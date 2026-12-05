"""Safe MCP configuration planning, JSON/TOML writing, and sanitized exports."""

from __future__ import annotations

import dataclasses
import difflib
import json
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .adapters import serialize_report
from .models import (
    AgentProfile,
    MatrixRow,
    MCPServerEntry,
    ScanReport,
    SnapshotRecord,
    SyncPlan,
)
from .presets import get_preset
from .redaction import redact_env
from .snapshot import SnapshotManager


def _toml_quote(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def _render_toml_server_block(server: MCPServerEntry) -> list[str]:
    lines = [f"[mcp_servers.{server.name}]"]
    if server.url:
        lines.append(f"url = {_toml_quote(server.url)}")
    if server.command:
        lines.append(f"command = {_toml_quote(server.command)}")
    if server.args:
        rendered_args = ", ".join(_toml_quote(arg) for arg in server.args)
        lines.append(f"args = [{rendered_args}]")
    if server.env:
        lines.append("")
        lines.append(f"[mcp_servers.{server.name}.env]")
        for key in sorted(server.env):
            lines.append(f"{key} = {_toml_quote(server.env[key])}")
    return lines


def _upsert_toml_mcp_servers(existing_text: str, servers: Sequence[MCPServerEntry]) -> str:
    """Replace or append ``[mcp_servers.<name>]`` sections while keeping unrelated keys."""
    lines = existing_text.splitlines()
    target_names = {srv.name for srv in servers}
    header_re = re.compile(r"^\s*\[([^\]]+)\]\s*$")

    kept: list[str] = []
    skipping = False
    for line in lines:
        match = header_re.match(line)
        if match:
            section = match.group(1).strip()
            if section.startswith("mcp_servers."):
                parts = section.split(".")
                skipping = len(parts) >= 2 and parts[1] in target_names
            else:
                skipping = False
        if not skipping:
            kept.append(line)

    while kept and not kept[-1].strip():
        kept.pop()

    for srv in servers:
        if kept:
            kept.append("")
        kept.extend(_render_toml_server_block(srv))

    return "\n".join(kept) + "\n"


def _server_to_json_obj(server: MCPServerEntry, redact: bool = False) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    if server.url:
        obj["url"] = server.url
    if server.command:
        obj["command"] = server.command
    if server.args:
        obj["args"] = list(server.args)
    if server.env:
        obj["env"] = redact_env(server.env) if redact else dict(server.env)
    return obj


def _render_updated_config(
    target: AgentProfile,
    selected: Sequence[MCPServerEntry],
    redact_preview: bool = False,
) -> str:
    target_path = Path(target.config_path)
    existing_text = target_path.read_text(encoding="utf-8") if target_path.is_file() else ""

    if target.config_format == "toml":
        rendered_servers = [
            MCPServerEntry(
                name=s.name,
                command=s.command,
                args=s.args,
                env=redact_env(s.env) if redact_preview else dict(s.env),
                url=s.url,
                transport=s.transport,
            )
            for s in selected
        ]
        return _upsert_toml_mcp_servers(existing_text, rendered_servers)

    data: dict[str, Any] = {}
    if existing_text.strip():
        parsed = json.loads(existing_text)
        if isinstance(parsed, dict):
            data = parsed

    key_name = "servers" if target.id == "vscode" and "mcpServers" not in data else "mcpServers"
    current_map = data.get(key_name)
    if not isinstance(current_map, dict):
        current_map = {}

    if redact_preview:
        sanitized_map: dict[str, Any] = {}
        for k, v in current_map.items():
            if isinstance(v, dict):
                entry = dict(v)
                if isinstance(entry.get("env"), dict):
                    entry["env"] = redact_env({str(ek): str(ev) for ek, ev in entry["env"].items()})
                sanitized_map[k] = entry
            else:
                sanitized_map[k] = v
        current_map = sanitized_map

    for srv in selected:
        current_map[srv.name] = _server_to_json_obj(srv, redact=redact_preview)
    data[key_name] = current_map
    return json.dumps(data, indent=2) + "\n"


def _select_servers(
    source: AgentProfile,
    server_names: Sequence[str] | None,
) -> list[MCPServerEntry]:
    if not server_names:
        return list(source.mcp_servers)
    wanted = set(server_names)
    selected = [srv for srv in source.mcp_servers if srv.name in wanted]
    missing = sorted(wanted - {srv.name for srv in selected})
    if missing:
        raise ValueError(
            f"Server(s) {missing} not found on source agent '{source.id}'."
        )
    return selected


def _plan_servers(
    source_id: str,
    target: AgentProfile,
    selected: Sequence[MCPServerEntry],
) -> SyncPlan:
    target_by_name = {srv.name: srv for srv in target.mcp_servers}

    to_add: list[str] = []
    to_update: list[str] = []
    unchanged: list[str] = []

    for srv in selected:
        existing = target_by_name.get(srv.name)
        if existing is None:
            to_add.append(srv.name)
        elif existing.signature() != srv.signature():
            to_update.append(srv.name)
        else:
            unchanged.append(srv.name)

    target_path = Path(target.config_path)
    before_text = (
        _render_updated_config(target, [], redact_preview=True)
        if target_path.is_file()
        else ""
    )
    after_text = _render_updated_config(target, selected, redact_preview=True)
    diff_lines = list(
        difflib.unified_diff(
            before_text.splitlines(keepends=True),
            after_text.splitlines(keepends=True),
            fromfile=f"{target_path.name} (before)",
            tofile=f"{target_path.name} (after)",
        )
    )
    return SyncPlan(
        source_agent=source_id,
        target_agent=target.id,
        target_path=str(target_path),
        to_add=to_add,
        to_update=to_update,
        unchanged=unchanged,
        preview_diff="".join(diff_lines),
    )


def _apply_servers(
    source_id: str,
    target: AgentProfile,
    snapshot_manager: SnapshotManager,
    selected: Sequence[MCPServerEntry],
    note: str,
) -> tuple[SnapshotRecord, SyncPlan]:
    plan = _plan_servers(source_id, target, selected)
    target_path = Path(target.config_path)
    snapshot = snapshot_manager.create_snapshot(
        files=[target_path],
        source_agent=source_id,
        target_agent=target.id,
        note=note,
    )
    updated_text = _render_updated_config(target, selected, redact_preview=False)
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(updated_text, encoding="utf-8")
    return snapshot, plan


def plan_mcp_sync(
    source: AgentProfile,
    target: AgentProfile,
    server_names: Sequence[str] | None = None,
) -> SyncPlan:
    """Compute a dry-run sync plan and redacted unified diff without modifying files."""
    if source.id == target.id:
        raise ValueError("Source and target agent cannot be the same.")
    selected = _select_servers(source, server_names)
    return _plan_servers(source.id, target, selected)


def apply_mcp_sync(
    source: AgentProfile,
    target: AgentProfile,
    snapshot_manager: SnapshotManager,
    server_names: Sequence[str] | None = None,
) -> tuple[SnapshotRecord, SyncPlan]:
    """Create a pre-sync snapshot and write selected MCP entries to ``target``."""
    if source.id == target.id:
        raise ValueError("Source and target agent cannot be the same.")
    selected = _select_servers(source, server_names)
    note = f"Sync {len(selected)} MCP server(s) from {source.id} to {target.id}"
    return _apply_servers(source.id, target, snapshot_manager, selected, note)


def _resolve_preset_entry(
    preset_name: str,
    env_overrides: dict[str, str] | None = None,
) -> MCPServerEntry:
    preset = get_preset(preset_name)
    merged_env = dict(preset.server.env)
    if env_overrides:
        for key, val in env_overrides.items():
            clean_val = str(val).strip()
            if clean_val:
                merged_env[str(key)] = clean_val
    return MCPServerEntry(
        name=preset.server.name,
        command=preset.server.command,
        args=preset.server.args,
        env=merged_env,
        url=preset.server.url,
        transport=preset.server.transport,
    )


def plan_preset_install(
    target: AgentProfile,
    preset_name: str,
    env_overrides: dict[str, str] | None = None,
) -> SyncPlan:
    """Preview installing a built-in MCP preset into ``target``."""
    entry = _resolve_preset_entry(preset_name, env_overrides=env_overrides)
    return _plan_servers(f"preset:{preset_name}", target, [entry])


def apply_preset_install(
    target: AgentProfile,
    preset_name: str,
    snapshot_manager: SnapshotManager,
    env_overrides: dict[str, str] | None = None,
) -> tuple[SnapshotRecord, SyncPlan]:
    """Snapshot ``target`` config and install a curated MCP preset."""
    entry = _resolve_preset_entry(preset_name, env_overrides=env_overrides)
    note = f"Install MCP preset '{preset_name}' into {target.id}"
    return _apply_servers(f"preset:{preset_name}", target, snapshot_manager, [entry], note)


def export_bundle(
    report: ScanReport,
    matrix: Sequence[MatrixRow],
    fmt: str = "json",
) -> str:
    """Export a secret-redacted inventory and matrix report as JSON or Markdown."""
    if fmt == "json":
        payload = serialize_report(report, redact=True)
        payload["matrix"] = [dataclasses.asdict(row) for row in matrix]
        return json.dumps(payload, indent=2, ensure_ascii=False)

    if fmt == "markdown":
        installed = [a for a in report.agents if a.installed]
        lines = [
            "# AgentSync Studio Export",
            "",
            f"- **Mode**: `{'DEMO' if report.demo_mode else 'LOCAL'}`",
            f"- **Detected Agents**: {len(installed)} / {len(report.agents)}",
            f"- **Unique MCP Servers**: {len(matrix)}",
            "",
            "## Detected Agents",
            "",
            "| Agent | Format | Status | MCP Servers | Rules | Skills |",
            "| --- | --- | --- | ---: | ---: | ---: |",
        ]
        for agent in installed:
            rules_count = sum(1 for r in agent.rule_files if r.exists)
            lines.append(
                f"| **{agent.display_name}** (`{agent.id}`) | `{agent.config_format.upper()}` "
                f"| `{agent.status}` | {len(agent.mcp_servers)} | {rules_count} "
                f"| {len(agent.skills)} |"
            )

        lines.extend(["", "## MCP Alignment Matrix", ""])
        if matrix:
            header = "| Server | " + " | ".join(a.id for a in installed) + " |"
            sep = "| --- | " + " | ".join("---" for _ in installed) + " |"
            lines.extend([header, sep])
            for row in matrix:
                cells = " | ".join(row.statuses.get(a.id, "missing") for a in installed)
                lines.append(f"| `{row.server_name}` | {cells} |")
        else:
            lines.append("_No MCP servers discovered._")
        return "\n".join(lines)

    raise ValueError(f"Unsupported export format: {fmt}")
