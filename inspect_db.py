"""
Utility script to inspect the SQLite database (database/files.db)
Run anytime with: python inspect_db.py
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "database" / "files.db"


def inspect():
    if not DB_PATH.exists():
        print(f"[ERROR] Database file not found at: {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    print("==================================================================")
    print(f" DATABASE INSPECTION: {DB_PATH.name}")
    print("==================================================================")

    # 1. Tables List
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    tables = [row["name"] for row in cursor.fetchall() if not row["name"].startswith("sqlite_")]
    print(f"\n📂 Registered Tables: {', '.join(tables)}")

    # 2. Users Table
    print("\n" + "-" * 66)
    print(" 👤 USERS TABLE (`users`)")
    print("-" * 66)
    cursor.execute("SELECT id, username, role, created_at FROM users")
    users = cursor.fetchall()
    if users:
        for u in users:
            print(f"  [ID {u['id']:02d}] Username: {u['username']:<15} Role: {u['role']:<15} Created: {u['created_at']}")
    else:
        print("  (No users found)")

    # 3. Files Summary
    cursor.execute("SELECT COUNT(*) as count, COALESCE(SUM(file_size), 0) as total_size FROM files")
    summary = cursor.fetchone()
    print("\n" + "-" * 66)
    print(f" 📄 FILES TABLE (`files`) — Total: {summary['count']} files ({summary['total_size']} bytes)")
    print("-" * 66)

    cursor.execute("""
        SELECT id, original_name, stored_name, node_name, file_size, sha256, upload_time
        FROM files
        ORDER BY id DESC
        LIMIT 5
    """)
    latest_files = cursor.fetchall()
    if latest_files:
        print("  Latest 5 Uploaded Files:")
        for f in latest_files:
            short_hash = f["sha256"][:12] + "..." if f["sha256"] else "None"
            print(f"  • ID {f['id']:02d}: {f['original_name']} ({f['file_size']} bytes)")
            print(f"         Primary Node: {f['node_name']} | SHA-256: {short_hash}")
            print(f"         UUID on Disk: {f['stored_name']}")
    else:
        print("  (No files found)")

    # 4. Replicas Table
    print("\n" + "-" * 66)
    print(" 🔁 REPLICAS TABLE (`replicas`)")
    print("-" * 66)
    cursor.execute("""
        SELECT r.file_id, f.original_name, r.node_name, r.is_primary, r.stored_name
        FROM replicas r
        LEFT JOIN files f ON r.file_id = f.id
        ORDER BY r.file_id DESC, r.is_primary DESC
        LIMIT 10
    """)
    reps = cursor.fetchall()
    if reps:
        print("  Latest 10 Replica Entries:")
        for r in reps:
            role = "★ PRIMARY" if r["is_primary"] else "⟳ REPLICA"
            fname = r["original_name"] or f"File #{r['file_id']}"
            print(f"  • File #{r['file_id']:02d} ({fname[:20]:<20}) -> {r['node_name']:<8} [{role}]")
    else:
        print("  (No replicas found)")

    print("\n==================================================================")
    conn.close()


if __name__ == "__main__":
    inspect()
