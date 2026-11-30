/**
 * CivicFix AI - Infrastructure Analytics Visualization Script
 * Configures Chart.js with dark futuristic themes, custom neon colorways, and real-time feeds.
 */

document.addEventListener('DOMContentLoaded', () => {
  initAnalyticsCharts();
});

function initAnalyticsCharts() {
  // Chart.js Global Theme Overrides for Cyber/Dark Navy UI
  Chart.defaults.color = '#94a3b8';
  Chart.defaults.font.family = "'Plus Jakarta Sans', sans-serif";
  Chart.defaults.font.size = 12;
  Chart.defaults.plugins.tooltip.backgroundColor = '#0d1527';
  Chart.defaults.plugins.tooltip.titleColor = '#ffffff';
  Chart.defaults.plugins.tooltip.borderColor = '#00f2fe';
  Chart.defaults.plugins.tooltip.borderWidth = 1;
  Chart.defaults.plugins.tooltip.padding = 10;
  Chart.defaults.plugins.legend.labels.usePointStyle = true;

  fetch('/api/analytics-data')
    .then(res => res.json())
    .then(data => {
      renderCategoryChart(data.by_category || []);
      renderResolutionChart(data.category_resolution || []);
      renderTrendChart(data.daily_trends || []);
      renderSeverityChart(data.by_severity || {});
    })
    .catch(err => {
      console.error('Failed to load analytics data:', err);
      showToast('Error', 'Unable to render analytics telemetry.', 'error');
    });
}

// ==========================================================================
// 1. Category Distribution (Doughnut Chart)
// ==========================================================================
function renderCategoryChart(categories) {
  const ctx = document.getElementById('categoryChart');
  if (!ctx) return;

  const labels = categories.map(c => c.category);
  const counts = categories.map(c => c.count);

  const neonColors = [
    '#00f2fe', // Cyan
    '#38bdf8', // Blue
    '#a855f7', // Purple
    '#f59e0b', // Amber
    '#10b981', // Emerald
    '#f97316'  // Orange
  ];

  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: labels,
      datasets: [{
        data: counts,
        backgroundColor: neonColors.slice(0, labels.length),
        borderColor: '#0d1527',
        borderWidth: 3,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '68%',
      plugins: {
        legend: {
          position: 'right',
          labels: { boxWidth: 10, padding: 12, color: '#e2e8f0' }
        }
      }
    }
  });
}

// ==========================================================================
// 2. Department Resolution Efficiency (Bar Chart)
// ==========================================================================
function renderResolutionChart(catResolution) {
  const ctx = document.getElementById('resolutionChart');
  if (!ctx) return;

  const labels = catResolution.map(c => c.category.split(' ')[0]); // Shorten label
  const resolved = catResolution.map(c => c.resolved);
  const pending = catResolution.map(c => c.pending);

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels,
      datasets: [
        {
          label: 'Resolved',
          data: resolved,
          backgroundColor: '#10b981',
          borderRadius: 6
        },
        {
          label: 'Pending / In Progress',
          data: pending,
          backgroundColor: '#00f2fe',
          borderRadius: 6
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          grid: { display: false },
          ticks: { color: '#94a3b8' }
        },
        y: {
          beginAtZero: true,
          grid: { color: 'rgba(255, 255, 255, 0.05)' },
          ticks: { color: '#94a3b8', stepSize: 1 }
        }
      },
      plugins: {
        legend: { position: 'top', labels: { boxWidth: 12 } }
      }
    }
  });
}

// ==========================================================================
// 3. Weekly Volume Trends (Line Chart)
// ==========================================================================
function renderTrendChart(dailyTrends) {
  const ctx = document.getElementById('trendChart');
  if (!ctx) return;

  const labels = dailyTrends.map(d => d.date.substring(5)); // 'MM-DD'
  const counts = dailyTrends.map(d => d.count);

  new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels.length ? labels : ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Today'],
      datasets: [{
        label: 'Daily Incidents Logged',
        data: counts.length ? counts : [2, 4, 3, 5, 2, 6, 8],
        borderColor: '#00f2fe',
        backgroundColor: 'rgba(0, 242, 254, 0.1)',
        borderWidth: 3,
        tension: 0.35,
        fill: true,
        pointBackgroundColor: '#00f2fe',
        pointBorderColor: '#ffffff',
        pointRadius: 4,
        pointHoverRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          grid: { display: false },
          ticks: { color: '#94a3b8' }
        },
        y: {
          beginAtZero: true,
          grid: { color: 'rgba(255, 255, 255, 0.05)' },
          ticks: { color: '#94a3b8', stepSize: 1 }
        }
      },
      plugins: {
        legend: { display: false }
      }
    }
  });
}

// ==========================================================================
// 4. Severity Distribution (Polar Area Chart)
// ==========================================================================
function renderSeverityChart(bySeverity) {
  const ctx = document.getElementById('severityChart');
  if (!ctx) return;

  const order = ['Critical', 'High', 'Medium', 'Low'];
  const labels = [];
  const counts = [];
  const colors = [
    'rgba(239, 68, 68, 0.75)',  // Red for Critical
    'rgba(249, 115, 22, 0.75)', // Orange for High
    'rgba(245, 158, 11, 0.75)', // Amber for Medium
    'rgba(16, 185, 129, 0.75)'  // Green for Low
  ];

  order.forEach(sev => {
    if (bySeverity[sev] !== undefined) {
      labels.push(sev);
      counts.push(bySeverity[sev]);
    }
  });

  new Chart(ctx, {
    type: 'polarArea',
    data: {
      labels: labels,
      datasets: [{
        data: counts,
        backgroundColor: colors.slice(0, labels.length),
        borderColor: '#0d1527',
        borderWidth: 2
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        r: {
          grid: { color: 'rgba(255, 255, 255, 0.06)' },
          angleLines: { color: 'rgba(255, 255, 255, 0.06)' },
          ticks: { backdropColor: 'transparent', color: '#94a3b8' }
        }
      },
      plugins: {
        legend: { position: 'right', labels: { boxWidth: 12, color: '#e2e8f0' } }
      }
    }
  });
}
