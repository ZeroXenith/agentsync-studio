const I18N = {
  en: {
    subtitle: "Inspect, diff, safely sync & rollback AI agent configs",
    export_md: "Export Markdown",
    refresh: "Refresh Scan",
    kpi_agents_label: "Detected Agents",
    kpi_mcps_label: "Unique MCP Servers",
    kpi_mcps_hint: "Normalized stdio & HTTP transports",
    kpi_drifts_label: "Config Drifts",
    kpi_drifts_hint: "Cross-agent argument or env mismatches",
    kpi_snaps_label: "Rollback Snapshots",
    kpi_snaps_hint: "Auto-saved before any write operation",
    step1_title: "1. Inspect Installed Agents",
    step1_desc: "Check MCPs, rules & masked secrets",
    step2_title: "2. Quick Install MCP Preset",
    step2_desc: "Add Grok, GitHub, Playwright in 1 click",
    step3_title: "3. Dry-Run Sync & Rollback",
    step3_desc: "Preview JSON/TOML diff + auto backup",
    tab_matrix: "MCP Matrix",
    tab_agents: "Detected Agents",
    tab_presets: "Quick Install MCP",
    tab_diff: "Rules Diff",
    tab_sync: "Safe Sync",
    tab_snaps: "Snapshots & Export",
    matrix_title: "Cross-Agent MCP Alignment Matrix",
    matrix_desc: "Compare MCP servers across installed agents. Click Sync → to align drift or missing entries.",
    search_placeholder: "Filter MCP servers...",
    add_preset_btn: "+ Quick Install MCP",
    open_sync_btn: "Sync in Studio →",
    agents_title: "Discovered AI Coding Agents",
    agents_desc: "Installed agents appear first with collapsed env drawers and masked tokens.",
    uninstalled_heading: "Not Detected Locally",
    presets_title: "Quick Install Curated MCP Presets",
    presets_desc: "Pick a target agent (JSON or Codex TOML), preview the diff safely, then install with automatic snapshot backup.",
    target_agent_label: "Target Agent:",
    diff_title: "Global Rules & Instructions Diff",
    diff_desc: "Inspect divergence between CLAUDE.md, AGENTS.md, and GEMINI.md.",
    compare_rules: "Compare Rules",
    sync_title: "Safe MCP Sync (Dry-Run First)",
    sync_desc: "Always preview the redacted unified diff before writing. Every apply creates an automatic snapshot.",
    source_agent: "Source Agent",
    target_agent: "Target Agent",
    preview_diff: "Preview Dry-Run Diff",
    apply_sync: "Create Snapshot & Apply",
    servers_to_sync: "Servers to Sync from Source:",
    snaps_title: "Snapshot Timeline",
    snaps_desc: "Instant 1-click rollback to any pre-sync file state.",
    export_title: "Sanitized Bundle Export",
    export_desc: "Safe to share in docs or GitHub issues (all secrets masked).",
    preview_btn: "Preview Diff",
    install_btn: "Snapshot & Install",
    sync_row_btn: "Sync →",
    add_mcp_card: "+ Add MCP",
    view_rules_card: "Rules",
    sync_from_card: "Sync From →",
    no_mcps: "No MCP servers configured.",
    no_snaps: "No snapshots yet. Installing or syncing creates one automatically.",
    rollback_btn: "Rollback",
  },
  zh: {
    subtitle: "跨 AI 编程助手的 MCP 与规则可视化体检、安全同步及一键回滚中心",
    export_md: "导出 Markdown",
    refresh: "重新扫描",
    kpi_agents_label: "已检测到工具",
    kpi_mcps_label: "唯一 MCP 服务数",
    kpi_mcps_hint: "已统一解析 stdio 与 HTTP 传输",
    kpi_drifts_label: "配置漂移项",
    kpi_drifts_hint: "多端命令参数或环境变量不一致",
    kpi_snaps_label: "可回滚快照",
    kpi_snaps_hint: "每次写入前自动保存字节级备份",
    step1_title: "1. 盘点本机已装工具",
    step1_desc: "查看各客户端 MCP、规则与脱敏密钥",
    step2_title: "2. 一键安装常用 MCP",
    step2_desc: "给 Codex / Antigravity 装 Grok、GitHub 等",
    step3_title: "3. 先预览再安全同步",
    step3_desc: "JSON ↔ TOML 跨格式同步 + 自动快照回滚",
    tab_matrix: "MCP 矩阵对比",
    tab_agents: "已装工具",
    tab_presets: "一键装 MCP",
    tab_diff: "规则文件 Diff",
    tab_sync: "安全同步",
    tab_snaps: "快照回滚与导出",
    matrix_title: "多客户端 MCP 对齐矩阵",
    matrix_desc: "一眼看清每个 MCP 在不同工具间的一致性；点右侧「去同步」可直接带入对比并预览变更。",
    search_placeholder: "搜索 MCP 服务名...",
    add_preset_btn: "+ 安装新 MCP",
    open_sync_btn: "去安全同步 →",
    agents_title: "本机 AI 编程客户端盘点",
    agents_desc: "已安装工具排在最前，环境变量默认折叠收纳并自动脱敏，告别长路径刷屏。",
    uninstalled_heading: "本地未检测到（未安装或尚未创建配置）",
    presets_title: "精选 MCP 一键安装中心",
    presets_desc: "先选目标客户端（自动适配 Codex TOML 与各家 JSON），预览确认 Diff 后再自动备份并写入。",
    target_agent_label: "安装到客户端：",
    diff_title: "全局规则文件逐行对比",
    diff_desc: "对比 CLAUDE.md、AGENTS.md 与 GEMINI.md 的指令差异。",
    compare_rules: "开始对比",
    sync_title: "跨客户端安全同步（先预览后写入）",
    sync_desc: "写入前强制先看脱敏 Diff；每次写入都会自动在 ~/.agentsync/snapshots/ 保存恢复点。",
    source_agent: "配置来源（从谁复制）",
    target_agent: "目标客户端（同步给谁）",
    preview_diff: "预览变更 Diff",
    apply_sync: "保存快照并应用",
    servers_to_sync: "勾选要同步的 MCP 服务：",
    snaps_title: "历史快照时间线",
    snaps_desc: "同步不满意随时点击 Rollback 无损恢复原配置文件。",
    export_title: "脱敏配置清单导出",
    export_desc: "所有 Token 与密钥已打码，可安全用于文档或提 Issue。",
    preview_btn: "预览 Diff",
    install_btn: "备份并安装",
    sync_row_btn: "去同步 →",
    add_mcp_card: "+ 装 MCP",
    view_rules_card: "查规则",
    sync_from_card: "作为源同步 →",
    no_mcps: "暂未配置 MCP 服务。",
    no_snaps: "暂无快照；执行一次安全安装或同步后会自动生成恢复点。",
    rollback_btn: "一键回滚",
  },
};

const state = {
  lang: localStorage.getItem("agentsync_lang") || "en",
  scan: null,
  presets: [],
  snapshots: [],
};

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function escapeHtml(text) {
  return String(text)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function showToast(message) {
  const el = document.getElementById("toast");
  el.textContent = message;
  el.classList.remove("hidden");
  setTimeout(() => el.classList.add("hidden"), 3400);
}

async function apiGet(url) {
  const resp = await fetch(url);
  const data = await resp.json();
  if (!resp.ok) throw new Error(data.error || "Request failed");
  return data;
}

async function apiPost(url, payload) {
  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await resp.json();
  if (!resp.ok) throw new Error(data.error || "Request failed");
  return data;
}

function applyLanguage() {
  document.getElementById("btn-lang").textContent = state.lang === "en" ? "中文" : "EN";
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    el.textContent = t(el.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    el.placeholder = t(el.dataset.i18nPlaceholder);
  });
}

function renderDiffHtml(diffText) {
  if (!diffText || !diffText.trim()) {
    return '<span class="muted">No differences detected.</span>';
  }
  return diffText
    .split("\n")
    .map((line) => {
      const safe = escapeHtml(line);
      if (line.startsWith("+") && !line.startsWith("+++")) return `<span class="diff-add">${safe}</span>`;
      if (line.startsWith("-") && !line.startsWith("---")) return `<span class="diff-del">${safe}</span>`;
      if (line.startsWith("@@")) return `<span class="diff-hunk">${safe}</span>`;
      return safe;
    })
    .join("\n");
}

function renderKPIs(scan) {
  const s = scan.summary;
  document.getElementById("kpi-agents").textContent = `${s.installed_agents} / ${s.total_agents}`;
  document.getElementById("kpi-mcps").textContent = String(s.unique_servers);
  document.getElementById("kpi-drifts").textContent = String(s.drifted_servers);
  document.getElementById("kpi-snapshots").textContent = String(s.snapshots);

  const pill = document.getElementById("mode-pill");
  if (scan.demo_mode) {
    pill.textContent = "DEMO SANDBOX";
    pill.className = "pill pill-demo";
  } else {
    pill.textContent = "LOCAL WORKSPACE";
    pill.className = "pill pill-local";
  }
}

function renderMatrix() {
  if (!state.scan) return;
  const query = document.getElementById("matrix-search").value.trim().toLowerCase();
  const activeAgents = state.scan.agents.filter((a) => a.installed);
  const thead = document.querySelector("#matrix-table thead");
  const tbody = document.querySelector("#matrix-table tbody");

  thead.innerHTML =
    "<tr><th>MCP Server &amp; Canonical Command</th>" +
    activeAgents.map((a) => `<th translate="no">${escapeHtml(a.display_name)}</th>`).join("") +
    "<th>Action</th></tr>";

  const rows = state.scan.matrix.filter((row) =>
    row.server_name.toLowerCase().includes(query)
  );

  tbody.innerHTML = rows
    .map((row) => {
      const syncedOwner = activeAgents.find((a) => row.statuses[a.id] === "synced")?.id || "";
      const firstNeed = activeAgents.find(
        (a) => row.statuses[a.id] === "drift" || row.statuses[a.id] === "missing"
      )?.id || "";

      const cells = activeAgents
        .map((agent) => {
          const st = row.statuses[agent.id] || "missing";
          const cls = st === "synced" ? "st-synced" : st === "drift" ? "st-drift" : "st-missing";
          return `<td><span class="status-badge ${cls}" translate="no">${st.toUpperCase()}</span></td>`;
        })
        .join("");

      const actionBtn =
        syncedOwner && firstNeed
          ? `<button class="btn btn-sm btn-ghost" onclick="jumpToSync('${escapeHtml(syncedOwner)}','${escapeHtml(firstNeed)}','${escapeHtml(row.server_name)}')">${escapeHtml(t("sync_row_btn"))}</button>`
          : '<span class="muted">-</span>';

      return `<tr>
        <td>
          <div class="srv-name" translate="no">${escapeHtml(row.server_name)}</div>
          <div class="srv-sig" translate="no">${escapeHtml(row.canonical_signature)}</div>
        </td>
        ${cells}
        <td>${actionBtn}</td>
      </tr>`;
    })
    .join("");
}

function renderServerCardItem(srv) {
  const argsText = (srv.args || []).join(" ");
  const cmdLine = srv.url || `${srv.command} ${argsText}`.trim();
  const envEntries = Object.entries(srv.env || {});
  const envHtml = envEntries.length
    ? `<details class="env-details">
        <summary>env (${envEntries.length} vars)</summary>
        <div class="env-list" translate="no">${envEntries
          .map(([k, v]) => `<div><strong>${escapeHtml(k)}</strong>=${escapeHtml(v)}</div>`)
          .join("")}</div>
      </details>`
    : "";
  return `<div class="mcp-item" translate="no">
    <div><strong>${escapeHtml(srv.name)}</strong> <span class="chip">${escapeHtml(srv.transport)}</span></div>
    <div class="mcp-cmd">${escapeHtml(cmdLine)}</div>
    ${envHtml}
  </div>`;
}

function renderAgents() {
  if (!state.scan) return;
  const installed = state.scan.agents.filter((a) => a.installed);
  const uninstalled = state.scan.agents.filter((a) => !a.installed);

  const grid = document.getElementById("agents-grid");
  grid.innerHTML = installed
    .map((agent) => {
      const stCls = agent.status === "ready" ? "st-synced" : "st-drift";
      const rulesCount = agent.rule_files.filter((r) => r.exists).length;
      const serversHtml = agent.mcp_servers.length
        ? agent.mcp_servers.map(renderServerCardItem).join("")
        : `<div class="muted">${escapeHtml(t("no_mcps"))}</div>`;

      return `<article class="agent-card">
        <div class="agent-head">
          <div class="agent-name" translate="no">${escapeHtml(agent.display_name)}</div>
          <span class="status-badge ${stCls}" translate="no">${escapeHtml(agent.status.toUpperCase())}</span>
        </div>
        <div class="agent-path" translate="no">${escapeHtml(agent.config_path)}</div>
        <div class="agent-stats">
          <span class="chip" translate="no">${escapeHtml(agent.config_format.toUpperCase())}</span>
          <span class="chip">${agent.mcp_servers.length} MCP</span>
          <span class="chip">${rulesCount} Rules</span>
          <span class="chip">${agent.skills.length} Skills</span>
        </div>
        <div class="mcp-list">${serversHtml}</div>
        <div class="agent-actions">
          <button class="btn btn-sm btn-accent" onclick="jumpToPresetFor('${escapeHtml(agent.id)}')">${escapeHtml(t("add_mcp_card"))}</button>
          <button class="btn btn-sm btn-ghost" onclick="jumpToDiffFor('${escapeHtml(agent.id)}')">${escapeHtml(t("view_rules_card"))}</button>
          <button class="btn btn-sm btn-ghost" onclick="jumpToSync('${escapeHtml(agent.id)}','','')">${escapeHtml(t("sync_from_card"))}</button>
        </div>
      </article>`;
    })
    .join("");

  const unWrap = document.getElementById("uninstalled-wrap");
  const unGrid = document.getElementById("uninstalled-grid");
  if (uninstalled.length) {
    unWrap.classList.remove("hidden");
    unGrid.innerHTML = uninstalled
      .map(
        (agent) => `<div class="agent-mini">
          <div class="agent-head">
            <strong translate="no">${escapeHtml(agent.display_name)}</strong>
            <span class="status-badge st-missing" translate="no">${escapeHtml(agent.config_format.toUpperCase())}</span>
          </div>
          <div class="agent-path" translate="no">${escapeHtml(agent.config_path)}</div>
        </div>`
      )
      .join("");
  } else {
    unWrap.classList.add("hidden");
  }
}

function renderPresets() {
  const grid = document.getElementById("presets-grid");
  if (!state.presets.length) return;

  grid.innerHTML = state.presets
    .map((preset) => {
      const cmdText = `${preset.server.command} ${(preset.server.args || []).join(" ")}`.trim();
      const envInputs = (preset.env_keys || [])
        .map((key) => {
          const defVal = (preset.defaults && preset.defaults[key]) || "";
          return `<input class="input preset-env" data-preset="${escapeHtml(preset.name)}" data-key="${escapeHtml(key)}" placeholder="${escapeHtml(key)} (${escapeHtml(defVal)})" />`;
        })
        .join("");

      return `<article class="preset-card">
        <div class="preset-head">
          <strong class="srv-name" translate="no">${escapeHtml(preset.title)}</strong>
          <span class="preset-cat" translate="no">${escapeHtml(preset.category)}</span>
        </div>
        <div class="muted">${escapeHtml(preset.description)}</div>
        <div class="mcp-item" translate="no">${escapeHtml(cmdText)}</div>
        ${envInputs ? `<div class="preset-env-inputs">${envInputs}</div>` : ""}
        <div class="preset-actions">
          <button class="btn btn-sm btn-ghost" onclick="previewPreset('${escapeHtml(preset.name)}')">${escapeHtml(t("preview_btn"))}</button>
          <button class="btn btn-sm btn-primary" onclick="applyPreset('${escapeHtml(preset.name)}')">${escapeHtml(t("install_btn"))}</button>
        </div>
      </article>`;
    })
    .join("");
}

function collectPresetEnv(presetName) {
  const env = {};
  document
    .querySelectorAll(`.preset-env[data-preset="${CSS.escape(presetName)}"]`)
    .forEach((input) => {
      if (input.value.trim()) env[input.dataset.key] = input.value.trim();
    });
  return env;
}

window.previewPreset = async function previewPreset(presetName) {
  const target = document.getElementById("preset-target").value;
  const plan = await apiPost("/api/presets/preview", {
    target,
    preset: presetName,
    env: collectPresetEnv(presetName),
  });
  document.getElementById("preset-preview-box").classList.remove("hidden");
  document.getElementById("preset-preview-meta").textContent =
    `Dry Run: ${presetName} → ${plan.target_agent} (${plan.target_path})`;
  document.getElementById("preset-preview-diff").innerHTML = renderDiffHtml(plan.preview_diff);
};

window.applyPreset = async function applyPreset(presetName) {
  const target = document.getElementById("preset-target").value;
  const res = await apiPost("/api/presets/apply", {
    target,
    preset: presetName,
    env: collectPresetEnv(presetName),
  });
  state.scan = res.scan;
  renderAll();
  await loadSnapshots();
  showToast(`Installed '${presetName}' into ${target} (snapshot ${res.snapshot.snapshot_id})`);
};

function populateSelectors() {
  if (!state.scan) return;
  const installed = state.scan.agents.filter((a) => a.installed);
  const allOptions = state.scan.agents
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}${a.installed ? "" : " (create config)"}</option>`)
    .join("");
  const installedOptions = installed
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}</option>`)
    .join("");

  const diffLeft = document.getElementById("diff-left");
  const diffRight = document.getElementById("diff-right");
  const syncSrc = document.getElementById("sync-source");
  const syncDst = document.getElementById("sync-target");
  const presetTarget = document.getElementById("preset-target");

  const prevSrc = syncSrc.value;
  const prevDst = syncDst.value;
  const prevPresetDst = presetTarget.value;

  diffLeft.innerHTML = installedOptions;
  diffRight.innerHTML = installedOptions;
  syncSrc.innerHTML = installedOptions;
  syncDst.innerHTML = allOptions;
  presetTarget.innerHTML = allOptions;

  if (installed.length >= 2) {
    diffLeft.selectedIndex = 0;
    diffRight.selectedIndex = 1;
    syncSrc.value = prevSrc || installed[0].id;
    syncDst.value = prevDst || installed[1].id;
  } else if (installed.length === 1) {
    syncSrc.value = installed[0].id;
    syncDst.value = state.scan.agents.find((a) => a.id !== installed[0].id)?.id || installed[0].id;
  }
  presetTarget.value = prevPresetDst || (installed[0] ? installed[0].id : "codex");
  renderSyncServerChecks();
}

function renderSyncServerChecks() {
  if (!state.scan) return;
  const srcId = document.getElementById("sync-source").value;
  const agent = state.scan.agents.find((a) => a.id === srcId);
  const wrap = document.getElementById("sync-server-checks");
  if (!agent || !agent.mcp_servers.length) {
    wrap.innerHTML = `<span class="muted">${escapeHtml(t("no_mcps"))}</span>`;
    return;
  }
  wrap.innerHTML = agent.mcp_servers
    .map(
      (srv) => `<label class="check-pill" translate="no">
        <input type="checkbox" value="${escapeHtml(srv.name)}" checked />
        <span>${escapeHtml(srv.name)}</span>
      </label>`
    )
    .join("");
}

async function runRulesDiff() {
  const left = document.getElementById("diff-left").value;
  const right = document.getElementById("diff-right").value;
  if (!left || !right) return;
  const data = await apiGet(`/api/diff/rules?left=${encodeURIComponent(left)}&right=${encodeURIComponent(right)}`);
  document.getElementById("diff-meta").textContent =
    `${data.left_label} vs ${data.right_label} · +${data.added} added · -${data.removed} removed`;
  document.getElementById("diff-output").innerHTML = renderDiffHtml(data.diff_text);
}

function selectedSyncServers() {
  return Array.from(document.querySelectorAll("#sync-server-checks input:checked")).map((el) => el.value);
}

async function previewSync() {
  const source = document.getElementById("sync-source").value;
  const target = document.getElementById("sync-target").value;
  const servers = selectedSyncServers();
  const plan = await apiPost("/api/sync/preview", { source, target, servers });
  document.getElementById("sync-summary").textContent =
    `Dry Run (${plan.source_agent} → ${plan.target_agent}) · add=${plan.to_add.length}, update=${plan.to_update.length}, unchanged=${plan.unchanged.length}`;
  document.getElementById("sync-diff-output").innerHTML = renderDiffHtml(plan.preview_diff);
}

async function applySync() {
  const source = document.getElementById("sync-source").value;
  const target = document.getElementById("sync-target").value;
  const servers = selectedSyncServers();
  const res = await apiPost("/api/sync/apply", { source, target, servers });
  state.scan = res.scan;
  renderAll();
  await loadSnapshots();
  showToast(`Applied sync & saved snapshot ${res.snapshot.snapshot_id}`);
}

async function loadSnapshots() {
  const data = await apiGet("/api/snapshots");
  state.snapshots = data.snapshots;
  const list = document.getElementById("snapshots-list");
  if (!state.snapshots.length) {
    list.innerHTML = `<div class="muted">${escapeHtml(t("no_snaps"))}</div>`;
    return;
  }
  list.innerHTML = state.snapshots
    .map(
      (snap) => `<div class="snap-card">
        <div>
          <div class="srv-name" translate="no">${escapeHtml(snap.snapshot_id)}</div>
          <div class="srv-sig">${escapeHtml(snap.note || `${snap.source_agent} -> ${snap.target_agent}`)}</div>
        </div>
        <button class="btn btn-ghost" onclick="rollbackSnapshot('${escapeHtml(snap.snapshot_id)}')">${escapeHtml(t("rollback_btn"))}</button>
      </div>`
    )
    .join("");
}

window.rollbackSnapshot = async function rollbackSnapshot(snapshotId) {
  const res = await apiPost("/api/snapshots/rollback", { snapshot_id: snapshotId });
  state.scan = res.scan;
  renderAll();
  await loadSnapshots();
  showToast(`Rolled back snapshot ${snapshotId}`);
};

window.jumpToSync = function jumpToSync(srcId, dstId, serverName) {
  activateTab("sync");
  if (srcId) document.getElementById("sync-source").value = srcId;
  renderSyncServerChecks();
  if (dstId) document.getElementById("sync-target").value = dstId;
  if (serverName) {
    document.querySelectorAll("#sync-server-checks input").forEach((el) => {
      el.checked = el.value === serverName;
    });
  }
  if (srcId && dstId && srcId !== dstId) {
    previewSync().catch((e) => showToast(e.message));
  }
};

window.jumpToPresetFor = function jumpToPresetFor(agentId) {
  activateTab("presets");
  document.getElementById("preset-target").value = agentId;
};

window.jumpToDiffFor = function jumpToDiffFor(agentId) {
  activateTab("diff");
  document.getElementById("diff-left").value = agentId;
  runRulesDiff().catch((e) => showToast(e.message));
};

async function loadExport(fmt) {
  const data = await apiGet(`/api/export?format=${encodeURIComponent(fmt)}`);
  document.getElementById("export-output").textContent = data.content;
}

function renderAll() {
  renderKPIs(state.scan);
  renderMatrix();
  renderAgents();
  renderPresets();
  populateSelectors();
  applyLanguage();
}

async function refreshAll() {
  const [scanData, presetsData] = await Promise.all([apiGet("/api/scan"), apiGet("/api/presets")]);
  state.scan = scanData;
  state.presets = presetsData.presets || [];
  renderAll();
  await Promise.all([runRulesDiff(), loadSnapshots(), loadExport("markdown")]);
}

function activateTab(tabName) {
  document.querySelectorAll(".tab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.tab === tabName);
  });
  document.querySelectorAll(".panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `tab-${tabName}`);
  });
}

document.querySelectorAll(".tab").forEach((btn) => {
  btn.addEventListener("click", () => activateTab(btn.dataset.tab));
});
document.querySelectorAll(".guide-step").forEach((btn) => {
  btn.addEventListener("click", () => activateTab(btn.dataset.jump));
});
document.getElementById("btn-lang").addEventListener("click", () => {
  state.lang = state.lang === "en" ? "zh" : "en";
  localStorage.setItem("agentsync_lang", state.lang);
  renderAll();
});
document.getElementById("matrix-search").addEventListener("input", renderMatrix);
document.getElementById("btn-refresh").addEventListener("click", () =>
  refreshAll().then(() => showToast("Scan refreshed"))
);
document.getElementById("btn-run-diff").addEventListener("click", () => runRulesDiff());
document.getElementById("sync-source").addEventListener("change", renderSyncServerChecks);
document.getElementById("btn-preview-sync").addEventListener("click", () =>
  previewSync().catch((e) => showToast(e.message))
);
document.getElementById("btn-apply-sync").addEventListener("click", () =>
  applySync().catch((e) => showToast(e.message))
);
document.getElementById("btn-quick-install-jump").addEventListener("click", () => activateTab("presets"));
document.getElementById("btn-quick-sync").addEventListener("click", () => {
  activateTab("sync");
  previewSync().catch((e) => showToast(e.message));
});
document.getElementById("btn-export-md").addEventListener("click", () => {
  activateTab("snapshots");
  loadExport("markdown");
});
document.getElementById("btn-view-json").addEventListener("click", () => loadExport("json"));
document.getElementById("btn-view-md").addEventListener("click", () => loadExport("markdown"));

refreshAll().catch((err) => showToast(err.message));
