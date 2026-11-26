from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREP = ROOT / "tools/c11d/d9/c11e_e6_challenge_drill_next_gate_prepare_v1.py"
EXEC = ROOT / "tools/c11d/d9/c11e_e6_challenge_runtime_readback_execute_v1.py"
GATE = ROOT / "tools/c11d/d9/APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1"

class ArtifactScanExclusionContractTests(unittest.TestCase):
    def test_policy_and_manifest_bind_exclusion_contract(self):
        code = PREP.read_text(encoding="utf-8")
        self.assertGreaterEqual(code.count('"artifact_scan_exclusion": dict(artifact_scan_exclusion)'), 2)
        self.assertIn('"require_artifacts_scan_exclusion": True', code)
        self.assertIn('"artifact_envelopes_read_by_absolute_fileaccess": True', code)

    def test_executor_revalidates_exact_runtime_closure_before_consumption(self):
        code = EXEC.read_text(encoding="utf-8")
        self.assertIn('validate_artifact_scan_exclusion(\n            project, manifest.get("source_dependency_pins", [])\n        )', code)
        self.assertIn('ARTIFACT_SCAN_EXCLUSION_POLICY_MANIFEST_OR_SOURCE_MISMATCH', code)
        self.assertLess(code.index('validate_artifact_scan_exclusion('), code.index('consumed_auth_marker ='))

    def test_gate_revalidates_empty_gdignore_before_record_creation(self):
        code = GATE.read_text(encoding="utf-8")
        self.assertIn("$ExpectedArtifactsIgnorePath = 'artifacts/.gdignore'", code)
        self.assertIn("$ExpectedArtifactsIgnoreSha = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'", code)
        self.assertGreaterEqual(code.count('Assert-ArtifactsScanExclusion'), 3)
        self.assertLess(code.rindex('Assert-ArtifactsScanExclusion'), code.index('$AuthId ='))

    def test_prep_enforces_fileaccess_and_resource_loader_boundary(self):
        code = PREP.read_text(encoding="utf-8")
        self.assertIn('"FileAccess.file_exists(envelope_path)"', code)
        self.assertIn('"FileAccess.open(envelope_path, FileAccess.READ)"', code)
        self.assertIn('CHALLENGE_ENVELOPE_RESOURCELOADER_CONTRACT_FORBIDDEN', code)
        self.assertIn('challenge_runtime_dependencies: list[dict[str, Any]]', code)

if __name__ == "__main__":
    unittest.main(verbosity=2)
