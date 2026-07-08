# BHILAI INSTITUTE OF TECHNOLOGY, DURG
### Affiliated to Chhattisgarh Swami Vivekanand Technical University, Bhilai (C.G.)

## 1st Progress Report of Major Project MCA
**4th Semester | Session: [2024 – 2026 / Your Session]**

---

### Project Title: [NeuroFace / VisionGuard AI] — Fast, Accurate, Intelligent

* **Submitted By:** [Your Name / Vomesh Kumar]  
  MCA - 4th Semester  
  Roll No: [Your Roll No / 500102124044]  
  Enrollment No: [Your Enrollment No / CF1097]
* **Internal Guide:** [Guide Name / Mr. B Varghese], Assistant Professor

---

### 1. INTRODUCTION AND OBJECTIVE
This project is an intelligent, high-performance edge-and-cloud microservices platform engineered to automate threat identification and tracking in video feeds.

* **Problem Statement:** In conventional physical security environments, monitoring multiple live camera feeds is extremely labor-intensive, slow, and prone to human error. Real-time identification of blacklisted suspects or unauthorized personnel relies on security guards manually scanning screens, which lacks scalability and precision.
* **Objective:** To build a centralized, real-time surveillance platform utilizing AI-based face detection (YuNet), high-dimensional similarity search (FAISS + pgvector), and asynchronous event brokers (Redis Streams/PubSub) to automatically track suspects across camera nodes and push instant security alerts to a web-based guard dashboard.

---

### 2. TECHNOLOGY STACK
* **Frontend UI:** React.js, TypeScript, Vite, Vanilla CSS (For premium glassmorphic dashboard design and real-time feeds)
* **Backend APIs:** FastAPI (Python 3.11+), Uvicorn (For asynchronous REST and WebSocket orchestration)
* **Database System:** PostgreSQL (For persistent users, cameras, logs) + pgvector Extension (For 512-D facial embedding storage)
* **Event Broker & Cache:** Redis (For real-time MJPEG live feeds, tracking presence, and asynchronous face event streams)
* **AI / Vision Core:** YuNet ONNX (For high-speed face detection/landmarks), GhostFaceNet ONNX (For 512-D face embedding generation), FAISS HNSW (For sub-millisecond vector indexing)

---

### 3. WORK COMPLETED
* **Requirement Analysis:** Formulated the Software Requirement Specification (SRS) mapping out microservices communication, real-time alert dispatching, and camera-node allocation logic.
* **System Modeling:** Finalized architectural block diagrams, database ER diagrams (3NF/BCNF relational model), and sequence flows (showing frame extraction, embedding generation, vector matching, and UI broadcast).
* **Database & Vector Setup:** Designed database schemas comprising users, cameras, people (watchlist), embeddings, event logs, alerts, archives, and suppression rules. Tested pgvector indexing options in PostgreSQL.

---

### 4. WORK IN PROGRESS
* **Video Ingestion & Detection Node:** Developing the multi-threaded video stream ingestor using OpenCV FFMPEG backends. Implementing the YuNet ONNX face detection model to crop face bounding boxes.
* **Service Orchestration:** Setting up the main system orchestrator (`start_system.py`) to launch the AI Engine API, camera workers, Redis cache, PostgreSQL DB, and Vite server concurrently.

---

### 5. PENDING WORK
* **Vector Matching Engine:** Integrating the GhostFaceNet ONNX model and syncing PostgreSQL vectors into the FAISS memory index for active matching.
* **Asynchronous Event Consumer:** Implementing the backpressure queue consumers using Redis streams and consumer groups to coordinate alerts and location history tracking.
* **UI Dashboard Development:** Constructing React dashboard screens, live stream feeds, interactive alerts pages, and suspect search tables.

---

### 6. TIMELINE

| Phase / Task | Start Date | End Date | Status |
| :--- | :---: | :---: | :---: |
| **Phase 1:** Requirement & Design | [Start Date 1] | [End Date 1] | **Completed** |
| **Phase 2:** Database & Orchestrator Setup | [Start Date 2] | [End Date 2] | **In Progress** |
| **Phase 3:** AI Engine & Detection Node | [Start Date 3] | [End Date 3] | **Pending** |
| **Phase 4:** Event Consumers & API Routes | [Start Date 4] | [End Date 4] | **Pending** |
| **Phase 5:** UI & Live Stream Integration | [Start Date 5] | [End Date 5] | **Pending** |

---

### 7. CHALLENGES AND STRATEGIC SOLUTIONS

#### Challenge 1: Camera Ingestion and Thread Starvation
* **Problem:** Decoding high-resolution RTSP video streams sequentially blocks the CPU, resulting in frame delays and micro-pauses in downstream AI inference.
* **Solution:** Implemented a multi-threaded video capture module (`VideoCaptureThreaded`) that grabs frame buffers asynchronously, immediately dropping older frames to keep the stream real-time.

#### Challenge 2: Watchlist Vector Matching Latency
* **Problem:** Querying the database for similarity checks on every face frame crop in high-traffic zones creates database connection bottlenecks.
* **Solution:** Leveraged an in-memory FAISS HNSW Flat index mapped with unique person IDs. Embedding matching is processed in RAM, while PostgreSQL serves as the persistent database system-of-record.

#### Challenge 3: Real-Time Live Feed Streaming
* **Problem:** Streaming raw RTSP feeds directly to web browsers requires heavy transcoding or proprietary plugins.
* **Solution:** Designed a Redis-backed MJPEG stream generator. Camera workers encode annotated frames to base64, save them in Redis keys, and the dashboard API decodes and serves them via standard multipart HTTP responses.
