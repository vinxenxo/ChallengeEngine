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
    (3, """
CREATE TABLE editorial_drafts (id TEXT PRIMARY KEY, asset_id TEXT NOT NULL, asset_revision INTEGER NOT NULL, platform TEXT NOT NULL, version INTEGER NOT NULL, content_json TEXT NOT NULL, content_hash TEXT NOT NULL, state TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, UNIQUE(asset_id,asset_revision,platform,version));
CREATE TABLE editorial_approvals (id TEXT PRIMARY KEY, draft_id TEXT NOT NULL REFERENCES editorial_drafts(id), draft_version INTEGER NOT NULL, content_hash TEXT NOT NULL, actor TEXT NOT NULL, created_at TEXT NOT NULL, UNIQUE(draft_id,draft_version));
CREATE TABLE editorial_audit (id INTEGER PRIMARY KEY AUTOINCREMENT, draft_id TEXT NOT NULL, action TEXT NOT NULL, actor TEXT NOT NULL, version INTEGER NOT NULL, content_hash TEXT NOT NULL, detail_json TEXT NOT NULL, created_at TEXT NOT NULL);
"""),
    (4, """
ALTER TABLE editorial_approvals ADD COLUMN asset_id TEXT NOT NULL DEFAULT '';
ALTER TABLE editorial_approvals ADD COLUMN asset_revision INTEGER NOT NULL DEFAULT 0;
ALTER TABLE editorial_approvals ADD COLUMN platform TEXT NOT NULL DEFAULT '';
ALTER TABLE editorial_approvals ADD COLUMN privacy TEXT NOT NULL DEFAULT '';
ALTER TABLE editorial_approvals ADD COLUMN status TEXT NOT NULL DEFAULT 'VALID';
ALTER TABLE editorial_approvals ADD COLUMN invalidated_at TEXT;
ALTER TABLE editorial_approvals ADD COLUMN invalidation_reason TEXT;
"""),
    (5, """
ALTER TABLE editorial_approvals ADD COLUMN video_sha256 TEXT NOT NULL DEFAULT '';
"""),
    (6, """
CREATE TABLE distribution_intents (intent_id TEXT PRIMARY KEY, asset_id TEXT NOT NULL, asset_revision INTEGER NOT NULL, video_sha256 TEXT NOT NULL, draft_id TEXT NOT NULL, draft_version INTEGER NOT NULL, editorial_content_hash TEXT NOT NULL, platform TEXT NOT NULL, privacy TEXT NOT NULL, approval_id TEXT NOT NULL, approval_status TEXT NOT NULL, scheduled_at TEXT, schema_version TEXT NOT NULL, policy_version TEXT NOT NULL, canonical_json TEXT NOT NULL, intent_hash TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL);
CREATE TABLE distribution_jobs (job_id TEXT PRIMARY KEY, intent_id TEXT NOT NULL UNIQUE REFERENCES distribution_intents(intent_id), state TEXT NOT NULL, available_at TEXT NOT NULL, lease_owner TEXT, lease_until TEXT, attempts INTEGER NOT NULL DEFAULT 0, last_error TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE distribution_attempts (id INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT NOT NULL, attempt_no INTEGER NOT NULL, outcome TEXT NOT NULL, provider_id TEXT, detail_json TEXT NOT NULL, created_at TEXT NOT NULL);
"""),
    (7, """
ALTER TABLE distribution_jobs ADD COLUMN lease_token TEXT;
"""),
    (8, """
CREATE UNIQUE INDEX IF NOT EXISTS ux_distribution_jobs_lease_token ON distribution_jobs(lease_token) WHERE lease_token IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS ux_distribution_attempts_job_attempt ON distribution_attempts(job_id, attempt_no);
"""),
    (9, """
ALTER TABLE distribution_attempts ADD COLUMN worker_id TEXT;
ALTER TABLE distribution_attempts ADD COLUMN lease_token TEXT;
ALTER TABLE distribution_attempts ADD COLUMN started_at TEXT;
ALTER TABLE distribution_attempts ADD COLUMN finished_at TEXT;
"""),
    (10, """
CREATE UNIQUE INDEX IF NOT EXISTS ux_distribution_attempts_lease_token ON distribution_attempts(lease_token) WHERE lease_token IS NOT NULL;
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
