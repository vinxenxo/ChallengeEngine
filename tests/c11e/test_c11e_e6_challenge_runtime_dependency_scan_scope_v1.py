from __future__ import annotations
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
PREP_PATH = PACKAGE_ROOT / "tools" / "c11d" / "d9" / "c11e_e6_challenge_drill_next_gate_prepare_v1.py"
SPEC = importlib.util.spec_from_file_location("runtime_closure_prep", PREP_PATH)
prep = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(prep)

RUNTIME_PATHS = (
    "project.godot",
    "Main.tscn",
    "core/authoring/ChallengeMigrationAdapter.gd",
    "core/execution/ChallengeTimelineBuilder.gd",
    "core/authoring/ChallengeTimeLiine.gd",
    "core/authoring/TemporalCore.gd",
    "core/validation/ChallengeDefinitionValidator.gd",
    "core/presentation/PresentationProfile.gd",
    "core/validation/PresentationProfileValidator.gd",
    "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd",
    "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd",
    "GeneradorMaestro.gd",
)

class ChallengeRuntimeDependencyScanTests(unittest.TestCase):
    def _root_and_dependencies(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        ignore = root / "artifacts" / ".gdignore"
        ignore.parent.mkdir(parents=True)
        ignore.write_bytes(b"")
        dependencies = []
        for rel in RUNTIME_PATHS:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            if rel.endswith("C11EChallengeLiveEditorialConsumer.gd"):
                content = (
                    "if not FileAccess.file_exists(envelope_path):\n"
                    "var file := FileAccess.open(envelope_path, FileAccess.READ)\n"
                )
            else:
                content = "extends Node\n"
            raw = content.encode("utf-8")
            path.write_bytes(raw)
            dependencies.append({
                "path": rel, "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(), "status": "PASS",
            })
        return root, dependencies

    def test_historical_test_and_prototype_references_are_outside_runtime_closure(self):
        root, dependencies = self._root_and_dependencies()
        for rel in ("tests/C10CPreparePhysicalFixtures.gd", "tests/C11ABulkEnvelopeGenerator.gd", "tools/prototypes/example/Example.gd"):
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('const OUTPUT_DIR = "res://artifacts/legacy/output"\n', encoding="utf-8")
        self.assertEqual(prep.validate_artifact_scan_exclusion(root, dependencies), prep.ARTIFACTS_SCAN_EXCLUSION)

    def test_artifact_reference_in_active_challenge_scene_fails_closed(self):
        root, dependencies = self._root_and_dependencies()
        scene = root / "Main.tscn"
        scene.write_text('[ext_resource path="res://artifacts/tests/sample.png" type="Texture2D" id="1"]\n', encoding="utf-8")
        dependencies[1]["bytes"] = scene.stat().st_size
        dependencies[1]["sha256"] = hashlib.sha256(scene.read_bytes()).hexdigest()
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS:Main.tscn"):
            prep.validate_artifact_scan_exclusion(root, dependencies)

    def test_artifact_reference_in_active_challenge_script_fails_closed(self):
        root, dependencies = self._root_and_dependencies()
        active = root / "core/authoring/ChallengeMigrationAdapter.gd"
        active.write_text('var x = preload("res://artifacts/hidden.tres")\n', encoding="utf-8")
        dependencies[2]["bytes"] = active.stat().st_size
        dependencies[2]["sha256"] = hashlib.sha256(active.read_bytes()).hexdigest()
        with self.assertRaisesRegex(prep.AuditError, "GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS"):
            prep.validate_artifact_scan_exclusion(root, dependencies)

    def test_runtime_dependency_identity_and_hashes_are_mandatory(self):
        root, dependencies = self._root_and_dependencies()
        dependencies[2]["sha256"] = "0" * 64
        with self.assertRaisesRegex(prep.AuditError, "SHA256_MISMATCH"):
            prep.validate_artifact_scan_exclusion(root, dependencies)

    def test_missing_or_duplicate_runtime_dependency_fails_closed(self):
        root, dependencies = self._root_and_dependencies()
        with self.assertRaisesRegex(prep.AuditError, "CHALLENGE_RUNTIME_SCAN_CLOSURE_MISMATCH"):
            prep.validate_artifact_scan_exclusion(root, dependencies[:-1])
        duplicate = list(dependencies)
        duplicate[-1] = dict(duplicate[0])
        with self.assertRaisesRegex(prep.AuditError, "CHALLENGE_RUNTIME_SCAN_CLOSURE_MISMATCH"):
            prep.validate_artifact_scan_exclusion(root, duplicate)

    def test_absolute_fileaccess_contract_and_empty_gdignore_remain_mandatory(self):
        root, dependencies = self._root_and_dependencies()
        consumer = root / "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd"
        consumer.write_text('var x = FileAccess.open(envelope_path, FileAccess.READ)\n', encoding="utf-8")
        row = next(x for x in dependencies if x["path"].endswith("C11EChallengeLiveEditorialConsumer.gd"))
        row["bytes"] = consumer.stat().st_size
        row["sha256"] = hashlib.sha256(consumer.read_bytes()).hexdigest()
        with self.assertRaisesRegex(prep.AuditError, "CHALLENGE_ENVELOPE_FILEACCESS_CONTRACT_MISSING"):
            prep.validate_artifact_scan_exclusion(root, dependencies)

if __name__ == "__main__":
    unittest.main(verbosity=2)
