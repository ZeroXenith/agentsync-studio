"""Tests for cross-agent config discovery, TOML/JSON parsing, and redaction."""

from __future__ import annotations

from pathlib import Path

from agentsync_studio.adapters import (
    discover_all,
    discover_wsl_claude_home,
    serialize_report,
)
from agentsync_studio.demo import create_demo_workspace
from agentsync_studio.redaction import mask_value, redact_env, redact_text


def test_secret_redaction_never_leaks_tokens() -> None:
    fake_gh = "ghp_" + "SyntheticToken" + "1234567890abcd"
    fake_xai = "xai-" + "SyntheticKey" + "9876543210xyz"

    masked = redact_env(
        {
            "GITHUB_PERSONAL_ACCESS_TOKEN": fake_gh,
            "XAI_API_KEY": fake_xai,
            "LOG_LEVEL": "info",
        }
    )
    assert masked["LOG_LEVEL"] == "info"
    assert fake_gh not in masked["GITHUB_PERSONAL_ACCESS_TOKEN"]
    assert fake_xai not in masked["XAI_API_KEY"]
    assert masked["GITHUB_PERSONAL_ACCESS_TOKEN"].startswith("ghp...")
    assert mask_value("<YOUR_KEY>") == "<YOUR_KEY>"
    assert fake_gh not in redact_text(f"export TOKEN={fake_gh}")


def test_discover_demo_workspace_and_serialize(tmp_path: Path) -> None:
    home, ws = create_demo_workspace(tmp_path)
    report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=True)

    by_id = {agent.id: agent for agent in report.agents}
    assert by_id["claude-code"].status == "ready"
    assert len(by_id["claude-code"].mcp_servers) == 5
    assert by_id["codex"].config_format == "toml"
    assert {srv.name for srv in by_id["codex"].mcp_servers} == {
        "github",
        "filesystem",
        "grok-mcp",
    }
    assert len(by_id["antigravity"].skills) == 3

    serialized = serialize_report(report, redact=True)
    assert serialized["demo_mode"] is True
    assert len(serialized["agents"]) == 6


def test_corrupt_config_returns_error_profile_without_crashing(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".codex").mkdir(parents=True)
    (home / ".codex" / "config.toml").write_text("not = [valid toml", encoding="utf-8")

    fake_token = "ghp_" + "SyntheticToken" + "1234567890abcd"
    (home / ".claude.json").write_text(
        '{"mcpServers": {"gh": {"command": "npx", "env": {"TOKEN": "' + fake_token + '"}}}}',
        encoding="utf-8",
    )

    report = discover_all(home_dir=home)
    by_id = {agent.id: agent for agent in report.agents}
    assert by_id["codex"].status == "error"
    assert by_id["codex"].error is not None
    assert by_id["claude-code"].status == "ready"

    serialized = serialize_report(report, redact=True)
    claude_srv = [a for a in serialized["agents"] if a["id"] == "claude-code"][0]["mcp_servers"][0]
    assert fake_token not in claude_srv["env"]["TOKEN"]


def test_empty_antigravity_mcp_config_and_hidden_skills(tmp_path: Path) -> None:
    home = tmp_path / "home"
    cfg_dir = home / ".gemini" / "config"
    cfg_dir.mkdir(parents=True)
    (cfg_dir / "mcp_config.json").write_text("", encoding="utf-8")
    # Hidden directory (.system) and dir without SKILL.md must be ignored
    (home / ".codex" / "skills" / ".system").mkdir(parents=True)
    (home / ".codex" / "skills" / "empty-dir").mkdir(parents=True)
    (home / ".codex" / "config.toml").write_text('model = "gpt-5"\n', encoding="utf-8")

    report = discover_all(home_dir=home)
    by_id = {agent.id: agent for agent in report.agents}
    ag = by_id["antigravity"]
    assert ag.installed is True
    assert ag.status == "ready"
    assert ag.mcp_servers == []
    assert ag.config_path.endswith("mcp_config.json")
    assert by_id["codex"].skills == []


def test_antigravity_falls_back_to_legacy_settings_and_wsl_helper(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".gemini").mkdir(parents=True)
    (home / ".gemini" / "settings.json").write_text(
        '{"mcpServers": {"fetch": {"command": "uvx", "args": ["mcp-server-fetch"]}}}',
        encoding="utf-8",
    )
    report = discover_all(home_dir=home)
    by_id = {agent.id: agent for agent in report.agents}
    assert by_id["antigravity"].config_path.endswith("settings.json")
    assert [s.name for s in by_id["antigravity"].mcp_servers] == ["fetch"]
    # Explicit home_dir must never pull host WSL Claude Code into synthetic test scans
    assert by_id["claude-code"].installed is False

    distro_root = tmp_path / "Ubuntu-24.04"
    wsl_user = distro_root / "home" / "venus"
    wsl_user.mkdir(parents=True)
    (wsl_user / ".claude.json").write_text('{"mcpServers": {}}', encoding="utf-8")
    found = discover_wsl_claude_home(distro_roots=[distro_root])
    assert found == ("Ubuntu-24.04", wsl_user)
