"""Embedded HTTP REST API and static asset server for AgentSync Studio."""

from __future__ import annotations

import dataclasses
import json
import threading
import urllib.parse
import webbrowser
from functools import partial
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib import resources
from pathlib import Path
from typing import Any

from ._version import __version__
from .adapters import discover_all, serialize_report
from .diff_engine import (
    build_mcp_matrix,
    build_recommendations,
    diff_rule_files,
    summarize_report,
)
from .editor import (
    delete_mcp_server,
    preview_raw_config_save,
    preview_rule_save,
    read_agent_config,
    read_rule_file,
    save_raw_config,
    save_rule_file,
    sync_rule_file,
    upsert_mcp_server,
)
from .health import probe_mcp_server
from .models import AgentProfile, MCPServerEntry, ScanReport
from .presets import list_presets
from .skills import read_skill, sync_skill
from .snapshot import SnapshotManager
from .sync_engine import (
    apply_mcp_sync,
    apply_preset_install,
    export_bundle,
    plan_mcp_sync,
    plan_preset_install,
)

_CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
}


class StudioState:
    """Thread-safe configuration and discovery state backing the HTTP server."""

    def __init__(
        self,
        home_dir: Path,
        workspace_dir: Path | None,
        snapshot_dir: Path,
        demo_mode: bool = False,
    ) -> None:
        self.home_dir = home_dir
        self.workspace_dir = workspace_dir
        self.snapshot_manager = SnapshotManager(snapshot_dir)
        self.demo_mode = demo_mode
        self._lock = threading.Lock()

    def scan(self) -> tuple[ScanReport, list[dict[str, Any]], dict[str, int]]:
        report, matrix, summary, _ = self._scan_full()
        return report, matrix, summary

    def _scan_full(
        self,
    ) -> tuple[ScanReport, list[dict[str, Any]], dict[str, int], list[dict[str, Any]]]:
        with self._lock:
            report = discover_all(
                home_dir=self.home_dir,
                workspace_dir=self.workspace_dir,
                demo_mode=self.demo_mode,
            )
            matrix_rows = build_mcp_matrix(report.agents)
            summary = summarize_report(report, matrix_rows)
            summary["snapshots"] = len(self.snapshot_manager.list_snapshots())
            recs = build_recommendations(report, matrix_rows)
            return report, [dataclasses.asdict(r) for r in matrix_rows], summary, recs

    def scan_payload(self) -> dict[str, Any]:
        report, matrix, summary, recs = self._scan_full()
        payload = serialize_report(report, redact=True)
        payload["matrix"] = matrix
        payload["summary"] = summary
        payload["recommendations"] = recs
        payload["version"] = __version__
        return payload

    def find_agent(self, report: ScanReport, agent_id: str) -> AgentProfile:
        for agent in report.agents:
            if agent.id == agent_id:
                return agent
        raise ValueError(f"Unknown agent id '{agent_id}'.")


def _load_static_asset(filename: str) -> tuple[bytes, str] | None:
    clean = filename.lstrip("/") or "index.html"
    if ".." in clean or "/" in clean:
        return None
    package_root = resources.files("agentsync_studio").joinpath("static", clean)
    if not package_root.is_file():
        return None
    ext = Path(clean).suffix.lower()
    mime = _CONTENT_TYPES.get(ext, "application/octet-stream")
    return package_root.read_bytes(), mime


class _StudioHandler(BaseHTTPRequestHandler):
    def __init__(self, *args: Any, state: StudioState, **kwargs: Any) -> None:
        self.state = state
        super().__init__(*args, **kwargs)

    def log_message(self, format: str, *args: object) -> None:
        return

    def _send_bytes(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, status: int, payload: Any) -> None:
        raw = json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8")
        self._send_bytes(status, raw, "application/json; charset=utf-8")

    def _read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
        parsed = json.loads(raw)
        if not isinstance(parsed, dict):
            raise ValueError("Expected JSON object body.")
        return parsed

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        try:
            if path == "/api/health":
                self._send_json(200, {"status": "ok", "version": __version__})
                return

            if path == "/api/scan":
                self._send_json(200, self.state.scan_payload())
                return

            if path == "/api/presets":
                self._send_json(200, {"presets": list_presets()})
                return

            if path == "/api/config":
                agent_id = (query.get("agent") or [""])[0]
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                self._send_json(200, read_agent_config(agent))
                return

            if path == "/api/rules":
                agent_id = (query.get("agent") or [""])[0]
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                self._send_json(200, read_rule_file(agent))
                return

            if path == "/api/skills":
                agent_id = (query.get("agent") or [""])[0]
                skill_name = (query.get("name") or [""])[0]
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                self._send_json(200, read_skill(agent, skill_name))
                return

            if path == "/api/diff/rules":
                left_id = (query.get("left") or ["claude-code"])[0]
                right_id = (query.get("right") or ["codex"])[0]
                report, _, _ = self.state.scan()
                left = self.state.find_agent(report, left_id)
                right = self.state.find_agent(report, right_id)
                if not left.rule_files or not right.rule_files:
                    raise ValueError("Selected agents do not define rule files.")
                diff = diff_rule_files(
                    left.rule_files[0].path,
                    right.rule_files[0].path,
                    left_label=left.display_name,
                    right_label=right.display_name,
                )
                self._send_json(200, diff)
                return

            if path == "/api/snapshots":
                snaps = self.state.snapshot_manager.list_snapshots()
                self._send_json(200, {"snapshots": [dataclasses.asdict(s) for s in snaps]})
                return

            if path == "/api/export":
                fmt = (query.get("format") or ["json"])[0]
                report = discover_all(
                    home_dir=self.state.home_dir,
                    workspace_dir=self.state.workspace_dir,
                    demo_mode=self.state.demo_mode,
                )
                matrix = build_mcp_matrix(report.agents)
                text = export_bundle(report, matrix, fmt=fmt)
                self._send_json(200, {"format": fmt, "content": text})
                return

            asset_name = "index.html" if path == "/" else path.lstrip("/")
            loaded = _load_static_asset(asset_name)
            if loaded is not None:
                body, mime = loaded
                self._send_bytes(200, body, mime)
                return

            self._send_json(404, {"error": f"Not found: {path}"})
        except (ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
            self._send_json(400, {"error": str(exc)})

    def do_POST(self) -> None:
        path = urllib.parse.urlparse(self.path).path
        try:
            body = self._read_json_body()
            if path == "/api/sync/preview":
                source_id = str(body.get("source", ""))
                target_id = str(body.get("target", ""))
                servers = body.get("servers")
                report, _, _ = self.state.scan()
                src = self.state.find_agent(report, source_id)
                dst = self.state.find_agent(report, target_id)
                plan = plan_mcp_sync(src, dst, server_names=servers)
                self._send_json(200, dataclasses.asdict(plan))
                return

            if path == "/api/sync/apply":
                source_id = str(body.get("source", ""))
                target_id = str(body.get("target", ""))
                servers = body.get("servers")
                report, _, _ = self.state.scan()
                src = self.state.find_agent(report, source_id)
                dst = self.state.find_agent(report, target_id)
                snap, plan = apply_mcp_sync(
                    src,
                    dst,
                    self.state.snapshot_manager,
                    server_names=servers,
                )
                self._send_json(
                    200,
                    {
                        "snapshot": dataclasses.asdict(snap),
                        "plan": dataclasses.asdict(plan),
                        "scan": self.state.scan_payload(),
                    },
                )
                return

            if path == "/api/presets/preview":
                target_id = str(body.get("target", ""))
                preset_name = str(body.get("preset", ""))
                env_raw = body.get("env")
                env_overrides = (
                    {str(k): str(v) for k, v in env_raw.items()}
                    if isinstance(env_raw, dict)
                    else None
                )
                report, _, _ = self.state.scan()
                dst = self.state.find_agent(report, target_id)
                plan = plan_preset_install(dst, preset_name, env_overrides=env_overrides)
                self._send_json(200, dataclasses.asdict(plan))
                return

            if path == "/api/presets/apply":
                target_id = str(body.get("target", ""))
                preset_name = str(body.get("preset", ""))
                env_raw = body.get("env")
                env_overrides = (
                    {str(k): str(v) for k, v in env_raw.items()}
                    if isinstance(env_raw, dict)
                    else None
                )
                report, _, _ = self.state.scan()
                dst = self.state.find_agent(report, target_id)
                snap, plan = apply_preset_install(
                    dst,
                    preset_name,
                    self.state.snapshot_manager,
                    env_overrides=env_overrides,
                )
                self._send_json(
                    200,
                    {
                        "snapshot": dataclasses.asdict(snap),
                        "plan": dataclasses.asdict(plan),
                        "scan": self.state.scan_payload(),
                    },
                )
                return

            if path == "/api/config/preview":
                agent_id = str(body.get("agent", ""))
                content = str(body.get("content", ""))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                self._send_json(200, preview_raw_config_save(agent, content))
                return

            if path == "/api/config/save":
                agent_id = str(body.get("agent", ""))
                content = str(body.get("content", ""))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                snap, preview = save_raw_config(agent, content, self.state.snapshot_manager)
                self._send_json(
                    200,
                    {
                        "snapshot": dataclasses.asdict(snap),
                        "preview": preview,
                        "scan": self.state.scan_payload(),
                    },
                )
                return

            if path == "/api/mcp/upsert":
                agent_id = str(body.get("agent", ""))
                raw_srv = body.get("server")
                dry_run = bool(body.get("dry_run", False))
                if not isinstance(raw_srv, dict):
                    raise ValueError("Expected 'server' object in request body.")
                raw_args = raw_srv.get("args") or []
                raw_env = raw_srv.get("env") or {}
                entry = MCPServerEntry(
                    name=str(raw_srv.get("name", "")).strip(),
                    command=str(raw_srv.get("command", "")).strip(),
                    args=tuple(str(a) for a in raw_args) if isinstance(raw_args, list) else (),
                    env={str(k): str(v) for k, v in raw_env.items()}
                    if isinstance(raw_env, dict)
                    else {},
                    url=str(raw_srv["url"]).strip() if raw_srv.get("url") else None,
                    transport="http" if raw_srv.get("url") else "stdio",
                )
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                snap, plan = upsert_mcp_server(
                    agent,
                    entry,
                    snapshot_manager=None if dry_run else self.state.snapshot_manager,
                    dry_run=dry_run,
                )
                resp: dict[str, Any] = {"plan": dataclasses.asdict(plan)}
                if snap is not None:
                    resp["snapshot"] = dataclasses.asdict(snap)
                    resp["scan"] = self.state.scan_payload()
                self._send_json(200, resp)
                return

            if path == "/api/mcp/delete":
                agent_id = str(body.get("agent", ""))
                srv_name = str(body.get("name", ""))
                dry_run = bool(body.get("dry_run", False))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                snap, result = delete_mcp_server(
                    agent,
                    srv_name,
                    snapshot_manager=None if dry_run else self.state.snapshot_manager,
                    dry_run=dry_run,
                )
                resp_del: dict[str, Any] = {"result": result}
                if snap is not None:
                    resp_del["snapshot"] = dataclasses.asdict(snap)
                    resp_del["scan"] = self.state.scan_payload()
                self._send_json(200, resp_del)
                return

            if path == "/api/rules/preview":
                agent_id = str(body.get("agent", ""))
                content = str(body.get("content", ""))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                self._send_json(200, preview_rule_save(agent, content))
                return

            if path == "/api/rules/save":
                agent_id = str(body.get("agent", ""))
                content = str(body.get("content", ""))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                snap, preview = save_rule_file(agent, content, self.state.snapshot_manager)
                self._send_json(
                    200,
                    {
                        "snapshot": dataclasses.asdict(snap),
                        "preview": preview,
                        "scan": self.state.scan_payload(),
                    },
                )
                return

            if path == "/api/rules/sync":
                src_id = str(body.get("source", ""))
                dst_id = str(body.get("target", ""))
                dry_run = bool(body.get("dry_run", False))
                report, _, _ = self.state.scan()
                src = self.state.find_agent(report, src_id)
                dst = self.state.find_agent(report, dst_id)
                snap, preview = sync_rule_file(
                    src,
                    dst,
                    snapshot_manager=None if dry_run else self.state.snapshot_manager,
                    dry_run=dry_run,
                )
                resp_sync: dict[str, Any] = {"preview": preview}
                if snap is not None:
                    resp_sync["snapshot"] = dataclasses.asdict(snap)
                    resp_sync["scan"] = self.state.scan_payload()
                self._send_json(200, resp_sync)
                return

            if path == "/api/mcp/health":
                agent_id = str(body.get("agent", ""))
                srv_filter = str(body["name"]) if body.get("name") else None
                timeout = float(body.get("timeout", 6.0))
                report, _, _ = self.state.scan()
                agent = self.state.find_agent(report, agent_id)
                targets = [
                    srv
                    for srv in agent.mcp_servers
                    if srv_filter is None or srv.name == srv_filter
                ]
                results = [
                    dataclasses.asdict(
                        probe_mcp_server(srv, timeout=timeout, demo_mode=self.state.demo_mode)
                    )
                    for srv in targets
                ]
                self._send_json(200, {"agent": agent.id, "results": results})
                return

            if path == "/api/skills/sync":
                src_id = str(body.get("source", ""))
                dst_id = str(body.get("target", ""))
                skill_name = str(body.get("name", ""))
                dry_run = bool(body.get("dry_run", False))
                report, _, _ = self.state.scan()
                src = self.state.find_agent(report, src_id)
                dst = self.state.find_agent(report, dst_id)
                snap, preview = sync_skill(
                    src,
                    dst,
                    skill_name,
                    snapshot_manager=None if dry_run else self.state.snapshot_manager,
                    dry_run=dry_run,
                )
                resp_skill: dict[str, Any] = {"preview": preview}
                if snap is not None:
                    resp_skill["snapshot"] = dataclasses.asdict(snap)
                    resp_skill["scan"] = self.state.scan_payload()
                self._send_json(200, resp_skill)
                return

            if path == "/api/snapshots/rollback":
                snap_id = str(body.get("snapshot_id", ""))
                restored = self.state.snapshot_manager.rollback(snap_id)
                self._send_json(
                    200,
                    {
                        "snapshot_id": snap_id,
                        "restored": restored,
                        "scan": self.state.scan_payload(),
                    },
                )
                return

            self._send_json(404, {"error": f"Unknown endpoint: {path}"})
        except (ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
            self._send_json(400, {"error": str(exc)})


def create_http_server(
    host: str,
    port: int,
    home_dir: Path,
    workspace_dir: Path | None,
    snapshot_dir: Path,
    demo_mode: bool = False,
) -> ThreadingHTTPServer:
    """Instantiate an ephemeral or fixed-port ``ThreadingHTTPServer`` for AgentSync Studio."""
    state = StudioState(
        home_dir=home_dir,
        workspace_dir=workspace_dir,
        snapshot_dir=snapshot_dir,
        demo_mode=demo_mode,
    )
    handler = partial(_StudioHandler, state=state)
    return ThreadingHTTPServer((host, port), handler)


def serve_ui(
    host: str,
    port: int,
    home_dir: Path,
    workspace_dir: Path | None,
    snapshot_dir: Path,
    demo_mode: bool = False,
    open_browser: bool = True,
) -> None:
    """Start the local AgentSync Studio HTTP server and block until interrupted."""
    server = create_http_server(
        host=host,
        port=port,
        home_dir=home_dir,
        workspace_dir=workspace_dir,
        snapshot_dir=snapshot_dir,
        demo_mode=demo_mode,
    )
    actual_host, actual_port = server.server_address
    url = f"http://{actual_host}:{actual_port}"
    print(f"AgentSync Studio v{__version__} listening at {url} (demo={demo_mode})", flush=True)
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down AgentSync Studio.")
    finally:
        server.server_close()
