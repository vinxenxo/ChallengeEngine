from __future__ import annotations

import sqlite3
from pathlib import Path

MIGRATIONS = (
    (1, """
CREATE TABLE IF NOT EXISTS assets (asset_id TEXT NOT NULL, revision INTEGER NOT NULL, sha256 TEXT NOT NULL, size_bytes INTEGER NOT NULL, storage_path TEXT NOT NULL, manifest_json TEXT NOT NULL, probe_json TEXT NOT NULL, state TEXT NOT NULL, created_at TEXT NOT NULL, PRIMARY KEY(asset_id, revision), UNIQUE(sha256));
CREATE TABLE IF NOT EXISTS ingest_events (event_id TEXT PRIMARY KEY, payload_sha256 TEXT NOT NULL, asset_id TEXT, revision INTEGER, outcome TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS audit_events (id INTEGER PRIMARY KEY AUTOINCREMENT, action TEXT NOT NULL, subject TEXT NOT NULL, detail_json TEXT NOT NULL, created_at TEXT NOT NULL);
"""),
    (2, """
CREATE TABLE blobs (sha256 TEXT PRIMARY KEY, size_bytes INTEGER NOT NULL, storage_path TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL);
INSERT INTO blobs SELECT sha256,size_bytes,storage_path,created_at FROM assets;
ALTER TABLE assets RENAME TO assets_v1;
CREATE TABLE assets (asset_id TEXT NOT NULL, revision INTEGER NOT NULL, sha256 TEXT NOT NULL REFERENCES blobs(sha256), manifest_json TEXT NOT NULL, probe_json TEXT NOT NULL, state TEXT NOT NULL, created_at TEXT NOT NULL, PRIMARY KEY(asset_id, revision));
INSERT INTO assets SELECT asset_id,revision,sha256,manifest_json,probe_json,state,created_at FROM assets_v1;
DROP TABLE assets_v1;
"""),
)

def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=10, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON"); conn.execute("PRAGMA busy_timeout=10000"); conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("CREATE TABLE IF NOT EXISTS schema_migrations(version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL)")
    has_assets = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='assets'").fetchone()
    if has_assets and not conn.execute("SELECT 1 FROM schema_migrations").fetchone():
        columns = {r[1] for r in conn.execute("PRAGMA table_info(assets)")}
        if {"size_bytes", "storage_path"} <= columns: conn.execute("INSERT INTO schema_migrations VALUES(1, datetime('now'))")
    for version, sql in MIGRATIONS:
        if not conn.execute("SELECT 1 FROM schema_migrations WHERE version=?", (version,)).fetchone():
            conn.execute("BEGIN IMMEDIATE")
            try:
                # sqlite3.executescript implicitly commits, so it cannot make the
                # migration marker atomic. Statements here intentionally have no
                # embedded semicolons.
                for statement in (part.strip() for part in sql.split(";") if part.strip()):
                    conn.execute(statement)
                conn.execute("INSERT INTO schema_migrations(version, applied_at) VALUES (?, datetime('now'))", (version,))
                conn.execute("COMMIT")
            except Exception:
                conn.execute("ROLLBACK")
                raise
    return conn
