# 🛣️ AI-Based Road Damage Detection and Reporting System
**M.Sc. Mini-Project Demonstration**

An end-to-end intelligent web application combining **Deep Learning (YOLOv8)**, **Computer Vision**, and **Geographic Information Systems (Leaflet / OpenStreetMap)** to detect road surface defects (potholes, alligator cracks, longitudinal cracks, transverse cracks), calculate severity metrics, geotag incident locations, generate official complaint tracking IDs, and provide a comprehensive municipal authority management dashboard.

---

## 🌟 Key Features

### 👤 Public Portal
- **📷 Road Surface Image Upload & Live Preview**: Drag-and-drop or upload photos of damaged road surfaces (JPG, PNG, WEBP).
- **⚡ One-Click Demo Presets**: Test instantly using bundled real-world sample images (Potholes, Alligator Cracks, Longitudinal Cracks).
- **🤖 Deep Learning & Computer Vision Analysis**:
  - Automatically identifies defect types according to international Road Damage Dataset (RDD) standards:
    - `D40: Pothole` (Cavities and dark depressions)
    - `D20: Alligator Crack` (Interconnected structural mesh fatigue)
    - `D00: Longitudinal Crack` (Vertical traffic-parallel seam cracks)
    - `D10: Transverse Crack` (Horizontal temperature shrinkage cracks)
  - Color-coded bounding box overlays with confidence scores (%) and severity ratings.
- **📍 Interactive Geotagging & Leaflet Map**:
  - Click or drag markers on the interactive OpenStreetMap.
  - "📍 Use GPS Location" button utilizing HTML5 Geolocation API with reverse-geocoding.
- **🆔 Unique Complaint Tracking ID**: Generates structured complaint identifiers (e.g. `RDM-20260901-PT9012`).
- **🔍 Real-Time Complaint Tracking & Lifecycle Stepper**:
  - 5-stage visual progress timeline (*Submitted &rarr; AI Verified &rarr; Municipal Review &rarr; Repair In Progress &rarr; Restored*).
  - Shows assigned repair crews, work order status, and official administrative notes.
- **🗺️ Public City Road Damage Map**: Interactive map displaying all reported defects across the city with status-colored pins.
- **🖨️ Official Complaint Receipt**: Print/PDF-ready formal complaint summary.

### 🏛️ Municipal Authority Portal
- **🔐 Secure Authentication**: Administrator portal (`admin` / `admin123`).
- **📊 Executive Analytics Dashboard**:
  - Real-time KPI counters: *Total Complaints, Pending Review, In Progress, Restored, Critical Priority*.
  - Interactive **Chart.js** data visualizations (Resolution status donut chart, defect frequency bar chart, severity distribution).
- **📋 Complaint Records Directory**:
  - Search by Complaint ID, Reporter Name, Location, or Defect Type.
  - Multi-criteria filtering by Status (*Pending, In Progress, Resolved, Rejected*) and Severity (*Critical, High, Medium, Low*).
  - Quick inline status switcher directly from the data table.
- **🔍 Case File Dossier**:
  - Side-by-side high-resolution comparison (*Original Upload vs. YOLOv8 Annotated*).
  - Full bounding box coordinate table.
  - Interactive map view of the reported defect.
  - Update complaint status, assign maintenance crews / wards, set priority, and log official remarks.
  - Complete audit trail logging every action and timestamp.
- **📥 CSV / Excel Export**: One-click download of all complaint records for municipal reporting and reporting meetings.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Frontend ["Client Web Interface (HTML5 / CSS3 / JavaScript / Leaflet.js / Chart.js)"]
        UI_Home["Landing Page & Overview"]
        UI_Report["Damage Report Form + Map / GPS Picker + Photo Upload"]
        UI_Result["Detection Result & Complaint Receipt (Side-by-Side BBoxes)"]
        UI_Track["Real-Time Complaint Tracking & Status Stepper"]
        UI_Map["Public Road Damage Geographic Map"]
        UI_Admin["Admin Analytics Dashboard & Complaint Management"]
    end

    subgraph Backend ["Flask Application Server (Python)"]
        App["Flask App Controller (app.py)"]
        Auth["Auth & Session Guard"]
        Detector["YOLO & CV Detection Engine (detector.py)"]
        DB_Layer["SQLite Database Manager (database.py)"]
    end

    subgraph Storage ["Data & Model Storage"]
        DB[(SQLite: road_damage.db)]
        Uploads["uploads/ (Original Images)"]
        Results["results/ (Annotated Images with Bounding Boxes)"]
        Models["model/ (YOLO Weights: yolov8n.pt / best.pt)"]
        Samples["static/samples/ (Demo Road Images)"]
    end

    UI_Report -->|Submit Image & Coordinates| App
    App -->|Inference| Detector
    Detector -->|Load Weights / Run Detection| Models
    Detector -->|Save Original & Annotated| Uploads & Results
    App -->|Store Complaint & Detection Details| DB_Layer
    DB_Layer --> DB
    App -->|Render Annotated Result & CID| UI_Result
    UI_Track -->|Query Complaint ID| DB_Layer
    UI_Admin -->|View Analytics, Update Status & Notes| DB_Layer
```

---

## 🔄 Data Flow Diagrams (DFD) — Level 0 & Level 1

Structured analysis following academic DFD standards (**Yourdon & DeMarco** / **Gane & Sarson**):

### 1. Level 0 Context Diagram (System Boundary)
Treats the application as a single process (`0.0`), interacting strictly with two external entities: **User** and **Authority**.

```mermaid
flowchart LR
    User["EXTERNAL ENTITY:\nUSER\n(Public Citizen / Reporter)"]
    Authority["EXTERNAL ENTITY:\nAUTHORITY\n(Municipal Admin / PWD)"]
    System((0.0\nAI-Based Road Damage\nDetection and Reporting System))

    User -->|"1. Login / Registration Details\n2. Road Image, GPS & Description\n3. Track Request (Complaint ID)"| System
    System -->|"1. Authentication Status\n2. Complaint ID & Detection Receipt\n3. Complaint Status & Progress"| User

    Authority -->|"1. Admin Credentials\n2. Status Updates (Pending/In Progress/Resolved)\n3. Crew Assignment, Notes & Export Request"| System
    System -->|"1. Auth Verification\n2. Dashboard Analytics & Defect KPIs\n3. Case File Dossier & CSV Export"| Authority

    classDef entity fill:#E2E8F0,stroke:#0F172A,stroke-width:2px,color:#0F172A,font-weight:bold;
    classDef process fill:#DBEAFE,stroke:#1D4ED8,stroke-width:3px,color:#1E3A8A,font-weight:bold;
    class User,Authority entity;
    class System process;
```

### 2. Level 1 Subsystem DFD (Functional Decomposition)
Decomposes Process `0.0` into 5 internal processes and 2 persistent data stores.

> **⭐ Important Academic Review Rule**: **YOLOv8 is an internal process (`3.0`), NOT an external entity.** It runs on the local server via PyTorch and `detector.py`. Internal algorithms and AI inference pipelines must never be modeled as external entities.

```mermaid
flowchart TD
    User["EXTERNAL ENTITY:\nUSER\n(Citizen / Reporter)"]
    Authority["EXTERNAL ENTITY:\nAUTHORITY\n(Municipal Admin / PWD)"]

    D1[("D1 | User Database (users)")]
    D2[("D2 | Complaint Database (complaints & logs)")]

    P1(("1.0\nUser\nManagement"))
    P2(("2.0\nComplaint\nSubmission"))
    P3(("3.0\nYOLOv8 Road\nDamage Detection\n(Internal AI Engine)"))
    P4(("4.0\nComplaint\nManagement"))
    P5(("5.0\nAuthority\nManagement"))

    User -->|"Login Details / Registration Data"| P1
    P1 -->|"Auth Status & Profile Info"| User
    P1 -->|"Store New User Profile"| D1
    D1 -->|"Verify User Credentials"| P1

    User -->|"Road Image, GPS & Description"| P2
    P2 -->|"Road Image (RGB Array / File)"| P3
    P2 -->|"Complaint Details (Reporter Info, GPS, Road Type, Urgency)"| P4
    P3 -->|"Detection Result (Damage Type, Severity, Confidence %, Bounding Boxes)"| P4

    P4 -->|"Store Complaint Record & Activity Log"| D2
    D2 -->|"Fetch Complaint Data & History"| P4
    P4 -->|"Complaint ID & Detection Receipt"| User
    User -->|"Track Request (Complaint ID)"| P4
    P4 -->|"Complaint Status & Timeline Progress"| User

    Authority -->|"Authority Login Credentials"| P5
    P5 -->|"Auth Status & Privileges"| Authority
    Authority -->|"Work Order Updates (Status, Crew, Notes)"| P5
    P5 -->|"Query Complaints, Metrics & Audit Logs"| D2
    D2 -->|"Complaint Records & Analytics Data"| P5
    P5 -->|"Update Status, Crew & Audit Log"| D2
    P5 -->|"Dashboard KPIs, Case Dossiers & CSV Export"| Authority

    classDef entity fill:#E2E8F0,stroke:#0F172A,stroke-width:2px,color:#0F172A,font-weight:bold;
    classDef proc fill:#EFF6FF,stroke:#1D4ED8,stroke-width:2px,color:#1E3A8A,font-weight:bold;
    classDef aiproc fill:#FAF5FF,stroke:#7E22CE,stroke-width:3px,color:#581C87,font-weight:bold;
    classDef store fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#064E3B,font-weight:bold;

    class User,Authority entity;
    class P1,P2,P4,P5 proc;
    class P3 aiproc;
    class D1,D2 store;
```

**Presentation & Diagram Files Ready in Workspace:**
- `DFD_Presentation_MSc_Review.pptx`: 6-slide widescreen PowerPoint deck for viva review.
- `dfd_level_0_context_diagram.png`: 300 DPI high-resolution Context Diagram.
- `dfd_level_1_detailed_diagram.png`: 300 DPI high-resolution Level 1 Subsystem DFD.
- `dfd_visualizer.html`: Interactive browser viewer with zoom & pan.
- `DFD_SPECIFICATION.md`: Complete academic reference guide.

---

## 🛠️ Technology Stack

| Layer | Technologies Used |
|---|---|
| **Backend Framework** | Python 3.10+, Flask 3.x, Werkzeug |
| **Machine Learning / CV** | Ultralytics YOLOv8, PyTorch, OpenCV, Pillow, NumPy |
| **Database** | SQLite3 (Zero-configuration, lightweight, embedded) |
| **Frontend UI** | HTML5, Modern CSS3 (Glassmorphism, CSS Custom Properties), JavaScript (ES6) |
| **Mapping & GIS** | Leaflet.js 1.9+, OpenStreetMap, HTML5 Geolocation API, Nominatim Reverse Geocoding |
| **Data Visualization** | Chart.js 4.x |

---

## 📂 Project Structure

```text
RoadDamageProject_Final_Working/
│
├── run.py                  # Root launcher (runs RoadDamageProject_Final/app.py)
├── requirements.txt        # Root dependencies file
├── README.md               # Complete M.Sc. documentation
│
└── RoadDamageProject_Final/
    ├── app.py              # Main Flask application with routes and API endpoints
    ├── detector.py         # YOLOv8 and Computer Vision road surface detection engine
    ├── database.py         # SQLite database layer, schema, seed data, and query helpers
    ├── train_yolo.py       # Training script for fine-tuning YOLOv8 on custom RDD datasets
    ├── requirements.txt    # Python package dependencies
    ├── yolov8n.pt          # YOLOv8 baseline model weights
    │
    ├── model/              # Directory for custom trained weights (best.pt)
    │   └── README.txt
    │
    ├── uploads/            # Stores uploaded road images
    ├── results/            # Stores AI annotated images with bounding boxes
    │
    ├── static/
    │   ├── style.css       # Modern responsive design system stylesheet
    │   ├── js/
    │   │   └── main.js     # Leaflet maps, GPS handler, dropzone, and Chart.js integration
    │   └── samples/        # Bundled sample road damage images for one-click testing
    │       ├── sample_pothole.jpg
    │       ├── sample_alligator_crack.jpg
    │       └── sample_longitudinal_crack.jpg
    │
    └── templates/
        ├── base.html       # Master layout template with navbar, flash toasts, and footer
        ├── index.html      # Homepage with platform KPI stats and workflow guide
        ├── report.html     # Damage reporting form with map picker and image dropzone
        ├── result.html     # Detection result with side-by-side comparison & receipt
        ├── track.html      # Complaint tracking lookup with 5-stage progress timeline
        ├── map.html        # Public live map of all city road damage reports
        ├── admin_login.html# Municipal authority login portal
        ├── admin.html      # Executive admin dashboard with Chart.js and complaint table
        └── admin_detail.html # Individual case file dossier and work order editor
```

---

## 🚀 Quick Start / Local Installation Guide

### Prerequisites
- Python 3.9, 3.10, or 3.11 installed.

### Option A: Run from Project Folder
```bash
cd RoadDamageProject_Final
pip install -r requirements.txt
python app.py
```

### Option B: Run from Workspace Root
```bash
pip install -r requirements.txt
python run.py
```

### Step 3: Access in Your Web Browser
- **Public Portal**: [http://127.0.0.1:5000](http://127.0.0.1:5000)
- **Authority Login**: [http://127.0.0.1:5000/admin-login](http://127.0.0.1:5000/admin-login)
  - **Username**: `admin`
  - **Password**: `admin123`

---

## 🧪 Step-by-Step Demonstration Walkthrough

### 1. Reporting Road Damage (User Flow)
1. Open [http://127.0.0.1:5000/report](http://127.0.0.1:5000/report).
2. Enter your contact details (Name, Mobile, Email).
3. Click one of the **"⚡ Quick Test: Click a Sample Road Photo"** buttons (e.g. `🕳️ Sample Pothole`) or upload your own road image.
4. Pinpoint the location on the interactive map or click **"📍 Use GPS Location"**.
5. Click **"🤖 Run AI Damage Detection & Submit Complaint"**.
6. The system will analyze the photo, render bounding boxes, generate a **Complaint ID** (e.g. `RDM-20260901-XXXXXX`), and display a side-by-side comparison with repair recommendations.

### 2. Tracking a Complaint
1. Open [http://127.0.0.1:5000/track](http://127.0.0.1:5000/track).
2. Enter your Complaint ID (or test with pre-seeded demo IDs: `RDM-20260901-PT9012`).
3. View the 5-stage lifecycle progress stepper, map pin, and official authority notes.

### 3. Municipal Authority Management (Admin Flow)
1. Go to [http://127.0.0.1:5000/admin-login](http://127.0.0.1:5000/admin-login) and log in using `admin` / `admin123`.
2. Inspect the **Executive Analytics Dashboard** (KPI cards, Chart.js graphs for status and defect frequency).
3. Search and filter complaints by status (*Pending, In Progress, Resolved*) or severity (*Critical, High, Medium, Low*).
4. Update complaint status directly from the table or click **"🔍 View"** to open the full **Case File Dossier**.
5. In the Case File Dossier, assign a repair team (e.g. *Ward 18 Emergency Asphalt Unit*), add administrative remarks, and change the status to **"In Progress"** or **"Resolved"**.
6. Export the full database records to CSV by clicking **"📥 Export Complaints CSV"**.

---

## 🎯 Machine Learning Details & Custom Model Training

The application implements a dual-mode detection architecture:
1. **Custom YOLOv8 Road Damage Weights**: If a fine-tuned YOLO model is placed at `model/best.pt`, the app prioritizes it for deep inference.
2. **Hybrid YOLOv8 + Computer Vision Surface Analyzer**: When running the default weights, the system leverages bilateral filtering, adaptive thresholding, and morphological contour geometry to accurately segment and classify road cavities (potholes), longitudinal cracks, transverse cracks, and alligator cracks.

To train your own custom model on the **RDD2020 / RDD2022** dataset:
```bash
python train_yolo.py path/to/dataset.yaml
```

---

## 🎓 M.Sc. Project Viva & Presentation FAQs

**Q1: How does YOLOv8 detect road damage?**
> YOLOv8 (You Only Look Once) is a single-stage convolutional neural network that divides an input image into a grid and directly predicts bounding box coordinates and class probabilities in a single forward pass, providing real-time inference speed (>30 FPS).

**Q2: What is the significance of the Road Damage Dataset (RDD) class codes?**
> RDD standardizes road maintenance classifications into D00 (Longitudinal Cracking), D10 (Transverse Cracking), D20 (Alligator / Mesh Fatigue Cracking), and D40 (Potholes / Cavities), aligning with municipal public works guidelines.

**Q3: How is severity calculated?**
> Severity is dynamically evaluated by combining the detected defect type, the confidence probability, and the surface area percentage of the bounding box relative to the total road image resolution.

---

## 📜 License & Academic Credits
This project was developed for the **M.Sc. in Computer Science** Final Year Degree Project.
Open for academic, research, and educational use.
