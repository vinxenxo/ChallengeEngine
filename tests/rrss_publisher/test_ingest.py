import hashlib
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rrss_publisher.ingest import ContractError, ingest
from rrss_publisher.database import connect
from rrss_publisher.settings import Settings

class IngestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); root = Path(self.temp.name); self.video = root / "released.mp4"; self.video.write_bytes(b"not-a-real-video")
        digest = hashlib.sha256(self.video.read_bytes()).hexdigest(); self.manifest = root / "manifest.json"
        self.manifest.write_text(json.dumps({"schema_version":"1.0","event_id":"123e4567-e89b-12d3-a456-426614174000","source_system":"external","asset_id":"asset-1","asset_revision":1,"created_at":"2026-12-20T00:00:00Z","media":{"filename":"released.mp4","sha256":digest,"size_bytes":self.video.stat().st_size,"mime_type":"video/mp4"},"copy":{"language":"es","title":"x","description":"","hashtags":[]},"rights":{"video":"CLEARED","audio":"NOT_APPLICABLE","territories":["ES"],"evidence_ref":"rights-1"},"disclosures":{"ai_generated":False,"paid_partnership":False,"branded_content":False},"distribution_eligibility":{"status":"ELIGIBLE_FOR_RECEIPT","evidence_ref":"delivery-approval-1"}}))
        checkout = root / "checkout"; checkout.mkdir(); (checkout / "AGENTS.md").write_text("fixture")
        self.settings = Settings(root / "db.sqlite3", root / "storage", checkout)
    def tearDown(self): self.temp.cleanup()
    @patch("rrss_publisher.ingest._probe", return_value={"width":1920})
    def test_ingest_and_idempotent_event(self, _):
        first = ingest(self.settings, self.video, self.manifest); second = ingest(self.settings, self.video, self.manifest)
        self.assertEqual(first["status"], "accepted"); self.assertEqual(second["status"], "duplicate")
    def test_unapproved_is_rejected(self):
        payload = json.loads(self.manifest.read_text()); payload["distribution_eligibility"]["status"] = "NOT_ELIGIBLE"; self.manifest.write_text(json.dumps(payload))
        with self.assertRaises(ContractError): ingest(self.settings, self.video, self.manifest)

    def test_legacy_v1_migrates_to_v2(self):
        import sqlite3
        db = self.temp.name + "/legacy.sqlite3"; raw = sqlite3.connect(db)
        raw.execute("CREATE TABLE assets (asset_id TEXT, revision INTEGER, sha256 TEXT, size_bytes INTEGER, storage_path TEXT, manifest_json TEXT, probe_json TEXT, state TEXT, created_at TEXT, PRIMARY KEY(asset_id,revision), UNIQUE(sha256))")
        raw.execute("CREATE TABLE ingest_events (event_id TEXT PRIMARY KEY,payload_sha256 TEXT,asset_id TEXT,revision INTEGER,outcome TEXT,created_at TEXT)"); raw.execute("CREATE TABLE audit_events (id INTEGER PRIMARY KEY,action TEXT,subject TEXT,detail_json TEXT,created_at TEXT)"); raw.commit(); raw.close()
        conn = connect(Path(db)); versions = [r[0] for r in conn.execute("SELECT version FROM schema_migrations ORDER BY version")]; conn.close()
        self.assertEqual(versions, [1, 2])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg unavailable")
    def test_real_synthetic_mp4_is_probed(self):
        subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "color=c=blue:s=32x24:d=0.2", "-pix_fmt", "yuv420p", str(self.video)], check=True, capture_output=True)
        data = json.loads(self.manifest.read_text()); data["media"]["sha256"] = hashlib.sha256(self.video.read_bytes()).hexdigest(); data["media"]["size_bytes"] = self.video.stat().st_size; self.manifest.write_text(json.dumps(data))
        result = ingest(self.settings, self.video, self.manifest)
        self.assertEqual(result["probe"]["width"], 32); self.assertEqual(result["probe"]["height"], 24)
