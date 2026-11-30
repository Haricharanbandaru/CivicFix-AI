/**
 * CivicFix AI - Admin Operations Command Script
 * Handles issues fetching, filtering, live status updates, and GIS map view.
 */

document.addEventListener('DOMContentLoaded', () => {
  initAdminDashboard();
});

let currentIssues = [];
let adminMap = null;
let adminMarkersLayer = null;

function initAdminDashboard() {
  loadAdminIssues();
  setupFilterHandlers();
  setupViewModeToggle();
  setupStatusUpdateModal();
  setupResetSeedHandler();
}

// ==========================================================================
// 1. Fetch & Render Issues Table
// ==========================================================================
function loadAdminIssues() {
  const search = document.getElementById('adminSearchInput').value;
  const status = document.getElementById('filterStatus').value;
  const category = document.getElementById('filterCategory').value;
  const severity = document.getElementById('filterSeverity').value;

  const params = new URLSearchParams();
  if (search) params.append('search', search);
  if (status && status !== 'All') params.append('status', status);
  if (category && category !== 'All') params.append('category', category);
  if (severity && severity !== 'All') params.append('severity', severity);

  fetch(`/api/issues?${params.toString()}`)
    .then(res => res.json())
    .then(data => {
      currentIssues = data.issues || [];
      renderIssuesTable(currentIssues);
      if (adminMap) renderGISMarkers(currentIssues);
      updateHudTelemetry(currentIssues);
    })
    .catch(err => {
      console.error('Error fetching admin issues:', err);
      showToast('Error', 'Failed to retrieve issues list.', 'error');
    });
}

function renderIssuesTable(issues) {
  const tbody = document.getElementById('issuesTableBody');
  tbody.innerHTML = '';

  if (issues.length === 0) {
    tbody.innerHTML = `
      <tr>
        <td colspan="7" style="text-align: center; padding: 3rem; color: var(--text-muted);">
          No matching civic hazard tickets found.
        </td>
      </tr>
    `;
    return;
  }

  issues.forEach(issue => {
    const tr = document.createElement('tr');

    const imageSrc = issue.image_filename 
      ? `/static/uploads/${issue.image_filename}` 
      : `/static/uploads/pothole_indiranagar.jpg`;

    const statusPillClass = `status-${issue.status.toLowerCase().replace(' ', '-')}`;
    const severityBadgeClass = `badge-${issue.severity.toLowerCase()}`;

    tr.innerHTML = `
      <td>
        <span class="font-mono" style="font-weight: 700; color: var(--cyan-neon); font-size: 0.85rem;">
          ${issue.ticket_id}
        </span>
      </td>
      <td>
        <div style="display: flex; align-items: center; gap: 0.75rem;">
          <img src="${imageSrc}" alt="${issue.title}" style="width: 44px; height: 44px; border-radius: 6px; object-fit: cover; border: 1px solid rgba(255,255,255,0.1);">
          <div>
            <div style="font-weight: 600; color: #fff; max-width: 260px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">
              ${issue.title}
            </div>
            <div style="font-size: 0.75rem; color: var(--cyan-400);">
              ${issue.ai_department || 'BBMP Infrastructure'}
            </div>
          </div>
        </div>
      </td>
      <td>
        <span style="font-size: 0.82rem; color: var(--text-secondary);">${issue.category}</span>
      </td>
      <td>
        <span class="badge ${severityBadgeClass}">${issue.severity}</span>
      </td>
      <td>
        <div style="font-size: 0.82rem; color: var(--text-secondary); max-width: 200px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">
          ${issue.address}
        </div>
      </td>
      <td>
        <span class="status-pill ${statusPillClass}" id="status-pill-${issue.id}">
          ${issue.status}
        </span>
      </td>
      <td>
        <button type="button" class="btn btn-outline-cyan btn-sm btn-update-status" data-id="${issue.id}" style="font-size: 0.78rem;">
          Update Status
        </button>
      </td>
    `;

    tbody.appendChild(tr);
  });

  // Attach click listener to Update buttons
  document.querySelectorAll('.btn-update-status').forEach(btn => {
    btn.addEventListener('click', () => {
      const issueId = parseInt(btn.dataset.id);
      const issue = currentIssues.find(i => i.id === issueId);
      if (issue) openStatusModal(issue);
    });
  });
}

function updateHudTelemetry(issues) {
  const critical = issues.filter(i => i.severity === 'Critical').length;
  const inProgress = issues.filter(i => i.status === 'In Progress').length;
  const resolved = issues.filter(i => i.status === 'Resolved').length;
  const pending = issues.filter(i => i.status === 'Submitted' || i.status === 'Under Review').length;

  const critEl = document.getElementById('hudCriticalCount');
  const progEl = document.getElementById('hudInProgressCount');
  const resEl = document.getElementById('hudResolvedCount');
  const pendEl = document.getElementById('hudSubmittedCount');

  if (critEl) critEl.textContent = critical;
  if (progEl) progEl.textContent = inProgress;
  if (resEl) resEl.textContent = resolved;
  if (pendEl) pendEl.textContent = pending;
}

// ==========================================================================
// 2. Filters & Search Handlers
// ==========================================================================
function setupFilterHandlers() {
  const searchInput = document.getElementById('adminSearchInput');
  const btnApply = document.getElementById('btnApplyFilters');

  let debounceTimer;
  searchInput.addEventListener('input', () => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => loadAdminIssues(), 350);
  });

  btnApply.addEventListener('click', () => loadAdminIssues());

  ['filterStatus', 'filterCategory', 'filterSeverity'].forEach(id => {
    document.getElementById(id).addEventListener('change', () => loadAdminIssues());
  });
}

// ==========================================================================
// 3. View Mode Toggle (Table vs Fullscreen GIS Map)
// ==========================================================================
function setupViewModeToggle() {
  const btnTable = document.getElementById('btnTableView');
  const btnMap = document.getElementById('btnMapView');
  const tableContainer = document.getElementById('tableViewContainer');
  const mapContainer = document.getElementById('mapViewContainer');

  btnTable.addEventListener('click', () => {
    btnTable.className = 'btn btn-sm btn-primary';
    btnMap.className = 'btn btn-sm btn-secondary';
    tableContainer.style.display = 'block';
    mapContainer.style.display = 'none';
  });

  btnMap.addEventListener('click', () => {
    btnMap.className = 'btn btn-sm btn-primary';
    btnTable.className = 'btn btn-sm btn-secondary';
    tableContainer.style.display = 'none';
    mapContainer.style.display = 'block';

    initAdminGISMap();
  });
}

function initAdminGISMap() {
  if (adminMap) {
    adminMap.invalidateSize();
    renderGISMarkers(currentIssues);
    return;
  }

  adminMap = L.map('adminGISMap').setView([12.9716, 77.5946], 12);
  getFuturisticMapLayer().addTo(adminMap);
  adminMarkersLayer = L.layerGroup().addTo(adminMap);
  renderGISMarkers(currentIssues);
}

function renderGISMarkers(issues) {
  if (!adminMarkersLayer) return;
  adminMarkersLayer.clearLayers();

  issues.forEach(issue => {
    let pinColor = '#00f2fe';
    if (issue.status === 'Resolved') pinColor = '#10b981';
    else if (issue.severity === 'Critical') pinColor = '#ef4444';
    else if (issue.severity === 'High') pinColor = '#f97316';
    else if (issue.severity === 'Medium') pinColor = '#f59e0b';

    const customIcon = L.divIcon({
      className: 'custom-admin-pin',
      html: `
        <div style="
          width: 22px;
          height: 22px;
          background-color: ${pinColor};
          border: 2px solid #ffffff;
          border-radius: 50%;
          box-shadow: 0 0 16px ${pinColor};
        "></div>
      `,
      iconSize: [24, 24],
      iconAnchor: [12, 12]
    });

    const marker = L.marker([issue.latitude, issue.longitude], { icon: customIcon });

    const popupHtml = `
      <div style="min-width: 230px;">
        <div style="display:flex; justify-content:space-between; margin-bottom: 0.3rem;">
          <span style="font-family:'JetBrains Mono',monospace; color:#00f2fe; font-weight:700;">${issue.ticket_id}</span>
          <span style="font-size:0.75rem; color:#fff;">${issue.status}</span>
        </div>
        <strong style="display:block; color:#fff; font-size:0.9rem; margin-bottom:0.25rem;">${issue.title}</strong>
        <p style="font-size:0.78rem; color:#94a3b8; margin-bottom:0.5rem;">${issue.address}</p>
        <button onclick="triggerModalFromMap(${issue.id})" class="btn btn-outline-cyan btn-sm" style="width:100%; font-size:0.75rem; padding: 4px;">Update Status</button>
      </div>
    `;

    marker.bindPopup(popupHtml);
    adminMarkersLayer.addLayer(marker);
  });
}

// Window helper for map popup actions
window.triggerModalFromMap = function(issueId) {
  const issue = currentIssues.find(i => i.id === issueId);
  if (issue) openStatusModal(issue);
};

// ==========================================================================
// 4. Status Update Modal & API Call
// ==========================================================================
function setupStatusUpdateModal() {
  const modal = document.getElementById('statusUpdateModal');
  const form = document.getElementById('statusUpdateForm');

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    const issueId = document.getElementById('modalIssueId').value;
    const newStatus = document.getElementById('newStatusSelect').value;
    const notes = document.getElementById('statusNotesInput').value;
    const updatedBy = document.getElementById('updatedByInput').value;

    fetch(`/api/issues/${issueId}/status`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        status: newStatus,
        notes: notes,
        updated_by: updatedBy
      })
    })
      .then(res => res.json())
      .then(data => {
        if (data.status === 'success') {
          modal.classList.remove('show');
          showToast('Status Updated', `Incident status set to: ${newStatus}`, 'success');
          loadAdminIssues();
        } else {
          showToast('Update Failed', data.message || 'Could not update status.', 'error');
        }
      })
      .catch(err => {
        console.error('Status update error:', err);
        showToast('Network Error', 'Failed to connect to the server.', 'error');
      });
  });
}

function openStatusModal(issue) {
  const modal = document.getElementById('statusUpdateModal');
  document.getElementById('modalIssueId').value = issue.id;
  document.getElementById('modalTicketBadge').textContent = issue.ticket_id;
  document.getElementById('modalIssueTitle').textContent = issue.title;
  document.getElementById('modalIssueAddress').textContent = issue.address;
  document.getElementById('newStatusSelect').value = issue.status;
  document.getElementById('statusNotesInput').value = '';

  modal.classList.add('show');
}

// ==========================================================================
// 5. Re-seed Demo Data Handler
// ==========================================================================
function setupResetSeedHandler() {
  const btnReset = document.getElementById('btnResetSeed');
  if (!btnReset) return;

  btnReset.addEventListener('click', () => {
    if (!confirm('Reset database to original sample Bangalore infrastructure records?')) return;

    btnReset.disabled = true;
    fetch('/api/seed', { method: 'POST' })
      .then(res => res.json())
      .then(data => {
        btnReset.disabled = false;
        showToast('Database Seeded', 'Bangalore test dataset reloaded successfully.', 'success');
        loadAdminIssues();
      })
      .catch(err => {
        btnReset.disabled = false;
        console.error('Reset error:', err);
        showToast('Error', 'Failed to reseed database.', 'error');
      });
  });
}
