from __future__ import annotations
import hashlib
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
TOOLS = PACKAGE_ROOT / "tools" / "c11d" / "d9"
PREP_PATH = TOOLS / "c11e_e6_challenge_drill_next_gate_prepare_v1.py"
EXEC_PATH = TOOLS / "c11e_e6_challenge_runtime_readback_execute_v1.py"
GATE_PATH = TOOLS / "APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1"
CONSUMER_PATH = TOOLS / "C11EChallengeLiveEditorialConsumer.gd"
SPEC = importlib.util.spec_from_file_location("artifact_scan_prep", PREP_PATH)
prep = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(prep)

class ArtifactScanExclusionTests(unittest.TestCase):
    def _make_root(self, ignore_bytes: bytes = b"") -> Path:
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        ignore = root / "artifacts" / ".gdignore"
        ignore.parent.mkdir(parents=True)
        ignore.write_bytes(ignore_bytes)
        consumer = root / "tools" / "c11d" / "d9" / "C11EChallengeLiveEditorialConsumer.gd"
        consumer.parent.mkdir(parents=True)
        consumer.write_text(
            "if not FileAccess.file_exists(envelope_path):\n"
            "var file := FileAccess.open(envelope_path, FileAccess.READ)\n",
            encoding="utf-8",
        )
        return root

    def test_contract_is_empty_gdignore_at_artifacts_root(self):
        self.assertEqual(prep.ARTIFACTS_GDIGNORE_PATH, "artifacts/.gdignore")
        self.assertEqual(prep.ARTIFACTS_GDIGNORE_BYTES, 0)
        self.assertEqual(prep.ARTIFACTS_GDIGNORE_SHA256, hashlib.sha256(b"").hexdigest())

    def test_empty_gdignore_and_fileaccess_contract_pass(self):
        root = self._make_root()
        result = prep.validate_artifact_scan_exclusion(root)
        self.assertEqual(result, prep.ARTIFACTS_SCAN_EXCLUSION)

    def test_missing_gdignore_fails_closed(self):
        root = self._make_root()
        (root / "artifacts" / ".gdignore").unlink()
        with self.assertRaises(prep.AuditError):
            prep.validate_artifact_scan_exclusion(root)

    def test_nonempty_gdignore_fails_closed(self):
        root = self._make_root(b"ignore patterns are not supported")
        with self.assertRaises(prep.AuditError):
            prep.validate_artifact_scan_exclusion(root)

    def test_consumer_must_read_envelope_by_fileaccess(self):
        root = self._make_root()
        consumer = root / "tools" / "c11d" / "d9" / "C11EChallengeLiveEditorialConsumer.gd"
        consumer.write_text('var x = ResourceLoader.load(envelope_path)\n', encoding="utf-8")
        with self.assertRaises(prep.AuditError):
            prep.validate_artifact_scan_exclusion(root)

    def test_project_resource_references_to_artifacts_fail_closed(self):
        root = self._make_root()
        scene = root / "Main.tscn"
        scene.write_text('[ext_resource path="res://artifacts/tests/sample.png" type="Texture2D" id="1"]\n', encoding="utf-8")
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root)
        scene.write_text('var evidence_root = "res://artifacts"\n', encoding="utf-8")
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root)

    def test_policy_and_manifest_both_bind_exclusion_contract(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertGreaterEqual(code.count('"artifact_scan_exclusion": dict(artifact_scan_exclusion)'), 2)
        self.assertIn('"require_artifacts_scan_exclusion": True', code)
        self.assertIn('"artifact_envelopes_read_by_absolute_fileaccess": True', code)

    def test_executor_revalidates_exclusion_before_one_shot_consumption(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertIn('validate_artifact_scan_exclusion(project)', code)
        self.assertIn('ARTIFACT_SCAN_EXCLUSION_POLICY_MANIFEST_OR_SOURCE_MISMATCH', code)
        self.assertLess(code.index('validate_artifact_scan_exclusion(project)'), code.index('consumed_auth_marker ='))

    def test_exact_gate_revalidates_empty_gdignore_before_record_creation(self):
        code = GATE_PATH.read_text(encoding="utf-8")
        self.assertIn("$ExpectedArtifactsIgnorePath = 'artifacts/.gdignore'", code)
        self.assertIn("$ExpectedArtifactsIgnoreSha = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'", code)
        self.assertGreaterEqual(code.count('Assert-ArtifactsScanExclusion'), 3)
        self.assertLess(code.rindex('Assert-ArtifactsScanExclusion'), code.index('$AuthId ='))

    def test_prep_helper_enforces_the_consumer_fileaccess_contract(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('"FileAccess.file_exists(envelope_path)"', code)
        self.assertIn('"FileAccess.open(envelope_path, FileAccess.READ)"', code)
        self.assertIn('CHALLENGE_ENVELOPE_RESOURCELOADER_CONTRACT_FORBIDDEN', code)
        gate = GATE_PATH.read_text(encoding="utf-8")
        self.assertIn("$ActualArgv.Count -ne 8", gate)
        self.assertIn("[IO.Path]::GetFullPath($ActualConfigRaw)", gate)
        self.assertIn("[IO.Path]::GetFullPath($ActualEnvelopeRaw)", gate)
        self.assertIn("INVOCATION_ARGV_NOT_EXACT", gate)

if __name__ == "__main__":
    unittest.main(verbosity=2)
