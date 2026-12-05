# AgentSync Studio

[![CI](https://github.com/ZeroXenith/agentsync-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroXenith/agentsync-studio/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-10b981.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

**Stop editing five AI coding agent config files by hand.**  
**AgentSync Studio** is a zero-dependency, local-first Web UI and CLI hub to **inspect, diff, safely sync, and rollback** MCP servers, instruction rules (`CLAUDE.md` / `AGENTS.md` / `GEMINI.md`), and skills across **Claude Code, OpenAI Codex, Cursor, Antigravity, Windsurf, and VS Code**.

![AgentSync Studio Dashboard](docs/dashboard-preview.png)

---

## Why AgentSync Studio?

If you switch between **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Windsurf**, your setup quickly drifts:
- MCP servers use **incompatible formats** (`mcpServers` JSON vs. Codex `[mcp_servers.*]` TOML vs. `.vscode/mcp.json` `servers`).
- Rules and skills silently diverge across `~/.claude/`, `~/.codex/`, `~/.cursor/`, and `~/.gemini/`.
- Copying configs manually risks **breaking existing keys** or **leaking API tokens** when sharing bundles.

**AgentSync Studio** solves all three locally — with **zero external packages**, **no telemetry**, and **automatic snapshots before every write**.

---

## 2-Second Tryout (`--demo` Sandbox)

Test the full dashboard safely in an isolated temporary sandbox (never touches your real home config files):

```bash
pip install -e .
agentsync ui --demo
```

Or inspect your own machine in **read-only mode**:

```bash
agentsync scan
agentsync matrix
agentsync ui
```

---

## Supported Agents & Config Formats

| Agent | MCP Config Path | Format | Rules & Skills Discovery |
| --- | --- | --- | --- |
| **Claude Code** | `~/.claude.json` | JSON (`mcpServers`) | `~/.claude/CLAUDE.md`, `~/.claude/skills/` |
| **OpenAI Codex** | `~/.codex/config.toml` | TOML (`[mcp_servers.*]`) | `~/.codex/AGENTS.md`, `~/.codex/skills/` |
| **Cursor** | `~/.cursor/mcp.json` | JSON (`mcpServers`) | `~/.cursor/rules/*.mdc` |
| **Antigravity** | `~/.gemini/settings.json` | JSON (`mcpServers`) | `~/.gemini/config/GEMINI.md`, `~/.gemini/config/skills/` |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` | JSON (`mcpServers`) | `~/.codeium/windsurf/memories/global_rules.md` |
| **VS Code Copilot** | `<workspace>/.vscode/mcp.json` | JSON (`servers`) | `<workspace>/AGENTS.md`, `CLAUDE.md` |

---

## Key Capabilities

- **Visual Config Editor & MCP CRUD**: Edit raw JSON/TOML configs (`config.toml`, `settings.json`, `.claude.json`) with live syntax validation and diff previews, or add/edit/delete individual MCP servers via form controls.
- **Rules Editor & Cross-Agent Sync**: Compare `CLAUDE.md`, `AGENTS.md`, and `GEMINI.md` side-by-side, sync rules across tools, or edit Markdown files directly with pre-save snapshots.
- **Cross-Agent MCP Matrix**: Automatically computes canonical signatures and highlights `SYNCED`, `DRIFT`, and `MISSING` servers across JSON and TOML agents, with 1-click row sync into the Studio dry-run view.
- **Quick Install MCP Presets**: Curated presets (`filesystem`, `github`, `grok-mcp`, `playwright`, `fetch`, `postgres`) ready to preview and install into any target agent (JSON or Codex TOML) with automatic backup snapshots.
- **Built-in EN / 中文 Switcher & Clean Drawers**: Bilingual Web UI with `translate="no"` protection on technical identifiers and collapsible `env` drawers so long path variables never overflow cards.
- **Dry-Run First + Auto-Snapshot Sync**: Previews a secret-redacted unified diff before changing anything; writing changes (`--apply` or UI button) saves an exact byte-level backup under `~/.agentsync/snapshots/` for 1-click rollback.
- **Secret Redaction Everywhere**: Masks API keys, tokens, and credentials (`KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `AUTH`) across UI cards, diff previews, CLI output, and Markdown/JSON exports.
- **TOML Preservation**: Upserts `[mcp_servers.<name>]` blocks cleanly without clobbering unrelated Codex settings (e.g., `model`, `[features]`).

---

## CLI Reference

```bash
# Discover installed agents and counts (table, json, or markdown)
agentsync scan --format markdown

# Print cross-agent MCP alignment status
agentsync matrix

# Compare primary instruction files between two agents
agentsync diff claude-code codex

# Dry-run preview before syncing specific MCP servers (JSON <-> TOML)
agentsync sync --from claude-code --to codex --server playwright --server filesystem

# Create automatic snapshot and apply sync
agentsync sync --from claude-code --to codex --server playwright --apply

# List snapshots and rollback deterministically
agentsync snapshots list
agentsync snapshots rollback <snapshot_id>

# Export a secret-redacted Markdown or JSON inventory bundle
agentsync export --format markdown -o agent-stack.md
```

---

## Architecture

```text
src/agentsync_studio/
├── _version.py      # Single source of truth package version
├── models.py        # AgentProfile, MCPServerEntry, MatrixRow, SyncPlan, SnapshotRecord
├── redaction.py     # Credential key & token masking for safe UI/diff/export views
├── adapters.py      # Declarative JSON/TOML discovery across 6 AI coding agents
├── diff_engine.py   # Canonical MCP matrix builder, KPI summary, rules unified diff
├── snapshot.py      # Byte-level pre-sync snapshot manager & deterministic rollback
├── sync_engine.py   # Dry-run planner, TOML/JSON safe writer, sanitized exporter
├── server.py        # ThreadingHTTPServer REST API + offline static Web UI loader
├── static/          # Zero-CDN dark-mode dashboard (HTML/CSS/vanilla JS)
├── demo.py          # Isolated `--demo` multi-agent sandbox generator
└── cli.py           # argparse entrypoint (`agentsync`)
```

---

## Development

```bash
pip install -e ".[dev]"
ruff check src tests
pytest -v
```

## License

[MIT](LICENSE)
