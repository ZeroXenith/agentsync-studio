"""Tests for MCP matrix comparison, rule diffs, safe sync, rollback, and CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from agentsync_studio.adapters import discover_all
from agentsync_studio.cli import main
from agentsync_studio.demo import create_demo_workspace
from agentsync_studio.diff_engine import build_mcp_matrix, diff_rule_files
from agentsync_studio.snapshot import SnapshotManager
from agentsync_studio.sync_engine import (
    apply_mcp_sync,
    apply_preset_install,
    export_bundle,
    plan_mcp_sync,
    plan_preset_install,
)


def test_matrix_detects_drift_and_missing(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    matrix = build_mcp_matrix(report.agents)

    by_srv = {row.server_name: row for row in matrix}
    assert by_srv["github"].statuses["claude-code"] == "synced"
    assert by_srv["github"].statuses["codex"] == "synced"
    assert by_srv["filesystem"].statuses["codex"] == "drift"
    assert by_srv["playwright"].statuses["codex"] == "missing"


def test_rule_unified_diff(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}
    diff = diff_rule_files(
        by_id["claude-code"].rule_files[0].path,
        by_id["codex"].rule_files[0].path,
        left_label="Claude Code",
        right_label="OpenAI Codex",
    )
    assert diff["added"] > 0
    assert "Run ruff check and pytest" in diff["diff_text"]


def test_apply_sync_json_and_toml_with_snapshot_rollback(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}

    # Verify dry-run plan to Codex (TOML)
    codex_cfg_path = Path(by_id["codex"].config_path)
    original_toml = codex_cfg_path.read_text(encoding="utf-8")
    plan = plan_mcp_sync(
        by_id["claude-code"],
        by_id["codex"],
        server_names=["playwright", "filesystem"],
    )
    assert plan.to_add == ["playwright"]
    assert plan.to_update == ["filesystem"]
    assert codex_cfg_path.read_text(encoding="utf-8") == original_toml

    # Apply sync to Codex TOML while preserving top-level model key
    snap_toml, _ = apply_mcp_sync(
        by_id["claude-code"],
        by_id["codex"],
        mgr,
        server_names=["playwright", "filesystem"],
    )
    updated_toml = codex_cfg_path.read_text(encoding="utf-8")
    assert 'model = "gpt-5"' in updated_toml
    assert "[mcp_servers.playwright]" in updated_toml

    re_scan = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    codex_after = [a for a in re_scan.agents if a.id == "codex"][0]
    assert any(s.name == "playwright" for s in codex_after.mcp_servers)

    # Rollback TOML snapshot and confirm byte-for-byte restoration
    mgr.rollback(snap_toml.snapshot_id)
    assert codex_cfg_path.read_text(encoding="utf-8") == original_toml

    # Also test JSON sync to Windsurf
    snap_json, json_plan = apply_mcp_sync(
        by_id["claude-code"],
        by_id["windsurf"],
        mgr,
        server_names=["github"],
    )
    assert "github" in json_plan.to_add
    assert "github" in Path(by_id["windsurf"].config_path).read_text(encoding="utf-8")
    mgr.rollback(snap_json.snapshot_id)
    assert "github" not in Path(by_id["windsurf"].config_path).read_text(encoding="utf-8")


def test_sanitized_export_and_cli_demo_commands(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    demo_root = tmp_path / "sandbox"
    rc_scan = main(["scan", "--demo", "--demo-dir", str(demo_root), "--format", "json"])
    assert rc_scan == 0
    scan_json = json.loads(capsys.readouterr().out)
    assert scan_json["summary"]["installed_agents"] == 5

    rc_sync = main(
        [
            "sync",
            "--demo",
            "--demo-dir",
            str(demo_root),
            "--from",
            "claude-code",
            "--to",
            "windsurf",
            "--server",
            "playwright",
            "--apply",
        ]
    )
    assert rc_sync == 0
    assert "APPLIED:" in capsys.readouterr().out

    rc_snaps = main(["snapshots", "list", "--demo", "--demo-dir", str(demo_root)])
    assert rc_snaps == 0
    snaps = json.loads(capsys.readouterr().out)
    assert len(snaps) == 1

    home, ws = create_demo_workspace(tmp_path / "exp")
    rep = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    md = export_bundle(rep, build_mcp_matrix(rep.agents), fmt="markdown")
    assert "# AgentSync Studio Export" in md
    assert "| `github` |" in md


def test_preset_preview_install_and_rollback(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    codex = [a for a in report.agents if a.id == "codex"][0]
    codex_cfg = Path(codex.config_path)
    before = codex_cfg.read_text(encoding="utf-8")

    plan = plan_preset_install(codex, "fetch")
    assert plan.to_add == ["fetch"]
    assert "[mcp_servers.fetch]" in plan.preview_diff

    snap, _ = apply_preset_install(codex, "fetch", mgr)
    assert "[mcp_servers.fetch]" in codex_cfg.read_text(encoding="utf-8")

    mgr.rollback(snap.snapshot_id)
    assert codex_cfg.read_text(encoding="utf-8") == before
