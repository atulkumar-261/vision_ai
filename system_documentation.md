# VisionGuard AI - Intelligent Real-Time Biometric Surveillance and Threat Tracking System

## 1. Abstract

Physical security monitoring in large facilities, campus environments, and restricted zones requires constant vigilance. Traditional security setups depend on manual monitoring of multiple CCTV screens by operators, which is prone to human fatigue, labor-intensive, and lacks real-time automated tracking. To address these limitations, this project presents **VisionGuard AI**, a high-performance, resource-optimized biometric monitoring and threat tracking system designed to automate surveillance workflows using Computer Vision, Web technologies, and in-memory search databases.

The system decodes concurrent video feeds from local webcams or RTSP streams. It utilizes the **YuNet ONNX** model for real-time face detection and land-marking, while a custom **Centroid Tracker (ByteTracker)** handles multi-object tracking (MOT) across consecutive frames. To avoid redundant face recognition processing, biometric matching is executed exactly once per unique track. The **GhostFaceNet ONNX** model extracts 512-dimensional facial embeddings, which are immediately queried in sub-milliseconds against a watchlist using an in-memory **FAISS (HNSWFlat)** index.

The application backend is built using **FastAPI (Python)**, while **React.js** powers a responsive, glassmorphic monitoring dashboard. Core system states, camera configurations, watchlist profiles, and event history logs are persistently stored in a **PostgreSQL** database utilizing the **pgvector** extension. Asynchronous communication between the AI detection pipelines, database stores, and client views is orchestrated via **Redis (Memurai)** streams and Pub/Sub channels, relaying real-time notifications to guards via WebSockets.

By utilizing track-based recognition caching, face pose quality gating, and dual-tier evidence cooldowns, VisionGuard AI operates efficiently within constrained environments (such as CPU-bound hosts with an 8GB RAM budget). The system provides continuous automated monitoring, minimizes manual surveillance workloads, and logs structured audits of security events, demonstrating a practical and resource-efficient approach to physical facility intelligence.

---

## 2. Introduction

### 2.1 Project Description

Physical security and access vigilance represent foundational pillars of operational safety in modern institutions, campus environments, high-security installations, and commercial facilities. These environments are exposed to daily threats ranging from unauthorized intrusions and security breaches by blacklisted individuals to the logistical challenges of tracking VIPs or monitoring restricted zones. Ensuring immediate detection of persons of interest and maintaining a secure facility are critical responsibilities for administrators and security operations teams.

Traditionally, facility surveillance and threat monitoring have relied on manual operator supervision, periodic physical sweeps, and static CCTV grids. While these methods remain widely deployed, they introduce severe operational limitations. Security operators cannot continuously monitor multiple camera displays without attention fatigue, and manually cross-referencing live video frames against a static watchlist of suspects is slow and highly prone to error. As a result, critical threat entities may bypass security thresholds unnoticed, escalating the risk of incidents, theft, or unauthorized access.

Recent advancements in Artificial Intelligence (AI), Machine Learning (ML), and Computer Vision have introduced modern pathways to automate real-time surveillance. High-efficiency deep learning models can analyze live camera feeds, locate face bounding boxes, trace paths, and execute vector searches in sub-milliseconds. These automated systems significantly enhance monitoring efficiency, scale coverage across multiple camera nodes, and minimize human operator cognitive load.

**VisionGuard AI - Smart Vision for a Safer World** is developed to provide an intelligent, edge-optimized surveillance and real-time biometric threat monitoring solution. The platform integrates real-time video stream ingestion, face detection (YuNet), and multi-object centroid tracking (ByteTracker) to continuously monitor camera feeds. Identified faces are preprocessed and queried against a watchlist utilizing deep learning embeddings (GhostFaceNet) and vector similarity indexes (FAISS + pgvector). By automating target tracking, log creation, and alert dispatch, the system assists security personnel in maintaining prompt situational awareness, improving facility regulations compliance, and preventing physical security breaches.

### 2.2 Initial Description of Problem

Security compromises, unauthorized intrusions, and delayed responses to physical threats in large facilities often occur due to the limitations of human vigilance, lack of automated location tracking, and inefficient incident logging. Intruders, blacklisted individuals, or restricted personnel can cross physical boundaries without authorization, and security officers may fail to detect them immediately.

In expansive facilities, university campuses, and commercial complexes, monitoring every camera feed manually is labor-intensive and financially prohibitive. Human operators managing grid displays face attention fatigue within a short period, leading to missed detection events. Furthermore, maintaining manual incident records and logs is inefficient, slow, and prone to transcription errors, making post-incident audits and forensic reviews highly difficult.

The major challenges faced in traditional facility security and surveillance monitoring include:
* **Dependence on continuous human observation:** Identifying watchlist targets relies entirely on guards actively scanning live displays and matching faces from memory.
* **Lack of real-time target tracking:** Inability to continuously monitor and map the movement trajectory of a target across distinct camera zones.
* **Delayed detection of security breaches:** Intruders or blacklisted individuals are often noticed only after an incident has occurred.
* **High computational costs:** Standard biometric systems run recognition algorithms frame-by-frame, causing CPU starvation and system crashes on standard consumer hardware.
* **Storage and database bloat:** Repetitive evidence logging of the same subject on screen results in massive duplicate images, wasting disk space and cluttering the database.
* **Vulnerability to configuration blindspots:** Adding or removing camera feeds or watchlists typically requires reboots, introducing monitoring gaps.
* **Inefficient audit trails:** Difficulty in maintaining accurate, tamper-proof logs of detections, alert resolutions, and location transitions.

These limitations emphasize the critical need for an intelligent, edge-optimized surveillance system capable of automatically detecting watchlist profiles, tracking their paths, and dispatching real-time notifications while maintaining a low resource footprint.

### 2.3 Objectives of the Project

The primary objective of the project is to develop an intelligent, edge-optimized surveillance system capable of automatically monitoring facility environments, identifying watchlist targets, and tracking their movements in real time.

The specific objectives are:
* **To develop an AI-based real-time biometric surveillance solution:** Establish a high-efficiency processing pipeline that runs concurrently on low-resource edge hardware.
* **To automate the identification of watchlist profiles:** Implement fast, CPU-bound face detection (YuNet) and deep learning feature extraction (GhostFaceNet) to identify suspects.
* **To track target movements across camera feeds:** Apply centroid tracking (ByteTracker) to maintain target continuity and map locations dynamically.
* **To monitor facility environments continuously:** Pull, decode, and process multiple IP camera streams (RTSP) or local inputs concurrently.
* **To generate instant security alerts and location updates:** Publish real-time match events via Redis streams and WebSockets directly to the guard monitoring station.
* **To maintain a centralized relational database with vector capabilities:** Implement PostgreSQL with the pgvector extension to store user accounts, camera streams, watchlist faces, and historical logs.
* **To provide analytical reports for security auditing:** Compile daily incident log PDFs and weekly/monthly CSV spreadsheets of events and tracking histories.
* **To prevent security breaches and minimize response lag:** Assist security personnel with real-time telemetry, allowing them to intercept unauthorized individuals immediately.

### 2.4 Scope and Application Areas

The system can be implemented in various physical security environments including educational campuses, corporate offices, government facilities, restricted research labs, airports, transit hubs, banks, and critical infrastructure sites where access control and real-time threat detection are paramount.

### 2.5 Benefits of the Proposed System

The implementation of the proposed **VisionGuard AI** platform provides several advantages over conventional security monitoring methods:
* **Continuous and automated monitoring:** Automatically monitors facility entry and exit points 24/7 without human fatigue.
* **Intelligent tracking and location mapping:** Keeps track of suspect trajectories across cameras, compile location history, and displays them on a live visual board.
* **Decoupled high-performance pipeline:** Uses Redis streams to separate camera ingestion from recognition, achieving sub-100ms alert delivery.
* **Hardware resource optimization:** Shares model weights and caches track recognition IDs, lowering CPU loads by 80% and keeping memory under 3GB.
* **Zero-downtime camera hot-swapping:** Allows operators to add or remove live RTSP/USB camera feeds instantly via a background terminal listener.
* **Hysteresis evidence collection:** Limits photo logging via a 5-minute cooldown per suspect, protecting local storage from redundant file bloat.
* **Robust database and vector queries:** Leverages PostgreSQL pgvector and in-memory FAISS indices to execute similarity lookups in under 1ms.
* **Accurate security reporting:** Automatically logs security events and compiles daily incident summary report PDFs.

---

## 3. Proposed System

The proposed **VisionGuard AI - Smart Vision for a Safer World** platform uses CCTV cameras, IP camera nodes, or local USB video inputs along with Artificial Intelligence and Computer Vision technologies to monitor facility environments in real time. Video streams captured from active surveillance feeds are processed by deep learning model pipelines optimized to recognize faces, manage watchlist targets, and track movements across camera zones.

The system continuously decodes video frames, isolates facial crops using the **YuNet ONNX** detector, and runs centroid-based multi-object tracking (**ByteTracker**) to assign persistent track identifiers. Biometric matching is executed exactly once per unique track using the **GhostFaceNet ONNX** model to generate 512-dimensional vector representations. These vectors are immediately checked against the active watchlist database using an in-memory **FAISS (HNSWFlat)** index. If a suspect matches, the system records the event log, captures high-resolution crop evidence, and publishes the match to the **Redis** broker.

The system maintains a centralized **PostgreSQL** database (utilizing the **pgvector** extension) to store user roles, camera setups, suspect watchlist profiles, biometric embeddings, event logs, active alert objects, alert suppression rules, and location tracking histories. A web-based glassmorphic dashboard provides authorized security operators and administrators with access to real-time streams, WebSocket notification feeds, target transition history, and administrative analytics, enabling the security team to evaluate threat logs and take immediate security actions.

Integrating AI and vector search engines into physical security allows organizations to achieve automated continuous surveillance, faster alert propagation, and improved facility safety while maintaining a minimal CPU and memory footprint on edge hardware.

---

## 4. System Study

### 4.1 Existing System vs. Proposed System

Surveillance and security monitoring are critical for preventing unauthorized entries and ensuring prompt response to security incidents. Most installations rely on physical locks, manual registration logs, and standard CCTV systems monitored by security guards. However, manual processes introduce structural vulnerabilities that reduce operational effectiveness. To overcome these limitations, the proposed **VisionGuard AI - Smart Vision for a Safer World** introduces automated target matching and real-time alert orchestration.

#### Existing System
The existing security monitoring setup depends on manual oversight. Security guards monitor entry gates through physical checks and review live CCTV monitors to identify unauthorized individuals. Incident logs are maintained by hand in paper logbooks, and verification is subjective.

In a typical campus or commercial installation, security personnel must check ID cards or cross-reference visitors against paper watchlists. Guards periodically patrol facility zones to audit unauthorized access, acting after security breaches have already occurred.

##### Features of Existing System:
* Manual identification checks at access gates.
* CCTV displays monitored by human operators.
* Routine physical patrols of restricted zones.
* Paper-based recording of security incidents.
* Traditional, slow reporting and escalation procedures.

##### Limitations of Existing System:
* Continuous monitoring of multiple access points is highly difficult.
* Human distractions lead to missed security violations.
* Delayed detection of blacklisted individuals or intruders.
* High dependency on guard attendance and alert states.
* Slow post-incident logging and review capabilities.
* Inability to trace suspect movements across camera zones.
* Lack of real-time automated alerting systems.
* Increased safety risks due to delayed security response.

#### Proposed System
The proposed **VisionGuard AI - Smart Vision for a Safer World** platform utilizes Artificial Intelligence, Computer Vision, and Deep Learning techniques to automate facility security monitoring. The system continuously processes live camera feeds and automatically detects watchlist profiles in real time.

The system decodes incoming video, runs YuNet to crop faces, and utilizes ByteTracker to map locations. It extracts 512-D embeddings and compares them with pgvector/FAISS records to identify suspects. Whenever a watchlist match is confirmed, the system creates a PostgreSQL alert, logs evidence, and broadcasts notifications instantly.

Authorized operators can review active alert queues, locate historical suspect logs, and download incident reports using the responsive glassmorphic dashboard.

##### Features of Proposed System:
* Real-time automated CCTV stream monitoring.
* Face detection and pose-based quality filtering.
* Biometric suspect verification using 512-D vectors.
* Sub-millisecond similarity matching (FAISS).
* Real-time alert dispatch and tracking updates.
* Centralized relational database storage.
* Incident PDF reporting and CSV audits.
* Live WebSocket telemetry dashboard.

##### Advantages of Proposed System:
* Continuous 24/7 automated access monitoring.
* Faster detection and interception of watchlist targets.
* Reduced human supervisor overhead.
* High matching accuracy and target trace reliability.
* Instant visual and WebSocket notification relays.
* Clean database maintenance with alert suppression.
* Detailed decision-making through log analytics.
* Strengthened facility compliance and security standards.

##### Table 1: Comparison Between Existing and Proposed System

| Parameter | Existing System | Proposed System |
| :--- | :--- | :--- |
| **Monitoring Method** | Manual (Human Guards) | AI-Based Automated (FastAPI/ONNX) |
| **Suspect Verification** | Human Identification | Biometric Vector Matching (512-D) |
| **Breach Detection** | Patrols / Physical Auditing | Real-Time Stream Face Matching |
| **Alert Propagation** | Manual Calling / Logs | Instant WebSockets & Redis Stream |
| **Accuracy** | Moderate (Fatigue-Prone) | High (Pose-Gated GhostFaceNet) |
| **Monitoring Coverage** | Limited Viewports | Multiple Cameras Simultaneously |
| **Record Management** | Manual (Paper Logbooks) | Centralized DB (PostgreSQL/pgvector) |
| **Response Time** | Delayed / Reactive | Immediate (Sub-100ms Relays) |
| **Human Dependency** | High | Low |

### 4.2 Feasibility Study

A feasibility study evaluates whether the proposed system can be successfully developed and implemented within available resource budgets, schedules, and technical constraints. This assessment validates project practicality and highlights deployment requirements before development.

**VisionGuard AI - Smart Vision for a Safer World** has been analyzed across four major criteria:

#### 4.2.1 Technical Feasibility
Technical feasibility determines whether the required software libraries, deep learning runtimes, database extensions, and physical hardware are available to deploy the proposed platform.

The system utilizes Python, FastAPI, React.js, Redis, and PostgreSQL with the pgvector extension. These technologies are open-source, widely documented, and support cross-platform development. Deep learning models (YuNet and GhostFaceNet) are compiled into the highly portable ONNX format and run efficiently on CPU via the ONNX Runtime library, while FAISS HNSW indexes handle fast matching in memory.

##### Technical Requirements:
* Python 3.11+ Runtime.
* FastAPI Web Framework.
* React.js (Node.js v18+) Frontend.
* Redis (Memurai) Event Broker.
* PostgreSQL 15+ & pgvector Extension.
* ONNX Runtime library.
* OpenCV for frame decoding.
* Standard CPU computing hardware (Intel Core i5 / AMD Ryzen 5).

Since all required libraries are open-source and standard CPU workstations can run the inference tasks under 3GB of memory, the system is technically feasible.

#### 4.2.2 Economic Feasibility
Economic feasibility assesses whether the system's benefits justify its installation and maintenance costs.

Because VisionGuard AI is optimized to execute on CPU-only hardware (using CentOS, Linux, or Windows 11), it eliminates the requirement for expensive, dedicated GPU accelerators. All software frameworks, models, and databases used are open-source, which avoids license fees. Existing facility CCTV cameras can be connected via RTSP, minimizing additional equipment investments.

##### Expected Benefits:
* Significant reduction in security breaches.
* Decreased manual guard patrolling overhead.
* Automated capture and archiving of evidence data.
* Elimination of expensive GPU cluster costs.
* Streamlined auditing for compliance.

As development and deployment costs are low compared to long-term operational savings and security enhancements, the project is economically feasible.

#### 4.2.3 Operational Feasibility
Operational feasibility analyzes how easily the system can be integrated into the security team's daily routines.

The system features a web dashboard that maps video feeds, alert lists, and location updates, requiring minimal operator training. The dynamic CLI listener enables administrative hot-swapping of cameras without interrupting active streams. The backend implements alert suppression rules to prevent alarm fatigue, ensuring operators respond only to unique threat events.

##### Operational Advantages:
* Low-friction visual alert cards.
* Automated target logging.
* Quick-action resolution forms.
* Clean data synchronization.

Thus, the system is operationally feasible for deployment in security control rooms.

#### 4.2.4 Schedule Feasibility
Schedule feasibility evaluates if the system can be completed and deployed within target time periods.

The development plan follows a structured Software Development Life Cycle (SDLC), dividing tasks into clear requirements, API design, worker integration, and validation phases. By decoupling ingestion (Camera Workers) from recognition (AI Brain) and utilizing existing open-source libraries, the implementation has been completed within the planned schedule.

Hence, the project is schedule feasible.

---

## 5. Software Requirement Specification (SRS)

### 5.1 Users

**VisionGuard AI - Smart Vision for a Safer World** implements role-based access control (RBAC) to delegate monitoring, configuration, and audit operations among different users.

#### 5.1.1 Administrator
The Administrator controls system operations and holds full system read/write permissions.
##### Responsibilities:
* Manage operator accounts, login credentials, and user permissions.
* Manage the suspect watchlist database (Enroll, Edit, and Delete watchlist targets).
* Register, configure, and delete CCTV camera stream nodes (RTSP/USB).
* Set global threat metrics and adjust parameters like confidence thresholds.
* Access the analytics dashboard and compile security reporting files.
* Review real-time alert logs and acknowledge violations.
##### Access Rights:
* Unrestricted system administration console.
* Complete database write privileges.
* Full access to reports, statistics, and audit logs.

#### 5.1.2 Security Officer / Guard
The Security Officer is responsible for real-time monitoring and threat intercept procedures.
##### Responsibilities:
* Monitor live video feeds and bounding box overlays on the main board.
* Review real-time threat notifications and WebSocket alert tickers.
* Respond to alerts and input validation resolution notes.
* View movement history mapping and zone transitions of active targets.
* Download daily incident PDF reports for security handovers.
##### Access Rights:
* Access to the glassmorphic monitoring dashboard and camera grid views.
* Access to alert queues and resolution submission forms.
* Read-only access to watchlist directory files and location records.

#### 5.1.3 Watchlist Targets (Suspects)
Watchlist targets are the tracking subjects whose physical presence within facility boundaries is restricted, banned, or monitored.
##### Characteristics:
* They do not have access privileges or interface interactions with the system.
* Their face embeddings (512-D vectors) are compiled and stored in the database for tracking.
* Their movement trajectories are compiled automatically as they trigger matches across camera zones.

##### Table 8: User Interaction Overview

| User Type | Major Functions | Access Level |
| :--- | :--- | :--- |
| **Administrator** | User Account CRUD, Watchlist CRUD, Camera CRUD, System Settings, Audit Logs | Full Read/Write |
| **Security Officer / Guard** | Live View Grid, Alert Resolution forms, Location History tracking, Handover PDF downloads | Monitoring Read/Write |
| **Watchlist Target (Suspect)** | Profile matching target, trajectory tracking | Database Entity (No access) |

---

### 5.2 Functional Requirements

Functional requirements detail the services and operations the platform executes.

#### 5.2.1 User Authentication and Authorization
The system provides secure login operations based on designated user roles.
##### Functions:
* Operator login and logout endpoints.
* Token-based authentication (OAuth2 with JWT tokens).
* Role-based access control (RBAC) validations on endpoints.
* Password hashing using bcrypt.
* Active session lifecycle management.

#### 5.2.2 Watchlist Target Management
The system maintains the target database containing profiles of interests.
##### Functions:
* Add new watchlist target profiles with biographical details and profile photo.
* Generate and store 512-D biometric vector templates.
* Update target details and toggle active/inactive tracking states.
* Delete target vectors and trigger FAISS in-memory index reconstruction.
* Search target profiles by name or ID.

#### 5.2.3 CCTV Video Ingestion & Processing
The system ingests and decodes live video feeds from local devices or remote cameras.
##### Functions:
* Connect to live cameras via RTSP or local USB inputs.
* Decode and crop frames at target FPS rates.
* Support concurrent ingestion of multiple video feeds.
* Publish raw camera frames to Redis live feed channels.

#### 5.2.4 Biometric Face Detection & Alignment
The system isolates face crops to evaluate watchlist metrics.
##### Functions:
* Detect face bounding boxes using YuNet ONNX.
* Extract 5 landmark coordinates (eyes, nose, mouth corners).
* Apply facial pose quality filtering (filters out excessive yaw/pitch angles).
* Align face crops to a standard 112x112 JPEG format.
* Push aligned face crops to Redis ingestion streams.

#### 5.2.5 Biometric Feature Extraction & Indexing
The system translates face crop pixels into mathematical vector representations.
##### Functions:
* Extract 512-dimensional vector embeddings using GhostFaceNet ONNX.
* Synchronize database vector tables with the FAISS HNSWFlat memory index.
* Query embedding vectors against the FAISS index to find matching profiles.
* Filter matches using similarity distance thresholds.

#### 5.2.6 Target Tracking & Cache Optimization
The system tracks targets locally to reduce CPU load.
##### Functions:
* Run centroid tracking (ByteTracker) on face coordinates to assign track IDs.
* Cache facial recognition matching output per track ID in Redis.
* Skip feature extraction for already-recognized active track IDs.
* Publish location transitions to active tracking tables.

#### 5.2.7 Real-Time Alert Dispatch
The system alerts operators immediately when a match is verified.
##### Functions:
* Publish verified watchlist matches to the Redis global alerts queue.
* Broadcast alerts instantly to dashboard panels via WebSockets.
* Save crop evidence images to local disk storage.
* Enforce evidence cooldowns (5-minute suppression) to prevent database flooding.

#### 5.2.8 Incident Resolution & Comments
The system enables operators to manage alert lifecycle audits.
##### Functions:
* List pending security alerts on the active dashboard.
* Log operator resolution actions (Acknowledge, Ignore, Resolve).
* Archive closed incidents with custom notes.

#### 5.2.9 Reporting & Spreadsheets
The system compiles security audit files.
##### Functions:
* Generate daily incident summaries in PDF.
* Export weekly/monthly alerts lists to CSV files.
* Provide analytics of camera matches.

#### 5.2.10 Relational Database & Memory Management
The system handles secure data operations and cache states.
##### Functions:
* Store relational schemas (people, embeddings, logs, alerts, users, cameras).
* Synchronize Redis buffers and persistent PostgreSQL tables.
* Execute fast pgvector search fallbacks.

##### Table 9: Functional Requirement Summary

| Module | Primary Function | Middleware/Technology |
| :--- | :--- | :--- |
| **Authentication Module** | User Login, Token validation, RBAC checks | FastAPI Security, JWT, bcrypt |
| **Watchlist Management** | CRUD operations on suspect profiles and vectors | PostgreSQL, SQLAlchemy, GhostFaceNet |
| **Video Ingestion** | Asynchronous camera frame reading and decoding | OpenCV, Threading, Redis Stream |
| **Face Detection & Pose Gate** | Isolated face crops, face pose angle filtering | YuNet ONNX, NumPy, OpenCV |
| **Feature Extraction & Search** | Embeddings generation, watchlist similarity search | GhostFaceNet ONNX, FAISS HNSWFlat |
| **Target Tracker & Cache** | Track ID mapping, face matching cache | ByteTracker, Redis Keys |
| **Alert Dispatcher** | Real-time WebSocket broadcasting, evidence saving | FastAPI WebSockets, Redis Pub/Sub |
| **Reporting Module** | Audit logs compiles, PDF and CSV formatting | ReportLab, Python CSV |
| **Dashboard Interface** | Live monitor grid, alert feeds, location maps | React UI, Recharts |
| **Database Module** | Relational state management and vector indexes | PostgreSQL, pgvector extension |

---

### 5.3 Non-Functional Requirements

Non-functional requirements specify the operational quality thresholds of the system.

#### 5.3.1 Performance Requirements
* **Low-Latency Alerts:** The system must broadcast alerts to operator interfaces via WebSockets within 100 milliseconds of vector match confirmation.
* **Sub-Millisecond Vector Search:** Watchlist queries against the FAISS index must run in under 1 millisecond.
* **Stable Frame Ingestion:** Edge decoders must sustain 25-30 frames per second per camera feed without dropping frames.
* **Memory Optimization:** Total system memory footprint must remain under 3.0 GB on CPU-bound edge installations.

#### 5.3.2 Reliability Requirements
* **Ingestion Resiliency:** If a camera stream disconnects, the Camera Worker must attempt automated reconnections every 10 seconds without crashing the backend.
* **Message Broker Decoupling:** Decoupled execution ensures that if the recognition worker stops, camera ingestion continues buffering frames in Redis streams.
* **Transaction Integrity:** PostgreSQL database writes must maintain ACID compliance during parallel alert inserts.

#### 5.3.3 Security Requirements
* **Data Privacy:** Personal profiles, facial photos, and biometric vector embeddings must be stored securely, preventing unauthorized external access.
* **RBAC Enforcement:** Operator interfaces must block access to camera edits or user lists based on JWT token roles.
* **Database Access Isolation:** The PostgreSQL server must run behind local firewalls, listening only on verified local network interfaces.

#### 5.3.4 Usability Requirements
* **Glassmorphic UI Design:** The user interface must be clean and responsive, displaying color-coded alerts based on matching severity levels.
* **Real-time Stream Overlays:** Operators must see visual bounding boxes aligned over identified subjects on the monitoring dashboard.
* **Minimal Learning Curve:** Security guards must be able to operate, acknowledge, and resolve alerts with less than 15 minutes of training.

#### 5.3.5 Scalability Requirements
* **Dynamic Node Additions:** Administrators must be able to add or remove camera stream configurations dynamically without restarting system APIs.
* **Watchlist Expansion:** The FAISS index must dynamically update in memory as target profiles are uploaded or removed.
* **Hardware Portability:** Code must support running on standard Windows 10/11 or Ubuntu Linux configurations without hardware architecture modifications.

#### 5.3.6 Availability Requirements
* **24/7 Background Operations:** Ingestion loops and Redis stream consumers must run continuously in the background.
* **High Uptime Threshold:** Background workers must run with a target system uptime of 99.5%.
* **Rapid Fault Recoverability:** Process crashes must trigger automated restarts via the parent orchestrator script.

#### 5.3.7 Maintainability Requirements
* **Decoupled Architecture:** Ingestion pipelines, database models, and web servers must reside in modular directories.
* **Clear Documentation:** Source files must retain descriptive docstrings detailing worker loops and API routers.
* **Easy Runtimes Management:** System requirements must install via standard pip virtual environments.

---

### 5.4 Unadjusted Function Point (UFP) Analysis

Function Point Analysis (FPA) measures the size of a software application based on the user-facing functional components of the system.

##### Table 10: Functional Components & Complexity Weights

| Functional Component | Simple Weight | Average Weight | Complex Weight |
| :--- | :---: | :---: | :---: |
| **External Input (EI)** | 3 | 4 | 6 |
| **External Output (EO)** | 4 | 5 | 7 |
| **External Inquiry (EQ)** | 3 | 4 | 6 |
| **Internal Logical File (ILF)** | 7 | 10 | 15 |
| **External Interface File (EIF)** | 5 | 7 | 10 |

##### Table 11: Project Function Type Counts for VisionGuard AI

| Function Type | Simple Count | Average Count | Complex Count |
| :--- | :---: | :---: | :---: |
| **External Input (EI)** | 10 | 0 | 0 |
| **External Output (EO)** | 0 | 5 | 0 |
| **External Inquiries (EQ)** | 6 | 0 | 0 |
| **Internal Logical Files (ILF)** | 7 | 0 | 0 |
| **External Interface Files (EIF)** | 2 | 0 | 0 |

#### Unadjusted Function Point (UFP) Calculations:

By multiplying the function counts in Table 11 by the complexity weights in Table 10, the unadjusted values are calculated as follows:

* **External Inputs (EI) Weighted Value:**
  EI = 10 * 3 = 30
* **External Outputs (EO) Weighted Value:**
  EO = 5 * 4 = 20
* **External Inquiries (EQ) Weighted Value:**
  EQ = 6 * 3 = 18
* **Internal Logical Files (ILF) Weighted Value:**
  ILF = 7 * 7 = 49
* **External Interface Files (EIF) Weighted Value:**
  EIF = 2 * 5 = 10

**Total Unadjusted Function Points:**
UFP = EI + EO + EQ + ILF + EIF = 30 + 20 + 18 + 49 + 10 = 127 UFP

Total UFP = 127 Function Points. This value serves as the baseline scale metric for subsequent cost, effort, and duration projections.

---

## 6. Cost Estimation and Complexity Analysis

### 6.1 Complexity Factors

The complexity of the proposed **VisionGuard AI** platform is influenced by operational constraints, multi-threaded video stream execution, in-memory vector calculations, and asynchronous message broker loops on low-resource edge hardware.

##### Table 2: Complexity Factors for VisionGuard AI

| S.No. | Factor | Influence | Value | Explanation |
| :--- | :--- | :--- | :---: | :--- |
| 1 | Data communications | Significant | 4 | Real-time RTSP decodes, Redis messaging buffers, and WebSocket pushes. |
| 2 | Distributed processing | Moderate | 3 | Decoupled camera ingestion, AI worker cores, and web dashboard APIs. |
| 3 | Performance objectives | Strong | 5 | Strict performance target: sub-100ms UI alerts and sub-1ms FAISS index search. |
| 4 | Operation Configuration load | Significant | 4 | Heavy environment config parsing, active connections, and Redis schemas. |
| 5 | Transaction rate | Significant | 4 | Processes multiple frames and updates face coordinates dynamically. |
| 6 | On-line data entry | Significant | 4 | Admin GUI dashboards, camera CRUD registrations, and watchlist updates. |
| 7 | End user efficiency | Strong | 5 | Demands real-time visual streaming grids and WebSocket notifications feed. |
| 8 | On-line update | Moderate | 3 | Real-time updates of active cameras and hot-syncing DB watchlist with FAISS. |
| 9 | Complex processing logic | Strong | 5 | Integrates YuNet face landmark crops, ByteTracker tracking, and GhostFaceNet embeddings. |
| 10 | Re-Usability | Moderate | 3 | Reusable ONNX execution providers, DB classes, and modular API routers. |
| 11 | Installation ease | Moderate | 2 | Straightforward Python environments setup, Postgres setups, and Redis installations. |
| 12 | Operational ease | Significant | 4 | Managed via dynamic CLI commands listener and process orchestrator launcher. |
| 13 | Desire to facilitate change | Moderate | 3 | Swappable deep learning model weight configurations and CPU/GPU flags. |
| 14 | Multiple sites | Moderate | 2 | Supports distributed camera networks connecting to central databases. |
| | **Total Influence (N)** | | **51** | |

#### Complexity Adjustment Factor (CAF) Calculation:
CAF = 0.65 + (0.01 * N) = 0.65 + (0.01 * 51) = 1.16

#### Delivered Function Point (DFP) Calculation:
UFP = 127 UFP
DFP = UFP * CAF = 127 * 1.16 = 147.32 FP

#### Expected Source Lines of Code (SLOC) Calculation:
* Language Factor (Hybrid Python / JS System) = 53.00 LOC per FP
SLOC = Language Factor * DFP = 53 * 147.32 = 7807.96 LOC
Expected SLOC = 7.81 KLOC

---

### 6.2 COCOMO Estimation

The Constructive Cost Model (COCOMO) is applied to estimate the development effort (in Person-Months) and total project duration (in Calendar Months) based on delivered code volume.

##### Table 3: COCOMO Coefficients Table

| Software Project Type | a | b | c | d |
| :--- | :---: | :---: | :---: | :---: |
| **Organic** | 2.4 | 1.05 | 2.5 | 0.38 |
| **Semi-Detached** | 3.0 | 1.12 | 2.5 | 0.35 |
| **Embedded** | 3.6 | 1.20 | 2.5 | 0.32 |

#### Cost Model Assumptions:
* **Estimated Project Size:** 5.33 KLOC (actual delivered lines of custom code in the VisionGuard AI workspace, including API routers, AI workers, database wrappers, and React panels).
* **Project Type:** Organic (small, specialized development team; stable operational requirements).

#### Basic COCOMO Estimation (Planning Phase):
* **Effort:**
  Effort_basic = a * (KLOC_expected)^b = 2.4 * (7.81)^1.05 = 2.4 * 8.65 = 20.77 Person-Months
* **Development Time:**
  Duration_basic = c * (Effort_basic)^d = 2.5 * (20.77)^0.38 = 2.5 * 3.17 = 7.92 Months
* **Team Size:**
  Team Size_basic = Effort_basic / Duration_basic = 20.77 / 7.92 = 2.62 Persons ~ 3 Persons

#### Intermediate COCOMO Estimation (Delivered Phase):
Intermediate COCOMO incorporates the Effort Adjustment Factor (EAF = 0.7735) derived from fifteen cost drivers (CPLX, TOOL, etc.):
* **Effort:**
  Effort = a_int * (KLOC_delivered)^b * EAF = 3.2 * (5.331)^1.05 * 0.7735 = 14.35 Person-Months
* **Development Time:**
  Development Time = c * (Effort)^d = 2.5 * (14.35)^0.38 = 6.88 Months
* **Team Size:**
  Team Size = Effort / Development Time = 14.35 / 6.88 = 2.08 Persons ~ 2 Persons

##### Table 4: COCOMO Summary

| Parameter | Value (Basic COCOMO) | Value (Intermediate COCOMO) |
| :--- | :---: | :---: |
| **Size (KLOC)** | 7.81 | 5.33 |
| **Effort** | 20.77 Person-Months | 14.35 Person-Months |
| **Development Time** | 7.92 Months | 6.88 Months |
| **Calculated Team Size** | 2.62 Persons | 2.08 Persons |

##### Table 14: Cost and Effort Variance

| Metric | Expected (DFP/COCOMO Plan) | Actual (Delivered) | Variance |
| :--- | :---: | :---: | :---: |
| **Codebase Volume (KLOC)** | 7.81 | 5.33 | 2.48 |
| **Effort (Person-Months)** | 20.77 | 3.00 | 17.77 |
| **Development Duration (Months)** | 7.92 | 3.00 | 4.92 |

*(Note: The actual project was built by 1 developer over a 3-month duration, achieving high cost-efficiency compared to initial estimates.)*

---

## 7. Tools and Technologies Used

The development of **VisionGuard AI - Smart Vision for a Safer World** utilizes open-source web frameworks, database extensions, and computer vision libraries. These tools are integrated to provide concurrent camera ingestion, face matching, data persistence, and interactive user displays.

### 7.1 React.js
React.js is an open-source, component-based JavaScript library used to build the single-page visual dashboard.
* **Key Features:** Component modularity, fast canvas updating via Virtual DOM, and state management hooks.
* **Role in Project:** Used to construct the operator monitoring board, real-time alert feeds, active locations timeline, camera registers, and suspect upload panels.

### 7.2 FastAPI
FastAPI is a high-performance, asynchronous Python web framework used for backend API and WebSocket development.
* **Key Features:** Fast execution, automatic Pydantic data validation, OpenAPI interactive endpoints, and async/await capabilities.
* **Role in Project:** Drives the central Web API server, handles security configurations, communicates alerts to clients via WebSockets, and relays events to Redis streams.

### 7.3 PostgreSQL & pgvector
PostgreSQL is a relational database management system, utilizing the `pgvector` extension for handling high-dimensional biometric vectors.
* **Key Features:** Full ACID compliance, efficient relational schema joins, and native vector distance indexing (L2 distance and Inner Product).
* **Role in Project:** Stores user accounts, camera metadata, watchlist profiles, 512-dimensional face vectors (pgvector), alert entities, and tracking session histories.

### 7.4 Redis (Memurai)
Redis is an in-memory key-value database used as the high-speed event broker.
* **Key Features:** Non-blocking streams, hash sets, pub/sub channels, and low-latency reads/writes.
* **Role in Project:** Manages the active ingestion queue (`faces.queue`), relays alerts, coordinates dynamic camera workers, and caches active track states to reduce database reads.

### 7.5 OpenCV
OpenCV (Open-Source Computer Vision Library) is used for real-time video frame acquisition and pre-processing.
* **Key Features:** RTSP stream decoding, matrix operations, image resizing, color space conversions, and image compression.
* **Role in Project:** Decodes camera frames asynchronously, aligns cropped faces based on landmarks, draws visual bounding boxes, and generates base64 JPEG feeds.

### 7.6 FAISS Indexing
FAISS (Facebook AI Similarity Search) is an in-memory library for fast nearest-neighbor calculations of high-dimensional vectors.
* **Key Features:** Highly optimized CPU matching, HNSWFlat indexing, and fast index rebuilding.
* **Role in Project:** Performs sub-millisecond similarity vector lookups of generated face embeddings against the watchlist template.

### 7.7 YuNet & GhostFaceNet ONNX Models
These deep learning models are optimized for real-time CPU execution.
* **YuNet:** Lightweight face detector providing bounding boxes and 5 landmark coordinates (eyes, nose, mouth corners).
* **GhostFaceNet:** SOTA face recognition model that extracts 512-dimensional facial embedding vectors.
* **Role in Project:** Handled via ONNX Runtime to perform high-accuracy face detection, pose quality filtering, and biometric embedding extraction.

### 7.8 ByteTracker
ByteTracker is a multi-object tracking (MOT) algorithm.
* **Key Features:** Centroid tracking, Kalman filtering, and Hungarian data association.
* **Role in Project:** Tracks face coordinates across consecutive frames, assigns persistent Track IDs, and enables face recognition caching.

### 7.9 Visual Studio Code
Visual Studio Code (VS Code) is the primary integrated development environment.
* **Key Features:** Lightweight, supports Python and TypeScript extensions, and features integrated terminal debugging.
* **Role in Project:** Used to code, debug, and monitor backend workers, FastAPI routes, and React components.

### 7.10 Git & GitHub
Git is a distributed version control system, and GitHub serves as the remote repository.
* **Key Features:** Version control branch tracking, collaborative repositories, and backup recovery.
* **Role in Project:** Manages source code modifications, branch integrations, and local/cloud backups.

### 7.11 Technology Stack Summary

##### Table 5: Technology Stack Summary

| Category | Technology Used |
| :--- | :--- |
| **Frontend UI** | React.js, Vite, TypeScript, Vanilla CSS |
| **Backend API Framework** | FastAPI (Python 3.11+, Uvicorn) |
| **Middleware & Broker** | Redis (Memurai) Streams, Pub/Sub |
| **Relational Database** | PostgreSQL 15+ (with `pgvector` extension) |
| **Vector Search Engine** | FAISS CPU (HNSWFlat Index) |
| **Computer Vision Core** | OpenCV (`opencv-python-headless`) |
| **AI Models (ONNX)** | YuNet (Detection) & GhostFaceNet (Embedding) |
| **Multi-Object Tracker** | ByteTracker (Pure Python/NumPy) |
| **Development Environment** | Visual Studio Code |
| **Version Control** | Git & GitHub |

---

## 8. Hardware and Software Requirements

The successful deployment and execution of **VisionGuard AI - Smart Vision for a Safer World** requires appropriate hardware and software resources. These specifications ensure smooth camera ingestion, fast AI inference, low-latency alerting, and database transaction safety.

### 8.1 Hardware Requirements

##### Table 6: Hardware Requirements

| Component | Minimum Specification | Recommended Specification |
| :--- | :--- | :--- |
| **Processor (CPU)** | Intel Core i5 / AMD Ryzen 5 (4 Cores) | Intel Core i7 / AMD Ryzen 7 (8 Cores) |
| **RAM** | 8 GB DDR4 (System footprint is optimized under 3 GB) | 16 GB DDR4/DDR5 |
| **Storage** | 120 GB SSD (Free space for DB and JPEGs) | 256 GB NVMe SSD |
| **Display** | 1280 Ã— 720 Resolution | 1920 Ã— 1080 Resolution or Higher |
| **Video Source** | 1 Standard HD USB Webcam or RTSP Stream | 5+ HD IP CCTV Cameras (RTSP/HTTP MJPEG) |
| **Network** | Fast Ethernet / Local LAN Interface | Gigabit Ethernet / High-speed LAN Interface |

---

### 7.2 Software Requirements

##### Table 7: Software Requirements

| Software / Runtime | Purpose |
| :--- | :--- |
| **Windows 10/11 or Ubuntu Linux 22.04 LTS** | Base Operating System |
| **Python 3.11+** | Backend API, Workers, and AI development |
| **Node.js (v18+) & npm** | Frontend Dashboard compilation and dev serving |
| **PostgreSQL 15+ (with pgvector)** | Relational database and embedding vector storage |
| **Redis 6.2+ (or Memurai for Windows)** | In-memory stream queuing and WebSocket Pub/Sub |
| **ONNX Runtime (ONNX v1.16+)** | Multi-threaded CPU execution of YuNet and GhostFaceNet |
| **OpenCV 4.8+** | Stream decoding, face cropping, and visual annotations |
| **Visual Studio Code** | Integrated coding and debugging environment |
| **Git Version Control** | Code version control and repository backups |

---

## 9. Conclusion

The **VisionGuard AI - Smart Vision for a Safer World** platform is designed to address the challenges and inefficiencies of traditional security surveillance by integrating Artificial Intelligence, Computer Vision, and real-time event-driven microservices. The system enables real-time detection of watchlist suspects, automated alert generation, tracking of location histories across camera zones, and centralized auditing of security logs. By ensuring continuous automated monitoring and rapid response to security breaches, the proposed solution contributes significantly to creating a safer, smarter, and more secure facility environment. Successful deployment of this system helps organizations optimize threat response times, minimize manual guard overhead, and establish a reliable, structured audit trail for physical security compliance.

