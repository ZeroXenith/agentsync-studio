"""Isolated synthetic sandbox generator for ``--demo`` exploration and tests."""

from __future__ import annotations

import json
from pathlib import Path


def _write_json(path: Path, data: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.lstrip("\n"), encoding="utf-8")


def create_demo_workspace(base_dir: str | Path) -> tuple[Path, Path]:
    """Populate a self-contained demo home and workspace with realistic agent drift."""
    root = Path(base_dir).resolve()
    home = root / "demo_home"
    workspace = root / "demo_workspace"

    gh_placeholder = "<DEMO_GITHUB_TOKEN>"
    xai_placeholder = "<DEMO_XAI_KEY>"
    pg_placeholder = "postgresql://demo:demo@127.0.0.1:5432/app"
    brave_placeholder = "<DEMO_BRAVE_KEY>"

    # 1. Claude Code (canonical reference setup: 5 MCP servers, 2 skills)
    _write_json(
        home / ".claude.json",
        {
            "mcpServers": {
                "github": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-github"],
                    "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": gh_placeholder},
                },
                "filesystem": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-filesystem", "./workspace"],
                },
                "grok-mcp": {
                    "command": "grok-kit",
                    "args": ["serve-mcp"],
                    "env": {"XAI_API_KEY": xai_placeholder},
                },
                "postgres": {
                    "command": "uvx",
                    "args": ["mcp-server-postgres", pg_placeholder],
                    "env": {"DATABASE_URL": pg_placeholder},
                },
                "playwright": {
                    "command": "npx",
                    "args": ["-y", "@playwright/mcp@latest"],
                },
            }
        },
    )
    _write_text(
        home / ".claude" / "CLAUDE.md",
        """
# Global Coding Standards

- Always write targeted unit tests before finishing any change.
- Keep modules small, typed, and free of duplicated logic.
- Never commit API keys, tokens, or local user paths.
- Prefer standard-library Python over heavy runtime dependencies.
""",
    )
    _write_text(
        home / ".claude" / "skills" / "mcp-debug" / "SKILL.md",
        """
---
name: mcp-debug
description: Inspect JSON-RPC stdio payloads and verify MCP server tool schemas.
---
# MCP Debug Checklist
""",
    )
    _write_text(
        home / ".claude" / "skills" / "release-checklist" / "SKILL.md",
        """
---
name: release-checklist
description: Validate ruff lint, pytest coverage, and CHANGELOG updates before tagging.
---
# Release Checklist
""",
    )

    # 2. OpenAI Codex (TOML format; drift on filesystem args, missing playwright & postgres)
    _write_text(
        home / ".codex" / "config.toml",
        f"""
model = "gpt-5"

[mcp_servers.github]
command = "npx"
args = ["-y", "@modelcontextprotocol/server-github"]

[mcp_servers.github.env]
GITHUB_PERSONAL_ACCESS_TOKEN = "{gh_placeholder}"

[mcp_servers.filesystem]
command = "npx"
args = ["-y", "@modelcontextprotocol/server-filesystem", "/tmp/old-path"]

[mcp_servers.grok-mcp]
command = "grok-kit"
args = ["serve-mcp"]

[mcp_servers.grok-mcp.env]
XAI_API_KEY = "{xai_placeholder}"
""",
    )
    _write_text(
        home / ".codex" / "AGENTS.md",
        """
# Global Coding Standards

- Always write targeted unit tests before finishing any change.
- Keep modules small, typed, and free of duplicated logic.
- Never commit API keys, tokens, or local user paths.
- Run ruff check and pytest after every edit.
- Use TOML [mcp_servers] formatting for Codex MCP entries.
""",
    )

    # 3. Cursor (JSON; drift on grok-mcp args, has brave-search extra)
    _write_json(
        home / ".cursor" / "mcp.json",
        {
            "mcpServers": {
                "github": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-github"],
                    "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": gh_placeholder},
                },
                "grok-mcp": {
                    "command": "uvx",
                    "args": ["grok-mcp-toolkit", "serve-mcp"],
                    "env": {"XAI_API_KEY": xai_placeholder},
                },
                "brave-search": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-brave-search"],
                    "env": {"BRAVE_API_KEY": brave_placeholder},
                },
            }
        },
    )
    _write_text(
        home / ".cursor" / "rules" / "python.mdc",
        """
# Cursor Python Rules

- Target Python 3.11+ with from __future__ import annotations.
- Keep functions under 40 lines where possible.
""",
    )

    # 4. Antigravity (JSON + GEMINI.md + 3 skills)
    _write_json(
        home / ".gemini" / "settings.json",
        {
            "mcpServers": {
                "github": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-github"],
                    "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": gh_placeholder},
                },
                "filesystem": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-filesystem", "./workspace"],
                },
                "playwright": {
                    "command": "npx",
                    "args": ["-y", "@playwright/mcp@latest"],
                },
            }
        },
    )
    _write_text(
        home / ".gemini" / "config" / "GEMINI.md",
        """
# Global Coding Standards

- Always write targeted unit tests before finishing any change.
- Keep modules small, typed, and free of duplicated logic.
- Verify all UI and CLI workflows with automated checks before reporting.
""",
    )
    for skill_name, desc in (
        ("mcp-debug", "Inspect JSON-RPC stdio payloads and verify MCP server tool schemas."),
        ("sql-audit", "Audit database queries and parameterized bindings before migration."),
        ("release-checklist", "Validate ruff lint, pytest coverage, and CHANGELOG updates."),
    ):
        _write_text(
            home / ".gemini" / "config" / "skills" / skill_name / "SKILL.md",
            f"---\nname: {skill_name}\ndescription: {desc}\n---\n",
        )

    # 5. Windsurf (JSON; minimal config)
    _write_json(
        home / ".codeium" / "windsurf" / "mcp_config.json",
        {
            "mcpServers": {
                "filesystem": {
                    "command": "npx",
                    "args": ["-y", "@modelcontextprotocol/server-filesystem", "./workspace"],
                }
            }
        },
    )

    # 6. Project Workspace (.vscode/mcp.json intentionally left absent to show not_installed/empty)
    _write_text(
        workspace / "AGENTS.md",
        "# Workspace Agent Instructions\n\n- Run pytest before committing.\n",
    )

    return home, workspace
