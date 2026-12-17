"""Live MCP server health probe and tool schema inspector (stdio & HTTP)."""

from __future__ import annotations

import json
import os
import queue
import shutil
import subprocess
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ._version import __version__
from .models import MCPServerEntry
from .redaction import redact_text

MCP_PROTOCOL_VERSION = "2024-11-05"


@dataclass(frozen=True)
class MCPHealthResult:
    """Result of probing an MCP server with ``initialize`` + ``tools/list``."""

    server_name: str
    transport: str
    ok: bool
    status: str
    latency_ms: float | None = None
    server_info: dict[str, Any] = field(default_factory=dict)
    tools: list[dict[str, str]] = field(default_factory=list)
    tool_count: int = 0
    error: str | None = None


_DEMO_CATALOG: dict[str, tuple[bool, float, list[dict[str, str]], str | None]] = {
    "github": (
        True,
        42.0,
        [
            {"name": "create_issue", "description": "Create a GitHub issue in a repository."},
            {"name": "get_pull_request", "description": "Fetch PR metadata, diff, and reviews."},
            {"name": "search_code", "description": "Search code across repositories."},
            {"name": "list_commits", "description": "Inspect branch commit history."},
        ],
        None,
    ),
    "grok-mcp": (
        True,
        24.0,
        [
            {"name": "grok_chat", "description": "Chat with xAI Grok with token tracking."},
            {"name": "grok_structured_extract", "description": "Extract strict JSON from text."},
            {"name": "grok_code_review", "description": "Audit source code or diffs."},
            {"name": "grok_estimate_cost", "description": "Estimate USD cost offline."},
        ],
        None,
    ),
    "filesystem": (
        True,
        31.0,
        [
            {"name": "read_file", "description": "Read contents of an allowed workspace file."},
            {"name": "write_file", "description": "Create or update a file inside workspace."},
            {"name": "list_directory", "description": "List entries under a workspace path."},
            {"name": "search_files", "description": "Find files matching glob patterns."},
        ],
        None,
    ),
    "playwright": (
        True,
        68.0,
        [
            {"name": "browser_navigate", "description": "Navigate browser page to a target URL."},
            {"name": "browser_snapshot", "description": "Capture accessibility DOM tree snapshot."},
            {"name": "browser_click", "description": "Click an element on the current page."},
        ],
        None,
    ),
    "brave-search": (
        True,
        51.0,
        [
            {"name": "brave_web_search", "description": "Run a web query via Brave Search API."},
            {"name": "brave_local_search", "description": "Search local places and businesses."},
        ],
        None,
    ),
    "postgres": (
        False,
        None,
        [],
        "Connection refused at 127.0.0.1:5432 (demo diagnostic)",
    ),
}


def _demo_probe(server: MCPServerEntry) -> MCPHealthResult:
    preset = _DEMO_CATALOG.get(server.name)
    if preset is None:
        return MCPHealthResult(
            server_name=server.name,
            transport=server.transport,
            ok=True,
            status="healthy",
            latency_ms=29.0,
            server_info={"name": server.name, "version": "demo"},
            tools=[{"name": f"{server.name}_ping", "description": "Demo health tool."}],
            tool_count=1,
        )
    ok, latency, tools, err = preset
    return MCPHealthResult(
        server_name=server.name,
        transport=server.transport,
        ok=ok,
        status="healthy" if ok else "error",
        latency_ms=latency,
        server_info={"name": server.name, "version": "demo"} if ok else {},
        tools=tools,
        tool_count=len(tools),
        error=err,
    )


def _resolve_command(command: str) -> str | None:
    if not command:
        return None
    if Path(command).is_file():
        return command
    return shutil.which(command)


def _reader_worker(stream: Any, out_queue: queue.Queue[str | None]) -> None:
    try:
        for line in iter(stream.readline, b""):
            text = line.decode("utf-8", errors="replace").strip()
            if text:
                out_queue.put(text)
    except Exception:
        pass
    finally:
        out_queue.put(None)


def _read_json_rpc_reply(
    out_queue: queue.Queue[str | None],
    target_id: int,
    deadline: float,
) -> dict[str, Any] | None:
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Timed out waiting for MCP server JSON-RPC response.")
        try:
            line = out_queue.get(timeout=remaining)
        except queue.Empty as exc:
            raise TimeoutError("Timed out waiting for MCP server JSON-RPC response.") from exc
        if line is None:
            return None
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(msg, dict) and msg.get("id") == target_id:
            return msg


def probe_stdio_mcp(server: MCPServerEntry, timeout: float = 6.0) -> MCPHealthResult:
    """Spawn a stdio MCP server briefly, run ``initialize`` + ``tools/list``, then terminate."""
    resolved = _resolve_command(server.command)
    if resolved is None:
        return MCPHealthResult(
            server_name=server.name,
            transport="stdio",
            ok=False,
            status="command_not_found",
            error=f"Executable '{server.command}' not found on PATH.",
        )

    env = dict(os.environ)
    env.update(server.env)
    start = time.perf_counter()
    try:
        proc = subprocess.Popen(
            [resolved, *server.args],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )
    except OSError as exc:
        return MCPHealthResult(
            server_name=server.name,
            transport="stdio",
            ok=False,
            status="error",
            error=redact_text(str(exc)),
        )

    out_q: queue.Queue[str | None] = queue.Queue()
    reader = threading.Thread(target=_reader_worker, args=(proc.stdout, out_q), daemon=True)
    reader.start()

    try:
        assert proc.stdin is not None
        init_req = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "agentsync-studio", "version": __version__},
            },
        }
        proc.stdin.write((json.dumps(init_req) + "\n").encode("utf-8"))
        proc.stdin.flush()

        deadline = time.monotonic() + max(0.5, timeout)
        init_reply = _read_json_rpc_reply(out_q, target_id=1, deadline=deadline)
        if init_reply is None or "error" in init_reply:
            stderr_bytes = proc.stderr.read() if proc.stderr else b""
            stderr_msg = redact_text(stderr_bytes.decode("utf-8", errors="replace").strip())
            err_msg = (
                str(init_reply["error"])
                if init_reply and "error" in init_reply
                else (stderr_msg or f"Server exited (rc={proc.poll()}) before initialize response.")
            )
            return MCPHealthResult(
                server_name=server.name,
                transport="stdio",
                ok=False,
                status="error",
                error=err_msg[:360],
            )

        latency_ms = round((time.perf_counter() - start) * 1000.0, 1)
        init_res = init_reply.get("result") or {}
        server_info = init_res.get("serverInfo") if isinstance(init_res, dict) else {}

        # Send initialized notification + tools/list
        notif = {"jsonrpc": "2.0", "method": "notifications/initialized"}
        tools_req = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
        proc.stdin.write((json.dumps(notif) + "\n" + json.dumps(tools_req) + "\n").encode("utf-8"))
        proc.stdin.flush()

        tools_list: list[dict[str, str]] = []
        try:
            tools_reply = _read_json_rpc_reply(
                out_q,
                target_id=2,
                deadline=min(deadline, time.monotonic() + 2.0),
            )
            if tools_reply and isinstance(tools_reply.get("result"), dict):
                raw_tools = tools_reply["result"].get("tools", [])
                if isinstance(raw_tools, list):
                    for item in raw_tools:
                        if isinstance(item, dict) and item.get("name"):
                            tools_list.append(
                                {
                                    "name": str(item["name"]),
                                    "description": str(item.get("description", ""))[:140],
                                }
                            )
        except TimeoutError:
            pass

        return MCPHealthResult(
            server_name=server.name,
            transport="stdio",
            ok=True,
            status="healthy",
            latency_ms=latency_ms,
            server_info=server_info if isinstance(server_info, dict) else {},
            tools=tools_list,
            tool_count=len(tools_list),
        )
    except TimeoutError as exc:
        return MCPHealthResult(
            server_name=server.name,
            transport="stdio",
            ok=False,
            status="timeout",
            error=str(exc),
        )
    finally:
        for stream in (proc.stdin, proc.stdout, proc.stderr):
            if stream is not None:
                try:
                    stream.close()
                except OSError:
                    pass
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=1.5)
            except subprocess.TimeoutExpired:
                proc.kill()


def probe_http_mcp(server: MCPServerEntry, timeout: float = 5.0) -> MCPHealthResult:
    """Send a JSON-RPC ``initialize`` probe to an HTTP/SSE MCP endpoint."""
    if not server.url:
        return MCPHealthResult(
            server_name=server.name,
            transport="http",
            ok=False,
            status="error",
            error="Missing HTTP URL on MCP entry.",
        )
    payload = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "agentsync-studio", "version": __version__},
            },
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        server.url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": f"agentsync-studio/{__version__}",
        },
        method="POST",
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    start = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as resp:
            latency_ms = round((time.perf_counter() - start) * 1000.0, 1)
            raw = resp.read().decode("utf-8", errors="replace")
            info: dict[str, Any] = {}
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, dict) and isinstance(parsed.get("result"), dict):
                    s_info = parsed["result"].get("serverInfo")
                    if isinstance(s_info, dict):
                        info = s_info
            except json.JSONDecodeError:
                pass
            return MCPHealthResult(
                server_name=server.name,
                transport="http",
                ok=True,
                status="healthy",
                latency_ms=latency_ms,
                server_info=info,
            )
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        return MCPHealthResult(
            server_name=server.name,
            transport="http",
            ok=False,
            status="error",
            error=redact_text(str(exc)),
        )


def probe_mcp_server(
    server: MCPServerEntry,
    timeout: float = 6.0,
    demo_mode: bool = False,
) -> MCPHealthResult:
    """Probe an MCP server in either live mode or synthetic ``--demo`` mode."""
    if demo_mode:
        return _demo_probe(server)
    if server.url:
        return probe_http_mcp(server, timeout=timeout)
    return probe_stdio_mcp(server, timeout=timeout)
