"""Cross-agent MCP matrix comparison and rules unified-diff helpers."""

from __future__ import annotations

import difflib
from collections import Counter
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .models import AgentProfile, MatrixRow, ScanReport
from .redaction import redact_text


def _format_signature(sig: tuple[object, ...]) -> str:
    transport, command, args, url, env_keys = sig
    if url:
        base = f"{transport}:{url}"
    else:
        arg_text = " ".join(str(a) for a in args) if isinstance(args, tuple) else ""
        base = f"{command} {arg_text}".strip()
    if env_keys:
        keys = ", ".join(str(k) for k in env_keys) if isinstance(env_keys, tuple) else ""
        return f"{base} [env: {keys}]"
    return base


def build_mcp_matrix(agents: Sequence[AgentProfile]) -> list[MatrixRow]:
    """Build cross-agent alignment rows for all discovered MCP servers."""
    active_agents = [agent for agent in agents if agent.installed]
    server_names = sorted(
        {srv.name for agent in active_agents for srv in agent.mcp_servers}
    )

    rows: list[MatrixRow] = []
    for name in server_names:
        present: dict[str, tuple[object, ...]] = {}
        for agent in active_agents:
            match = next((srv for srv in agent.mcp_servers if srv.name == name), None)
            if match is not None:
                present[agent.id] = match.signature()

        counts = Counter(present.values())
        canonical_sig = counts.most_common(1)[0][0]
        statuses: dict[str, str] = {}
        for agent in active_agents:
            sig = present.get(agent.id)
            if sig is None:
                statuses[agent.id] = "missing"
            elif sig == canonical_sig:
                statuses[agent.id] = "synced"
            else:
                statuses[agent.id] = "drift"

        rows.append(
            MatrixRow(
                server_name=name,
                statuses=statuses,
                canonical_signature=_format_signature(canonical_sig),
            )
        )
    return rows


def summarize_report(report: ScanReport, matrix: Sequence[MatrixRow]) -> dict[str, int]:
    """Compute top-level KPI metrics for CLI and Web UI summary cards."""
    installed = [agent for agent in report.agents if agent.installed]
    drifted = sum(
        1 for row in matrix if any(status == "drift" for status in row.statuses.values())
    )
    missing_cells = sum(
        1 for row in matrix if any(status == "missing" for status in row.statuses.values())
    )
    total_rules = sum(sum(1 for r in agent.rule_files if r.exists) for agent in installed)
    total_skills = sum(len(agent.skills) for agent in installed)
    return {
        "installed_agents": len(installed),
        "total_agents": len(report.agents),
        "unique_servers": len(matrix),
        "drifted_servers": drifted,
        "missing_cells": missing_cells,
        "total_rules": total_rules,
        "total_skills": total_skills,
    }


def diff_rule_files(
    left_path: str | Path,
    right_path: str | Path,
    left_label: str = "left",
    right_label: str = "right",
) -> dict[str, Any]:
    """Compute a sanitized unified diff between two agent rule files."""
    left_p = Path(left_path)
    right_p = Path(right_path)

    left_lines = (
        redact_text(left_p.read_text(encoding="utf-8", errors="replace")).splitlines(keepends=True)
        if left_p.is_file()
        else []
    )
    right_lines = (
        redact_text(right_p.read_text(encoding="utf-8", errors="replace")).splitlines(keepends=True)
        if right_p.is_file()
        else []
    )

    diff_lines = list(
        difflib.unified_diff(
            left_lines,
            right_lines,
            fromfile=f"{left_label} ({left_p.name})",
            tofile=f"{right_label} ({right_p.name})",
        )
    )
    added = sum(1 for ln in diff_lines if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in diff_lines if ln.startswith("-") and not ln.startswith("---"))
    return {
        "left_label": left_label,
        "right_label": right_label,
        "left_path": str(left_p),
        "right_path": str(right_p),
        "left_exists": left_p.is_file(),
        "right_exists": right_p.is_file(),
        "added": added,
        "removed": removed,
        "diff_text": "".join(diff_lines),
    }


_SKILL_CAPABLE_IDS = {"claude-code", "codex", "antigravity"}


def build_recommendations(
    report: ScanReport,
    matrix: Sequence[MatrixRow],
) -> list[dict[str, Any]]:
    """Compute actionable cross-agent alignment suggestions for the Overview dashboard."""
    installed = [agent for agent in report.agents if agent.installed]
    by_id = {agent.id: agent for agent in installed}
    recs: list[dict[str, Any]] = []

    # 1. Missing primary rule files
    rule_sources = [
        agent
        for agent in installed
        if agent.rule_files and agent.rule_files[0].exists and agent.rule_files[0].line_count > 0
    ]
    if rule_sources:
        best_rule_src = max(rule_sources, key=lambda a: a.rule_files[0].line_count)
        for dst in installed:
            if dst.id == best_rule_src.id or not dst.rule_files:
                continue
            if not dst.rule_files[0].exists:
                recs.append(
                    {
                        "id": f"rule:{best_rule_src.id}:{dst.id}",
                        "kind": "sync_rule",
                        "source": best_rule_src.id,
                        "source_name": best_rule_src.display_name,
                        "target": dst.id,
                        "target_name": dst.display_name,
                        "label": best_rule_src.rule_files[0].label,
                    }
                )

    # 2. Missing skills across skill-capable agents
    skill_agents = [agent for agent in installed if agent.id in _SKILL_CAPABLE_IDS]
    seen_skill_pairs: set[tuple[str, str]] = set()
    for src in skill_agents:
        for skill in src.skills:
            for dst in skill_agents:
                if dst.id == src.id:
                    continue
                if any(s.name == skill.name for s in dst.skills):
                    continue
                if (dst.id, skill.name) in seen_skill_pairs:
                    continue
                seen_skill_pairs.add((dst.id, skill.name))
                recs.append(
                    {
                        "id": f"skill:{src.id}:{dst.id}:{skill.name}",
                        "kind": "sync_skill",
                        "source": src.id,
                        "source_name": src.display_name,
                        "target": dst.id,
                        "target_name": dst.display_name,
                        "skill": skill.name,
                    }
                )

    # 3. Drifted or missing MCP servers (drift prioritized before missing)
    drift_mcps: list[dict[str, Any]] = []
    missing_mcps: list[dict[str, Any]] = []
    for row in matrix:
        src_id = next(
            (a.id for a in installed if row.statuses.get(a.id) == "synced"),
            None,
        )
        if src_id is None:
            continue
        drifted = [a for a in installed if row.statuses.get(a.id) == "drift"]
        missing = [a for a in installed if row.statuses.get(a.id) == "missing"]
        if not drifted and not missing:
            continue
        targets = [
            {"id": a.id, "name": a.display_name, "status": row.statuses[a.id]}
            for a in (drifted + missing)
        ]
        item = {
            "id": f"mcp:{row.server_name}",
            "kind": "sync_mcp",
            "server": row.server_name,
            "source": src_id,
            "source_name": by_id[src_id].display_name,
            "targets": targets,
            "reason": "drift" if drifted else "missing",
        }
        if drifted:
            drift_mcps.append(item)
        else:
            missing_mcps.append(item)

    recs.extend(drift_mcps)
    recs.extend(missing_mcps)
    return recs[:12]
