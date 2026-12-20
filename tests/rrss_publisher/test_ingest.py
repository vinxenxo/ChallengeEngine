import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rrss_publisher.ingest import ContractError, ingest
from rrss_publisher.settings import Settings

class IngestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); root = Path(self.temp.name); self.video = root / "released.mp4"; self.video.write_bytes(b"not-a-real-video")
        digest = hashlib.sha256(self.video.read_bytes()).hexdigest(); self.manifest = root / "manifest.json"
        self.manifest.write_text(json.dumps({"schema_version":"1.0","event_id":"123e4567-e89b-12d3-a456-426614174000","source_system":"external","asset_id":"asset-1","asset_revision":1,"created_at":"2026-12-20T00:00:00Z","media":{"filename":"released.mp4","sha256":digest,"size_bytes":self.video.stat().st_size,"mime_type":"video/mp4"},"copy":{"language":"es","title":"x","description":"","hashtags":[]},"rights":{"video":"CLEARED","audio":"NOT_APPLICABLE","territories":["ES"],"evidence_ref":"rights-1"},"disclosures":{"ai_generated":False,"paid_partnership":False,"branded_content":False},"release_eligibility":{"status":"APPROVED_FOR_DISTRIBUTION","release_receipt_id":"receipt-1","release_receipt_sha256":"a"*64}}))
        self.settings = Settings(root / "db.sqlite3", root / "storage")
    def tearDown(self): self.temp.cleanup()
    @patch("rrss_publisher.ingest._probe", return_value={"width":1920})
    def test_ingest_and_idempotent_event(self, _):
        first = ingest(self.settings, self.video, self.manifest); second = ingest(self.settings, self.video, self.manifest)
        self.assertEqual(first["status"], "accepted"); self.assertEqual(second["status"], "duplicate")
    def test_unapproved_is_rejected(self):
        payload = json.loads(self.manifest.read_text()); payload["release_eligibility"]["status"] = "UNKNOWN"; self.manifest.write_text(json.dumps(payload))
        with self.assertRaises(ContractError): ingest(self.settings, self.video, self.manifest)
