"""Local-first Web UI & CLI hub for AI coding agent configs and MCP servers."""

from ._version import __version__
from .adapters import discover_all, serialize_report
from .demo import create_demo_workspace
from .models import AgentProfile, MCPServerEntry, ScanReport, SnapshotRecord, SyncPlan

__all__ = [
    "AgentProfile",
    "MCPServerEntry",
    "ScanReport",
    "SnapshotRecord",
    "SyncPlan",
    "__version__",
    "create_demo_workspace",
    "discover_all",
    "serialize_report",
]
