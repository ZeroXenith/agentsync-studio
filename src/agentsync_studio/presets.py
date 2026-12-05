"""Curated catalog of popular MCP server presets for 1-click installation."""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from typing import Any

from .models import MCPServerEntry
from .redaction import redact_env


@dataclass(frozen=True)
class MCPPreset:
    """Built-in MCP server template ready to preview and install into any agent."""

    name: str
    title: str
    description: str
    category: str
    server: MCPServerEntry


BUILTIN_PRESETS: tuple[MCPPreset, ...] = (
    MCPPreset(
        name="filesystem",
        title="Filesystem",
        description="Read, search, and edit allowed workspace files locally.",
        category="Core",
        server=MCPServerEntry(
            name="filesystem",
            command="npx",
            args=("-y", "@modelcontextprotocol/server-filesystem", "./workspace"),
        ),
    ),
    MCPPreset(
        name="github",
        title="GitHub",
        description="Query issues, PRs, branches, and repository files via GitHub API.",
        category="Developer",
        server=MCPServerEntry(
            name="github",
            command="npx",
            args=("-y", "@modelcontextprotocol/server-github"),
            env={"GITHUB_PERSONAL_ACCESS_TOKEN": "<YOUR_GITHUB_TOKEN>"},
        ),
    ),
    MCPPreset(
        name="grok-mcp",
        title="Grok MCP Toolkit",
        description="Connect xAI Grok chat, JSON extraction, and cost tools over stdio.",
        category="AI",
        server=MCPServerEntry(
            name="grok-mcp",
            command="grok-kit",
            args=("serve-mcp",),
            env={"XAI_API_KEY": "<YOUR_XAI_API_KEY>"},
        ),
    ),
    MCPPreset(
        name="playwright",
        title="Playwright Browser",
        description="Automate headless/headed browser navigation, clicks, and screenshots.",
        category="Browser",
        server=MCPServerEntry(
            name="playwright",
            command="npx",
            args=("-y", "@playwright/mcp@latest"),
        ),
    ),
    MCPPreset(
        name="fetch",
        title="Web Fetch",
        description="Fetch web pages and convert HTML documentation cleanly to Markdown.",
        category="Web",
        server=MCPServerEntry(
            name="fetch",
            command="uvx",
            args=("mcp-server-fetch",),
        ),
    ),
    MCPPreset(
        name="postgres",
        title="PostgreSQL Read-Only",
        description="Inspect database schemas and run read-only SQL diagnostics.",
        category="Database",
        server=MCPServerEntry(
            name="postgres",
            command="uvx",
            args=("mcp-server-postgres", "postgresql://user:pass@127.0.0.1:5432/db"),
            env={"DATABASE_URL": "<YOUR_DATABASE_URL>"},
        ),
    ),
)

_PRESETS_BY_NAME: dict[str, MCPPreset] = {preset.name: preset for preset in BUILTIN_PRESETS}


def get_preset(name: str) -> MCPPreset:
    """Return a built-in ``MCPPreset`` by name or raise ``ValueError``."""
    preset = _PRESETS_BY_NAME.get(name)
    if preset is None:
        known = ", ".join(sorted(_PRESETS_BY_NAME))
        raise ValueError(f"Unknown preset '{name}'. Available: {known}")
    return preset


def list_presets() -> list[dict[str, Any]]:
    """Serialize all built-in presets with masked environment templates."""
    items: list[dict[str, Any]] = []
    for preset in BUILTIN_PRESETS:
        srv = preset.server
        items.append(
            {
                "name": preset.name,
                "title": preset.title,
                "description": preset.description,
                "category": preset.category,
                "server": {
                    "name": srv.name,
                    "command": srv.command,
                    "args": list(srv.args),
                    "env": redact_env(srv.env),
                    "transport": srv.transport,
                },
                "env_keys": sorted(srv.env.keys()),
                "defaults": dataclasses.asdict(srv).get("env", {}),
            }
        )
    return items
