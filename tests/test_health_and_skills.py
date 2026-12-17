"""Tests for live MCP stdio probing, CLI check, and skill inspection/sync."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from agentsync_studio.adapters import discover_all
from agentsync_studio.cli import main
from agentsync_studio.demo import create_demo_workspace
from agentsync_studio.health import probe_mcp_server, probe_stdio_mcp
from agentsync_studio.models import MCPServerEntry
from agentsync_studio.skills import read_skill, sync_skill
from agentsync_studio.snapshot import SnapshotManager


def test_probe_stdio_mcp_against_real_subprocess(tmp_path: Path) -> None:
    server_script = tmp_path / "echo_mcp.py"
    server_script.write_text(
        """
import json, sys
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    msg = json.loads(line)
    mid = msg.get("id")
    method = msg.get("method")
    if method == "initialize":
        resp = {"jsonrpc": "2.0", "id": mid, "result": {"serverInfo": {"name": "mock-mcp"}}}
        sys.stdout.write(json.dumps(resp) + "\\n")
        sys.stdout.flush()
    elif method == "tools/list":
        tools = [{"name": "ping", "description": "Ping"}, {"name": "echo", "description": "Echo"}]
        payload = json.dumps({"jsonrpc": "2.0", "id": mid, "result": {"tools": tools}})
        sys.stdout.write(payload + "\\n")
        sys.stdout.flush()
""",
        encoding="utf-8",
    )

    entry = MCPServerEntry(
        name="real-py-mcp",
        command=sys.executable,
        args=(str(server_script),),
    )
    res = probe_stdio_mcp(entry, timeout=5.0)
    assert res.ok is True
    assert res.status == "healthy"
    assert res.tool_count == 2
    assert res.server_info["name"] == "mock-mcp"
    assert res.latency_ms is not None


def test_probe_stdio_missing_command_and_stderr_error(tmp_path: Path) -> None:
    missing = probe_stdio_mcp(MCPServerEntry(name="nope", command="definitely-not-installed-xyz"))
    assert missing.ok is False
    assert missing.status == "command_not_found"

    broken_script = tmp_path / "broken_mcp.py"
    broken_script.write_text(
        "import sys; sys.stderr.write('Missing XAI_API_KEY\\n'); sys.exit(2)",
        encoding="utf-8",
    )
    broken = probe_stdio_mcp(
        MCPServerEntry(name="broken", command=sys.executable, args=(str(broken_script),))
    )
    assert broken.ok is False
    assert broken.status == "error"
    assert "Missing XAI_API_KEY" in (broken.error or "")

    demo_pg = probe_mcp_server(MCPServerEntry(name="postgres"), demo_mode=True)
    assert demo_pg.ok is False
    assert "demo diagnostic" in (demo_pg.error or "")


def test_skills_read_sync_rollback_and_cli_check(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    home, ws = create_demo_workspace(tmp_path)
    mgr = SnapshotManager(tmp_path / "snaps")
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)
    by_id = {a.id: a for a in report.agents}

    skill = read_skill(by_id["antigravity"], "sql-audit")
    assert "sql-audit" in skill["content"]

    snap, prev = sync_skill(by_id["antigravity"], by_id["codex"], "sql-audit", mgr)
    assert snap is not None
    assert prev["changed"] is True
    codex_skill_md = home / ".codex" / "skills" / "sql-audit" / "SKILL.md"
    assert codex_skill_md.is_file()

    mgr.rollback(snap.snapshot_id)
    assert not codex_skill_md.exists()

    rc = main(["check", "--demo", "--demo-dir", str(tmp_path / "cli_demo"), "--format", "json"])
    assert rc == 1  # demo postgres intentionally reports error
    check_out = json.loads(capsys.readouterr().out)
    assert any(item["server_name"] == "github" and item["ok"] is True for item in check_out)


def test_skills_sync_with_antigravity_mcp_config_layout(tmp_path: Path) -> None:
    home = tmp_path / "home"
    ag_cfg = home / ".gemini" / "config"
    skill_dir = ag_cfg / "skills" / "local-memory"
    skill_dir.mkdir(parents=True)
    (ag_cfg / "mcp_config.json").write_text('{"mcpServers": {}}', encoding="utf-8")
    (skill_dir / "SKILL.md").write_text(
        "---\nname: local-memory\ndescription: Load local memory.\n---\n# Memory\n",
        encoding="utf-8",
    )
    (home / ".codex").mkdir(parents=True)
    (home / ".codex" / "config.toml").write_text('model = "gpt-5"\n', encoding="utf-8")

    report = discover_all(home_dir=home)
    by_id = {a.id: a for a in report.agents}
    assert by_id["antigravity"].config_path.endswith("mcp_config.json")

    mgr = SnapshotManager(tmp_path / "snaps")
    snap, prev = sync_skill(by_id["antigravity"], by_id["codex"], "local-memory", mgr)
    assert snap is not None
    assert prev["changed"] is True
    assert (home / ".codex" / "skills" / "local-memory" / "SKILL.md").is_file()
