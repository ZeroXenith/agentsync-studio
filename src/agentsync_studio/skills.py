"""Skill file inspection and snapshot-safe cross-agent syncing."""

from __future__ import annotations

import difflib
import re
from pathlib import Path
from typing import Any

from .models import AgentProfile, SnapshotRecord
from .snapshot import SnapshotManager

_SKILL_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def validate_skill_name(name: str) -> str:
    """Validate skill folder identifier, preventing path traversal."""
    cleaned = name.strip()
    if not cleaned or cleaned in {".", ".."} or not _SKILL_NAME_RE.match(cleaned):
        raise ValueError(f"Invalid skill name: '{name}'")
    return cleaned


def _skills_dir_for(agent: AgentProfile) -> Path:
    cfg_path = Path(agent.config_path)
    if agent.id == "claude-code":
        return cfg_path.parent / ".claude" / "skills"
    if agent.id == "codex":
        return cfg_path.parent / "skills"
    if agent.id == "antigravity":
        if cfg_path.parent.name == "config" and cfg_path.parent.parent.name == ".gemini":
            return cfg_path.parent / "skills"
        return cfg_path.parent / "config" / "skills"
    raise ValueError(f"Agent '{agent.display_name}' does not support skill directories.")


def read_skill(agent: AgentProfile, skill_name: str) -> dict[str, Any]:
    """Read ``SKILL.md`` and file listing for a skill belonging to ``agent``."""
    safe_name = validate_skill_name(skill_name)
    entry = next((s for s in agent.skills if s.name == safe_name), None)
    skill_dir = Path(entry.path) if entry else (_skills_dir_for(agent) / safe_name)
    skill_md = skill_dir / "SKILL.md"
    if not skill_dir.is_dir() or not skill_md.is_file():
        raise FileNotFoundError(f"Skill '{safe_name}' not found on {agent.display_name}.")
    files = sorted(p.relative_to(skill_dir).as_posix() for p in skill_dir.rglob("*") if p.is_file())
    return {
        "agent_id": agent.id,
        "display_name": agent.display_name,
        "name": safe_name,
        "path": str(skill_md),
        "content": skill_md.read_text(encoding="utf-8", errors="replace"),
        "files": files,
    }


def sync_skill(
    source: AgentProfile,
    target: AgentProfile,
    skill_name: str,
    snapshot_manager: SnapshotManager | None = None,
    dry_run: bool = False,
) -> tuple[SnapshotRecord | None, dict[str, Any]]:
    """Copy a skill's ``SKILL.md`` from ``source`` to ``target`` with diff preview & snapshot."""
    if source.id == target.id:
        raise ValueError("Source and target agent cannot be the same.")
    src_data = read_skill(source, skill_name)
    target_skills_dir = _skills_dir_for(target)
    target_skill_md = target_skills_dir / src_data["name"] / "SKILL.md"

    before = (
        target_skill_md.read_text(encoding="utf-8", errors="replace")
        if target_skill_md.is_file()
        else ""
    )
    after = src_data["content"]
    diff_lines = list(
        difflib.unified_diff(
            before.splitlines(keepends=True),
            after.splitlines(keepends=True),
            fromfile=f"{target.id}/{src_data['name']}/SKILL.md (before)",
            tofile=f"{target.id}/{src_data['name']}/SKILL.md (after)",
        )
    )
    preview = {
        "source_agent": source.id,
        "target_agent": target.id,
        "skill": src_data["name"],
        "target_path": str(target_skill_md),
        "changed": bool(diff_lines),
        "diff_text": "".join(diff_lines),
    }

    if dry_run or snapshot_manager is None:
        return None, preview

    snap = snapshot_manager.create_snapshot(
        files=[target_skill_md],
        source_agent=source.id,
        target_agent=target.id,
        note=f"Sync skill '{src_data['name']}' ({source.id} -> {target.id})",
    )
    target_skill_md.parent.mkdir(parents=True, exist_ok=True)
    target_skill_md.write_text(after, encoding="utf-8")
    return snap, preview
