const state = {
  scan: null,
  snapshots: [],
};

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
  setTimeout(() => el.classList.add("hidden"), 3200);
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
    activeAgents.map((a) => `<th>${escapeHtml(a.display_name)}</th>`).join("") +
    "</tr>";

  const rows = state.scan.matrix.filter((row) =>
    row.server_name.toLowerCase().includes(query)
  );

  tbody.innerHTML = rows
    .map((row) => {
      const cells = activeAgents
        .map((agent) => {
          const st = row.statuses[agent.id] || "missing";
          const cls = st === "synced" ? "st-synced" : st === "drift" ? "st-drift" : "st-missing";
          return `<td><span class="status-badge ${cls}">${st.toUpperCase()}</span></td>`;
        })
        .join("");
      return `<tr>
        <td>
          <div class="srv-name">${escapeHtml(row.server_name)}</div>
          <div class="srv-sig">${escapeHtml(row.canonical_signature)}</div>
        </td>
        ${cells}
      </tr>`;
    })
    .join("");
}

function renderAgents() {
  if (!state.scan) return;
  const grid = document.getElementById("agents-grid");
  grid.innerHTML = state.scan.agents
    .map((agent) => {
      const stCls = agent.status === "ready" ? "st-synced" : agent.status === "error" ? "st-drift" : "st-missing";
      const rulesCount = agent.rule_files.filter((r) => r.exists).length;
      const serversHtml = agent.mcp_servers.length
        ? agent.mcp_servers
            .map((srv) => {
              const envKeys = Object.entries(srv.env || {})
                .map(([k, v]) => `${k}=${v}`)
                .join(", ");
              return `<div class="mcp-item">
                <strong>${escapeHtml(srv.name)}</strong> · ${escapeHtml(srv.command || srv.url || srv.transport)}
                ${envKeys ? `<div class="srv-sig">env: ${escapeHtml(envKeys)}</div>` : ""}
              </div>`;
            })
            .join("")
        : '<div class="muted">No MCP servers configured.</div>';

      return `<article class="agent-card">
        <div class="agent-head">
          <div class="agent-name">${escapeHtml(agent.display_name)}</div>
          <span class="status-badge ${stCls}">${escapeHtml(agent.status.toUpperCase())}</span>
        </div>
        <div class="agent-path">${escapeHtml(agent.config_path)}</div>
        <div class="agent-stats">
          <span class="chip">${escapeHtml(agent.config_format.toUpperCase())}</span>
          <span class="chip">${agent.mcp_servers.length} MCPs</span>
          <span class="chip">${rulesCount} Rules</span>
          <span class="chip">${agent.skills.length} Skills</span>
        </div>
        <div class="mcp-list">${serversHtml}</div>
      </article>`;
    })
    .join("");
}

function populateSelectors() {
  if (!state.scan) return;
  const installed = state.scan.agents.filter((a) => a.installed);
  const options = installed
    .map((a) => `<option value="${escapeHtml(a.id)}">${escapeHtml(a.display_name)}</option>`)
    .join("");

  const diffLeft = document.getElementById("diff-left");
  const diffRight = document.getElementById("diff-right");
  const syncSrc = document.getElementById("sync-source");
  const syncDst = document.getElementById("sync-target");

  const prevSrc = syncSrc.value;
  const prevDst = syncDst.value;

  diffLeft.innerHTML = options;
  diffRight.innerHTML = options;
  syncSrc.innerHTML = options;
  syncDst.innerHTML = options;

  if (installed.length >= 2) {
    diffLeft.selectedIndex = 0;
    diffRight.selectedIndex = 1;
    syncSrc.value = prevSrc || installed[0].id;
    syncDst.value = prevDst || installed[1].id;
  }
  renderSyncServerChecks();
}

function renderSyncServerChecks() {
  if (!state.scan) return;
  const srcId = document.getElementById("sync-source").value;
  const agent = state.scan.agents.find((a) => a.id === srcId);
  const wrap = document.getElementById("sync-server-checks");
  if (!agent || !agent.mcp_servers.length) {
    wrap.innerHTML = '<span class="muted">Source agent has no MCP servers.</span>';
    return;
  }
  wrap.innerHTML = agent.mcp_servers
    .map(
      (srv) => `<label class="check-pill">
        <input type="checkbox" value="${escapeHtml(srv.name)}" checked />
        <span>${escapeHtml(srv.name)}</span>
      </label>`
    )
    .join("");
}

async function runRulesDiff() {
  const left = document.getElementById("diff-left").value;
  const right = document.getElementById("diff-right").value;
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
    list.innerHTML = '<div class="muted">No snapshots yet. Applying a sync creates one automatically.</div>';
    return;
  }
  list.innerHTML = state.snapshots
    .map(
      (snap) => `<div class="snap-card">
        <div>
          <div class="srv-name">${escapeHtml(snap.snapshot_id)}</div>
          <div class="srv-sig">${escapeHtml(snap.note || `${snap.source_agent} -> ${snap.target_agent}`)}</div>
        </div>
        <button class="btn btn-ghost" onclick="rollbackSnapshot('${escapeHtml(snap.snapshot_id)}')">Rollback</button>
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

async function loadExport(fmt) {
  const data = await apiGet(`/api/export?format=${encodeURIComponent(fmt)}`);
  document.getElementById("export-output").textContent = data.content;
}

function renderAll() {
  renderKPIs(state.scan);
  renderMatrix();
  renderAgents();
  populateSelectors();
}

async function refreshAll() {
  state.scan = await apiGet("/api/scan");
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
document.getElementById("matrix-search").addEventListener("input", renderMatrix);
document.getElementById("btn-refresh").addEventListener("click", () => refreshAll().then(() => showToast("Scan refreshed")));
document.getElementById("btn-run-diff").addEventListener("click", () => runRulesDiff());
document.getElementById("sync-source").addEventListener("change", renderSyncServerChecks);
document.getElementById("btn-preview-sync").addEventListener("click", () => previewSync().catch((e) => showToast(e.message)));
document.getElementById("btn-apply-sync").addEventListener("click", () => applySync().catch((e) => showToast(e.message)));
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
