"""Command-line interface for AgentSync Studio."""

from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import tempfile
from collections.abc import Sequence
from pathlib import Path

from ._version import __version__
from .adapters import discover_all, serialize_report
from .demo import create_demo_workspace
from .diff_engine import build_mcp_matrix, diff_rule_files, summarize_report
from .health import probe_mcp_server
from .models import AgentProfile, ScanReport
from .snapshot import SnapshotManager
from .sync_engine import apply_mcp_sync, export_bundle, plan_mcp_sync


def resolve_environment(
    demo: bool = False,
    home_dir: str | None = None,
    workspace_dir: str | None = None,
    snapshot_dir: str | None = None,
    demo_dir: str | None = None,
) -> tuple[Path, Path | None, Path, bool]:
    """Resolve home, workspace, and snapshot paths (never touches live home in demo)."""
    if demo:
        default_demo = Path(tempfile.gettempdir()) / "agentsync_studio_demo"
        base = Path(demo_dir) if demo_dir else default_demo
        d_home, d_ws = create_demo_workspace(base)
        snaps = Path(snapshot_dir) if snapshot_dir else (base / ".agentsync" / "snapshots")
        return d_home, d_ws, snaps, True

    resolved_home = Path(home_dir).resolve() if home_dir else Path.home().resolve()
    resolved_ws = Path(workspace_dir).resolve() if workspace_dir else Path.cwd().resolve()
    snaps = (
        Path(snapshot_dir).resolve()
        if snapshot_dir
        else (resolved_home / ".agentsync" / "snapshots")
    )
    return resolved_home, resolved_ws, snaps, False


def _find_agent(report: ScanReport, agent_id: str) -> AgentProfile:
    for agent in report.agents:
        if agent.id == agent_id:
            return agent
    valid = ", ".join(a.id for a in report.agents)
    raise ValueError(f"Unknown agent '{agent_id}'. Choose from: {valid}")


def build_parser() -> argparse.ArgumentParser:
    """Create the top-level ``agentsync`` parser."""
    parser = argparse.ArgumentParser(
        prog="agentsync",
        description="Inspect, diff, safely sync, and rollback AI coding agent configs.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    def _add_env_flags(cmd: argparse.ArgumentParser) -> None:
        cmd.add_argument("--demo", action="store_true", help="Run inside an isolated demo sandbox.")
        cmd.add_argument("--demo-dir", default=None, help="Override demo sandbox root directory.")
        cmd.add_argument("--home", default=None, help="Override home directory for discovery.")
        cmd.add_argument("--workspace", default=None, help="Project workspace root directory.")
        cmd.add_argument("--snapshot-dir", default=None, help="Override snapshot storage path.")

    scan_p = sub.add_parser("scan", help="Discover installed agents, MCPs, rules, and skills.")
    _add_env_flags(scan_p)
    scan_p.add_argument("--format", choices=("table", "json", "markdown"), default="table")

    matrix_p = sub.add_parser("matrix", help="Print cross-agent MCP alignment matrix.")
    _add_env_flags(matrix_p)

    diff_p = sub.add_parser("diff", help="Diff primary rule files between two agents.")
    diff_p.add_argument("left_agent", help="Left agent ID (e.g. claude-code).")
    diff_p.add_argument("right_agent", help="Right agent ID (e.g. codex).")
    _add_env_flags(diff_p)

    sync_p = sub.add_parser("sync", help="Preview or apply MCP server sync between two agents.")
    sync_p.add_argument("--from", dest="source", required=True, help="Source agent ID.")
    sync_p.add_argument("--to", dest="target", required=True, help="Target agent ID.")
    sync_p.add_argument("--server", action="append", default=[], help="Server name filter.")
    sync_p.add_argument(
        "--apply",
        action="store_true",
        help="Apply changes after creating an automatic rollback snapshot.",
    )
    _add_env_flags(sync_p)

    snap_p = sub.add_parser("snapshots", help="List or rollback pre-sync snapshots.")
    snap_p.add_argument("action", choices=("list", "rollback"))
    snap_p.add_argument("snapshot_id", nargs="?", default=None)
    _add_env_flags(snap_p)

    exp_p = sub.add_parser("export", help="Export secret-redacted configuration summary.")
    exp_p.add_argument("--format", choices=("json", "markdown"), default="markdown")
    exp_p.add_argument("-o", "--output", default=None, help="Write output to file.")
    _add_env_flags(exp_p)

    ui_p = sub.add_parser("ui", help="Launch the local dark-mode AgentSync Studio Web UI.")
    ui_p.add_argument("--host", default="127.0.0.1")
    ui_p.add_argument("--port", type=int, default=8765)
    ui_p.add_argument("--no-browser", action="store_true")
    _add_env_flags(ui_p)

    chk_p = sub.add_parser("check", help="Run live initialize + tools/list MCP health checks.")
    chk_p.add_argument("--agent", default=None, help="Filter to a single agent ID.")
    chk_p.add_argument("--server", default=None, help="Filter to a single MCP server name.")
    chk_p.add_argument("--timeout", type=float, default=6.0, help="Probe timeout in seconds.")
    chk_p.add_argument("--format", choices=("table", "json"), default="table")
    _add_env_flags(chk_p)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint returning an OS exit code."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        home, ws, snap_dir, is_demo = resolve_environment(
            demo=args.demo,
            home_dir=args.home,
            workspace_dir=args.workspace,
            snapshot_dir=args.snapshot_dir,
            demo_dir=args.demo_dir,
        )

        if args.command == "snapshots":
            mgr = SnapshotManager(snap_dir)
            if args.action == "list":
                snaps = mgr.list_snapshots()
                print(json.dumps([dataclasses.asdict(s) for s in snaps], indent=2))
                return 0
            if not args.snapshot_id:
                raise ValueError("rollback requires a snapshot_id.")
            restored = mgr.rollback(args.snapshot_id)
            print(f"Rolled back {args.snapshot_id}: {', '.join(restored)}")
            return 0

        if args.command == "ui":
            from .server import serve_ui

            serve_ui(
                host=args.host,
                port=args.port,
                home_dir=home,
                workspace_dir=ws,
                snapshot_dir=snap_dir,
                demo_mode=is_demo,
                open_browser=not args.no_browser,
            )
            return 0

        report = discover_all(home_dir=home, workspace_dir=ws, demo_mode=is_demo)
        matrix = build_mcp_matrix(report.agents)

        if args.command == "scan":
            if args.format == "json":
                payload = serialize_report(report, redact=True)
                payload["summary"] = summarize_report(report, matrix)
                print(json.dumps(payload, indent=2, ensure_ascii=False))
                return 0
            if args.format == "markdown":
                print(export_bundle(report, matrix, fmt="markdown"))
                return 0

            summary = summarize_report(report, matrix)
            print(
                f"AgentSync Scan ({'DEMO' if is_demo else 'LOCAL'}) | "
                f"Agents: {summary['installed_agents']}/{summary['total_agents']} | "
                f"MCPs: {summary['unique_servers']} | Drifts: {summary['drifted_servers']}"
            )
            for agent in report.agents:
                if not agent.installed:
                    continue
                names = ", ".join(s.name for s in agent.mcp_servers) or "none"
                print(
                    f"  - {agent.display_name:<16} [{agent.config_format.upper():<4}] "
                    f"mcps={len(agent.mcp_servers)} ({names})"
                )
            return 0

        if args.command == "matrix":
            if not matrix:
                print("No MCP servers discovered.")
                return 0
            for row in matrix:
                states = ", ".join(f"{k}={v}" for k, v in row.statuses.items())
                print(f"{row.server_name:<16} | {states}")
            return 0

        if args.command == "diff":
            left = _find_agent(report, args.left_agent)
            right = _find_agent(report, args.right_agent)
            if not left.rule_files or not right.rule_files:
                raise ValueError("Both agents must define at least one rule file path.")
            res = diff_rule_files(
                left.rule_files[0].path,
                right.rule_files[0].path,
                left_label=left.display_name,
                right_label=right.display_name,
            )
            print(res["diff_text"] or "Rule files are identical.")
            return 0

        if args.command == "sync":
            src = _find_agent(report, args.source)
            dst = _find_agent(report, args.target)
            servers = args.server or None
            if not args.apply:
                plan = plan_mcp_sync(src, dst, server_names=servers)
                print(
                    f"DRY RUN: {src.id} -> {dst.id} | "
                    f"add={plan.to_add} update={plan.to_update} unchanged={plan.unchanged}"
                )
                if plan.preview_diff:
                    print(plan.preview_diff)
                print("Re-run with --apply to write changes (with automatic rollback snapshot).")
                return 0

            mgr = SnapshotManager(snap_dir)
            snap, plan = apply_mcp_sync(src, dst, mgr, server_names=servers)
            print(
                f"APPLIED: {src.id} -> {dst.id} | snapshot={snap.snapshot_id} | "
                f"added={plan.to_add} updated={plan.to_update}"
            )
            return 0

        if args.command == "export":
            content = export_bundle(report, matrix, fmt=args.format)
            if args.output:
                Path(args.output).write_text(content + "\n", encoding="utf-8")
                print(f"Exported sanitized {args.format} bundle to {args.output}")
            else:
                print(content)
            return 0

        if args.command == "check":
            targets = [a for a in report.agents if a.installed]
            if args.agent:
                targets = [_find_agent(report, args.agent)]
            all_results = []
            for agent in targets:
                for srv in agent.mcp_servers:
                    if args.server and srv.name != args.server:
                        continue
                    res = probe_mcp_server(srv, timeout=args.timeout, demo_mode=is_demo)
                    all_results.append((agent.id, res))
            if args.format == "json":
                payload = [
                    {"agent": agent_id, **dataclasses.asdict(res)}
                    for agent_id, res in all_results
                ]
                print(json.dumps(payload, indent=2, ensure_ascii=False))
            else:
                for agent_id, res in all_results:
                    lat = f"{res.latency_ms:.0f}ms" if res.latency_ms is not None else "-"
                    detail = f"{res.tool_count} tools" if res.ok else (res.error or res.status)
                    print(
                        f"[{res.status.upper():<7}] {agent_id}/{res.server_name} "
                        f"({lat}) - {detail}"
                    )
            return 0 if all(res.ok for _, res in all_results) else 1

    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
