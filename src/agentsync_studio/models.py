"""Data structures for cross-agent MCP, rules, skills, diffs, and snapshots."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class MCPServerEntry:
    """Normalized MCP server configuration across JSON and TOML agent formats."""

    name: str
    command: str = ""
    args: tuple[str, ...] = ()
    env: dict[str, str] = field(default_factory=dict)
    url: str | None = None
    transport: str = "stdio"

    def signature(self) -> tuple[object, ...]:
        """Return comparison key ignoring raw secret values while tracking env key names."""
        return (
            self.transport,
            self.command,
            self.args,
            self.url or "",
            tuple(sorted(self.env.keys())),
        )


@dataclass(frozen=True)
class RuleFileEntry:
    """Discovered instruction / rules file for an AI coding agent."""

    label: str
    path: str
    exists: bool
    line_count: int = 0
    preview: str = ""


@dataclass(frozen=True)
class SkillEntry:
    """Discovered skill folder or definition belonging to an agent."""

    name: str
    path: str
    description: str = ""


@dataclass
class AgentProfile:
    """Normalized configuration snapshot for a single AI coding agent."""

    id: str
    display_name: str
    config_path: str
    config_format: str
    installed: bool
    status: str
    error: str | None = None
    mcp_servers: list[MCPServerEntry] = field(default_factory=list)
    rule_files: list[RuleFileEntry] = field(default_factory=list)
    skills: list[SkillEntry] = field(default_factory=list)


@dataclass(frozen=True)
class MatrixRow:
    """Cross-agent alignment status for a single MCP server name."""

    server_name: str
    statuses: dict[str, str]
    canonical_signature: str


@dataclass(frozen=True)
class SnapshotRecord:
    """Metadata describing a reversible pre-sync backup snapshot."""

    snapshot_id: str
    created_at: str
    source_agent: str
    target_agent: str
    files: list[str]
    note: str = ""


@dataclass(frozen=True)
class SyncPlan:
    """Dry-run or executed plan for syncing MCP servers from source to target."""

    source_agent: str
    target_agent: str
    target_path: str
    to_add: list[str]
    to_update: list[str]
    unchanged: list[str]
    preview_diff: str


@dataclass
class ScanReport:
    """Top-level discovery report returned by ``discover_all``."""

    home_dir: str
    workspace_dir: str | None
    demo_mode: bool
    agents: list[AgentProfile]
