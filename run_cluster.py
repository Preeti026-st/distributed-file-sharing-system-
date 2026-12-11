"""
Cluster Manager for Distributed File Sharing System
Starts all 3 storage nodes and the central coordinator in one unified process.
Monitors child processes and cleanly terminates all of them on shutdown.
"""

import subprocess
import sys
import time
import signal
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PYTHON_EXE = sys.executable

servers = [
    ("Storage Node 1", BASE_DIR / "storage_nodes" / "node1" / "server.py", 5001),
    ("Storage Node 2", BASE_DIR / "storage_nodes" / "node2" / "server.py", 5002),
    ("Storage Node 3", BASE_DIR / "storage_nodes" / "node3" / "server.py", 5003),
    ("Coordinator Server", BASE_DIR / "coordinator" / "server.py", 5000),
]

processes = []


def stop_all(signum=None, frame=None):
    print("\nShutting down all cluster servers...")
    for name, proc, port in processes:
        print(f"Stopping {name} (Port {port})...")
        proc.terminate()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
    print("All cluster services stopped cleanly.")
    sys.exit(0)


def main():
    signal.signal(signal.SIGINT, stop_all)
    signal.signal(signal.SIGTERM, stop_all)

    print("==========================================================")
    print(" Starting Distributed File Sharing System Cluster")
    print("==========================================================")

    for name, script_path, port in servers:
        print(f"-> Starting {name} on port {port}...")
        proc = subprocess.Popen(
            [PYTHON_EXE, str(script_path)],
            cwd=str(BASE_DIR)
        )
        processes.append((name, proc, port))
        time.sleep(0.5)

    time.sleep(1)

    print("\n==========================================================")
    print(" ALL CLUSTER SERVICES ARE ONLINE!")
    print("==========================================================")
    print(" 👉 Web Dashboard:          http://127.0.0.1:5000/")
    print(" 👉 Login / Auth URL:       http://127.0.0.1:5000/login")
    print(" 👉 Admin Credentials:      admin / Admin@DFS2026!")
    print(" 👉 Coordinator Status API: http://127.0.0.1:5000/api/status")
    print(" 👉 Nodes Health API:       http://127.0.0.1:5000/nodes")
    print(" 👉 Files Repository API:   http://127.0.0.1:5000/files")
    print("==========================================================")
    print(" Press Ctrl+C in this terminal at any time to stop all servers.\n")

    # Keep cluster alive and monitor child processes
    try:
        while True:
            time.sleep(1)
            for name, proc, port in processes:
                if proc.poll() is not None:
                    print(f"[ALERT] {name} exited unexpectedly with code {proc.returncode}!")
    except KeyboardInterrupt:
        stop_all()


if __name__ == "__main__":
    main()
