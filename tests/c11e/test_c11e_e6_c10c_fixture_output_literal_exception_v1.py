from __future__ import annotations
import hashlib
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
PREP_PATH = PACKAGE_ROOT / "tools" / "c11d" / "d9" / "c11e_e6_challenge_drill_next_gate_prepare_v1.py"
SPEC = importlib.util.spec_from_file_location("fixture_literal_prep", PREP_PATH)
prep = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(prep)

RESOURCE_REFERENCE = re.compile(r"(?i)(?<![A-Za-z0-9_])res://(?:\./)?artifacts(?:[\\/]|(?![A-Za-z0-9_.-]))")
EXACT_LINE = 'const OUTPUT_DIR: String = "res://artifacts/qa/physical_smoke/c10c_e2e/definitions"'

class C10CFixtureOutputLiteralTests(unittest.TestCase):
    def _root(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        ignore = root / "artifacts" / ".gdignore"
        ignore.parent.mkdir(parents=True)
        ignore.write_bytes(b"")
        consumer = root / "tools" / "c11d" / "d9" / "C11EChallengeLiveEditorialConsumer.gd"
        consumer.parent.mkdir(parents=True)
        consumer.write_text(
            "if not FileAccess.file_exists(envelope_path):\n"
            "var file := FileAccess.open(envelope_path, FileAccess.READ)\n",
            encoding="utf-8",
        )
        return root

    def test_exception_is_bound_to_operator_reported_file_identity(self):
        self.assertEqual(prep.C10C_FIXTURE_OUTPUT_LITERAL_PATH, "tests/C10CPreparePhysicalFixtures.gd")
        self.assertEqual(prep.C10C_FIXTURE_OUTPUT_LITERAL_SHA256,
                         "a91daa362d03108b21d9f7c6c1c3a127253b1e86e61f998f3a563ddffaba57f7")
        self.assertEqual(prep.C10C_FIXTURE_OUTPUT_LITERAL_LINE, EXACT_LINE)

    def test_exact_pinned_output_literal_passes_preparation_scan(self):
        root = self._root()
        fixture = root / "tests" / "C10CPreparePhysicalFixtures.gd"
        fixture.parent.mkdir(parents=True)
        raw = (EXACT_LINE + "\n").encode("utf-8")
        fixture.write_bytes(raw)
        with patch.object(prep, "C10C_FIXTURE_OUTPUT_LITERAL_SHA256", hashlib.sha256(raw).hexdigest()):
            result = prep.validate_artifact_scan_exclusion(root)
        self.assertEqual(result, prep.ARTIFACTS_SCAN_EXCLUSION)

    def test_extra_artifacts_reference_in_pinned_fixture_fails_closed(self):
        root = self._root()
        fixture = root / "tests" / "C10CPreparePhysicalFixtures.gd"
        fixture.parent.mkdir(parents=True)
        raw = (EXACT_LINE + "\nvar bad = preload(\"res://artifacts/definitions/not_allowed.tres\")\n").encode("utf-8")
        fixture.write_bytes(raw)
        with patch.object(prep, "C10C_FIXTURE_OUTPUT_LITERAL_SHA256", hashlib.sha256(raw).hexdigest()):
            with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
                prep.validate_artifact_scan_exclusion(root)

    def test_literal_in_any_other_script_fails_closed(self):
        root = self._root()
        other = root / "tests" / "OtherFixture.gd"
        other.parent.mkdir(parents=True)
        other.write_text(EXACT_LINE + "\n", encoding="utf-8")
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root)

    def test_modified_file_hash_does_not_receive_exception(self):
        root = self._root()
        fixture = root / "tests" / "C10CPreparePhysicalFixtures.gd"
        fixture.parent.mkdir(parents=True)
        raw = (EXACT_LINE + "\n# changed\n").encode("utf-8")
        fixture.write_bytes(raw)
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root)

    def test_scene_resource_reference_remains_forbidden(self):
        root = self._root()
        scene = root / "Main.tscn"
        scene.write_text('[ext_resource path="res://artifacts/tests/sample.png" type="Texture2D" id="1"]\n', encoding="utf-8")
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root)

if __name__ == "__main__":
    unittest.main(verbosity=2)
