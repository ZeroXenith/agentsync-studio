"""Integration tests for AgentSync Studio HTTP REST API and static UI delivery."""

from __future__ import annotations

import json
import threading
import urllib.request
from collections.abc import Iterator
from pathlib import Path

import pytest

from agentsync_studio.demo import create_demo_workspace
from agentsync_studio.server import create_http_server


@pytest.fixture()
def studio_http_url(tmp_path: Path) -> Iterator[tuple[str, Path]]:
    home, ws = create_demo_workspace(tmp_path)
    snap_dir = tmp_path / "snaps"
    srv = create_http_server(
        host="127.0.0.1",
        port=0,
        home_dir=home,
        workspace_dir=ws,
        snapshot_dir=snap_dir,
        demo_mode=True,
    )
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    host, port = srv.server_address
    try:
        yield f"http://{host}:{port}", home
    finally:
        srv.shutdown()
        srv.server_close()


def _http_json(url: str, payload: dict[str, object] | None = None) -> dict[str, object]:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if data is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with opener.open(req, timeout=5.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def test_static_ui_and_rest_api_lifecycle(studio_http_url: tuple[str, Path]) -> None:
    base_url, home = studio_http_url
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(f"{base_url}/", timeout=5.0) as resp:
        html = resp.read().decode("utf-8")
        assert resp.status == 200
        assert "AgentSync Studio" in html
        for tab_id in ("tab-overview", "tab-mcps", "tab-rules-skills", "tab-advanced"):
            assert tab_id in html

    scan = _http_json(f"{base_url}/api/scan")
    assert scan["demo_mode"] is True
    assert scan["summary"]["installed_agents"] == 5
    assert isinstance(scan.get("recommendations"), list)
    assert len(scan["recommendations"]) > 0

    diff = _http_json(f"{base_url}/api/diff/rules?left=claude-code&right=codex")
    assert diff["added"] > 0

    preview = _http_json(
        f"{base_url}/api/sync/preview",
        {"source": "claude-code", "target": "codex", "servers": ["playwright"]},
    )
    assert preview["to_add"] == ["playwright"]

    codex_path = home / ".codex" / "config.toml"
    before_toml = codex_path.read_text(encoding="utf-8")

    applied = _http_json(
        f"{base_url}/api/sync/apply",
        {"source": "claude-code", "target": "codex", "servers": ["playwright"]},
    )
    snap_id = applied["snapshot"]["snapshot_id"]
    assert "[mcp_servers.playwright]" in codex_path.read_text(encoding="utf-8")

    snaps = _http_json(f"{base_url}/api/snapshots")
    assert len(snaps["snapshots"]) == 1

    _http_json(f"{base_url}/api/snapshots/rollback", {"snapshot_id": snap_id})
    assert codex_path.read_text(encoding="utf-8") == before_toml

    exported = _http_json(f"{base_url}/api/export?format=markdown")
    assert "# AgentSync Studio Export" in exported["content"]

    presets = _http_json(f"{base_url}/api/presets")
    assert any(p["name"] == "grok-mcp" for p in presets["presets"])

    p_preview = _http_json(
        f"{base_url}/api/presets/preview",
        {"target": "codex", "preset": "fetch"},
    )
    assert p_preview["to_add"] == ["fetch"]

    p_apply = _http_json(
        f"{base_url}/api/presets/apply",
        {"target": "codex", "preset": "fetch"},
    )
    assert "[mcp_servers.fetch]" in codex_path.read_text(encoding="utf-8")
    _http_json(
        f"{base_url}/api/snapshots/rollback",
        {"snapshot_id": p_apply["snapshot"]["snapshot_id"]},
    )
    assert codex_path.read_text(encoding="utf-8") == before_toml

    raw_cfg = _http_json(f"{base_url}/api/config?agent=codex")
    assert 'model = "gpt-5"' in raw_cfg["content"]

    cfg_save = _http_json(
        f"{base_url}/api/config/save",
        {"agent": "codex", "content": raw_cfg["content"].replace("gpt-5", "gpt-5-mini")},
    )
    assert "gpt-5-mini" in codex_path.read_text(encoding="utf-8")
    _http_json(
        f"{base_url}/api/snapshots/rollback",
        {"snapshot_id": cfg_save["snapshot"]["snapshot_id"]},
    )
    assert codex_path.read_text(encoding="utf-8") == before_toml

    mcp_up = _http_json(
        f"{base_url}/api/mcp/upsert",
        {
            "agent": "codex",
            "server": {"name": "my-api", "command": "uvx", "args": ["my-api-mcp"]},
            "dry_run": False,
        },
    )
    assert "[mcp_servers.my-api]" in codex_path.read_text(encoding="utf-8")
    _http_json(
        f"{base_url}/api/mcp/delete",
        {"agent": "codex", "name": "my-api", "dry_run": False},
    )
    assert "[mcp_servers.my-api]" not in codex_path.read_text(encoding="utf-8")
    _http_json(
        f"{base_url}/api/snapshots/rollback",
        {"snapshot_id": mcp_up["snapshot"]["snapshot_id"]},
    )
    assert codex_path.read_text(encoding="utf-8") == before_toml

    rule_info = _http_json(f"{base_url}/api/rules?agent=antigravity")
    assert rule_info["exists"] is True
    rule_save = _http_json(
        f"{base_url}/api/rules/save",
        {"agent": "antigravity", "content": "# Edited Gemini\n- Fast tests.\n"},
    )
    assert rule_save["preview"]["changed"] is True
    _http_json(
        f"{base_url}/api/snapshots/rollback",
        {"snapshot_id": rule_save["snapshot"]["snapshot_id"]},
    )

    health = _http_json(f"{base_url}/api/mcp/health", {"agent": "claude-code"})
    assert len(health["results"]) == 5
    gh_health = [r for r in health["results"] if r["server_name"] == "github"][0]
    assert gh_health["ok"] is True
    assert gh_health["tool_count"] >= 1

    skill_info = _http_json(f"{base_url}/api/skills?agent=antigravity&name=sql-audit")
    assert "sql-audit" in skill_info["content"]

    skill_sync = _http_json(
        f"{base_url}/api/skills/sync",
        {"source": "antigravity", "target": "codex", "name": "sql-audit", "dry_run": False},
    )
    assert skill_sync["preview"]["changed"] is True
    _http_json(
        f"{base_url}/api/snapshots/rollback",
        {"snapshot_id": skill_sync["snapshot"]["snapshot_id"]},
    )
