# 🚀 CivicFix AI — Next-Gen Civic Infrastructure Intelligence

> **Hackathon-Ready Civic Tech Platform** powered by **Python Flask**, **SQLite**, **Leaflet.js**, **Chart.js**, and an **Autonomous AI Vision Diagnostics Engine** (with Google Gemini integration).

---

## 🌟 Overview & Key Features

**CivicFix AI** empowers citizens to report civic infrastructure hazards (potholes, water leaks, broken streetlights, sewage spills, garbage dumps) in seconds and provides municipal administrators (like Bangalore's BBMP & BWSSB) with real-time AI triage, GIS mapping, and automated dispatch telemetry.

### 5 Main Pages:
1. **Landing Page (`/`):**
   - Cyber-futuristic dark navy hero with glowing cyan HUD counters.
   - Interactive live Bangalore incident radar (Leaflet map with clickable markers).
   - Instant ticket lookup search widget.
   - 4-step autonomous pipeline workflow showcase.

2. **Citizen Dashboard (`/dashboard`):**
   - Real-time tracking of any ticket code (e.g. `CVX-BLR-1001`).
   - 4-stage visual progress stepper (`Submitted` ➔ `Inspection` ➔ `Crew Assigned` ➔ `Resolved`).
   - Detailed incident viewer with AI technical analysis, geotagged mini-map, and complete municipal audit timeline.
   - Public community feed of all reports across the city.

3. **Report Hazard Page (`/report`):**
   - Drag-and-drop or click-to-upload photo dropzone.
   - **Hologram Scanner Animation:** Displays an animated cyber scan line over the photo while AI analyzes the defect.
   - **Auto-Populates Form:** Category, severity, recommended municipal department, and technical damage description.
   - **Leaflet Coordinate Picker:** Draggable cyan pin on the Bangalore map with quick-select ward shortcuts (*Indiranagar*, *Koramangala*, *HSR Layout*, *MG Road*, *Whitefield*).
   - Generates a unique tracking ticket (e.g. `CVX-BLR-8921`) with instant copy to clipboard.

4. **Admin Command Center (`/admin`):**
   - High-level telemetry counters (Pending Triage, Critical Hazards, Active Crews, Resolved Rate).
   - Search by keyword and filter by status, category, and severity.
   - **Dual View Modes:**
     - **Table Mode:** Detailed triage table with action buttons.
     - **GIS Map Mode:** Fullscreen interactive map with color-coded pins.
   - **Status Update Modal:** Change incident status with official field dispatch notes without page reload.
   - **"Reset Demo Data" Button:** Instantly restores the pristine Bangalore demo dataset anytime during a presentation!

5. **Public Analytics (`/analytics`):**
   - 4 dark-themed Chart.js visualizations:
     1. *Defects by Category* (Doughnut Chart)
     2. *Department Resolution Speed* (Bar Chart)
     3. *7-Day Reporting Velocity* (Line Chart with cyan glow)
     4. *Hazard Severity Profile* (Polar Area Chart)

---

## 🛠️ Technology Stack Explained Simply

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend** | Python Flask 3.1 | Handles web routes, file uploads, and REST API endpoints. |
| **Database** | SQLite 3 | Single-file zero-config database (`civicfix.db`) storing issues and audit logs. |
| **AI Vision Engine** | `gemini_service.py` | Modular AI service supporting simulated vision by default or live Google Gemini 2.5 Flash via API key. |
| **GIS Mapping** | Leaflet.js 1.9 | Interactive maps with CartoDB Dark Matter tiles and pulsing glowing pins. |
| **Data Analytics** | Chart.js 4.4 | High-performance interactive charts styled for dark cyber theme. |
| **Frontend UI** | HTML5, CSS3, Vanilla JS | Glassmorphism, CSS grid/flexbox, custom animations, responsive on phones and desktop. |

---

## 🚦 How to Run the Application

### 1. Prerequisites
Ensure Python 3.10+ is installed.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Seed Demo Data (Already Pre-Seeded!)
```bash
python seed_data.py
```

### 4. Start the Server
```bash
python app.py
```

Open your browser and navigate to:
👉 **`http://127.0.0.1:5000`**

---

## 🤖 AI Vision: How It Works & Switching to Live Gemini

CivicFix AI is designed with a **modular AI architecture**:
- **By Default (Demo-Safe Simulated Mode):** The app runs offline or online without requiring any API key or credit card. It intelligently inspects uploaded photos, analyzes defect patterns, and returns realistic civic classifications with confidence scores and technical summaries.
- **To Enable Live Google Gemini API:**
  1. Open `.env`
  2. Paste your Gemini API key:
     ```env
     GEMINI_API_KEY=your_actual_gemini_api_key_here
     ```
  3. Restart the server (`python app.py`). CivicFix AI will automatically detect the key and switch to live `gemini-2.5-flash` vision analysis!

---

## 📁 Project Structure

```
CivicFix-AI/
│
├── app.py                     # Main Flask web server & REST API
├── database.py                # SQLite connection, CRUD queries & analytics aggregation
├── gemini_service.py          # Modular AI Vision analyzer (Gemini + Demo simulation)
├── seed_data.py               # Seed script with realistic Bangalore civic issues
├── requirements.txt           # Python dependencies (Flask, Gunicorn, Pillow, etc.)
├── render.yaml                # Render Blueprint deployment configuration
├── .gitignore                 # Files excluded from Git (venv, .env, secrets, DB)
├── .env                       # Local environment configuration (Gemini API key)
│
├── static/
│   ├── css/
│   │   ├── style.css          # Core futuristic design system (dark navy, cyan/blue, buttons)
│   │   ├── components.css     # AI scanner, stepper, table, modals, toast alerts
│   │   └── responsive.css     # Mobile drawer navigation & touch breakpoints
│   ├── js/
│   │   ├── app.js             # Global notifications & mobile menu
│   │   ├── report.js          # Photo dropzone, AI scanner & Leaflet pin picker
│   │   ├── admin.js           # Admin table triage & GIS map markers
│   │   └── analytics.js       # Chart.js initialization & dark theme charts
│   └── uploads/               # Stored defect images
│
└── templates/
    ├── base.html              # Master layout with floating glass navbar & footer
    ├── index.html             # Landing page with live Bangalore incident map
    ├── dashboard.html         # Citizen tracker with 4-stage visual stepper
    ├── report.html            # Report hazard with AI scan & map pin
    ├── admin.html             # Admin operations command center
    └── analytics.html         # Public infrastructure analytics charts
```

---

## 🏆 Demo Flow for Hackathon Presentations

1. **Start on Landing Page (`/`):**
   - Point out the glowing Bangalore Municipal telemetry HUD.
   - Show the interactive live incident map.
2. **Report a New Defect (`/report`):**
   - Click the upload area or select an image.
   - Watch the **cyber scanner line** animate across the photo.
   - Show how the AI automatically detected the category (e.g., Road Hazards), severity (High), and synthesized the technical repair summary.
   - Click one of the quick ward buttons (e.g. *Indiranagar*) or drag the pin.
   - Click **"Submit Complaint"** and show the generated ticket (e.g., `CVX-BLR-8921`).
3. **Track on Citizen Dashboard (`/dashboard`):**
   - Click "Track Progress".
   - Show the **4-stage progress stepper**.
   - Show the audit log timeline and mini-map.
4. **Triage in Admin Command (`/admin`):**
   - Switch between **Table View** and **GIS Map View**.
   - Filter by Critical hazards.
   - Click **"Update Status"**, change it to `In Progress` or `Resolved`, add a dispatch note, and show the live update without reloading!
5. **View City Analytics (`/analytics`):**
   - Showcase the 4 interactive Chart.js visualizations and resolution speed metrics.

---

## 🌐 Deploying on Render (Free Plan)

Follow these simple steps when you are ready to deploy CivicFix AI to Render:

1. **Push your code to GitHub:**
   - Commit your code and push it to your GitHub repository (ensure `.env` is ignored by `.gitignore`).
2. **Log into Render:**
   - Go to [render.com](https://render.com) and click **New +** ➔ **Web Service**.
   - Connect your GitHub repository.
3. **Configure the Web Service Settings:**
   - **Name:** `civicfix-ai` (or your chosen name)
   - **Environment:** `Python`
   - **Region:** `Singapore` (or region closest to you)
   - **Branch:** `main`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** `Free`
4. **Environment Variables (Optional):**
   - If you want to use live Gemini AI on Render, add:
     - `GEMINI_API_KEY`: `your_gemini_api_key`
   - Otherwise, leave it empty; the app will use its built-in realistic mock analyzer by default!
5. **Click "Create Web Service":**
   - Render will build and launch your app. The database will automatically initialize and seed with the Bangalore demo dataset upon boot!
