# AgentSync Studio

[![CI](https://github.com/ZeroXenith/agentsync-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeroXenith/agentsync-studio/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-10b981.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

**One local control center for all your AI coding assistants.**  
**AgentSync Studio** is a zero-dependency, local-first Web UI and CLI workbench to **inspect, health-check, diff, safely sync, and rollback** MCP plugins, global instruction rules (`CLAUDE.md` / `AGENTS.md` / `GEMINI.md`), and reusable skills (`SKILL.md`) across **Claude Code (including Windows WSL2), OpenAI Codex, Antigravity, Cursor, Windsurf, and VS Code Copilot**.

![AgentSync Studio Dashboard](docs/dashboard-preview.png)

---

## Why AgentSync Studio?

If you switch between **Claude Code**, **OpenAI Codex**, **Antigravity**, **Cursor**, and **Windsurf**, your local setup quickly drifts:
- **Rules & memory diverge**: Your coding standards live in Antigravity's `GEMINI.md`, while Codex (`AGENTS.md`) or Claude Code (`CLAUDE.md`) knows nothing about them.
- **Incompatible MCP formats**: Claude/Antigravity/Cursor use JSON (`mcpServers`), Codex uses TOML (`[mcp_servers.*]`), and VS Code uses `servers` — plus a typo in JSON/TOML breaks startup.
- **WSL & Windows split**: On Windows, Claude Code often runs inside WSL2 (`Ubuntu` / `\\wsl.localhost\...`) while Codex and Antigravity run natively on Windows.
- **No visibility into broken plugins**: You don't know if an MCP server actually boots or exposes tools until an agent fails mid-session.

**AgentSync Studio** solves all four locally — with **zero external packages**, **no telemetry**, **secret redaction everywhere**, and **automatic byte-level snapshots before every write**.

---

## 2-Second Tryout (`--demo` Sandbox)

Test the full 4-workspace dashboard safely in an isolated temporary sandbox (never touches your real home config files):

```bash
pip install -e .
agentsync ui --demo
```

Or inspect your own machine in **read-only mode**:

```bash
agentsync scan
agentsync matrix
agentsync check --agent claude-code
agentsync ui
```

---

## 4-Workspace Workbench (v0.4.0)

1. **Overview & Health (`总览与体检`)**
   - **Smart Alignment Suggestions**: Automatically detects missing rules, un-synced skills, and drifted/missing MCP plugins across your installed assistants, with 1-click dry-run diff & snapshot sync.
   - **Live MCP Health Probe**: Click **Probe MCPs** on any assistant card (or **Probe** on a single plugin) to run live `initialize` + `tools/list` checks (`ms` latency + discovered tool list).
2. **MCP Hub (`插件中心`)**
   - **Cross-Agent Alignment Matrix**: Highlights `SYNCED`, `DRIFT`, and `MISSING` servers across JSON and TOML agents with 1-click alignment.
   - **Quick Install Presets**: Curated presets (`filesystem`, `github`, `grok-mcp`, `playwright`, `fetch`, `postgres`) adapted automatically to target JSON or Codex TOML.
   - **Custom MCP CRUD & Batch Sync**: Form controls to add/edit/delete individual servers or batch-copy across assistants.
3. **Rules & Skills (`规则与技能`)**
   - **Rules Editor & Sync**: Edit `GEMINI.md` / `AGENTS.md` / `CLAUDE.md` directly or compare unified diffs side-by-side and sync across assistants.
   - **Skills Hub (`SKILL.md`)**: Inspect discovered skills, view files inside each skill folder, preview diffs, and sync `SKILL.md` safely between Antigravity, Codex, and Claude Code.
4. **Config & Time Machine (`高级与时光机`)**
   - **Validated Raw Config Editor**: Edit raw JSON or TOML configs with live syntax checking and unified diff preview.
   - **Snapshot Time Machine**: Automatic byte-level backups under `~/.agentsync/snapshots/` before every change, with 1-click rollback.
   - **Sanitized Stack Export**: Export secret-masked Markdown or JSON inventories safe to share in docs or GitHub issues.

*(Auto-detects browser language `EN / 中文`, plus `?lang=en` / `?lang=zh` query override and a top-bar language toggle.)*

---

## Supported Agents & Config Formats

| Agent | MCP Config Path | Format | Rules & Skills Discovery |
| --- | --- | --- | --- |
| **Claude Code** | `~/.claude.json` *(auto-falls back to WSL2 on Windows)* | JSON (`mcpServers`) | `~/.claude/CLAUDE.md`, `~/.claude/skills/` |
| **OpenAI Codex** | `~/.codex/config.toml` | TOML (`[mcp_servers.*]`) | `~/.codex/AGENTS.md`, `~/.codex/skills/` |
| **Antigravity** | `~/.gemini/config/mcp_config.json` *(or `~/.gemini/settings.json`)* | JSON (`mcpServers`) | `~/.gemini/config/GEMINI.md`, `~/.gemini/config/skills/` |
| **Cursor** | `~/.cursor/mcp.json` | JSON (`mcpServers`) | `~/.cursor/rules/*.mdc` |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` | JSON (`mcpServers`) | `~/.codeium/windsurf/memories/global_rules.md` |
| **VS Code Copilot** | `<workspace>/.vscode/mcp.json` | JSON (`servers`) | `<workspace>/AGENTS.md`, `CLAUDE.md` |

---

## CLI Reference

```bash
# Discover installed agents and counts (table, json, or markdown)
agentsync scan --format markdown

# Print cross-agent MCP alignment status
agentsync matrix

# Run live MCP initialize + tools/list health probes
agentsync check
agentsync check --agent claude-code --format json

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
├── _version.py      # Single source of truth package version (v0.4.0)
├── models.py        # AgentProfile, MCPServerEntry, MatrixRow, SyncPlan, SnapshotRecord
├── redaction.py     # Credential key & token masking for safe UI/diff/export views
├── adapters.py      # Cross-agent JSON/TOML + WSL2 discovery across 6 AI coding agents
├── diff_engine.py   # Canonical MCP matrix, smart recommendations, rules unified diff
├── health.py        # Live stdio & HTTP MCP initialize + tools/list health probe
├── skills.py        # Skill inspection and snapshot-safe SKILL.md syncing
├── editor.py        # Validated raw config editor, MCP CRUD, and rules editor/sync
├── snapshot.py      # Byte-level pre-sync snapshot manager & deterministic rollback
├── sync_engine.py   # Dry-run planner, TOML/JSON safe writer, sanitized exporter
├── server.py        # ThreadingHTTPServer REST API + offline static Web UI loader
├── static/          # Zero-CDN 4-workspace bilingual dashboard (HTML/CSS/vanilla JS)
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
