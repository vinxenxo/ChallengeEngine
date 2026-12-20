from __future__ import annotations

import sqlite3
from pathlib import Path


SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS assets (
 asset_id TEXT NOT NULL, revision INTEGER NOT NULL, sha256 TEXT NOT NULL, size_bytes INTEGER NOT NULL,
 storage_path TEXT NOT NULL, manifest_json TEXT NOT NULL, probe_json TEXT NOT NULL, state TEXT NOT NULL,
 created_at TEXT NOT NULL, PRIMARY KEY(asset_id, revision), UNIQUE(sha256)
);
CREATE TABLE IF NOT EXISTS ingest_events (
 event_id TEXT PRIMARY KEY, payload_sha256 TEXT NOT NULL, asset_id TEXT, revision INTEGER, outcome TEXT NOT NULL,
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit_events (
 id INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT NOT NULL, subject TEXT NOT NULL, detail_json TEXT NOT NULL, created_at TEXT NOT NULL
);
"""


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
