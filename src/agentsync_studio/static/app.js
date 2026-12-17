const I18N = {
  en: {
    subtitle: "One local control center for Claude Code, Codex, Antigravity, Cursor & Windsurf",
    refresh: "Refresh Scan",
    kpi_agents_label: "AI Assistants",
    kpi_agents_hint: "Detected on this machine",
    kpi_mcps_label: "MCP Plugins",
    kpi_mcps_hint: "Shared tools & plugins across agents",
    kpi_knowledge_label: "Rules & Skills",
    kpi_knowledge_hint: "Instruction files & reusable skills",
    kpi_snaps_label: "Safety Snapshots",
    kpi_snaps_hint: "Auto-saved before every change",
    tab_overview: "Overview & Health",
    tab_mcps: "MCP Hub",
    tab_rules_skills: "Rules & Skills",
    tab_advanced: "Config & Time Machine",
    rec_title: "Smart Alignment Suggestions",
    rec_desc: "Detected gaps across your AI assistants — preview differences and sync in one click.",
    rec_apply_btn: "Snapshot & Sync Now",
    rec_all_good: "All installed AI assistants are aligned — rules, skills, and MCP plugins match.",
    close_btn: "Close",
    agents_title: "Your AI Assistants",
    agents_desc: "Run live MCP health checks, inspect plugin env vars, or jump straight to rules and skills.",
    uninstalled_heading: "Not Detected Locally",
    probe_all_btn: "Probe MCPs",
    probing_btn: "Probing...",
    probe_one_btn: "Probe",
    rules_skills_btn: "Rules & Skills",
    raw_cfg_btn: "Raw Config",
    add_mcp_card: "+ Add MCP",
    edit_srv_btn: "Edit",
    del_srv_btn: "Delete",
    no_mcps: "No MCP plugins configured.",
    matrix_title: "Cross-Agent MCP Alignment",
    matrix_desc: "See which plugins are synced, drifted, or missing across agents. Click Align to sync directly below.",
    search_placeholder: "Filter MCP plugins...",
    sub_presets: "Quick Install Presets",
    sub_custom: "Add / Edit Custom MCP",
    sub_sync: "Cross-Agent Batch Sync",
    presets_title: "Curated MCP Plugins (1-Click Install)",
    presets_desc: "Automatically adapts JSON or Codex TOML format and creates a safety snapshot before installing.",
    target_agent_label: "Install to:",
    mcp_form_title: "Add or Update Custom MCP Server",
    mcp_name_label: "Plugin Name",
    mcp_cmd_label: "Command (or leave empty for URL)",
    mcp_args_label: "Args (space-separated or JSON array)",
    mcp_url_label: "HTTP URL (optional, remote MCP)",
    mcp_env_label: "Environment Variables (one KEY=VALUE per line)",
    mcp_preview_btn: "Preview Diff",
    mcp_save_btn: "Snapshot & Save MCP",
    sync_title: "Copy MCP Plugins Across Assistants",
    sync_desc: "Preview a secret-masked diff before writing. Every apply creates an automatic snapshot.",
    source_agent: "Copy From",
    target_agent: "Sync To",
    preview_diff: "Preview Diff",
    apply_sync: "Snapshot & Apply",
    servers_to_sync: "Select MCP Plugins to Sync:",
    rules_title: "Global Instructions & Memory",
    rules_desc: "Edit GEMINI.md / AGENTS.md / CLAUDE.md directly, or compare and copy rules across assistants.",
    rules_edit_title: "Edit Rules Markdown",
    rules_compare_title: "Compare & Sync Across Agents",
    compare_rules: "Compare",
    sync_rules_btn: "Sync Left → Right",
    save_rules_btn: "Snapshot & Save Rules",
    skills_title: "Skills Hub (SKILL.md)",
    skills_desc: "Inspect discovered skills and copy SKILL.md safely between Antigravity, Codex, and Claude Code.",
    skills_filter_label: "Filter by Agent:",
    skill_select_hint: "Select a skill on the left to inspect its SKILL.md and sync it to another assistant.",
    sync_to_label: "Sync to:",
    sync_skill_btn: "Snapshot & Sync",
    no_skills: "No skills discovered yet.",
    raw_editor_title: "Raw Configuration File (JSON / TOML)",
    reload_btn: "Reload",
    validate_preview_btn: "Validate & Preview Diff",
    save_cfg_btn: "Snapshot & Save",
    snaps_title: "Snapshot Time Machine",
    snaps_desc: "Restore any configuration, rule, or skill file to its exact state before a write.",
    export_title: "Sanitized Stack Export",
    export_desc: "All API keys & tokens are automatically masked before sharing.",
    copy_btn: "Copy",
    preview_btn: "Preview Diff",
    install_btn: "Snapshot & Install",
    align_btn: "Align →",
    no_snaps: "No snapshots yet. Editing, installing, or syncing creates one automatically.",
    rollback_btn: "Rollback",
    status_synced: "SYNCED",
    status_drift: "DRIFT",
    status_missing: "MISSING",
    rules_ok: "Rules OK",
    rules_missing: "No Rules",
    all_agents_opt: "All Agents",
  },
  zh: {
    subtitle: "你本机 AI 编程助手的统一大管家 — 在同一处管理插件、规则、记忆与技能",
    refresh: "重新扫描",
    kpi_agents_label: "已检测到 AI 助手",
    kpi_agents_hint: "自动扫描本机与 WSL 环境",
    kpi_mcps_label: "MCP 插件总数",
    kpi_mcps_hint: "跨客户端统一识别工具与服务",
    kpi_knowledge_label: "规则与技能",
    kpi_knowledge_hint: "全局记忆文件与可复用技能数",
    kpi_snaps_label: "安全快照",
    kpi_snaps_hint: "每次写入前自动备份，随时回滚",
    tab_overview: "总览与体检",
    tab_mcps: "插件中心",
    tab_rules_skills: "规则与技能",
    tab_advanced: "高级与时光机",
    rec_title: "智能对齐建议",
    rec_desc: "自动找出各 AI 助手之间的配置落差，点一下即可预览差异并安全同步。",
    rec_apply_btn: "备份并立即同步",
    rec_all_good: "太棒了！已安装的 AI 助手在规则、技能和插件上已基本对齐。",
    close_btn: "收起",
    agents_title: "你的 AI 编程助手",
    agents_desc: "支持一键测活 MCP 插件连通性、查看已隐藏打码的环境变量，或直接跳转编辑规则与技能。",
    uninstalled_heading: "本地未检测到（未安装或尚未创建配置）",
    probe_all_btn: "一键体检 MCP",
    probing_btn: "体检中...",
    probe_one_btn: "测活",
    rules_skills_btn: "规则与技能",
    raw_cfg_btn: "查看原始配置",
    add_mcp_card: "+ 装插件",
    edit_srv_btn: "修改",
    del_srv_btn: "删除",
    no_mcps: "暂未配置 MCP 插件。",
    matrix_title: "跨助手 MCP 插件对齐表",
    matrix_desc: "一眼看清哪些插件在各助手间已同步、参数不一致或缺失；点「去对齐」即可在下方直接同步。",
    search_placeholder: "搜索 MCP 插件名...",
    sub_presets: "精选插件一键安装",
    sub_custom: "自定义添加 / 修改 MCP",
    sub_sync: "跨助手批量同步",
    presets_title: "精选 MCP 插件库（自动适配 JSON / TOML）",
    presets_desc: "选好目标 AI 助手，先预览变更 Diff 再写入，每次安装都会自动保存恢复快照。",
    target_agent_label: "安装到助手：",
    mcp_form_title: "添加或修改自定义 MCP 插件",
    mcp_name_label: "插件名称",
    mcp_cmd_label: "启动命令（远程 URL 模式可留空）",
    mcp_args_label: "命令参数 Args（空格分隔或 JSON 数组）",
    mcp_url_label: "远程 HTTP URL（可选）",
    mcp_env_label: "环境变量（每行一个 KEY=VALUE）",
    mcp_preview_btn: "预览变更",
    mcp_save_btn: "备份并保存插件",
    sync_title: "把 MCP 插件从一个助手复制到另一个助手",
    sync_desc: "写入前强制预览脱敏 Diff（密钥自动打码），每次写入自动留快照。",
    source_agent: "从谁复制",
    target_agent: "同步给谁",
    preview_diff: "预览 Diff",
    apply_sync: "保存快照并应用",
    servers_to_sync: "勾选要同步的 MCP 插件：",
    rules_title: "全局规则与记忆（GEMINI.md / AGENTS.md / CLAUDE.md）",
    rules_desc: "直接编辑某个助手的全局规则文件，或在左右两个助手间对比与一键同步。",
    rules_edit_title: "编辑规则 Markdown",
    rules_compare_title: "跨助手规则对比与同步",
    compare_rules: "对比差异",
    sync_rules_btn: "将左侧规则同步到右侧",
    save_rules_btn: "备份并保存规则",
    skills_title: "Skills 技能中心（SKILL.md）",
    skills_desc: "浏览各个助手已有的技能包，并在 Antigravity、Codex、Claude Code 之间安全同步。",
    skills_filter_label: "按助手筛选：",
    skill_select_hint: "在左侧点选任意技能，即可查看 SKILL.md 正文并一键同步给其他 AI 助手。",
    sync_to_label: "同步到：",
    sync_skill_btn: "备份并同步技能",
    no_skills: "暂未发现 Skills 技能目录。",
    raw_editor_title: "原始配置文件编辑器（JSON / TOML 语法校验）",
    reload_btn: "重新读取",
    validate_preview_btn: "校验语法并预览 Diff",
    save_cfg_btn: "保存快照并写入",
    snaps_title: "历史快照时光机",
    snaps_desc: "对任何配置、规则或技能修改不满意，点「一键回滚」即可无损恢复修改前状态。",
    export_title: "脱敏配置清单导出",
    export_desc: "所有 Token 与 API 密钥均已自动打码，可放心复制分享。",
    copy_btn: "复制全文",
    preview_btn: "预览 Diff",
    install_btn: "备份并安装",
    align_btn: "去对齐 →",
    no_snaps: "暂无快照；执行过编辑、安装或同步后会自动生成恢复点。",
    rollback_btn: "一键回滚",
    status_synced: "已同步",
    status_drift: "参数不同",
    status_missing: "未安装",
    rules_ok: "已有规则",
    rules_missing: "无规则",
    all_agents_opt: "全部助手",
  },
};

function detectInitialLang() {
  const params = new URLSearchParams(window.location.search);
  const queryLang = params.get("lang");
  if (queryLang === "en" || queryLang === "zh") return queryLang;
  const saved = localStorage.getItem("agentsync_lang");
  if (saved === "en" || saved === "zh") return saved;
  return (navigator.language || "").toLowerCase().startsWith("zh") ? "zh" : "en";
}

const state = {
  lang: detectInitialLang(),
  scan: null,
  presets: [],
  snapshots: [],
  healthByAgent: {},
  probingAgent: {},
  pendingRec: null,
  showAllRecs: false,
  selectedSkill: null,
  activeMcpSubtab: "presets",
};

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
}

function escapeHtml(text) {
  return String(text ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function showToast(message) {
  const el = document.getElementById("toast");
  el.textContent = message;
  el.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.add("hidden"), 3800);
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
  document.documentElement.lang = state.lang === "zh" ? "zh-CN" : "en";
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
    return state.lang === "zh"
      ? '<span class="muted">文件内容完全一致，无差异。</span>'
      : '<span class="muted">No differences detected.</span>';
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
  document.getElementById("kpi-knowledge").textContent = `${s.total_rules || 0} / ${s.total_skills || 0}`;
  document.getElementById("kpi-snapshots").textContent = String(s.snapshots);

  const verPill = document.getElementById("version-pill");
  if (scan.version) verPill.textContent = `v${scan.version}`;

  const pill = document.getElementById("mode-pill");
  if (scan.demo_mode) {
    pill.textContent = state.lang === "zh" ? "演示沙盒" : "DEMO SANDBOX";
    pill.className = "pill pill-demo";
  } else {
    pill.textContent = state.lang === "zh" ? "本机环境" : "LOCAL MACHINE";
    pill.className = "pill pill-local";
  }
}

function describeRecommendation(rec) {
  const zh = state.lang === "zh";
  if (rec.kind === "sync_rule") {
    return {
      tag: zh ? "规则缺失" : "MISSING RULES",
      warn: false,
      title: zh
        ? `${rec.target_name} 还没有全局规则，而 ${rec.source_name} 已有 ${rec.label}`
        : `${rec.target_name} has no global rules yet (${rec.source_name} has ${rec.label})`,
      sub: zh
        ? `建议从 ${rec.source_name} 复制一份过去，保持偏好一致`
        : `Copy ${rec.label} from ${rec.source_name} so both assistants share your standards`,
      btn: zh ? "预览并同步规则" : "Preview & Sync",
    };
  }
  if (rec.kind === "sync_skill") {
    return {
      tag: zh ? "技能未同步" : "SKILL GAP",
      warn: false,
      title: zh
        ? `${rec.source_name} 的技能「${rec.skill}」尚未同步到 ${rec.target_name}`
        : `Skill "${rec.skill}" on ${rec.source_name} is missing on ${rec.target_name}`,
      sub: zh
        ? `把 SKILL.md 抄过去即可直接在 ${rec.target_name} 里调用`
        : `Copy SKILL.md to ${rec.target_name} with automatic rollback backup`,
      btn: zh ? "预览并同步技能" : "Preview & Sync",
    };
  }
  const targetNames = (rec.targets || []).map((x) => x.name).join(zh ? "、" : ", ");
  const isDrift = rec.reason === "drift";
  return {
    tag: isDrift ? (zh ? "参数冲突" : "MCP DRIFT") : (zh ? "插件缺失" : "MCP MISSING"),
    warn: isDrift,
    title: zh
      ? (isDrift
          ? `插件「${rec.server}」在 ${targetNames} 上的参数与 ${rec.source_name} 不一致`
          : `${targetNames} 缺少插件「${rec.server}」（${rec.source_name} 已配置）`)
      : (isDrift
          ? `MCP "${rec.server}" differs on ${targetNames} vs ${rec.source_name}`
          : `MCP "${rec.server}" is missing on ${targetNames} (configured on ${rec.source_name})`),
    sub: zh
      ? `推荐以 ${rec.source_name} 为准进行对齐`
      : `Align configuration using ${rec.source_name} as reference`,
    btn: zh ? "预览并对齐" : "Preview & Align",
  };
}

function renderRecommendations() {
  const list = document.getElementById("recommendations-list");
  const toggleBtn = document.getElementById("btn-rec-toggle");
  if (!state.scan) return;
  const recs = state.scan.recommendations || [];
  if (!recs.length) {
    toggleBtn.classList.add("hidden");
    list.innerHTML = `<div class="rec-card rec-ok">
      <div class="rec-body">
        <div class="rec-title">${escapeHtml(t("rec_all_good"))}</div>
      </div>
    </div>`;
    return;
  }

  const limit = 3;
  const visible = state.showAllRecs ? recs : recs.slice(0, limit);
  if (recs.length > limit) {
    toggleBtn.classList.remove("hidden");
    toggleBtn.textContent = state.showAllRecs
      ? (state.lang === "zh" ? "收起建议" : "Show Top 3")
      : (state.lang === "zh" ? `展开全部 ${recs.length} 条建议` : `Show All (${recs.length})`);
  } else {
    toggleBtn.classList.add("hidden");
  }

  list.innerHTML = visible
    .map((rec, idx) => {
      const info = describeRecommendation(rec);
      return `<article class="rec-card">
        <div class="rec-body">
          <div class="rec-title">
            <span class="rec-tag ${info.warn ? "warn" : ""}">${escapeHtml(info.tag)}</span>
            ${escapeHtml(info.title)}
          </div>
          <div class="rec-sub">${escapeHtml(info.sub)}</div>
        </div>
        <button class="btn btn-sm btn-accent" data-rec-idx="${idx}">${escapeHtml(info.btn)}</button>
      </article>`;
    })
    .join("");
}

async function handleRecommendationClick(idx) {
  const rec = (state.scan?.recommendations || [])[idx];
  if (!rec) return;

  const box = document.getElementById("rec-preview-box");
  const meta = document.getElementById("rec-preview-meta");
  const diffEl = document.getElementById("rec-preview-diff");

  if (rec.kind === "sync_rule") {
    const res = await apiPost("/api/rules/sync", {
      source: rec.source,
      target: rec.target,
      dry_run: true,
    });
    state.pendingRec = rec;
    meta.textContent = `${rec.source_name} → ${rec.target_name} (${res.preview.path})`;
    diffEl.innerHTML = renderDiffHtml(res.preview.diff_text);
    box.classList.remove("hidden");
    return;
  }

  if (rec.kind === "sync_skill") {
    const res = await apiPost("/api/skills/sync", {
      source: rec.source,
      target: rec.target,
      name: rec.skill,
      dry_run: true,
    });
    state.pendingRec = rec;
    meta.textContent = `Skill '${rec.skill}': ${rec.source_name} → ${rec.target_name} (${res.preview.target_path})`;
    diffEl.innerHTML = renderDiffHtml(res.preview.diff_text);
    box.classList.remove("hidden");
    return;
  }

  if (rec.kind === "sync_mcp") {
    const targets = rec.targets || [];
    if (targets.length === 1) {
      const plan = await apiPost("/api/sync/preview", {
        source: rec.source,
        target: targets[0].id,
        servers: [rec.server],
      });
      state.pendingRec = { ...rec, singleTarget: targets[0].id };
      meta.textContent = `MCP '${rec.server}': ${rec.source_name} → ${targets[0].name} (${plan.target_path})`;
      diffEl.innerHTML = renderDiffHtml(plan.preview_diff);
      box.classList.remove("hidden");
    } else {
      jumpToSync(rec.source, targets[0]?.id || "", rec.server);
    }
  }
}

async function applyPendingRecommendation() {
  const rec = state.pendingRec;
  if (!rec) return;

  if (rec.kind === "sync_rule") {
    const res = await apiPost("/api/rules/sync", {
      source: rec.source,
      target: rec.target,
      dry_run: false,
    });
    state.scan = res.scan;
    showToast(`Synced rules → ${rec.target_name} (${res.snapshot.snapshot_id})`);
  } else if (rec.kind === "sync_skill") {
    const res = await apiPost("/api/skills/sync", {
      source: rec.source,
      target: rec.target,
      name: rec.skill,
      dry_run: false,
    });
    state.scan = res.scan;
    showToast(`Synced skill '${rec.skill}' → ${rec.target_name} (${res.snapshot.snapshot_id})`);
  } else if (rec.kind === "sync_mcp" && rec.singleTarget) {
    const res = await apiPost("/api/sync/apply", {
      source: rec.source,
      target: rec.singleTarget,
      servers: [rec.server],
    });
    state.scan = res.scan;
    showToast(`Aligned '${rec.server}' (${res.snapshot.snapshot_id})`);
  }

  state.pendingRec = null;
  document.getElementById("rec-preview-box").classList.add("hidden");
  renderAll();
  await Promise.all([loadSnapshots(), runRulesDiff()]);
}

function renderHealthPill(agentId, serverName) {
  const healthMap = state.healthByAgent[agentId];
  if (!healthMap || !healthMap[serverName]) return "";
  const res = healthMap[serverName];
  if (res.ok) {
    const ms = res.latency_ms != null ? `${Math.round(res.latency_ms)}ms` : "OK";
    const toolsText = state.lang === "zh" ? `${res.tool_count} 个工具` : `${res.tool_count} tools`;
    return `<span class="status-badge st-synced">${escapeHtml(ms)} · ${escapeHtml(toolsText)}</span>`;
  }
  return `<span class="status-badge st-error">${escapeHtml(res.status.toUpperCase())}</span>`;
}

function renderHealthDetails(agentId, serverName) {
  const res = state.healthByAgent[agentId]?.[serverName];
  if (!res) return "";
  if (!res.ok && res.error) {
    return `<div class="health-err" translate="no">${escapeHtml(res.error)}</div>`;
  }
  if (res.ok && Array.isArray(res.tools) && res.tools.length) {
    const summaryLabel =
      state.lang === "zh" ? `查看 ${res.tools.length} 个可用工具` : `tools (${res.tools.length})`;
    const items = res.tools
      .map((tool) => `<div><strong>${escapeHtml(tool.name)}</strong> — ${escapeHtml(tool.description || "")}</div>`)
      .join("");
    return `<details class="env-details">
      <summary>${escapeHtml(summaryLabel)}</summary>
      <div class="env-list" translate="no">${items}</div>
    </details>`;
  }
  return "";
}

function renderServerCardItem(agentId, srv) {
  const argsText = (srv.args || []).join(" ");
  const cmdLine = srv.url || `${srv.command} ${argsText}`.trim();
  const envEntries = Object.entries(srv.env || {});
  const envHtml = envEntries.length
    ? `<details class="env-details">
        <summary>env (${envEntries.length})</summary>
        <div class="env-list" translate="no">${envEntries
          .map(([k, v]) => `<div><strong>${escapeHtml(k)}</strong>=${escapeHtml(v)}</div>`)
          .join("")}</div>
      </details>`
    : "";

  return `<div class="mcp-item" translate="no">
    <div class="mcp-item-head">
      <div class="mcp-item-title">
        <strong>${escapeHtml(srv.name)}</strong>
        <span class="chip">${escapeHtml(srv.transport)}</span>
        ${renderHealthPill(agentId, srv.name)}
      </div>
      <div class="mcp-item-actions">
        <button class="btn btn-xs btn-ghost" data-action="probe-one" data-agent="${escapeHtml(agentId)}" data-server="${escapeHtml(srv.name)}">${escapeHtml(t("probe_one_btn"))}</button>
        <button class="btn btn-xs btn-ghost" data-action="edit-mcp" data-agent="${escapeHtml(agentId)}" data-server="${escapeHtml(srv.name)}">${escapeHtml(t("edit_srv_btn"))}</button>
        <button class="btn btn-xs btn-danger" data-action="del-mcp" data-agent="${escapeHtml(agentId)}" data-server="${escapeHtml(srv.name)}">${escapeHtml(t("del_srv_btn"))}</button>
      </div>
    </div>
    <div class="mcp-cmd">${escapeHtml(cmdLine)}</div>
    ${renderHealthDetails(agentId, srv.name)}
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
      const stCls = agent.status === "ready" ? "st-synced" : "st-error";
      const hasRules = agent.rule_files.some((r) => r.exists);
      const isProbing = Boolean(state.probingAgent[agent.id]);
      const serversHtml = agent.mcp_servers.length
        ? agent.mcp_servers.map((srv) => renderServerCardItem(agent.id, srv)).join("")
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
          <span class="chip ${hasRules ? "chip-ok" : "chip-warn"}">${escapeHtml(hasRules ? t("rules_ok") : t("rules_missing"))}</span>
          <span class="chip">${agent.skills.length} Skills</span>
        </div>
        <div class="mcp-list">${serversHtml}</div>
        <div class="agent-actions">
          <button class="btn btn-sm btn-accent" data-action="probe-all" data-agent="${escapeHtml(agent.id)}" ${agent.mcp_servers.length === 0 || isProbing ? "disabled" : ""}>${escapeHtml(isProbing ? t("probing_btn") : t("probe_all_btn"))}</button>
          <button class="btn btn-sm btn-primary" data-action="jump-presets" data-agent="${escapeHtml(agent.id)}">${escapeHtml(t("add_mcp_card"))}</button>
          <button class="btn btn-sm btn-ghost" data-action="jump-rules" data-agent="${escapeHtml(agent.id)}">${escapeHtml(t("rules_skills_btn"))}</button>
          <button class="btn btn-sm btn-ghost" data-action="jump-raw" data-agent="${escapeHtml(agent.id)}">${escapeHtml(t("raw_cfg_btn"))}</button>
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

async function probeAgentMcp(agentId, serverName = null) {
  state.probingAgent[agentId] = true;
  renderAgents();
  try {
    const payload = serverName ? { agent: agentId, name: serverName } : { agent: agentId };
    const res = await apiPost("/api/mcp/health", payload);
    if (!state.healthByAgent[agentId]) state.healthByAgent[agentId] = {};
    for (const item of res.results || []) {
      state.healthByAgent[agentId][item.server_name] = item;
    }
    const okCount = (res.results || []).filter((r) => r.ok).length;
    showToast(`${agentId}: ${okCount}/${(res.results || []).length} MCP healthy`);
  } finally {
    state.probingAgent[agentId] = false;
    renderAgents();
  }
}

function statusLabel(st) {
  if (st === "synced") return t("status_synced");
  if (st === "drift") return t("status_drift");
  return t("status_missing");
}

function renderMatrix() {
  if (!state.scan) return;
  const query = document.getElementById("matrix-search").value.trim().toLowerCase();
  const activeAgents = state.scan.agents.filter((a) => a.installed);
  const thead = document.querySelector("#matrix-table thead");
  const tbody = document.querySelector("#matrix-table tbody");

  const colTitle = state.lang === "zh" ? "MCP 插件与启动命令" : "MCP Plugin & Command";
  const actTitle = state.lang === "zh" ? "操作" : "Action";

  thead.innerHTML =
    `<tr><th>${escapeHtml(colTitle)}</th>` +
    activeAgents.map((a) => `<th translate="no">${escapeHtml(a.display_name)}</th>`).join("") +
    `<th>${escapeHtml(actTitle)}</th></tr>`;

  const rows = state.scan.matrix.filter((row) => row.server_name.toLowerCase().includes(query));
  if (!rows.length) {
    tbody.innerHTML = `<tr><td colspan="${activeAgents.length + 2}" class="muted">${escapeHtml(t("no_mcps"))}</td></tr>`;
    return;
  }

  tbody.innerHTML = rows
    .map((row) => {
      const syncedOwner = activeAgents.find((a) => row.statuses[a.id] === "synced")?.id || "";
      const firstNeed =
        activeAgents.find((a) => row.statuses[a.id] === "drift" || row.statuses[a.id] === "missing")?.id || "";

      const cells = activeAgents
        .map((agent) => {
          const st = row.statuses[agent.id] || "missing";
          const cls = st === "synced" ? "st-synced" : st === "drift" ? "st-drift" : "st-missing";
          return `<td><span class="status-badge ${cls}">${escapeHtml(statusLabel(st))}</span></td>`;
        })
        .join("");

      const actionBtn =
        syncedOwner && firstNeed
          ? `<button class="btn btn-sm btn-ghost" data-action="matrix-align" data-src="${escapeHtml(syncedOwner)}" data-dst="${escapeHtml(firstNeed)}" data-server="${escapeHtml(row.server_name)}">${escapeHtml(t("align_btn"))}</button>`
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
          <button class="btn btn-sm btn-ghost" data-action="preset-preview" data-preset="${escapeHtml(preset.name)}">${escapeHtml(t("preview_btn"))}</button>
          <button class="btn btn-sm btn-primary" data-action="preset-apply" data-preset="${escapeHtml(preset.name)}">${escapeHtml(t("install_btn"))}</button>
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

async function previewPreset(presetName) {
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
}

async function applyPreset(presetName) {
  const target = document.getElementById("preset-target").value;
  const res = await apiPost("/api/presets/apply", {
    target,
    preset: presetName,
    env: collectPresetEnv(presetName),
  });
  state.scan = res.scan;
  renderAll();
  await loadSnapshots();
  showToast(`Installed '${presetName}' into ${target} (${res.snapshot.snapshot_id})`);
}

function parseMcpFormPayload() {
  const name = document.getElementById("mcp-name-input").value.trim();
  const command = document.getElementById("mcp-cmd-input").value.trim();
  const url = document.getElementById("mcp-url-input").value.trim();
  const rawArgs = document.getElementById("mcp-args-input").value.trim();
  const rawEnv = document.getElementById("mcp-env-input").value;

  let args = [];
  if (rawArgs) {
    args = rawArgs.startsWith("[") ? JSON.parse(rawArgs) : rawArgs.split(/\s+/).filter(Boolean);
  }
  const env = {};
  for (const line of rawEnv.split("\n")) {
    const clean = line.trim();
    if (!clean || !clean.includes("=")) continue;
    const idx = clean.indexOf("=");
    const k = clean.slice(0, idx).trim();
    const v = clean.slice(idx + 1).trim();
    if (k) env[k] = v;
  }
  return { name, command, args, env, url: url || null };
}

async function submitMcpForm(dryRun) {
  const agent = document.getElementById("mcp-form-agent").value;
  const server = parseMcpFormPayload();
  const res = await apiPost("/api/mcp/upsert", { agent, server, dry_run: dryRun });
  document.getElementById("mcp-form-diff-wrap").classList.remove("hidden");
  document.getElementById("mcp-form-diff-meta").textContent =
    `MCP ${dryRun ? "Dry Run" : "Saved"}: ${server.name} → ${agent}`;
  document.getElementById("mcp-form-diff-output").innerHTML = renderDiffHtml(res.plan.preview_diff);
  if (!dryRun && res.scan) {
    state.scan = res.scan;
    renderAll();
    await Promise.all([loadSnapshots(), loadAgentConfigIntoEditor(document.getElementById("editor-agent-select").value)]);
    showToast(`Saved MCP '${server.name}' (${res.snapshot.snapshot_id})`);
  }
}

function editMcpInForm(agentId, serverName) {
  activateTab("mcps");
  activateSubtab("custom");
  document.getElementById("mcp-form-agent").value = agentId;
  const agent = state.scan.agents.find((a) => a.id === agentId);
  const srv = agent?.mcp_servers.find((s) => s.name === serverName);
  if (srv) {
    document.getElementById("mcp-name-input").value = srv.name;
    document.getElementById("mcp-cmd-input").value = srv.command || "";
    document.getElementById("mcp-args-input").value = (srv.args || []).join(" ");
    document.getElementById("mcp-url-input").value = srv.url || "";
    document.getElementById("mcp-env-input").value = Object.entries(srv.env || {})
      .map(([k, v]) => `${k}=${v}`)
      .join("\n");
  }
}

async function deleteMcpFromCard(agentId, serverName) {
  const res = await apiPost("/api/mcp/delete", { agent: agentId, name: serverName, dry_run: false });
  state.scan = res.scan;
  renderAll();
  await Promise.all([loadSnapshots(), loadAgentConfigIntoEditor(document.getElementById("editor-agent-select").value)]);
  showToast(`Deleted '${serverName}' from ${agentId} (${res.snapshot.snapshot_id})`);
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
  showToast(`Applied sync (${res.snapshot.snapshot_id})`);
}

function jumpToSync(srcId, dstId, serverName) {
  activateTab("mcps");
  activateSubtab("sync");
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
}

/* Rules & Skills */
async function loadRuleForEdit(agentId) {
  if (!agentId) return;
  const data = await apiGet(`/api/rules?agent=${encodeURIComponent(agentId)}`);
  document.getElementById("rule-edit-path").textContent =
    `${data.path}${data.exists ? "" : " (new file will be created on save)"}`;
  document.getElementById("rule-editor-textarea").value = data.content || "";
  document.getElementById("rule-preview-wrap").classList.add("hidden");
}

async function previewEditedRules() {
  const agent = document.getElementById("rule-edit-agent").value;
  const content = document.getElementById("rule-editor-textarea").value;
  const res = await apiPost("/api/rules/preview", { agent, content });
  document.getElementById("rule-preview-wrap").classList.remove("hidden");
  document.getElementById("rule-preview-diff").innerHTML = renderDiffHtml(res.diff_text);
}

async function saveEditedRules() {
  const agent = document.getElementById("rule-edit-agent").value;
  const content = document.getElementById("rule-editor-textarea").value;
  const res = await apiPost("/api/rules/save", { agent, content });
  state.scan = res.scan;
  renderAll();
  await Promise.all([runRulesDiff(), loadSnapshots()]);
  showToast(`Saved rules for ${agent} (${res.snapshot.snapshot_id})`);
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

async function syncLeftToRightRules() {
  const source = document.getElementById("diff-left").value;
  const target = document.getElementById("diff-right").value;
  const res = await apiPost("/api/rules/sync", { source, target, dry_run: false });
  state.scan = res.scan;
  renderAll();
  await Promise.all([
    runRulesDiff(),
    loadSnapshots(),
    loadRuleForEdit(document.getElementById("rule-edit-agent").value),
  ]);
  showToast(`Synced rules ${source} → ${target} (${res.snapshot.snapshot_id})`);
}

function collectSkillsIndex() {
  if (!state.scan) return [];
  const filterAgent = document.getElementById("skills-filter-agent").value;
  const map = new Map();
  for (const agent of state.scan.agents) {
    if (!agent.installed) continue;
    if (filterAgent && filterAgent !== "all" && agent.id !== filterAgent) continue;
    for (const sk of agent.skills || []) {
      if (!map.has(sk.name)) {
        map.set(sk.name, {
          name: sk.name,
          description: sk.description || "",
          owners: [],
        });
      }
      map.get(sk.name).owners.push({ id: agent.id, display_name: agent.display_name });
    }
  }
  return Array.from(map.values()).sort((a, b) => a.name.localeCompare(b.name));
}

function renderSkillsList() {
  const listEl = document.getElementById("skills-list");
  const skills = collectSkillsIndex();
  if (!skills.length) {
    listEl.innerHTML = `<div class="muted">${escapeHtml(t("no_skills"))}</div>`;
    return;
  }

  listEl.innerHTML = skills
    .map((sk) => {
      const isSelected = state.selectedSkill && state.selectedSkill.name === sk.name;
      const primaryOwner = sk.owners[0].id;
      const ownerChips = sk.owners
        .map((o) => `<span class="chip" translate="no">${escapeHtml(o.display_name)}</span>`)
        .join("");
      return `<button class="skill-item ${isSelected ? "active" : ""}" data-action="select-skill" data-agent="${escapeHtml(primaryOwner)}" data-skill="${escapeHtml(sk.name)}">
        <div class="skill-item-top">
          <strong class="srv-name" translate="no">${escapeHtml(sk.name)}</strong>
          <span class="chip">${sk.owners.length}</span>
        </div>
        <div class="skill-desc">${escapeHtml(sk.description || "SKILL.md")}</div>
        <div class="skill-owners">${ownerChips}</div>
      </button>`;
    })
    .join("");
}

async function openSkillDetail(agentId, skillName) {
  const data = await apiGet(
    `/api/skills?agent=${encodeURIComponent(agentId)}&name=${encodeURIComponent(skillName)}`
  );
  state.selectedSkill = { agentId, name: skillName };
  renderSkillsList();

  document.getElementById("skill-detail-empty").classList.add("hidden");
  document.getElementById("skill-detail-body").classList.remove("hidden");
  document.getElementById("skill-detail-title").textContent = data.name;
  document.getElementById("skill-detail-meta").textContent = `${data.display_name} · ${data.path}`;
  document.getElementById("skill-files-row").innerHTML = (data.files || [])
    .map((f) => `<span class="chip">${escapeHtml(f)}</span>`)
    .join("");
  document.getElementById("skill-content-box").textContent = data.content || "";
  document.getElementById("skill-diff-wrap").classList.add("hidden");

  const targetSel = document.getElementById("skill-sync-target");
  const firstOther = Array.from(targetSel.options).find((opt) => opt.value !== agentId);
  if (firstOther) targetSel.value = firstOther.value;
}

async function runSkillSync(dryRun) {
  if (!state.selectedSkill) return;
  const target = document.getElementById("skill-sync-target").value;
  const res = await apiPost("/api/skills/sync", {
    source: state.selectedSkill.agentId,
    target,
    name: state.selectedSkill.name,
    dry_run: dryRun,
  });
  document.getElementById("skill-diff-wrap").classList.remove("hidden");
  document.getElementById("skill-diff-meta").textContent =
    `${dryRun ? "Dry Run" : "Synced"}: ${res.preview.skill} → ${res.preview.target_path}`;
  document.getElementById("skill-diff-output").innerHTML = renderDiffHtml(res.preview.diff_text);
  if (!dryRun && res.scan) {
    state.scan = res.scan;
    renderAll();
    await loadSnapshots();
    showToast(`Synced skill '${res.preview.skill}' (${res.snapshot.snapshot_id})`);
  }
}

/* Raw Config, Snapshots & Export */
async function loadAgentConfigIntoEditor(agentId) {
  if (!agentId) return;
  const data = await apiGet(`/api/config?agent=${encodeURIComponent(agentId)}`);
  document.getElementById("editor-format-badge").textContent = data.config_format.toUpperCase();
  document.getElementById("editor-path").textContent =
    `${data.config_path}${data.exists ? "" : " (new file will be created on save)"}`;
  document.getElementById("raw-config-textarea").value = data.content || "";
  document.getElementById("cfg-error-banner").classList.add("hidden");
  document.getElementById("editor-diff-wrap").classList.add("hidden");
}

async function previewRawConfig() {
  const agent = document.getElementById("editor-agent-select").value;
  const content = document.getElementById("raw-config-textarea").value;
  const banner = document.getElementById("cfg-error-banner");
  try {
    const res = await apiPost("/api/config/preview", { agent, content });
    banner.classList.add("hidden");
    document.getElementById("editor-diff-wrap").classList.remove("hidden");
    document.getElementById("editor-diff-meta").textContent =
      `Syntax Valid (${res.config_format.toUpperCase()}) · +${res.added} added · -${res.removed} removed`;
    document.getElementById("editor-diff-output").innerHTML = renderDiffHtml(res.diff_text);
  } catch (err) {
    banner.textContent = err.message;
    banner.classList.remove("hidden");
  }
}

async function saveRawConfig() {
  const agent = document.getElementById("editor-agent-select").value;
  const content = document.getElementById("raw-config-textarea").value;
  const banner = document.getElementById("cfg-error-banner");
  try {
    const res = await apiPost("/api/config/save", { agent, content });
    banner.classList.add("hidden");
    state.scan = res.scan;
    renderAll();
    await loadSnapshots();
    showToast(`Saved config for ${agent} (${res.snapshot.snapshot_id})`);
  } catch (err) {
    banner.textContent = err.message;
    banner.classList.remove("hidden");
  }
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
        <button class="btn btn-ghost" data-action="rollback" data-snap="${escapeHtml(snap.snapshot_id)}">${escapeHtml(t("rollback_btn"))}</button>
      </div>`
    )
    .join("");
}

async function rollbackSnapshot(snapshotId) {
  const res = await apiPost("/api/snapshots/rollback", { snapshot_id: snapshotId });
  state.scan = res.scan;
  renderAll();
  await Promise.all([
    loadSnapshots(),
    loadAgentConfigIntoEditor(document.getElementById("editor-agent-select").value),
    loadRuleForEdit(document.getElementById("rule-edit-agent").value),
  ]);
  showToast(`Rolled back snapshot ${snapshotId}`);
}

async function loadExport(fmt) {
  const data = await apiGet(`/api/export?format=${encodeURIComponent(fmt)}`);
  document.getElementById("export-output").textContent = data.content;
}

function populateSelectors() {
  if (!state.scan) return;
  const installed = state.scan.agents.filter((a) => a.installed);
  const allOptions = state.scan.agents
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}${a.installed ? "" : " (new)"}</option>`)
    .join("");
  const installedOptions = installed
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}</option>`)
    .join("");
  const skillCapable = state.scan.agents
    .filter((a) => ["claude-code", "codex", "antigravity"].includes(a.id))
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}</option>`)
    .join("");

  const ids = [
    ["diff-left", installedOptions || allOptions],
    ["diff-right", installedOptions || allOptions],
    ["rule-edit-agent", allOptions],
    ["editor-agent-select", allOptions],
    ["sync-source", installedOptions || allOptions],
    ["sync-target", allOptions],
    ["preset-target", allOptions],
    ["mcp-form-agent", allOptions],
    ["skill-sync-target", skillCapable],
    ["skills-filter-agent", `<option value="all">${escapeHtml(t("all_agents_opt"))}</option>` + installedOptions],
  ];

  const prev = {};
  for (const [id] of ids) prev[id] = document.getElementById(id).value;
  for (const [id, html] of ids) document.getElementById(id).innerHTML = html;

  const defaultAgent = installed[0] ? installed[0].id : "codex";
  for (const [id] of ids) {
    const el = document.getElementById(id);
    if (prev[id] && Array.from(el.options).some((o) => o.value === prev[id])) {
      el.value = prev[id];
    } else if (id === "skills-filter-agent") {
      el.value = "all";
    } else if (id === "diff-right" && installed.length >= 2) {
      el.value = installed[1].id;
    } else if (id === "sync-target" && installed.length >= 2) {
      el.value = installed[1].id;
    } else if (id !== "skill-sync-target") {
      el.value = defaultAgent;
    }
  }
  renderSyncServerChecks();
}

function activateTab(tabName) {
  document.querySelectorAll(".tab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.tab === tabName);
  });
  document.querySelectorAll(".panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `tab-${tabName}`);
  });
}

function activateSubtab(subName) {
  state.activeMcpSubtab = subName;
  document.querySelectorAll(".subtab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.subtab === subName);
  });
  document.querySelectorAll(".subpanel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `subpanel-${subName}`);
  });
}

function renderAll() {
  populateSelectors();
  applyLanguage();
  renderKPIs(state.scan);
  renderRecommendations();
  renderAgents();
  renderMatrix();
  renderPresets();
  renderSkillsList();
}

async function refreshAll() {
  const [scanData, presetsData] = await Promise.all([apiGet("/api/scan"), apiGet("/api/presets")]);
  state.scan = scanData;
  state.presets = presetsData.presets || [];
  renderAll();
  const edAgent = document.getElementById("editor-agent-select").value;
  const ruleAgent = document.getElementById("rule-edit-agent").value;
  await Promise.all([
    runRulesDiff(),
    loadSnapshots(),
    loadExport("markdown"),
    loadAgentConfigIntoEditor(edAgent),
    loadRuleForEdit(ruleAgent),
  ]);
}

/* Event wiring */
document.querySelectorAll(".tab").forEach((btn) => {
  btn.addEventListener("click", () => activateTab(btn.dataset.tab));
});
document.querySelectorAll(".subtab").forEach((btn) => {
  btn.addEventListener("click", () => activateSubtab(btn.dataset.subtab));
});

document.getElementById("btn-lang").addEventListener("click", () => {
  state.lang = state.lang === "en" ? "zh" : "en";
  localStorage.setItem("agentsync_lang", state.lang);
  renderAll();
});
document.getElementById("btn-refresh").addEventListener("click", () =>
  refreshAll().then(() => showToast(state.lang === "zh" ? "已刷新本机扫描" : "Scan refreshed"))
);

document.getElementById("btn-rec-toggle").addEventListener("click", () => {
  state.showAllRecs = !state.showAllRecs;
  renderRecommendations();
});
document.getElementById("recommendations-list").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-rec-idx]");
  if (btn) handleRecommendationClick(Number(btn.dataset.recIdx)).catch((err) => showToast(err.message));
});
document.getElementById("btn-rec-apply").addEventListener("click", () =>
  applyPendingRecommendation().catch((err) => showToast(err.message))
);
document.getElementById("btn-rec-close").addEventListener("click", () => {
  state.pendingRec = null;
  document.getElementById("rec-preview-box").classList.add("hidden");
});

document.getElementById("agents-grid").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-action]");
  if (!btn) return;
  const action = btn.dataset.action;
  const agent = btn.dataset.agent;
  const server = btn.dataset.server;
  if (action === "probe-all") probeAgentMcp(agent).catch((err) => showToast(err.message));
  else if (action === "probe-one") probeAgentMcp(agent, server).catch((err) => showToast(err.message));
  else if (action === "edit-mcp") editMcpInForm(agent, server);
  else if (action === "del-mcp") deleteMcpFromCard(agent, server).catch((err) => showToast(err.message));
  else if (action === "jump-presets") {
    activateTab("mcps");
    activateSubtab("presets");
    document.getElementById("preset-target").value = agent;
  } else if (action === "jump-rules") {
    activateTab("rules-skills");
    document.getElementById("diff-left").value = agent;
    document.getElementById("rule-edit-agent").value = agent;
    document.getElementById("skills-filter-agent").value = agent;
    renderSkillsList();
    Promise.all([runRulesDiff(), loadRuleForEdit(agent)]).catch((err) => showToast(err.message));
  } else if (action === "jump-raw") {
    activateTab("advanced");
    document.getElementById("editor-agent-select").value = agent;
    loadAgentConfigIntoEditor(agent).catch((err) => showToast(err.message));
  }
});

document.getElementById("matrix-search").addEventListener("input", renderMatrix);
document.getElementById("matrix-table").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-action='matrix-align']");
  if (btn) jumpToSync(btn.dataset.src, btn.dataset.dst, btn.dataset.server);
});

document.getElementById("presets-grid").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-action]");
  if (!btn) return;
  if (btn.dataset.action === "preset-preview") previewPreset(btn.dataset.preset).catch((err) => showToast(err.message));
  else if (btn.dataset.action === "preset-apply") applyPreset(btn.dataset.preset).catch((err) => showToast(err.message));
});

document.getElementById("btn-mcp-preview").addEventListener("click", () =>
  submitMcpForm(true).catch((e) => showToast(e.message))
);
document.getElementById("btn-mcp-save").addEventListener("click", () =>
  submitMcpForm(false).catch((e) => showToast(e.message))
);

document.getElementById("sync-source").addEventListener("change", renderSyncServerChecks);
document.getElementById("btn-preview-sync").addEventListener("click", () =>
  previewSync().catch((e) => showToast(e.message))
);
document.getElementById("btn-apply-sync").addEventListener("click", () =>
  applySync().catch((e) => showToast(e.message))
);

document.getElementById("rule-edit-agent").addEventListener("change", (e) => loadRuleForEdit(e.target.value));
document.getElementById("btn-rule-preview").addEventListener("click", () =>
  previewEditedRules().catch((e) => showToast(e.message))
);
document.getElementById("btn-rule-save").addEventListener("click", () =>
  saveEditedRules().catch((e) => showToast(e.message))
);
document.getElementById("btn-run-diff").addEventListener("click", () => runRulesDiff());
document.getElementById("btn-sync-rules").addEventListener("click", () =>
  syncLeftToRightRules().catch((e) => showToast(e.message))
);

document.getElementById("skills-filter-agent").addEventListener("change", renderSkillsList);
document.getElementById("skills-list").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-action='select-skill']");
  if (btn) openSkillDetail(btn.dataset.agent, btn.dataset.skill).catch((err) => showToast(err.message));
});
document.getElementById("btn-skill-preview").addEventListener("click", () =>
  runSkillSync(true).catch((err) => showToast(err.message))
);
document.getElementById("btn-skill-sync").addEventListener("click", () =>
  runSkillSync(false).catch((err) => showToast(err.message))
);

document.getElementById("editor-agent-select").addEventListener("change", (e) =>
  loadAgentConfigIntoEditor(e.target.value)
);
document.getElementById("btn-editor-reload").addEventListener("click", () =>
  loadAgentConfigIntoEditor(document.getElementById("editor-agent-select").value)
);
document.getElementById("btn-cfg-preview").addEventListener("click", () => previewRawConfig());
document.getElementById("btn-cfg-save").addEventListener("click", () => saveRawConfig());

document.getElementById("snapshots-list").addEventListener("click", (e) => {
  const btn = e.target.closest("[data-action='rollback']");
  if (btn) rollbackSnapshot(btn.dataset.snap).catch((err) => showToast(err.message));
});
document.getElementById("btn-view-json").addEventListener("click", () => loadExport("json"));
document.getElementById("btn-view-md").addEventListener("click", () => loadExport("markdown"));
document.getElementById("btn-copy-export").addEventListener("click", async () => {
  const text = document.getElementById("export-output").textContent || "";
  if (navigator.clipboard && text) {
    await navigator.clipboard.writeText(text);
    showToast(state.lang === "zh" ? "已复制到剪贴板" : "Copied sanitized bundle");
  }
});

refreshAll().catch((err) => showToast(err.message));
