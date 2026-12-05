"""Validated config file editing, MCP server CRUD, and rules editing/sync."""

from __future__ import annotations

import difflib
import json
import re
import tomllib
from pathlib import Path
from typing import Any

from .models import AgentProfile, MCPServerEntry, SnapshotRecord, SyncPlan
from .redaction import redact_env, redact_text
from .snapshot import SnapshotManager
from .sync_engine import _apply_servers, _plan_servers


def validate_config_syntax(content: str, config_format: str) -> None:
    """Validate JSON or TOML configuration syntax; raises ``ValueError`` if invalid."""
    if config_format == "toml":
        try:
            parsed = tomllib.loads(content)
        except tomllib.TOMLDecodeError as exc:
            raise ValueError(f"Invalid TOML syntax: {exc}") from exc
        if not isinstance(parsed, dict):
            raise ValueError("TOML configuration must decode to a table.")
        return

    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON syntax: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ValueError("JSON configuration must be a top-level object ({...}).")


def _compute_text_diff(
    before_text: str,
    after_text: str,
    filename: str,
    redact: bool = True,
) -> dict[str, Any]:
    left = (redact_text(before_text) if redact else before_text).splitlines(keepends=True)
    right = (redact_text(after_text) if redact else after_text).splitlines(keepends=True)
    diff_lines = list(
        difflib.unified_diff(
            left,
            right,
            fromfile=f"{filename} (before)",
            tofile=f"{filename} (after)",
        )
    )
    added = sum(1 for ln in diff_lines if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in diff_lines if ln.startswith("-") and not ln.startswith("---"))
    return {
        "diff_text": "".join(diff_lines),
        "added": added,
        "removed": removed,
        "changed": bool(diff_lines),
    }


def read_agent_config(agent: AgentProfile) -> dict[str, Any]:
    """Read raw config text and metadata for ``agent``."""
    path = Path(agent.config_path)
    exists = path.is_file()
    content = path.read_text(encoding="utf-8", errors="replace") if exists else ""
    return {
        "agent_id": agent.id,
        "display_name": agent.display_name,
        "config_path": str(path),
        "config_format": agent.config_format,
        "exists": exists,
        "content": content,
    }


def preview_raw_config_save(agent: AgentProfile, new_content: str) -> dict[str, Any]:
    """Validate ``new_content`` syntax and return a unified diff preview."""
    validate_config_syntax(new_content, agent.config_format)
    path = Path(agent.config_path)
    before = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    normalized = new_content if new_content.endswith("\n") else (new_content + "\n")
    diff = _compute_text_diff(before, normalized, path.name, redact=True)
    return {
        "valid": True,
        "agent_id": agent.id,
        "config_path": str(path),
        "config_format": agent.config_format,
        **diff,
    }


def save_raw_config(
    agent: AgentProfile,
    new_content: str,
    snapshot_manager: SnapshotManager,
) -> tuple[SnapshotRecord, dict[str, Any]]:
    """Validate, snapshot, and save raw configuration text for ``agent``."""
    preview = preview_raw_config_save(agent, new_content)
    path = Path(agent.config_path)
    snap = snapshot_manager.create_snapshot(
        files=[path],
        source_agent="editor",
        target_agent=agent.id,
        note=f"Edit raw {path.name} for {agent.display_name}",
    )
    normalized = new_content if new_content.endswith("\n") else (new_content + "\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(normalized, encoding="utf-8")
    return snap, preview


def upsert_mcp_server(
    agent: AgentProfile,
    server: MCPServerEntry,
    snapshot_manager: SnapshotManager | None = None,
    dry_run: bool = False,
) -> tuple[SnapshotRecord | None, SyncPlan]:
    """Add or update an MCP server definition on ``agent`` with optional snapshot apply."""
    if not server.name.strip():
        raise ValueError("MCP server name cannot be empty.")
    if not server.command.strip() and not (server.url or "").strip():
        raise ValueError("Provide either a command or an HTTP URL for the MCP server.")

    if dry_run or snapshot_manager is None:
        return None, _plan_servers("editor", agent, [server])

    note = f"Upsert MCP '{server.name}' on {agent.display_name}"
    snap, plan = _apply_servers("editor", agent, snapshot_manager, [server], note)
    return snap, plan


def _remove_toml_mcp_section(existing_text: str, server_name: str) -> str:
    header_re = re.compile(r"^\s*\[([^\]]+)\]\s*$")
    kept: list[str] = []
    skipping = False
    for line in existing_text.splitlines():
        match = header_re.match(line)
        if match:
            section = match.group(1).strip()
            if section == f"mcp_servers.{server_name}" or section.startswith(
                f"mcp_servers.{server_name}."
            ):
                skipping = True
            else:
                skipping = False
        if not skipping:
            kept.append(line)
    while kept and not kept[-1].strip():
        kept.pop()
    return ("\n".join(kept) + "\n") if kept else ""


def _render_deleted_config(
    agent: AgentProfile,
    server_name: str,
    redact_preview: bool = False,
) -> tuple[str, str]:
    path = Path(agent.config_path)
    if not path.is_file():
        raise FileNotFoundError(f"Config file does not exist: {path}")

    before_text = path.read_text(encoding="utf-8")
    if agent.config_format == "toml":
        data = tomllib.loads(before_text)
        mcp_tbl = data.get("mcp_servers", {})
        if not isinstance(mcp_tbl, dict) or server_name not in mcp_tbl:
            raise ValueError(f"MCP server '{server_name}' not found on {agent.id}.")
        after_text = _remove_toml_mcp_section(before_text, server_name)
        return before_text, after_text

    data = json.loads(before_text)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object.")
    key_name = "servers" if agent.id == "vscode" and "mcpServers" not in data else "mcpServers"
    srv_map = data.get(key_name)
    if not isinstance(srv_map, dict) or server_name not in srv_map:
        raise ValueError(f"MCP server '{server_name}' not found on {agent.id}.")

    def _mask_map(raw_map: dict[str, Any]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in raw_map.items():
            if isinstance(v, dict):
                copy_v = dict(v)
                if redact_preview and isinstance(copy_v.get("env"), dict):
                    copy_v["env"] = redact_env(
                        {str(ek): str(ev) for ek, ev in copy_v["env"].items()}
                    )
                out[k] = copy_v
            else:
                out[k] = v
        return out

    before_data = dict(data)
    before_data[key_name] = _mask_map(srv_map) if redact_preview else dict(srv_map)

    after_map = {k: v for k, v in srv_map.items() if k != server_name}
    after_data = dict(data)
    after_data[key_name] = _mask_map(after_map) if redact_preview else after_map

    return json.dumps(before_data, indent=2) + "\n", json.dumps(after_data, indent=2) + "\n"


def delete_mcp_server(
    agent: AgentProfile,
    server_name: str,
    snapshot_manager: SnapshotManager | None = None,
    dry_run: bool = False,
) -> tuple[SnapshotRecord | None, dict[str, Any]]:
    """Remove ``server_name`` from ``agent`` with unified diff preview and optional snapshot."""
    before_prev, after_prev = _render_deleted_config(agent, server_name, redact_preview=True)
    path = Path(agent.config_path)
    diff = _compute_text_diff(before_prev, after_prev, path.name, redact=True)
    result = {
        "agent_id": agent.id,
        "deleted": server_name,
        "target_path": str(path),
        **diff,
    }
    if dry_run or snapshot_manager is None:
        return None, result

    _, raw_after = _render_deleted_config(agent, server_name, redact_preview=False)
    snap = snapshot_manager.create_snapshot(
        files=[path],
        source_agent="editor",
        target_agent=agent.id,
        note=f"Delete MCP '{server_name}' from {agent.display_name}",
    )
    path.write_text(raw_after, encoding="utf-8")
    return snap, result


def _primary_rule(agent: AgentProfile) -> tuple[str, Path]:
    if not agent.rule_files:
        raise ValueError(f"Agent '{agent.id}' has no primary rule file path defined.")
    entry = agent.rule_files[0]
    return entry.label, Path(entry.path)


def read_rule_file(agent: AgentProfile) -> dict[str, Any]:
    """Read the primary instruction/rules file for ``agent``."""
    label, path = _primary_rule(agent)
    exists = path.is_file()
    content = path.read_text(encoding="utf-8", errors="replace") if exists else ""
    return {
        "agent_id": agent.id,
        "display_name": agent.display_name,
        "label": label,
        "path": str(path),
        "exists": exists,
        "content": content,
    }


def preview_rule_save(agent: AgentProfile, new_content: str) -> dict[str, Any]:
    """Compute a unified diff preview before saving ``agent``'s primary rule file."""
    label, path = _primary_rule(agent)
    before = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    normalized = new_content if new_content.endswith("\n") else (new_content + "\n")
    diff = _compute_text_diff(before, normalized, label, redact=True)
    return {
        "agent_id": agent.id,
        "label": label,
        "path": str(path),
        **diff,
    }


def save_rule_file(
    agent: AgentProfile,
    new_content: str,
    snapshot_manager: SnapshotManager,
) -> tuple[SnapshotRecord, dict[str, Any]]:
    """Snapshot and write ``new_content`` to ``agent``'s primary rule file."""
    preview = preview_rule_save(agent, new_content)
    label, path = _primary_rule(agent)
    snap = snapshot_manager.create_snapshot(
        files=[path],
        source_agent="editor",
        target_agent=agent.id,
        note=f"Edit rules {label} for {agent.display_name}",
    )
    normalized = new_content if new_content.endswith("\n") else (new_content + "\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(normalized, encoding="utf-8")
    return snap, preview


def sync_rule_file(
    source: AgentProfile,
    target: AgentProfile,
    snapshot_manager: SnapshotManager | None = None,
    dry_run: bool = False,
) -> tuple[SnapshotRecord | None, dict[str, Any]]:
    """Copy ``source`` primary rule text into ``target`` primary rule file."""
    if source.id == target.id:
        raise ValueError("Source and target agent cannot be the same.")
    src_data = read_rule_file(source)
    if not src_data["exists"]:
        raise FileNotFoundError(f"Source rule file does not exist: {src_data['path']}")
    if dry_run or snapshot_manager is None:
        return None, preview_rule_save(target, src_data["content"])

    _, dst_path = _primary_rule(target)
    preview = preview_rule_save(target, src_data["content"])
    snap = snapshot_manager.create_snapshot(
        files=[dst_path],
        source_agent=source.id,
        target_agent=target.id,
        note=f"Sync rules {src_data['label']} ({source.id} -> {target.id})",
    )
    normalized = (
        src_data["content"]
        if str(src_data["content"]).endswith("\n")
        else (str(src_data["content"]) + "\n")
    )
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    dst_path.write_text(normalized, encoding="utf-8")
    return snap, preview
