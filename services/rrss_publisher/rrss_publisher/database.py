from __future__ import annotations

import sqlite3
from pathlib import Path


MIGRATIONS = ((1, """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS blobs (
 sha256 TEXT PRIMARY KEY, size_bytes INTEGER NOT NULL, storage_path TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS assets (
 asset_id TEXT NOT NULL, revision INTEGER NOT NULL, sha256 TEXT NOT NULL REFERENCES blobs(sha256), manifest_json TEXT NOT NULL, probe_json TEXT NOT NULL, state TEXT NOT NULL,
 created_at TEXT NOT NULL, PRIMARY KEY(asset_id, revision), UNIQUE(sha256)
);
CREATE TABLE IF NOT EXISTS ingest_events (
 event_id TEXT PRIMARY KEY, payload_sha256 TEXT NOT NULL, asset_id TEXT, revision INTEGER, outcome TEXT NOT NULL,
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit_events (
 id INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT NOT NULL, subject TEXT NOT NULL, detail_json TEXT NOT NULL, created_at TEXT NOT NULL
);
"""),)


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=10, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=10000")
    conn.execute("CREATE TABLE IF NOT EXISTS schema_migrations(version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL)")
    for version, sql in MIGRATIONS:
        if not conn.execute("SELECT 1 FROM schema_migrations WHERE version=?", (version,)).fetchone():
            # executescript manages its own transaction in sqlite; record only after DDL succeeds.
            conn.executescript(sql)
            conn.execute("INSERT INTO schema_migrations VALUES (?, datetime('now'))", (version,))
    return conn
