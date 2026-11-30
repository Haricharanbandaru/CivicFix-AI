/**
 * CivicFix AI - Issue Reporting & AI Diagnostics Script
 * Manages photo dropzone, AI scanner animation, Leaflet coordinate picking, and form submission.
 */

document.addEventListener('DOMContentLoaded', () => {
  initImageDropzone();
  initCoordinatePickerMap();
  initReportFormSubmission();
});

let selectedFile = null;
let pickerMap = null;
let pickerMarker = null;

// ==========================================================================
// 1. Image Dropzone & File Handling
// ==========================================================================
function initImageDropzone() {
  const dropzone = document.getElementById('imageDropzone');
  const fileInput = document.getElementById('imageInput');
  const previewContainer = document.getElementById('imagePreviewContainer');
  const previewImg = document.getElementById('imagePreview');
  const btnAnalyzeAI = document.getElementById('btnAnalyzeAI');

  if (!dropzone || !fileInput) return;

  // Open file dialog on dropzone click
  dropzone.addEventListener('click', () => fileInput.click());

  // Drag and drop event listeners
  ['dragenter', 'dragover'].forEach(eventName => {
    dropzone.addEventListener(eventName, (e) => {
      e.preventDefault();
      e.stopPropagation();
      dropzone.classList.add('drag-over');
    });
  });

  ['dragleave', 'drop'].forEach(eventName => {
    dropzone.addEventListener(eventName, (e) => {
      e.preventDefault();
      e.stopPropagation();
      dropzone.classList.remove('drag-over');
    });
  });

  dropzone.addEventListener('drop', (e) => {
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      handleImageSelection(e.dataTransfer.files[0]);
    }
  });

  fileInput.addEventListener('change', () => {
    if (fileInput.files && fileInput.files.length > 0) {
      handleImageSelection(fileInput.files[0]);
    }
  });

  // Handle selected image file
  function handleImageSelection(file) {
    if (!file.type.startsWith('image/')) {
      showToast('Invalid File', 'Please select a valid image (JPG, PNG, WebP).', 'error');
      return;
    }

    selectedFile = file;

    const reader = new FileReader();
    reader.onload = (e) => {
      previewImg.src = e.target.result;
      previewContainer.style.display = 'block';
      btnAnalyzeAI.style.display = 'inline-flex';
      
      // Auto-trigger AI analysis on upload for a seamless magical experience!
      triggerAIAnalysis();
    };
    reader.readAsDataURL(file);
  }

  // Manual Trigger AI Button
  btnAnalyzeAI.addEventListener('click', () => {
    triggerAIAnalysis();
  });
}

// ==========================================================================
// 2. AI Vision Analysis Call & Scanner Animation
// ==========================================================================
function triggerAIAnalysis() {
  if (!selectedFile) return;

  const scannerOverlay = document.getElementById('scannerOverlay');
  const aiResultBox = document.getElementById('aiResultBox');
  const btnAnalyzeAI = document.getElementById('btnAnalyzeAI');

  // Start visual hologram scan line
  scannerOverlay.style.display = 'block';
  btnAnalyzeAI.disabled = true;
  btnAnalyzeAI.innerHTML = `
    <span class="ai-radar-icon"></span>
    <span>Analyzing Defect Structure...</span>
  `;

  const formData = new FormData();
  formData.append('image', selectedFile);
  formData.append('hint', document.getElementById('issueTitle').value || '');

  fetch('/api/analyze-image', {
    method: 'POST',
    body: formData
  })
    .then(res => res.json())
    .then(data => {
      // Stop scanner animation
      scannerOverlay.style.display = 'none';
      btnAnalyzeAI.disabled = false;
      btnAnalyzeAI.innerHTML = `
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        <span>Re-Analyze with AI</span>
      `;

      if (data.status === 'success' && data.analysis) {
        const ai = data.analysis;

        // Auto-fill form fields
        if (ai.title && !document.getElementById('issueTitle').value) {
          document.getElementById('issueTitle').value = ai.title;
        }

        if (ai.category) {
          document.getElementById('issueCategory').value = ai.category;
        }

        if (ai.severity) {
          document.getElementById('issueSeverity').value = ai.severity;
        }

        if (ai.department) {
          document.getElementById('issueDepartment').value = ai.department;
        }

        if (ai.summary && !document.getElementById('issueDescription').value) {
          document.getElementById('issueDescription').value = `${ai.summary}\n\nRecommended Action: ${ai.suggested_action || 'Inspect and repair.'}`;
        }

        // Store hidden fields
        document.getElementById('aiAnalyzed').value = "1";
        document.getElementById('aiDetectedCategory').value = ai.category || '';
        document.getElementById('aiConfidence').value = ai.confidence || 0.92;
        document.getElementById('aiSummary').value = ai.summary || '';

        // Display AI Result Banner
        aiResultBox.style.display = 'flex';
        document.getElementById('aiEngineLabel').textContent = ai.engine || 'AI Diagnostic Verified';
        document.getElementById('aiSummaryPreview').textContent = ai.summary;
        document.getElementById('aiConfidenceBadge').textContent = `Confidence: ${Math.round((ai.confidence || 0.92) * 100)}% • Category: ${ai.category}`;

        showToast('AI Diagnostic Ready', `${ai.category} identified (${Math.round(ai.confidence * 100)}% match)`, 'info');
      }
    })
    .catch(err => {
      scannerOverlay.style.display = 'none';
      btnAnalyzeAI.disabled = false;
      console.error("AI Analysis Error:", err);
      showToast('AI Triage Notice', 'Standard triage applied.', 'info');
    });
}

// ==========================================================================
// 3. Leaflet Coordinate Picker & Bangalore Shortcuts
// ==========================================================================
function initCoordinatePickerMap() {
  const mapElement = document.getElementById('pickerMap');
  if (!mapElement) return;

  const defaultCoords = [12.9716, 77.5946]; // Bangalore Center

  pickerMap = L.map('pickerMap', {
    zoomControl: true,
    scrollWheelZoom: true
  }).setView(defaultCoords, 13);

  // Futuristic dark tile layer
  getFuturisticMapLayer().addTo(pickerMap);

  // Custom Glowing Cyan Marker Icon
  const glowingMarkerIcon = L.divIcon({
    className: 'custom-picker-pin',
    html: `
      <div style="
        width: 22px;
        height: 22px;
        background-color: #00f2fe;
        border: 2px solid #ffffff;
        border-radius: 50%;
        box-shadow: 0 0 18px #00f2fe;
        cursor: grab;
      "></div>
    `,
    iconSize: [24, 24],
    iconAnchor: [12, 12]
  });

  // Create draggable marker
  pickerMarker = L.marker(defaultCoords, {
    draggable: true,
    icon: glowingMarkerIcon
  }).addTo(pickerMap);

  // Update inputs when dragged
  pickerMarker.on('dragend', (e) => {
    const latlng = e.target.getLatLng();
    updateCoordinatesUI(latlng.lat, latlng.lng);
  });

  // Move marker when clicking anywhere on map
  pickerMap.on('click', (e) => {
    pickerMarker.setLatLng(e.latlng);
    updateCoordinatesUI(e.latlng.lat, e.latlng.lng);
  });

  // Ward Quick Shortcut Buttons
  document.querySelectorAll('.loc-shortcut-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const lat = parseFloat(btn.dataset.lat);
      const lng = parseFloat(btn.dataset.lng);
      const addr = btn.dataset.addr;

      pickerMap.flyTo([lat, lng], 15, { duration: 1.2 });
      pickerMarker.setLatLng([lat, lng]);
      updateCoordinatesUI(lat, lng);

      if (addr && !document.getElementById('issueAddress').value) {
        document.getElementById('issueAddress').value = addr;
      }
    });
  });

  function updateCoordinatesUI(lat, lng) {
    document.getElementById('issueLat').value = lat.toFixed(6);
    document.getElementById('issueLng').value = lng.toFixed(6);
  }
}

// ==========================================================================
// 4. Form Submission & Success Modal
// ==========================================================================
function initReportFormSubmission() {
  const form = document.getElementById('reportIssueForm');
  const btnSubmit = document.getElementById('btnSubmitReport');
  const submitText = document.getElementById('submitBtnText');
  const modal = document.getElementById('successModal');
  const modalTicketId = document.getElementById('modalTicketId');
  const modalTrackLink = document.getElementById('modalTrackLink');
  const btnCopy = document.getElementById('btnCopyTicket');

  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    btnSubmit.disabled = true;
    submitText.textContent = 'Transmitting to Municipal Grid...';

    const formData = new FormData(form);

    fetch('/api/issues', {
      method: 'POST',
      body: formData
    })
      .then(res => res.json())
      .then(data => {
        btnSubmit.disabled = false;
        submitText.textContent = 'Submit Complaint';

        if (data.status === 'success' && data.issue) {
          const ticketId = data.issue.ticket_id;
          modalTicketId.textContent = ticketId;
          modalTrackLink.href = `/dashboard?ticket=${ticketId}`;

          btnCopy.onclick = () => copyToClipboard(ticketId, 'Ticket ID');

          modal.classList.add('show');
          form.reset();
        } else {
          showToast('Submission Error', data.message || 'Failed to record complaint.', 'error');
        }
      })
      .catch(err => {
        btnSubmit.disabled = false;
        submitText.textContent = 'Submit Complaint';
        console.error('Submission Error:', err);
        showToast('Network Error', 'Unable to reach the server. Please try again.', 'error');
      });
  });
}
