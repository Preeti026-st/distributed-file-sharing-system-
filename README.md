# Distributed File Sharing System

A fault-tolerant, resilient **Distributed File Sharing System** built with **Python**, **Flask**, **SQLite**, and modern web technologies.

The project demonstrates key distributed systems concepts:
- **Centralized Master-Worker Coordination**
- **User Authentication & Session Management (SQLite-backed with Password Hashing)**
- **Dynamic Round-Robin Load Distribution**
- **Cluster-Wide Multi-Node File Replication**
- **Real-Time Node Heartbeat & Health Monitoring**
- **Transparent Download Failover from Primary to Replica Nodes**
- **Cryptographic File Integrity Verification using SHA-256**
- **Collision-Free Storage via UUID Renaming**
- **Modern, Responsive, Light-Themed Web Dashboard**

---

## 1. System Architecture & Port Allocation

| Component | Port | Directory / File | Description |
| :--- | :--- | :--- | :--- |
| **Coordinator Server** | `5000` | `coordinator/server.py` | Central API, metadata manager & web dashboard |
| **Storage Node 1** | `5001` | `storage_nodes/node1/server.py` | Storage repository: `storage_nodes/node1/files/` |
| **Storage Node 2** | `5002` | `storage_nodes/node2/server.py` | Storage repository: `storage_nodes/node2/files/` |
| **Storage Node 3** | `5003` | `storage_nodes/node3/server.py` | Storage repository: `storage_nodes/node3/files/` |
| **Web Dashboard** | `5000` | `app/templates/index.html` | Real-time monitoring & file operations UI |
| **SQLite Database** | N/A | `database/files.db` | ACID relational metadata store |

---

## 2. Quick Start Guide (Windows PowerShell)

### Step 1: Clone or Open Project Folder
Open PowerShell in the project root directory:
```powershell
cd C:\Users\lenovo\OneDrive\Desktop\distributedfilesharingsystem
```

### Step 2: Ensure Virtual Environment is Activated
```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Start the Entire Cluster (One-Click)
Run the provided automated cluster startup script:
```powershell
.\start_all.ps1
```
*(Alternatively, you can double-click `start_all.bat` in Windows Explorer).*

### Step 4: Open the Web Dashboard & Sign In
Open your web browser and navigate to:
```
http://127.0.0.1:5000/
```
Unauthenticated users are automatically routed to `/login`. Sign in using default administrator credentials:
- **Username:** `admin`
- **Strong Password:** `Admin@DFS2026!`

*(You can also click the 1-click **"Auto-Fill"** demo button, or switch to the **"Create Account"** tab to register a new user account with real-time password strength verification).*

### Step 5: Stop All Cluster Services
When finished, stop all servers cleanly:
```powershell
.\stop_all.ps1
```
*(Or double-click `stop_all.bat`).*

---

## 3. Running Directly Inside VS Code

### Open Project in VS Code:
1. Open VS Code.
2. Select **File > Open Folder...** and choose:
   `C:\Users\lenovo\OneDrive\Desktop\distributedfilesharingsystem`
3. Press `Ctrl + Shift + D` (Run and Debug panel).
4. Select **"🚀 Run Full Cluster (Nodes 1, 2, 3 + Coordinator)"** from the dropdown and click the green Play button (or press `F5`).
5. Open your browser at `http://127.0.0.1:5000/` and sign in.

You can also run automated tasks via `Terminal > Run Task...`:
- **Start Distributed Cluster**
- **Run 16-Scenario Test Suite**
- **Stop All Cluster Services**

---

## 3. Manual Startup (Step-by-Step in Separate Terminals)

If you prefer starting each service manually in its own terminal window:

**Terminal 1 (Storage Node 1):**
```powershell
.\.venv\Scripts\python.exe storage_nodes\node1\server.py
```

**Terminal 2 (Storage Node 2):**
```powershell
.\.venv\Scripts\python.exe storage_nodes\node2\server.py
```

**Terminal 3 (Storage Node 3):**
```powershell
.\.venv\Scripts\python.exe storage_nodes\node3\server.py
```

**Terminal 4 (Coordinator):**
```powershell
.\.venv\Scripts\python.exe coordinator\server.py
```

---

## 4. Automated Testing & Verification

A complete 16-scenario automated test suite is included in `tests/run_all_tests.py`.

To run the complete automated test verification:
```powershell
.\.venv\Scripts\python.exe tests\run_all_tests.py
```

### Scenarios Verified:
1. `[PASS]` Start all 3 storage nodes
2. `[PASS]` Start coordinator server
3. `[PASS]` Open dashboard route (`GET /` returns HTML)
4. `[PASS]` Upload sample file
5. `[PASS]` Verify file metadata stored in SQLite
6. `[PASS]` Verify replicas created across available nodes
7. `[PASS]` Round-robin distribution verification
8. `[PASS]` Download file by file ID
9. `[PASS]` Compare original and downloaded SHA-256 hashes
10. `[PASS]` Stop Node 1 (Simulate hardware/network crash)
11. `[PASS]` Confirm coordinator reports Node 1 as offline
12. `[PASS]` Download file whose primary copy was on dead Node 1
13. `[PASS]` Confirm automatic failover to replica with verified SHA-256
14. `[PASS]` Restart Node 1 & verify cluster self-healing
15. `[PASS]` Invalid file ID handling (HTTP 404)
16. `[PASS]` Empty uploads & invalid request validation (HTTP 400)

**Result: 16/16 Passed (100% Pass Rate).**

---

## 5. Individual Unit Test Scripts

You can also run targeted test scripts:

- **Upload Test:**
  ```powershell
  .\.venv\Scripts\python.exe tests\test_upload.py
  ```
- **Download Test:**
  ```powershell
  .\.venv\Scripts\python.exe tests\test_download.py
  ```
- **Integrity Check (SHA-256 comparison):**
  ```powershell
  .\.venv\Scripts\python.exe tests\test_integrity.py
  ```

---

## 6. Project Documentation Index

All submission documentation and architectural specifications are organized in the `docs/` folder:

- [PROJECT_REPORT.md](docs/PROJECT_REPORT.md) — Complete 17-section academic project report.
- [SYSTEM_ARCHITECTURE.md](docs/SYSTEM_ARCHITECTURE.md) — Architectural diagrams, data flows & sequence diagrams.
- [architecture_diagram.svg](docs/architecture_diagram.svg) — Vector architecture diagram for college report insertion.
- [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) — Detailed REST API reference with JSON payloads.
- [TEST_CASES.md](docs/TEST_CASES.md) — Comprehensive test execution matrix with actual outputs.
- [VIVA_QUESTIONS.md](docs/VIVA_QUESTIONS.md) — 30+ viva examination questions with answers & demo tips.

---

## 7. Project Directory Structure

```
distributedfilesharingsystem/
├── app/
│   └── templates/
│       └── index.html               # Professional modern web dashboard
├── coordinator/
│   └── server.py                    # Coordinator API, health monitor & failover
├── storage_nodes/
│   ├── node1/
│   │   ├── server.py                # Storage Node 1 (Port 5001)
│   │   └── files/                   # Node 1 storage directory
│   ├── node2/
│   │   ├── server.py                # Storage Node 2 (Port 5002)
│   │   └── files/                   # Node 2 storage directory
│   └── node3/
│       ├── server.py                # Storage Node 3 (Port 5003)
│       └── files/                   # Node 3 storage directory
├── database/
│   └── files.db                     # SQLite database (files & replicas tables)
├── tests/
│   ├── sample.txt                   # Sample test file
│   ├── test_upload.py               # Upload test script
│   ├── test_download.py             # Download test script
│   ├── test_integrity.py            # SHA-256 verification test script
│   └── run_all_tests.py             # Comprehensive 16-scenario test runner
├── docs/
│   ├── PROJECT_REPORT.md            # Academic project report
│   ├── SYSTEM_ARCHITECTURE.md       # Architecture specification
│   ├── architecture_diagram.svg     # SVG diagram for report
│   ├── API_DOCUMENTATION.md         # REST API documentation
│   ├── TEST_CASES.md                # Test execution matrix
│   ├── VIVA_QUESTIONS.md            # Viva defense preparation guide
│   └── README.md                    # Documentation summary
├── start_all.ps1                    # PowerShell one-click cluster launcher
├── stop_all.ps1                     # PowerShell one-click cluster shutdown
├── start_all.bat                     # Windows batch file cluster launcher
├── stop_all.bat                      # Windows batch file cluster shutdown
├── requirements.txt                 # Project dependencies
└── README.md                        # Project documentation
```
