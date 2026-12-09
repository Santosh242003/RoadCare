# Project Guide: AI-Based Road Damage Detection and Reporting System
**M.Sc. Computer Science / AI Mini-Project Demonstration Guide**

---

## 1. Project Objective
The primary objective of this project is to develop an automated, end-to-end intelligent web-based system that detects, classifies, and reports road surface distresses (potholes, structural cracks, and waterlogging) using **Deep Learning (YOLOv8)** and **Computer Vision (OpenCV)**.

The system connects two vital user groups:
1. **Public Users / Residents**: Empowers users to photograph road hazards, automatically extract geographic coordinates (GPS), run immediate automated visual inspections, receive structured complaint tracking IDs, and monitor repair status in real time.
2. **Municipal Authorities**: Provides municipal engineers and public works departments (PWD) with an operational dashboard featuring real-time KPI metrics, interactive GIS defect maps, automated severity assessment, work order assignment controls, and CSV compliance exports.

---

## 2. Problem Statement
Traditional road inspection and maintenance workflows suffer from significant operational bottlenecks:
- **Manual Visual Surveys**: Road condition surveys traditionally require trained municipal inspectors to drive through road networks and visually document defects using manual rating forms (e.g., Pavement Condition Index - PCI). This process is slow, labor-intensive, hazardous in high-speed traffic, and subjective.
- **Reporting Inefficiencies**: Public complaints submitted through conventional municipal portals typically lack structured defect classification, standard severity ratings, and precise geographic coordinates, leading to backlogs and misdirected maintenance crews.
- **Infrastructure Hazards**: Unrepaired potholes, alligator cracks, and stagnant water accumulations lead to vehicular wear-and-tear, severe traffic congestion, and fatal two-wheeler accidents, particularly during monsoon seasons.
- **Solution Proposed**: An automated AI computer vision pipeline integrated with GIS mapping and a database-backed civic ticketing system provides consistent, objective, and rapid road surface assessment with complete audit transparency.

---

## 3. Technologies Used

| Technology Layer | Tool / Library | Version / Details | Purpose in Project |
| :--- | :--- | :--- | :--- |
| **Programming Language** | Python | 3.10+ / 3.11+ | Primary backend logic and computer vision pipeline |
| **Web Framework** | Flask | 2.x / 3.x | Lightweight WSGI web application framework, URL routing, session management, template rendering |
| **Deep Learning** | Ultralytics YOLOv8 | YOLOv8 nano (`yolov8n.pt`) / custom `best.pt` | Object detection engine for pavement distress classification and bounding-box regression |
| **Computer Vision** | OpenCV (`cv2`) | 4.x | Bilateral filtering, Canny edge detection, adaptive thresholding, contour analysis, Laplacian variance texture calculation |
| **Image Processing** | Pillow (PIL) | 10.x | High-resolution bounding-box annotation, color palette rendering, dynamic typography, status header banners |
| **Database** | SQLite3 | Native Python driver (`sqlite3`) | Persistent relational database (`road_damage.db`) storing complaints, admin credentials, and activity logs |
| **GIS & Mapping** | Leaflet.js & OpenStreetMap | Leaflet v1.9.4 | Interactive web maps, drag-and-drop coordinate pins, dynamic status markers, reverse geocoding via OSM Nominatim |
| **Analytics & UI** | Chart.js & Vanilla JS | Chart.js v4.x | Interactive doughnut, bar, and pie charts on the administrative dashboard; drag-and-drop photo upload dropzone |
| **Frontend Styling** | Modern HTML5 & CSS3 | Custom Responsive Design | Academic, clean, professional user interface consistent across desktop and mobile devices |

---

## 4. Complete Workflow

The system operates across **5 sequential lifecycle stages**:

```mermaid
flowchart TD
    A["1. User Submission\n(Photo Upload + GPS Location)"] --> B["2. AI Processing Pipeline\n(YOLOv8 + Hybrid CV Surface Analyzer)"]
    B --> C["3. Ticket Generation\n(Issue CID: RDM-YYYYMMDD-XXXXXX & Save DB)"]
    C --> D["4. Authority Review\n(Admin Dashboard, Work Orders, Crew Dispatch)"]
    D --> E["5. Resolution & Public Tracking\n(Live Stepper: Submitted → Restored)"]
```

1. **Step 1: Defect Report Submission (`/report`)**
   - User enters contact details (name, phone, email) and road classification.
   - User uploads a photo of the damaged road surface via drag-and-drop or file selector, or selects one of the built-in demo presets.
   - Geolocation coordinates (latitude, longitude) are automatically captured via browser GPS (`btn-gps`) or selected by clicking/dragging the pin on the interactive Leaflet map.
2. **Step 2: AI Inspection & Visual Annotation**
   - Flask validates the file extension (`jpg`, `jpeg`, `png`, `webp`) and saves the image to `uploads/` with a unique timestamp prefix.
   - The image is passed to `RoadDamageDetector.detect_and_analyze()`:
     - YOLOv8 executes a forward inference pass (`conf=0.25`).
     - If no custom detections occur, the OpenCV Hybrid Surface Analyzer evaluates surface edges, contour geometry, and Laplacian variance.
     - Severity is estimated (Critical, High, Medium, Low) based on relative area footprint and defect class.
   - `RoadDamageDetector.annotate_and_save()` draws color-coded bounding boxes, confidence tags, severity labels, and an inspection summary banner onto the image, saving it to `results/`.
3. **Step 3: Database Registration & Receipt Generation (`/result/<cid>`)**
   - The complaint record, decimal coordinates, detected classes, confidence score, and serialized bounding boxes (JSON) are inserted into SQLite (`complaints` table).
   - An initial entry is created in `activity_logs`.
   - The user is redirected to the visual verification dossier displaying side-by-side photo comparison (original vs. annotated) and automated municipal repair recommendations.
4. **Step 4: Authority Review & Management (`/admin`)**
   - Authorized municipal engineers log in (`admin` / `admin123`).
   - The dashboard computes real-time KPI metrics and renders Chart.js defect frequency graphs.
   - Engineers search, filter, and inspect complaints in detail (`/admin/complaint/<id>`).
   - Engineers update work order status (`Pending` &rarr; `In Progress` &rarr; `Resolved`), assign maintenance crews, and log official remarks. Every update appends to the immutable audit trail.
   - Engineers can export the entire complaint directory to CSV (`/admin/export-csv`).
5. **Step 5: Real-Time Tracking (`/track`)**
   - Users enter their Complaint ID to monitor status.
   - The 5-stage progress timeline stepper visually indicates the exact stage of repair, showing assigned repair units and official engineering notes.

---

## 4.1 Data Flow Diagrams (DFD) — Level 0 & Level 1 Specification

In accordance with standard software engineering structured analysis (**Yourdon & DeMarco** / **Gane & Sarson** notation), the system data architecture is formally specified across Level 0 and Level 1 Data Flow Diagrams.

### Level 0: Context Diagram (System Boundary)
The Context Diagram treats the entire system as a unified process bubble (`0.0`), interacting strictly with two external entities:
1. **User (Citizen / Road Reporter)**: External data source and destination.
2. **Authority (Municipal Engineers / Admin / PWD)**: External supervisory entity.

```mermaid
flowchart LR
    User["EXTERNAL ENTITY:\nUSER\n(Citizen / Reporter)"]
    Authority["EXTERNAL ENTITY:\nAUTHORITY\n(Municipal Admin / PWD)"]
    System((0.0\nAI-Based Road Damage\nDetection and Reporting System))

    User -->|"1. Login / Registration Details\n2. Road Image, GPS & Description\n3. Track Request (Complaint ID)"| System
    System -->|"1. Authentication Status\n2. Complaint ID & Detection Receipt\n3. Complaint Status & Progress"| User

    Authority -->|"1. Authority Login Credentials\n2. Status Updates (Pending/In Progress/Resolved)\n3. Crew Assignment, Notes & Export Request"| System
    System -->|"1. Authentication Verification\n2. Dashboard Analytics & Defect KPIs\n3. Case File Dossier & CSV Export"| Authority

    classDef entity fill:#E2E8F0,stroke:#0F172A,stroke-width:2px,color:#0F172A,font-weight:bold;
    classDef process fill:#DBEAFE,stroke:#1D4ED8,stroke-width:3px,color:#1E3A8A,font-weight:bold;
    class User,Authority entity;
    class System process;
```

### Level 1: Subsystem Process Decomposition
Level 1 decomposes Process `0.0` into 5 internal processes and 2 data stores.

> **Critical Architectural Principle (M.Sc. Viva Defense)**:
> **YOLOv8 is an internal processing unit (`Process 3.0`), NOT an external entity.** External entities exist outside the system boundary. Because the YOLOv8 neural network inference runs natively on the application server via `detector.py` to mathematically transform raw image arrays into bounding boxes and confidence scores, it is strictly modeled as an internal process.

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

### Process Matrix & Data Flow Traceability:
- **1.0 User Management**: Validates credentials against `D1 (users)`.
- **2.0 Complaint Submission**: Receives user photo upload, GPS coordinates, and road metadata.
- **3.0 YOLOv8 Road Damage Detection**: Internal deep neural network single-pass forward inference classifying pavement distress (potholes, alligator cracks, longitudinal/transverse cracks, waterlogging) with confidence scores and pixel bounding boxes.
- **4.0 Complaint Management**: Generates tracking reference ID (`RDM-YYYYMMDD-XXXXXX`), commits record to `D2 (complaints)`, and powers the public tracking progress stepper.
- **5.0 Authority Management**: Provides PWD engineers with KPI dashboard analytics, work order status transitions (`Pending` &rarr; `In Progress` &rarr; `Resolved`), maintenance crew assignments, and CSV exports.

---

## 5. Explanation of YOLOv8
**YOLO (You Only Look Once)** is a state-of-the-art family of real-time single-stage object detection models. This project utilizes **YOLOv8** developed by Ultralytics.

### Key Architectural Concepts:
1. **Single-Stage Detection**:
   Unlike two-stage detectors (e.g., Faster R-CNN) that generate region proposals first and then classify them, YOLOv8 processes the entire image in a single forward pass through the neural network. This allows extremely fast inference speeds suitable for responsive web applications.
2. **Backbone (CSPDarknet + C2f)**:
   The feature extraction backbone uses Cross-Stage Partial connections combined with **C2f** (Cross-Stage Partial with two convolutions) modules. C2f modules split feature channels, pass them through bottleneck layers, and concatenate them, ensuring rich gradient flow while remaining computationally lightweight.
3. **Neck (Path Aggregation Network - PANet)**:
   The neck combines features from different depths of the backbone (Feature Pyramid Network + PANet). This multi-scale feature fusion allows YOLOv8 to detect both fine, thin cracks (high-resolution, shallow features) and large road potholes or standing water pools (low-resolution, deep semantic features).
4. **Head (Anchor-Free Decoupled Head)**:
   Earlier YOLO versions relied on predefined anchor box ratios. YOLOv8 utilizes an **anchor-free** design:
   - It directly predicts the distance from the center of an object to its bounding box boundaries $[l, r, t, b]$.
   - It **decouples** the classification head (predicting *what* the defect is) from the regression head (predicting *where* the bounding box is), significantly improving convergence and localization accuracy.
5. **Loss Functions**:
   - **CIoU (Complete Intersection-over-Union)** and **DFL (Distribution Focal Loss)** for bounding box regression.
   - **BCE (Binary Cross-Entropy)** for multi-class classification.

---

## 6. Bounding-Box Explanation

### Coordinates and Format
A bounding box defines the spatial boundary of a detected road defect.
In this project, bounding boxes are represented in absolute pixel coordinates:
$$\text{bbox} = [x_1, y_1, x_2, y_2]$$
- $(x_1, y_1)$: Top-left corner coordinates of the defect boundary.
- $(x_2, y_2)$: Bottom-right corner coordinates of the defect boundary.
- Width: $W_{\text{box}} = x_2 - x_1$
- Height: $H_{\text{box}} = y_2 - y_1$
- Area: $\text{Area}_{\text{box}} = W_{\text{box}} \times H_{\text{box}}$

### Confidence Score
Each bounding box carries an associated model confidence score $C \in [0.0, 1.0]$, representing the network's estimated probability that the enclosed region contains the designated defect class. In the application, this is formatted as a percentage:
$$\text{Confidence (\%)} = \text{round}(C \times 100, 1)$$

### Intersection-over-Union (IoU) & Non-Maximum Suppression (NMS)
When multiple overlapping bounding boxes detect the same defect, **Non-Maximum Suppression (NMS)** eliminates duplicates using **Intersection-over-Union (IoU)**:
$$\text{IoU}(A, B) = \frac{\text{Area}(A \cap B)}{\text{Area}(A \cup B)} = \frac{\text{Area}(A \cap B)}{\text{Area}(A) + \text{Area}(B) - \text{Area}(A \cap B)}$$
If two candidate boxes have an $\text{IoU} > 0.35$, the lower-confidence candidate is suppressed, leaving a single clean bounding box around the distress region.

### Severity Assessment Formula
The system assesses severity based on the relative footprint of the defect within the image:
$$\text{Area Percentage} = \left(\frac{\text{Area}_{\text{box}}}{\text{Area}_{\text{image}}}\right) \times 100\%$$
- **Critical Severity**: Pothole or Waterlogging $> 6\%$ of frame area or confidence $> 85\%$; Alligator crack $> 8\%$ of frame.
- **High Severity**: Pothole or Waterlogging; Alligator crack $> 3\%$; Linear crack spanning $> 40\%$ width/height.
- **Medium Severity**: Alligator cracks or linear cracks with moderate footprint.
- **Low Severity**: Minor hairline surface fractures.

### Color-Coded Visual Tagging
Pillow (`ImageDraw`) outlines bounding boxes using standardized high-contrast colors:
- **Pothole (D40)**: Bright Red (`#E63946`) &mdash; urgent structural cavity.
- **Waterlogging / Stagnant Water (D30)**: Cyan Blue (`#0096D6`) &mdash; drainage blockage hazard.
- **Alligator Crack (D20)**: Orange (`#F77F00`) &mdash; pavement base fatigue.
- **Longitudinal Crack (D00)**: Purple (`#7209B7`) &mdash; traffic-direction linear joint fracture.
- **Transverse Crack (D10)**: Amber Yellow (`#FCBF49`) &mdash; thermal shrinkage crack.

---

## 7. GPS and Geotag Explanation
Precise geographic location is critical for municipal road repair dispatch.

### Mechanism:
1. **HTML5 Geolocation API**:
   When the user clicks `"Use GPS Location"`, the browser executes:
   ```javascript
   navigator.geolocation.getCurrentPosition(successCallback, errorCallback, {
       enableHighAccuracy: true,
       timeout: 10000
   });
   ```
2. **Coordinate Representation**:
   Coordinates are captured as 64-bit floating-point numbers in decimal degrees:
   - Latitude ($\phi$): North/South position $(-90.0^{\circ} \text{ to } +90.0^{\circ})$.
   - Longitude ($\lambda$): East/West position $(-180.0^{\circ} \text{ to } +180.0^{\circ})$.
   - Storing 6 decimal places yields approximately $\sim 0.11\text{ meters}$ ground resolution, which accurately pinpoints a pothole to the exact road lane.
3. **Reverse Geocoding (OpenStreetMap Nominatim)**:
   Coordinates are passed to OpenStreetMap's Nominatim REST API via asynchronous HTTP fetch:
   ```
   https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lng}
   ```
   The JSON response extracts human-readable street names, neighborhoods, and cities, automatically populating the `Location / Street Address` input field.
4. **Fallback Handling**:
   If browser location access is denied or unavailable, users can simply click or drag the marker anywhere on the interactive map to automatically update latitude and longitude.

---

## 8. Interactive Map Explanation
The geographic visualization is built on **Leaflet.js** using **OpenStreetMap** tile layers:

1. **Client-Side Rendering**:
   Leaflet loads vector map tiles asynchronously via:
   ```javascript
   L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
       attribution: '&copy; OpenStreetMap contributors'
   }).addTo(map);
   ```
2. **Dynamic Marker Generation via REST API**:
   The public city map (`/map`) fetches geotagged complaints from the `/api/map-markers` endpoint:
   - Queries complaints where `latitude != 0.0` and `longitude != 0.0`.
   - Assigns color-coded circular pins based on resolution status:
     - **Red Pin (`#ef4444`)**: Pending review.
     - **Amber Pin (`#f59e0b`)**: In progress / assigned to repair crew.
     - **Green Pin (`#10b981`)**: Resolved / road restored.
3. **Interactive Popup Cards**:
   Clicking any marker displays a popup card featuring the complaint ID, defect thumbnail image from `/results/`, detected distress type, severity rating, location description, and a direct link to the real-time tracking dossier.
4. **Auto-Fit Bounds**:
   Uses `L.featureGroup` and `map.fitBounds()` to automatically frame all active city markers on page load.

---

## 9. Database Architecture (SQLite)
The application utilizes an embedded SQLite3 relational database (`road_damage.db`). SQLite was selected because it requires zero server configuration, provides ACID transactional compliance, and runs natively across all Python environments.

```mermaid
erDiagram
    COMPLAINTS ||--o{ ACTIVITY_LOGS : "tracks lifecycle"
    ADMINS ||--o{ ACTIVITY_LOGS : "logs actions by"
    
    COMPLAINTS {
        int id PK "Auto Increment"
        text complaint_id UK "RDM-YYYYMMDD-XXXXXX"
        text name "Reporter Name"
        text mobile "Phone Number"
        text email "Email Address"
        text location "Street Address"
        real latitude "GPS Latitude"
        real longitude "GPS Longitude"
        text road_type "City/Highway/Residential"
        text urgency "Normal/High/Critical"
        text description "Landmark Notes"
        text original_image "uploads/ filename"
        text annotated_image "results/ filename"
        text damage_type "Primary Defect"
        text severity "Critical/High/Medium/Low"
        real confidence "Confidence %"
        text detections_json "Bounding boxes JSON"
        text model_source "Engine Name"
        text status "Pending/In Progress/Resolved/Rejected"
        text priority "Normal/High/Emergency"
        text admin_notes "Official Remarks"
        text assigned_to "Maintenance Unit"
        text created_at "Submission Timestamp"
        text updated_at "Update Timestamp"
    }

    ADMINS {
        int id PK "Auto Increment"
        text username UK "admin"
        text password_hash "admin123"
        text role "Chief Municipal Engineer"
        text created_at "Creation Timestamp"
    }

    ACTIVITY_LOGS {
        int id PK "Auto Increment"
        text complaint_id "Related Complaint CID"
        text action "Status Transition / Submission"
        text actor "Reporter / Administrator"
        text notes "Remark Text"
        text timestamp "Event Timestamp"
    }
```

### Key Relational Features:
- **JSON Serialization**: Bounding-box detections are serialized using `json.dumps()` and stored in `detections_json`, allowing dynamic lists of multiple bounding boxes per image without requiring complex join tables.
- **Audit Logging**: The `activity_logs` table records every lifecycle event (`Complaint Submitted`, `Status Changed: Pending -> In Progress`, etc.), enabling an immutable audit trail for verification.
- **Thread Safety & Row Factory**: Connections utilize `conn.row_factory = sqlite3.Row`, enabling dictionary-style access (`row['location']`) while retaining index performance.

---

## 10. Admin Workflow
The administrative authority portal is restricted to municipal road engineers (`admin` / `admin123`):

1. **Authentication (`/admin-login`)**:
   Enforces session-based authentication via Flask's `@admin_required` decorator. Unauthenticated requests are rejected and redirected.
2. **Dashboard KPI Analytics (`/admin`)**:
   Computes summary statistics in real-time:
   - Total complaints, pending review, active in repair, resolved, and critical priority count.
   - **Chart.js** Doughnut chart showing resolution status breakdown.
   - **Chart.js** Bar chart showing frequency distribution across damage categories.
3. **Multi-Criteria Filter & Search**:
   Supports dynamic parameterized SQL filtering by:
   - Status (`All`, `Pending`, `In Progress`, `Resolved`, `Rejected`).
   - Severity (`All`, `Critical`, `High`, `Medium`, `Low`).
   - Keyword text search matching complaint ID, reporter name, location, or defect category.
4. **Case File Dossier (`/admin/complaint/<id>`)**:
   Displays full-resolution original vs. annotated inspection photos, exact bounding-box coordinates table, and work order controls to assign maintenance units, set priority, update status, and record notes.
5. **CSV Export (`/admin/export-csv`)**:
   Generates a RFC 4180-compliant CSV report with full complaint metadata, suitable for import into Excel, GIS software, or municipal progress meetings.

---

## 11. Limitations
In the spirit of honest academic integrity, the system has the following documented real-world limitations:
1. **2D Depth Ambiguity**:
   Standard monocular RGB images cannot directly measure pothole depth (vertical depression in centimeters) or asphalt volume. While area footprint and contrast provide strong severity heuristics, true 3D volumetric analysis requires stereo vision, depth sensors, or mobile LiDAR.
2. **Environmental & Lighting Variability**:
   Computer vision models are sensitive to extreme environmental conditions:
   - Night photography with poor illumination or high camera noise.
   - Heavy shadow patterns cast by roadside trees or buildings that resemble crack contours.
   - Standing water covering an asphalt surface may obscure the underlying pothole depth.
3. **Inference Latency on CPU**:
   On standard student hardware without dedicated CUDA GPUs, inference runs via CPU taking $\sim 200 - 500\text{ ms}$ per static image. While entirely sufficient for web form submissions, real-time 60 FPS continuous dashcam video processing requires GPU acceleration (TensorRT / CUDA).
4. **GPS Drift in Urban Canyons**:
   HTML5 Geolocation relies on mobile cellular, Wi-Fi SSID triangulation, and GPS satellite locks. In dense urban areas surrounded by tall concrete high-rises, GPS drift can deviate by $10 - 20\text{ meters}$, necessitating manual pin refinement on the Leaflet map.

---

## 12. Future Enhancements
For future M.Sc. dissertation extensions or production deployment, the following enhancements are recommended:
1. **Continuous Video & Dashcam Stream Processing**:
   Extend the detector to process live dashcam video feeds ($mp4/rtsp$) with ByteTrack/DeepSORT object tracking to prevent duplicate counting of the same defect across successive video frames.
2. **Edge Deployment (Mobile & Embedded)**:
   Export the trained YOLOv8 model to **ONNX** or **TensorFlow Lite (TFLite)** to run real-time on-device inference on Android/iOS smartphones or Raspberry Pi / NVIDIA Jetson Nano dashcam units mounted on municipal patrol vehicles.
3. **Automated Notification Gateway**:
   Integrate Twilio (SMS) and SendGrid (Email) webhooks to automatically notify users when their complaint status transitions (e.g., alert sent when maintenance crew is assigned and when road repair is completed).
4. **3D Volumetric Defect Measurement**:
   Incorporate Structure from Motion (SfM) or smartphone ToF (Time of Flight) LiDAR sensors to measure pothole cubic volume, automatically calculating the metric tons of asphalt patch material required for restoration.
5. **Pavement Condition Index (PCI) Aggregation**:
   Aggregate localized distress frequency into ASTM D6433 Pavement Condition Index scores per street segment to generate predictive road degradation heatmaps for long-term municipal capital planning.

---

## 13. Three Separate Portals Architecture (Ports 5001, 5002, 5003)

To ensure enterprise-grade security, clear separation of concerns, and role-based access control (RBAC), the system is deployed as **three distinct, independently listening web applications** sharing a central database:

| Portal | URL & Port | Target User Group | Permitted Operations | Restricted / Prohibited Actions |
| :--- | :--- | :--- | :--- | :--- |
| **Citizen User Portal** | `http://127.0.0.1:5001` | Public Residents & Road Users | User registration, login, road defect reporting (photo + GPS + YOLO/CV detection), personal complaint tracking stepper, and live defect map. | Cannot access municipal review, work order assignment, or department repair logs (HTTP 403 Access Denied). |
| **Municipal Authority Admin Portal** | `http://127.0.0.1:5002` | Municipal Engineers & PWD Admins (`admin` / `admin123`) | Central KPI analytics, reviewing submitted complaints & AI bounding boxes, assigning work orders to Roadways Department with unique ticket numbers (`TKT-YYYY-XXXXX`), CSV export. | Cannot file public complaints or artificially mark repairs as resolved without department execution (HTTP 403 Access Denied). |
| **Roadways Department Portal** | `http://127.0.0.1:5003` | Roadways Operations & Repair Teams (`roadways` / `roadways123`) | Viewing department-assigned complaints, recording field inspection measurements, initiating repair (`In Progress`), and confirming completion with mandatory remarks & photos (`Resolved`). | Cannot access municipal administrative settings or submit public complaints (HTTP 403 Access Denied). |

### Startup Commands:
* **Start All Three Portals Simultaneously**: Double-click `start_all_portals.bat` or run:
  ```powershell
  python run_all.py
  ```
* **Start Citizen User Portal Only (Port 5001)**:
  ```powershell
  python run_user.py
  ```
* **Start Municipal Admin Portal Only (Port 5002)**:
  ```powershell
  python run_admin.py
  ```
* **Start Roadways Department Portal Only (Port 5003)**:
  ```powershell
  python run_agency.py
  ```

