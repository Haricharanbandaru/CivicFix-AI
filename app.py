"""
CivicFix AI - Flask Web Application
Autonomous AI-Powered Civic Infrastructure Diagnosis & Dispatch Platform
"""

import os
import uuid
from flask import Flask, render_template, request, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import database
import gemini_service
import seed_data

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'civicfix-secret-dev-key-2026')
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max upload

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    """Checks if the file extension is an allowed image type."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# Initialize database tables on app startup and auto-seed if empty (vital for fresh deployments)
database.init_db()
try:
    seed_data.seed_database(reset=False)
except Exception as e:
    print(f"[Startup Notice] Auto-seed status: {e}")


# ==============================================================================
# HTML Page Routes
# ==============================================================================

@app.route('/')
def index():
    """1. Futuristic Landing Page with Live Bangalore Telemetry."""
    analytics = database.get_analytics()
    recent_issues = database.get_all_issues(limit=4)
    return render_template('index.html', active_page='index', analytics=analytics, recent_issues=recent_issues)


@app.route('/report')
def report_page():
    """3. Report an Issue Page with Photo Upload, AI Vision & Map Coordinate Picker."""
    return render_template('report.html', active_page='report')


@app.route('/dashboard')
def dashboard_page():
    """2. Citizen Dashboard: Visual Stepper Pipeline & Community Issues."""
    ticket_query = request.args.get('ticket', '').strip()
    selected_issue = None

    if ticket_query:
        selected_issue = database.get_issue_by_ticket_id(ticket_query)

    # If no specific ticket requested or ticket not found, default to the latest active issue
    all_issues = database.get_all_issues(limit=50)
    if not selected_issue and all_issues:
        selected_issue = database.get_issue_by_id(all_issues[0]['id'])

    current_ticket = selected_issue['ticket_id'] if selected_issue else ''

    return render_template(
        'dashboard.html',
        active_page='dashboard',
        selected_issue=selected_issue,
        all_issues=all_issues,
        current_ticket_id=current_ticket
    )


@app.route('/admin')
def admin_page():
    """4. Admin Infrastructure Operations Command Center."""
    stats = database.get_analytics()
    return render_template('admin.html', active_page='admin', stats=stats)


@app.route('/analytics')
def analytics_page():
    """5. City Infrastructure Analytics & Chart.js Visualizations."""
    analytics = database.get_analytics()
    return render_template('analytics.html', active_page='analytics', analytics=analytics)


# ==============================================================================
# REST API Endpoints
# ==============================================================================

@app.route('/api/analyze-image', methods=['POST'])
def api_analyze_image():
    """
    Analyzes an uploaded defect photo using AI Vision (Gemini or simulated fallback).
    Auto-detects category, severity, technical summary, and department.
    """
    if 'image' not in request.files:
        return jsonify({'status': 'error', 'message': 'No image file uploaded'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'status': 'error', 'message': 'No image selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'status': 'error', 'message': 'Unsupported image format'}), 400

    # Save temporary file for analysis
    ext = file.filename.rsplit('.', 1)[1].lower()
    temp_filename = f"temp_{uuid.uuid4().hex[:8]}.{ext}"
    temp_path = os.path.join(app.config['UPLOAD_FOLDER'], temp_filename)
    file.save(temp_path)

    user_hint = request.form.get('hint', '')

    try:
        analysis = gemini_service.analyze_image(temp_path, user_hint=user_hint)
        # Store temporary filename for form submission reuse
        analysis['temp_filename'] = temp_filename
        return jsonify({'status': 'success', 'analysis': analysis})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


@app.route('/api/issues', methods=['GET'])
def api_get_issues():
    """Returns issues with optional filtering for status, category, severity, search."""
    status = request.args.get('status')
    category = request.args.get('category')
    severity = request.args.get('severity')
    search = request.args.get('search')

    issues = database.get_all_issues(
        status=status,
        category=category,
        severity=severity,
        search=search
    )
    return jsonify({'status': 'success', 'count': len(issues), 'issues': issues})


@app.route('/api/issues/<int:issue_id>', methods=['GET'])
def api_get_issue_detail(issue_id):
    """Returns detailed information and full timeline for a specific issue."""
    issue = database.get_issue_by_id(issue_id)
    if not issue:
        return jsonify({'status': 'error', 'message': 'Issue not found'}), 404
    return jsonify({'status': 'success', 'issue': issue})


@app.route('/api/issues', methods=['POST'])
def api_create_issue():
    """
    Submits a new citizen complaint with photo, coordinates, and classification.
    """
    try:
        # Handle file upload
        saved_filename = ''
        if 'image' in request.files:
            file = request.files['image']
            if file and allowed_file(file.filename):
                ext = file.filename.rsplit('.', 1)[1].lower()
                saved_filename = f"issue_{uuid.uuid4().hex[:10]}.{ext}"
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], saved_filename))

        # Build issue record
        data = {
            'title': request.form.get('title', 'Infrastructure Defect'),
            'category': request.form.get('category', 'Road Hazards'),
            'description': request.form.get('description', ''),
            'severity': request.form.get('severity', 'Medium'),
            'status': 'Submitted',
            'latitude': float(request.form.get('latitude', 12.9716)),
            'longitude': float(request.form.get('longitude', 77.5946)),
            'address': request.form.get('address', 'Bangalore, Karnataka'),
            'landmark': request.form.get('landmark', ''),
            'image_filename': saved_filename,
            'ai_analyzed': int(request.form.get('ai_analyzed', 0)),
            'ai_detected_category': request.form.get('ai_detected_category', ''),
            'ai_confidence': float(request.form.get('ai_confidence', 0.0)),
            'ai_summary': request.form.get('ai_summary', ''),
            'ai_department': request.form.get('department', 'BBMP Municipal Works'),
            'citizen_name': request.form.get('citizen_name') or 'Anonymous Citizen',
            'citizen_contact': request.form.get('citizen_contact', '')
        }

        created_issue = database.create_issue(data)
        return jsonify({'status': 'success', 'issue': created_issue}), 201

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/issues/<int:issue_id>/status', methods=['POST'])
def api_update_issue_status(issue_id):
    """
    Updates the operational status of an issue with official field notes.
    """
    payload = request.get_json() or {}
    new_status = payload.get('status')
    notes = payload.get('notes', '')
    updated_by = payload.get('updated_by', 'BBMP Official')

    if not new_status:
        return jsonify({'status': 'error', 'message': 'New status required'}), 400

    success = database.update_issue_status(issue_id, new_status, notes=notes, updated_by=updated_by)

    if not success:
        return jsonify({'status': 'error', 'message': 'Issue not found'}), 404

    return jsonify({'status': 'success', 'message': f'Status updated to {new_status}'})


@app.route('/api/track/<string:ticket_id>', methods=['GET'])
def api_track_ticket(ticket_id):
    """Returns issue and timeline by public tracking ticket code."""
    issue = database.get_issue_by_ticket_id(ticket_id)
    if not issue:
        return jsonify({'status': 'error', 'message': 'Ticket ID not found'}), 404
    return jsonify({'status': 'success', 'issue': issue})


@app.route('/api/analytics-data', methods=['GET'])
def api_analytics_data():
    """Returns aggregated metrics for Chart.js dashboards."""
    return jsonify(database.get_analytics())


@app.route('/api/seed', methods=['POST'])
def api_seed_database():
    """Re-seeds demo Bangalore infrastructure records for presentation restarts."""
    seed_data.seed_database(reset=True)
    return jsonify({'status': 'success', 'message': 'Database re-seeded with 8 Bangalore records.'})


# ==============================================================================
# Application Entry Point
# ==============================================================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() in ('true', '1', 't')
    print("=" * 60)
    print(">> CivicFix AI - Next-Gen Infrastructure Intelligence")
    print(">> Metro Region: Bangalore, Karnataka, India")
    print(f">> Server listening on: http://127.0.0.1:{port} (and http://0.0.0.0:{port})")
    print("=" * 60)
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
