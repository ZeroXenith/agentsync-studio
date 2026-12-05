"""Tests for config file editor, MCP CRUD, and rules editor/sync."""

from __future__ import annotations

from pathlib import Path

import pytest

from agentsync_studio.adapters import discover_all
from agentsync_studio.demo import create_demo_workspace
from agentsync_studio.editor import (
    delete_mcp_server,
    preview_raw_config_save,
    read_agent_config,
    read_rule_file,
    save_raw_config,
    save_rule_file,
    sync_rule_file,
    upsert_mcp_server,
)
from agentsync_studio.models import MCPServerEntry
from agentsync_studio.snapshot import SnapshotManager


def test_raw_config_validation_save_and_rollback(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}

    codex = by_id["codex"]
    raw = read_agent_config(codex)
    assert 'model = "gpt-5"' in raw["content"]

    with pytest.raises(ValueError, match="Invalid TOML"):
        preview_raw_config_save(codex, "broken = [toml")

    with pytest.raises(ValueError, match="Invalid JSON"):
        preview_raw_config_save(by_id["antigravity"], "{not-json")

    updated = raw["content"].replace('model = "gpt-5"', 'model = "gpt-5.2"')
    snap, prev = save_raw_config(codex, updated, mgr)
    assert prev["changed"] is True
    assert 'model = "gpt-5.2"' in Path(codex.config_path).read_text(encoding="utf-8")

    mgr.rollback(snap.snapshot_id)
    assert 'model = "gpt-5"' in Path(codex.config_path).read_text(encoding="utf-8")


def test_mcp_upsert_edit_and_delete_json_and_toml(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}

    custom = MCPServerEntry(
        name="custom-tools",
        command="uvx",
        args=("custom-mcp", "--port", "9000"),
        env={"MODE": "strict"},
    )

    # Codex TOML upsert + delete + rollback
    codex = by_id["codex"]
    codex_before = Path(codex.config_path).read_text(encoding="utf-8")
    snap_add, _ = upsert_mcp_server(codex, custom, mgr)
    assert snap_add is not None
    assert "[mcp_servers.custom-tools]" in Path(codex.config_path).read_text(encoding="utf-8")
    assert 'model = "gpt-5"' in Path(codex.config_path).read_text(encoding="utf-8")

    re_report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    codex_v2 = [a for a in re_report.agents if a.id == "codex"][0]
    snap_del, res_del = delete_mcp_server(codex_v2, "custom-tools", mgr)
    assert snap_del is not None
    assert res_del["deleted"] == "custom-tools"
    assert "[mcp_servers.custom-tools]" not in Path(codex.config_path).read_text(encoding="utf-8")

    mgr.rollback(snap_add.snapshot_id)
    assert Path(codex.config_path).read_text(encoding="utf-8") == codex_before

    # Antigravity JSON delete + rollback
    ag = by_id["antigravity"]
    ag_before = Path(ag.config_path).read_text(encoding="utf-8")
    snap_ag_del, _ = delete_mcp_server(ag, "playwright", mgr)
    assert snap_ag_del is not None
    assert "playwright" not in Path(ag.config_path).read_text(encoding="utf-8")
    mgr.rollback(snap_ag_del.snapshot_id)
    assert Path(ag.config_path).read_text(encoding="utf-8") == ag_before


def test_rules_edit_sync_and_rollback(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}

    ag = by_id["antigravity"]
    rule_info = read_rule_file(ag)
    assert rule_info["exists"] is True
    original = rule_info["content"]

    snap, _ = save_rule_file(ag, "# Updated Gemini Rules\n- Keep functions concise.\n", mgr)
    assert "Updated Gemini Rules" in Path(rule_info["path"]).read_text(encoding="utf-8")

    mgr.rollback(snap.snapshot_id)
    assert Path(rule_info["path"]).read_text(encoding="utf-8") == original

    snap_sync, _ = sync_rule_file(by_id["claude-code"], by_id["codex"], mgr)
    assert snap_sync is not None
    codex_rules = Path(by_id["codex"].rule_files[0].path).read_text(encoding="utf-8")
    assert "Prefer standard-library Python" in codex_rules
