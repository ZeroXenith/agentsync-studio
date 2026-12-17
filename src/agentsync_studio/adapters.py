"""Cross-agent configuration, MCP server, rule file, and skill discovery."""

from __future__ import annotations

import dataclasses
import json
import subprocess
import sys
import tomllib
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .models import (
    AgentProfile,
    MCPServerEntry,
    RuleFileEntry,
    ScanReport,
    SkillEntry,
)
from .redaction import redact_env, redact_text


@dataclass(frozen=True)
class AgentAdapterSpec:
    """Declarative specification describing where an AI coding agent keeps config."""

    id: str
    display_name: str
    config_format: str
    resolve_config: Callable[[Path, Path | None], Path]
    resolve_rules: Callable[[Path, Path | None], list[tuple[str, Path]]]
    resolve_skills_dir: Callable[[Path], Path | None]


def _read_rule_entry(label: str, path: Path) -> RuleFileEntry:
    if not path.is_file():
        return RuleFileEntry(label=label, path=str(path), exists=False)
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    preview = redact_text("\n".join(lines[:6]))
    return RuleFileEntry(
        label=label,
        path=str(path),
        exists=True,
        line_count=len(lines),
        preview=preview,
    )


def _discover_skills(skills_dir: Path | None) -> list[SkillEntry]:
    if skills_dir is None or not skills_dir.is_dir():
        return []
    entries: list[SkillEntry] = []
    for item in sorted(skills_dir.iterdir()):
        if not item.is_dir() or item.name.startswith("."):
            continue
        skill_md = item / "SKILL.md"
        if not skill_md.is_file():
            continue
        desc = ""
        for raw in skill_md.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw.strip()
            if line and not line.startswith("---") and not line.startswith("#"):
                if line.lower().startswith("description:"):
                    desc = line.split(":", 1)[1].strip()
                else:
                    desc = line
                break
        entries.append(SkillEntry(name=item.name, path=str(item), description=desc[:120]))
    return entries


def _parse_mcp_mapping(raw_servers: Any) -> list[MCPServerEntry]:
    if not isinstance(raw_servers, dict):
        return []
    parsed: list[MCPServerEntry] = []
    for name in sorted(raw_servers):
        cfg = raw_servers[name]
        if not isinstance(cfg, dict):
            continue
        url = str(cfg["url"]) if cfg.get("url") else None
        command = str(cfg.get("command", ""))
        raw_args = cfg.get("args") or []
        args = tuple(str(a) for a in raw_args) if isinstance(raw_args, list) else ()
        raw_env = cfg.get("env") or {}
        env = (
            {str(k): str(v) for k, v in raw_env.items()}
            if isinstance(raw_env, dict)
            else {}
        )
        transport = "http" if url else str(cfg.get("type", "stdio"))
        parsed.append(
            MCPServerEntry(
                name=str(name),
                command=command,
                args=args,
                env=env,
                url=url,
                transport=transport,
            )
        )
    return parsed


def _parse_config_file(path: Path, config_format: str) -> list[MCPServerEntry]:
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return []

    if config_format == "toml":
        data = tomllib.loads(text)
        return _parse_mcp_mapping(data.get("mcp_servers", {}))

    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object.")
    raw = data.get("mcpServers")
    if raw is None:
        raw = data.get("servers", {})
    return _parse_mcp_mapping(raw)


def _antigravity_config(home: Path, _ws: Path | None) -> Path:
    cfg_new = home / ".gemini" / "config" / "mcp_config.json"
    cfg_legacy = home / ".gemini" / "settings.json"
    if cfg_new.is_file():
        has_content = bool(cfg_new.read_text(encoding="utf-8", errors="replace").strip())
        if has_content or not cfg_legacy.is_file():
            return cfg_new
    if cfg_legacy.is_file():
        return cfg_legacy
    return cfg_new


def _antigravity_rules(home: Path, _ws: Path | None) -> list[tuple[str, Path]]:
    cfg_rules = home / ".gemini" / "config" / "GEMINI.md"
    legacy_rules = home / ".gemini" / "GEMINI.md"
    primary = cfg_rules if cfg_rules.exists() or not legacy_rules.exists() else legacy_rules
    return [("GEMINI.md", primary)]


def _cursor_rules(home: Path, _ws: Path | None) -> list[tuple[str, Path]]:
    rules_dir = home / ".cursor" / "rules"
    if rules_dir.is_dir():
        mdc_files = sorted(rules_dir.glob("*.md*"))
        if mdc_files:
            return [(f.name, f) for f in mdc_files[:5]]
    return [(".cursorrules", home / ".cursor" / "rules" / "global.mdc")]


def _vscode_rules(home: Path, ws: Path | None) -> list[tuple[str, Path]]:
    base = ws or home
    return [("AGENTS.md", base / "AGENTS.md"), ("CLAUDE.md", base / "CLAUDE.md")]


ADAPTER_SPECS: tuple[AgentAdapterSpec, ...] = (
    AgentAdapterSpec(
        id="claude-code",
        display_name="Claude Code",
        config_format="json",
        resolve_config=lambda home, _ws: home / ".claude.json",
        resolve_rules=lambda home, _ws: [("CLAUDE.md", home / ".claude" / "CLAUDE.md")],
        resolve_skills_dir=lambda home: home / ".claude" / "skills",
    ),
    AgentAdapterSpec(
        id="codex",
        display_name="OpenAI Codex",
        config_format="toml",
        resolve_config=lambda home, _ws: home / ".codex" / "config.toml",
        resolve_rules=lambda home, _ws: [("AGENTS.md", home / ".codex" / "AGENTS.md")],
        resolve_skills_dir=lambda home: home / ".codex" / "skills",
    ),
    AgentAdapterSpec(
        id="cursor",
        display_name="Cursor",
        config_format="json",
        resolve_config=lambda home, _ws: home / ".cursor" / "mcp.json",
        resolve_rules=_cursor_rules,
        resolve_skills_dir=lambda _home: None,
    ),
    AgentAdapterSpec(
        id="antigravity",
        display_name="Antigravity",
        config_format="json",
        resolve_config=_antigravity_config,
        resolve_rules=_antigravity_rules,
        resolve_skills_dir=lambda home: home / ".gemini" / "config" / "skills",
    ),
    AgentAdapterSpec(
        id="windsurf",
        display_name="Windsurf",
        config_format="json",
        resolve_config=lambda home, _ws: home / ".codeium" / "windsurf" / "mcp_config.json",
        resolve_rules=lambda home, _ws: [
            ("global_rules.md", home / ".codeium" / "windsurf" / "memories" / "global_rules.md")
        ],
        resolve_skills_dir=lambda _home: None,
    ),
    AgentAdapterSpec(
        id="vscode",
        display_name="VS Code Copilot",
        config_format="json",
        resolve_config=lambda home, ws: (ws or home) / ".vscode" / "mcp.json",
        resolve_rules=_vscode_rules,
        resolve_skills_dir=lambda _home: None,
    ),
)


def discover_agent(
    spec: AgentAdapterSpec,
    home_dir: Path,
    workspace_dir: Path | None = None,
) -> AgentProfile:
    """Inspect a single agent installation under ``home_dir`` / ``workspace_dir``."""
    cfg_path = spec.resolve_config(home_dir, workspace_dir)
    rule_entries = [_read_rule_entry(label, path) for label, path in spec.resolve_rules(
        home_dir, workspace_dir
    )]
    skills = _discover_skills(spec.resolve_skills_dir(home_dir))
    has_rules = any(r.exists for r in rule_entries)
    installed = cfg_path.is_file() or cfg_path.parent.is_dir() and (has_rules or bool(skills))

    mcp_servers: list[MCPServerEntry] = []
    status = "not_installed"
    error: str | None = None

    if cfg_path.is_file():
        installed = True
        try:
            mcp_servers = _parse_config_file(cfg_path, spec.config_format)
            status = "ready"
        except (OSError, ValueError, json.JSONDecodeError, tomllib.TOMLDecodeError) as exc:
            status = "error"
            error = str(exc)
    elif installed:
        status = "ready"

    return AgentProfile(
        id=spec.id,
        display_name=spec.display_name,
        config_path=str(cfg_path),
        config_format=spec.config_format,
        installed=installed,
        status=status,
        error=error,
        mcp_servers=mcp_servers,
        rule_files=rule_entries,
        skills=skills,
    )


_WSL_CACHE: dict[str, tuple[str, Path] | None] = {}


def _find_claude_in_home_root(home_root: Path) -> Path | None:
    try:
        if not home_root.is_dir():
            return None
        for user_dir in sorted(home_root.iterdir()):
            if not user_dir.is_dir():
                continue
            claude_json = user_dir / ".claude.json"
            claude_md = user_dir / ".claude" / "CLAUDE.md"
            if claude_json.is_file() or claude_md.is_file():
                return user_dir
    except OSError:
        return None
    return None


def discover_wsl_claude_home(
    distro_roots: Sequence[Path] | None = None,
) -> tuple[str, Path] | None:
    """Locate a Claude Code home inside WSL on Windows (or synthetic test roots)."""
    if distro_roots is not None:
        for root in distro_roots:
            root_path = Path(root)
            found = _find_claude_in_home_root(root_path / "home")
            if found is not None:
                return root_path.name, found
        return None

    if sys.platform != "win32":
        return None
    if "result" in _WSL_CACHE:
        return _WSL_CACHE["result"]

    result: tuple[str, Path] | None = None
    try:
        proc = subprocess.run(
            ["wsl.exe", "-l", "-q"],
            capture_output=True,
            timeout=2.0,
            check=False,
        )
        raw_out = proc.stdout.decode("utf-16-le", errors="replace").replace("\x00", "")
        distros = [line.strip() for line in raw_out.splitlines() if line.strip()]
        for distro in distros:
            found = _find_claude_in_home_root(Path(f"\\\\wsl.localhost\\{distro}\\home"))
            if found is not None:
                result = (distro, found)
                break
    except (OSError, subprocess.SubprocessError):
        result = None

    _WSL_CACHE["result"] = result
    return result


def discover_all(
    home_dir: str | Path | None = None,
    workspace_dir: str | Path | None = None,
    demo_mode: bool = False,
) -> ScanReport:
    """Discover all supported AI coding agents and return a ``ScanReport``."""
    resolved_home = Path(home_dir).resolve() if home_dir is not None else Path.home().resolve()
    use_wsl_fallback = not demo_mode and resolved_home == Path.home().resolve()
    resolved_ws = Path(workspace_dir).resolve() if workspace_dir is not None else None
    agents = [discover_agent(spec, resolved_home, resolved_ws) for spec in ADAPTER_SPECS]

    if use_wsl_fallback:
        for idx, spec in enumerate(ADAPTER_SPECS):
            if spec.id == "claude-code" and not agents[idx].installed:
                wsl_match = discover_wsl_claude_home()
                if wsl_match is not None:
                    distro, wsl_home = wsl_match
                    wsl_agent = discover_agent(spec, wsl_home, resolved_ws)
                    agents[idx] = dataclasses.replace(
                        wsl_agent,
                        display_name=f"Claude Code (WSL: {distro})",
                    )
                break

    return ScanReport(
        home_dir=str(resolved_home),
        workspace_dir=str(resolved_ws) if resolved_ws is not None else None,
        demo_mode=demo_mode,
        agents=agents,
    )


def serialize_agent(agent: AgentProfile, redact: bool = True) -> dict[str, Any]:
    """Convert an ``AgentProfile`` into a JSON-safe dict with masked secrets."""
    servers: list[dict[str, Any]] = []
    for srv in agent.mcp_servers:
        env = redact_env(srv.env) if redact else dict(srv.env)
        servers.append(
            {
                "name": srv.name,
                "command": srv.command,
                "args": list(srv.args),
                "env": env,
                "url": srv.url,
                "transport": srv.transport,
            }
        )
    return {
        "id": agent.id,
        "display_name": agent.display_name,
        "config_path": agent.config_path,
        "config_format": agent.config_format,
        "installed": agent.installed,
        "status": agent.status,
        "error": agent.error,
        "mcp_servers": servers,
        "rule_files": [dataclasses.asdict(r) for r in agent.rule_files],
        "skills": [dataclasses.asdict(s) for s in agent.skills],
    }


def serialize_report(report: ScanReport, redact: bool = True) -> dict[str, Any]:
    """Serialize a ``ScanReport`` into a JSON-safe dictionary."""
    return {
        "home_dir": report.home_dir,
        "workspace_dir": report.workspace_dir,
        "demo_mode": report.demo_mode,
        "agents": [serialize_agent(agent, redact=redact) for agent in report.agents],
    }
