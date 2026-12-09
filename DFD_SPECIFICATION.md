# Data Flow Diagram (DFD) Specification
## AI-Based Road Damage Detection and Reporting System
**Academic Review & Viva Presentation Guide (M.Sc. Computer Science / AI)**

---

## 1. Introduction & DFD Standards

A **Data Flow Diagram (DFD)** is a graphical representation of the "flow" of data through an information system, modeling its process aspects. In software engineering and academic project reviews, DFDs must adhere to standard structured analysis notations (such as **Yourdon & DeMarco** or **Gane & Sarson**).

### Standard Notation Elements:
1. **External Entities (Terminators)**:
   - **Representation**: Rectangles with double borders or shaded boxes.
   - **Definition**: People, organizations, or external systems outside the boundary of the application that supply data (sources) or receive data (sinks).
   - **System Entities**:
     - `User`: Public citizen reporting road distresses and tracking repair status.
     - `Authority`: Municipal engineers, public works departments (PWD), and system administrators.
2. **Processes**:
   - **Representation**: Circles or rounded rectangles divided into a process identifier and descriptive action name.
   - **Definition**: Internal software units that receive incoming data flows, transform the data, and generate outgoing data flows.
   - **Critical Academic Note**: Internal algorithms, machine learning models, and computer vision pipelines (such as **YOLOv8**) are **internal transformations**, *never* external entities.
3. **Data Stores (Databases)**:
   - **Representation**: Open-ended rectangles (two parallel lines: `[===]`) with a store identifier (`D1`, `D2`).
   - **Definition**: Persistent data repositories (e.g. SQLite database tables). Data stores cannot communicate directly with external entities or other data stores; all access must be mediated by a process.
4. **Data Flows**:
   - **Representation**: Directed arrows labeled with clear noun phrases.
   - **Definition**: Data packets transferred between entities, processes, and stores.

---

## 2. Level 0 Data Flow Diagram (Context Diagram)

The **Context Diagram** establishes the boundary of the entire software system, showing all external interactions between the system as a single high-level process bubble (`0.0`) and external entities.

![Level 0 Context Diagram](C:/Users/user/.gemini/antigravity/brain/8338d585-6453-4723-837d-b4250741f839/dfd_level_0_context_diagram.png)

### Mermaid Representation: Level 0 DFD

```mermaid
flowchart LR
    %% External Entities
    User["EXTERNAL ENTITY:\nUSER\n(Public Citizen / Reporter)"]
    Authority["EXTERNAL ENTITY:\nAUTHORITY\n(Municipal Admin / PWD)"]

    %% Central Process Bubble
    System((0.0\nAI-Based Road Damage\nDetection and Reporting System))

    %% Data Flows: User <--> System
    User -->|"1. Registration / Login Details\n2. Road Image, GPS & Description\n3. Track Request (Complaint ID)"| System
    System -->|"1. Authentication Status\n2. Complaint ID & Detection Receipt\n3. Complaint Status & Progress"| User

    %% Data Flows: Authority <--> System
    Authority -->|"1. Admin Credentials\n2. Status Updates (Pending/In Progress/Resolved)\n3. Crew Assignment, Notes & Export Request"| System
    System -->|"1. Authentication Verification\n2. Dashboard Analytics & Defect KPIs\n3. Case File Dossier & CSV Export"| Authority

    %% Styling
    classDef entity fill:#E2E8F0,stroke:#0F172A,stroke-width:2px,color:#0F172A,font-weight:bold;
    classDef process fill:#DBEAFE,stroke:#1D4ED8,stroke-width:3px,color:#1E3A8A,font-weight:bold;
    class User,Authority entity;
    class System process;
```

### Context Diagram Data Flow Breakdown:
- **User to System Inputs**:
  - `Login / Registration Details`: Email, mobile, password, name.
  - `Road Image, GPS & Description`: Monocular JPG/PNG photo, GPS decimal latitude and longitude coordinates, road classification, urgency level.
  - `Track Request`: Unique Complaint Reference ID (`RDM-YYYYMMDD-XXXXXX`).
- **System to User Outputs**:
  - `Authentication Status`: Session state and user account profile.
  - `Complaint ID & Detection Receipt`: Immediate visual verification dossier showing side-by-side original and YOLOv8 annotated image, defect category, severity rating, confidence percentage, and tracking ID.
  - `Complaint Status & Progress`: Current 5-stage lifecycle state (*Submitted &rarr; AI Verified &rarr; Municipal Review &rarr; Repair In Progress &rarr; Restored*), assigned maintenance unit, and official engineer remarks.
- **Authority to System Inputs**:
  - `Admin Credentials`: Username and password for secure municipal session login.
  - `Status Updates`: Transitioning work order states (*Pending &rarr; In Progress &rarr; Resolved / Rejected*).
  - `Crew Assignment, Notes & Export Request`: Maintenance ward allocation, field notes, and CSV data requests.
- **System to Authority Outputs**:
  - `Authentication Verification`: Authorized session token and administrator privileges.
  - `Dashboard Analytics & Defect KPIs`: Real-time summary statistics, status distribution donut charts, and defect frequency bar charts.
  - `Case File Dossier & CSV Export`: Detailed side-by-side inspection view, bounding box coordinates table, and downloadable RFC 4180 CSV reports.

---

## 3. Level 1 Data Flow Diagram (Detailed Subsystem Decomposition)

The **Level 1 DFD** decomposes Process `0.0` into **5 discrete functional sub-processes** and **2 persistent relational data stores**, mapping the complete internal life cycle of a road distress report.

![Level 1 Subsystem DFD](C:/Users/user/.gemini/antigravity/brain/8338d585-6453-4723-837d-b4250741f839/dfd_level_1_detailed_diagram.png)

### Mermaid Representation: Level 1 DFD

```mermaid
flowchart TD
    %% External Entities
    User["EXTERNAL ENTITY:\nUSER\n(Citizen / Reporter)"]
    Authority["EXTERNAL ENTITY:\nAUTHORITY\n(Municipal Admin / PWD)"]

    %% Data Stores
    D1[("D1 | User Database (users)")]
    D2[("D2 | Complaint Database (complaints & logs)")]

    %% Processes
    P1(("1.0\nUser\nManagement"))
    P2(("2.0\nComplaint\nSubmission"))
    P3(("3.0\nYOLOv8 Road\nDamage Detection\n(Internal AI Engine)"))
    P4(("4.0\nComplaint\nManagement"))
    P5(("5.0\nAuthority\nManagement"))

    %% Flows: User Management
    User -->|"Login Details / Registration Data"| P1
    P1 -->|"Auth Status & Profile Info"| User
    P1 -->|"Store New User Profile"| D1
    D1 -->|"Verify User Credentials"| P1

    %% Flows: Complaint Submission & Detection
    User -->|"Road Image, GPS & Description"| P2
    P2 -->|"Road Image (RGB Array / File)"| P3
    P2 -->|"Complaint Details (Reporter Info, GPS, Road Type, Urgency)"| P4
    P3 -->|"Detection Result (Damage Type, Severity, Confidence %, Bounding Boxes)"| P4

    %% Flows: Complaint Management & Persistence
    P4 -->|"Store Complaint Record & Activity Log"| D2
    D2 -->|"Fetch Complaint Data & History"| P4
    P4 -->|"Complaint ID & Detection Receipt"| User
    User -->|"Track Request (Complaint ID)"| P4
    P4 -->|"Complaint Status & Timeline Progress"| User

    %% Flows: Authority Management
    Authority -->|"Authority Login Credentials"| P5
    P5 -->|"Auth Status & Privileges"| Authority
    Authority -->|"Work Order Updates (Status, Crew, Notes)"| P5
    P5 -->|"Query Complaints, Metrics & Audit Logs"| D2
    D2 -->|"Complaint Records & Analytics Data"| P5
    P5 -->|"Update Status, Crew & Audit Log"| D2
    P5 -->|"Dashboard KPIs, Case Dossiers & CSV Export"| Authority

    %% Styling
    classDef entity fill:#E2E8F0,stroke:#0F172A,stroke-width:2px,color:#0F172A,font-weight:bold;
    classDef proc fill:#EFF6FF,stroke:#1D4ED8,stroke-width:2px,color:#1E3A8A,font-weight:bold;
    classDef aiproc fill:#FAF5FF,stroke:#7E22CE,stroke-width:3px,color:#581C87,font-weight:bold;
    classDef store fill:#ECFDF5,stroke:#047857,stroke-width:2px,color:#064E3B,font-weight:bold;

    class User,Authority entity;
    class P1,P2,P4,P5 proc;
    class P3 aiproc;
    class D1,D2 store;
```

---

## 4. Subsystem & Data Flow Specification Matrix

| Component ID | Component Name | Notation Type | Input Data Flows | Internal Transformation Logic | Output Data Flows |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **User** | Public Reporter | External Entity | Auth Status, Complaint ID, Detection Receipt, Status Timeline | Citizen reporting road surface distresses | Login Credentials, Road Photo, GPS Location, Defect Details, CID Query |
| **Authority** | Municipal Admin / PWD | External Entity | Auth Status, Dashboard KPIs, Case File Dossier, CSV Reports | Municipal engineers overseeing repairs | Admin Login, Work Order Status, Crew Assignment, Notes |
| **1.0** | User Management | Internal Process | Login details, registration fields, credential records from D1 | Password hashing (PBKDF2/Werkzeug), session creation, credential validation | Session status & profile to User; User credentials to D1 |
| **2.0** | Complaint Submission | Internal Process | Road image file, GPS coordinates, road type, urgency from User | File validation (16MB max, JPG/PNG), coordinate decimal degrees normalization | Road image to 3.0 (Inference); Metadata to 4.0 |
| **3.0** | YOLOv8 Road Damage Detection | Internal Process (AI) | Road image RGB array / file path from 2.0 | Single-pass CSPDarknet CNN forward inference, NMS suppression, severity heuristic | Detection Result (Class, Bounding Boxes, Severity, Confidence %) to 4.0 |
| **4.0** | Complaint Management | Internal Process | Metadata from 2.0; Detection result from 3.0; Track query from User; Records from D2 | Unique CID generation (`RDM-YYYYMMDD-XXXXXX`), database transaction, status timeline staging | Complaint ID & Receipt to User; Write to D2; Read from D2; Status to User |
| **5.0** | Authority Management | Internal Process | Admin credentials, status updates, crew assignments from Authority; Data from D2 | Real-time KPI aggregation, Chart.js metrics, dynamic SQL filtering, CSV file compilation | Dashboard KPIs & Dossiers to Authority; Status updates to D2; CSV export |
| **D1** | User Database (`users`) | Data Store | User registration record (name, email, mobile, password_hash) | Persistent relational SQLite storage | User verification record & profile details to 1.0 |
| **D2** | Complaint Database (`complaints`, `activity_logs`) | Data Store | Complaint records (geotags, bounding boxes, status) & audit logs | Persistent relational SQLite storage | Complaint queries, tracking dossiers, metrics, and audit history |

---

## 5. M.Sc. Viva Defense Guide & Examiner FAQ

### Q1: Why is YOLOv8 represented as an internal process rather than an external entity?
> **Answer:** According to structured systems analysis (Yourdon & DeMarco standards), **External Entities** represent autonomous external actors that exist *outside* the boundary of the system under review (e.g., human citizens or external banking gateways). In this project, the YOLOv8 deep learning model is not a third-party cloud API; it is an internal single-stage convolutional neural network running natively on the web server runtime inside `detector.py`. Because it takes input data (an image array), performs an internal mathematical transformation (feature extraction, bounding box regression, and softmax classification), and outputs structured data (labels, confidence, coordinates), it strictly satisfies the criteria of an **Internal Process (Process 3.0)**.

### Q2: Why are User Data and Complaint Data split into two distinct data stores (D1 and D2)?
> **Answer:** This adheres to the software engineering principle of **Separation of Concerns (SoC)** and relational database normalization:
> - **D1 (User Database - `users` table)** manages user authentication, account identity, and hashed credentials.
> - **D2 (Complaint Database - `complaints` & `activity_logs` tables)** manages transactional civic service records, GPS coordinates, serialized bounding boxes (`detections_json`), and immutable lifecycle audit entries.
> Isolating these stores minimizes data coupling, simplifies user privacy compliance, and allows independent indexing and schema migrations.

### Q3: Can an External Entity communicate directly with a Data Store?
> **Answer:** No. That is a violation of fundamental DFD syntax. An external entity can never read or write directly to a data store. All persistent state access must pass through a processing unit (e.g., `1.0 User Management` or `4.0 Complaint Management`) that enforces authentication, parameter validation, input sanitization, and business logic before accessing storage.

### Q4: How does data flow between Process 2.0 (Complaint Submission) and Process 4.0 (Complaint Management)?
> **Answer:** Process 2.0 validates the incoming payload (image file, GPS coordinates, reporter information, and road type). It branches the data: the raw image array is passed to Process 3.0 (YOLOv8 Detection) for neural network inference, while the complaint metadata is forwarded directly to Process 4.0. Once Process 3.0 completes its forward pass, it outputs the detection results to Process 4.0, which binds the metadata and AI results together, generates a unique Complaint Reference ID (`RDM-YYYYMMDD-XXXXXX`), and writes the consolidated record to D2.

---

## 6. Generated Visual Assets & Artifacts

All diagrams and presentation materials are located in the project root:

| File Name | Description | Format |
| :--- | :--- | :--- |
| `dfd_level_0_context_diagram.png` | Level 0 Context Diagram (300 DPI High-Resolution) | PNG Image |
| `dfd_level_0_context_diagram.svg` | Level 0 Context Diagram (Scalable Vector Graphic) | Vector SVG |
| `dfd_level_1_detailed_diagram.png` | Level 1 Subsystem DFD (300 DPI High-Resolution) | PNG Image |
| `dfd_level_1_detailed_diagram.svg` | Level 1 Subsystem DFD (Scalable Vector Graphic) | Vector SVG |
| `DFD_Presentation_MSc_Review.pptx` | Complete 6-Slide 16:9 Presentation Deck for Viva | PowerPoint (.pptx) |
| `dfd_visualizer.html` | Interactive Web Visualizer with Pan/Zoom & Export | HTML / JS / SVG |
