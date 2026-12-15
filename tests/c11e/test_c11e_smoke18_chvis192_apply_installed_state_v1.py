from __future__ import annotations
import hashlib
import json
import os
import unittest
import zipfile
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parents[2]
RUN_ID = "CH192_F1A69E6DDED9204903F32E07DCB8DE43"
RUN_REL = Path("artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3") / RUN_ID
RUN = ROOT / RUN_REL
ZIP_NAME = "SMOKE18_CHVIS192_G4_RECOVERY_APPLY_20261215_V4.zip"
ZIP = Path.home() / "Downloads" / ZIP_NAME
RECEIPT_NAME = "CHVIS192_APPLY_INSTALL_RECEIPT_V1.json"
JOURNAL_NAME = "CHVIS192_APPLY_TRANSACTION_JOURNAL_V1.json"
OUTCOME_NAME = "CHVIS192_APPLY_TRANSACTION_OUTCOME_V1.json"
EXPECTED_PLAN_SHA = "4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970"
EXPECTED_PLAN_BINDING = "48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3"
EXPECTED_CONTROLLER_SHA = "6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d"
EXPECTED_SCENE_SHA = "be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516"
EXPECTED_C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
EXPECTED_D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
SOURCE_RECONCILIATION_SHA256 = "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f"
EXPECTED_G4_SHA = "d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b"
EXPECTED_CONTROL_TEMPS = {
    "journal": ".c192ctl_001.tmp",
    "journal_sidecar": ".c192ctl_002.tmp",
    "outcome": ".c192ctl_003.tmp",
    "outcome_sidecar": ".c192ctl_004.tmp",
    "receipt": ".c192_123.tmp",
    "receipt_sidecar": ".c192_124.tmp",
}
MAX_PATH = 220


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def verify_sidecar(path: Path, expected_digest: str | None = None):
    side = Path(str(path) + ".sha256")
    line = side.read_text(encoding="ascii").rstrip("\r\n")
    actual = sha_file(path)
    expected = expected_digest or actual
    assert line == f"{expected}  {path.name}"
    assert actual == expected


class TestCHVIS192ApplyInstalledState(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not ZIP.is_file():
            raise RuntimeError(f"V4_PACKAGE_ZIP_MISSING_FROM_DOWNLOADS: {ZIP}")
        cls.zip_sha = sha_file(ZIP)
        cls.zip_sidecar = Path(str(ZIP) + ".sha256")
        if not cls.zip_sidecar.is_file():
            raise RuntimeError(f"V4_PACKAGE_ZIP_SIDECAR_MISSING: {cls.zip_sidecar}")
        if cls.zip_sidecar.read_text(encoding="ascii").rstrip("\r\n") != f"{cls.zip_sha}  {ZIP.name}":
            raise RuntimeError("V4_PACKAGE_ZIP_SIDECAR_MISMATCH")
        cls.archive = zipfile.ZipFile(ZIP, "r")
        bad = cls.archive.testzip()
        if bad is not None:
            raise RuntimeError(f"V4_PACKAGE_ZIP_CRC_FAILURE: {bad}")
        cls.manifest_raw = cls.archive.read("__PACKAGE__/PACKAGE_MANIFEST_V1.json")
        cls.manifest_sha = sha_bytes(cls.manifest_raw)
        manifest_side = cls.archive.read("__PACKAGE__/PACKAGE_MANIFEST_V1.json.sha256").decode("ascii").rstrip("\r\n")
        if manifest_side != f"{cls.manifest_sha}  PACKAGE_MANIFEST_V1.json":
            raise RuntimeError("V4_PACKAGE_MANIFEST_SIDECAR_MISMATCH")
        cls.manifest = json.loads(cls.manifest_raw.decode("utf-8"))
        cls.receipt_path = RUN / RECEIPT_NAME
        cls.journal_path = RUN / JOURNAL_NAME
        cls.receipt = read_json(cls.receipt_path)
        cls.journal = read_json(cls.journal_path)

    @classmethod
    def tearDownClass(cls):
        archive = getattr(cls, "archive", None)
        if archive is not None:
            archive.close()

    def test_01_archive_identity_matches_install_receipt(self):
        self.assertEqual(self.receipt["package_zip_sha256"], self.zip_sha)
        self.assertEqual(self.receipt["package_manifest_sha256"], self.manifest_sha)
        self.assertEqual(self.manifest["run_id"], RUN_ID)
        self.assertEqual(self.manifest["artifact_id"], "SMOKE18_CHVIS192_G4_RECOVERY_APPLY_20261215_V4")

    def test_02_archive_has_exact_member_set_and_crc(self):
        expected = {"README_OPERATOR_ES.md", "__PACKAGE__/PACKAGE_MANIFEST_V1.json", "__PACKAGE__/PACKAGE_MANIFEST_V1.json.sha256"}
        expected.update("payload/" + row["path"] for row in self.manifest["files"])
        self.assertEqual(set(self.archive.namelist()), expected)
        self.assertEqual(len(expected), 125)

    def test_03_manifest_has_122_unique_payload_records(self):
        rows = self.manifest["files"]
        self.assertEqual(len(rows), 122)
        names = [row["path"].lower() for row in rows]
        self.assertEqual(len(names), len(set(names)))

    def test_04_install_receipt_is_committed_and_bound(self):
        verify_sidecar(self.receipt_path)
        self.assertEqual(self.receipt["schema"], "C11E-CHVIS192-APPLY-INSTALL-RECEIPT-V1")
        self.assertEqual(self.receipt["status"], "PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD")
        self.assertEqual(self.receipt["transaction_status"], "COMMITTED")
        self.assertEqual(self.receipt["new_run_id"], RUN_ID)
        self.assertEqual(self.receipt["active_checkout"].rstrip("\\/"), str(ROOT).rstrip("\\/"))

    def test_05_journal_sha_and_sidecar_are_receipt_bound(self):
        verify_sidecar(self.journal_path, self.receipt["transaction_journal_sha256"])
        self.assertEqual(sha_file(Path(str(self.journal_path) + ".sha256")), self.receipt["transaction_journal_sidecar_sha256"])

    def test_06_journal_and_receipt_transaction_ids_match(self):
        self.assertEqual(self.journal["schema"], "C11E-CHVIS192-APPLY-TRANSACTION-JOURNAL-V1")
        self.assertEqual(self.journal["transaction_id"], self.receipt["transaction_id"])
        self.assertEqual(self.journal["run_id"], RUN_ID)
        self.assertEqual(self.journal["status"], "PREPARED_BEFORE_FIRST_PAYLOAD_MUTATION")
        self.assertEqual(self.receipt["transaction_status"], "COMMITTED")

    def test_07_journal_operations_match_first_pass_added_count(self):
        self.assertEqual(self.journal["payload_add_count"], self.receipt["added_files"])
        self.assertEqual(len(self.journal["operations"]), self.receipt["added_files"])
        self.assertEqual(self.receipt["added_files"] + self.receipt["identical_files"], 122)

    def test_08_all_122_installed_payloads_match_archive_manifest(self):
        for row in self.manifest["files"]:
            target = ROOT.joinpath(*row["path"].split("/"))
            self.assertTrue(target.is_file(), row["path"])
            raw = target.read_bytes()
            self.assertEqual(len(raw), row["bytes"], row["path"])
            self.assertEqual(sha_bytes(raw), row["sha256"], row["path"])

    def test_09_journal_operation_postimages_match_filesystem(self):
        for op in self.journal["operations"]:
            target = Path(op["target"])
            self.assertTrue(target.is_file(), op["path"])
            self.assertEqual(target.stat().st_size, op["bytes"], op["path"])
            self.assertEqual(sha_file(target), op["sha256"], op["path"])
            self.assertEqual(op["operation"], "ADD_ONLY_ATOMIC")

    def test_10_source_pins_are_32_and_still_match(self):
        pins = self.manifest["preflight_source_pins"]
        self.assertEqual(len(pins), 32)
        for pin in pins:
            target = ROOT.joinpath(*pin["path"].split("/"))
            self.assertTrue(target.is_file(), pin["path"])
            self.assertEqual(target.stat().st_size, pin["bytes"], pin["path"])
            self.assertEqual(sha_file(target), pin["sha256"], pin["path"])

    def test_11_both_protected_anchors_are_unchanged(self):
        expected = {
            "release/C11C_FREEZE_PACKAGE_MANIFEST.json": EXPECTED_C11C_SHA,
            "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json": EXPECTED_D48_SHA,
        }
        anchors = self.manifest["protected_anchor_pins"]
        self.assertEqual(len(anchors), 2)
        for anchor in anchors:
            self.assertEqual(anchor["sha256"], expected[anchor["path"]])
            target = ROOT.joinpath(*anchor["path"].split("/"))
            expected_bytes = 796318 if anchor["path"] == "release/C11C_FREEZE_PACKAGE_MANIFEST.json" else 12996
            self.assertEqual(target.stat().st_size, expected_bytes)
            self.assertEqual(sha_file(target), expected[anchor["path"]])

    def test_21_d48_verified_source_provenance_matches_manifest_and_test(self):
        source = self.manifest["protected_anchor_pin_sources"]
        self.assertEqual(len(source), 1)
        row = source[0]
        self.assertEqual(row["path"], "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json")
        self.assertEqual(row["source_field"], "authority_pin_correction.verified_sha256")
        self.assertEqual(row["source_sha256"], SOURCE_RECONCILIATION_SHA256)
        self.assertEqual(row["verified_sha256"], EXPECTED_D48_SHA)
        self.assertRegex(row["verified_sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(row["verified_bytes"], 12996)
        self.assertNotEqual(row["rejected_superseded_transcription"], row["verified_sha256"])
        self.assertEqual(len(row["rejected_superseded_transcription"]), 65)
        pin = next(x for x in self.manifest["protected_anchor_pins"] if x["path"] == row["path"])
        self.assertEqual(pin["sha256"], row["verified_sha256"])
        self.assertEqual(pin["bytes"], row["verified_bytes"])

    def test_12_previous_chvis191_incident_evidence_is_preserved(self):
        evidence = self.journal["preserved_incident_evidence"]
        self.assertEqual(len(evidence), 6)
        labels = {row["label"] for row in evidence}
        self.assertEqual(labels, {"OLD_G4_RUN_STATE", "OLD_G4_FAILURE", "OLD_CONSUMED_ONE_SHOT_MARKER", "OLD_RUNTIME_AUTHORIZATION", "OLD_RUNTIME_AUTHORIZATION_SIDECAR", "OLD_GODOT_LOG"})
        for row in evidence:
            path = Path(row["path"])
            self.assertTrue(path.is_file(), row["label"])
            self.assertEqual(path.stat().st_size, row["bytes"], row["label"])
            self.assertEqual(sha_file(path), row["sha256"], row["label"])

    def test_13_control_temp_map_matches_exact_six_names(self):
        self.assertEqual(self.manifest["install_transaction_contract"]["control_temp_paths"], EXPECTED_CONTROL_TEMPS)

    def test_14_all_payload_and_payload_temp_paths_fit_220_char_budget(self):
        root = PureWindowsPath(str(ROOT))
        for index, row in enumerate(self.manifest["files"], 1):
            rel = PureWindowsPath(row["path"].replace("/", "\\"))
            target = root / rel
            payload_temp = target.parent / f".c192_{index:03d}.tmp"
            self.assertLessEqual(len(str(target)), MAX_PATH, row["path"])
            self.assertLessEqual(len(str(payload_temp)), MAX_PATH, row["path"])

    def test_15_all_control_paths_and_control_temps_fit_220_char_budget(self):
        root = PureWindowsPath(str(ROOT))
        rel = PureWindowsPath(self.manifest["install_transaction_contract"]["journal_path"].replace("/", "\\"))
        parent = root.joinpath(*rel.parts[:-1])
        targets = [
            self.manifest["install_transaction_contract"]["journal_path"],
            self.manifest["install_transaction_contract"]["journal_path"] + ".sha256",
            self.manifest["install_transaction_contract"]["outcome_path"],
            self.manifest["install_transaction_contract"]["outcome_path"] + ".sha256",
            self.manifest["install_receipt_path"],
            self.manifest["install_receipt_path"] + ".sha256",
        ]
        for rel_path in targets:
            absolute = root.joinpath(*PureWindowsPath(rel_path.replace("/", "\\")).parts)
            self.assertLessEqual(len(str(absolute)), MAX_PATH, rel_path)
        for name in EXPECTED_CONTROL_TEMPS.values():
            self.assertLessEqual(len(str(parent / name)), MAX_PATH, name)

    def test_16_18_p13_candidates_are_pending_and_unauthorized(self):
        register = read_json(RUN / "P13_CANDIDATE_REGISTER_V1.json")
        self.assertEqual(register["candidate_count"], 18)
        self.assertEqual(register["approval_boundary"]["p13_approved_count"], 0)
        self.assertFalse(register["runtime_boundary"]["runtime_authorized"])
        for i in range(1, 19):
            candidate = read_json(RUN / f"P13_CANDIDATE_{i:03d}.json")
            self.assertFalse(candidate["runtime_authorized"])
            self.assertEqual(candidate["status"], "PENDING_OPERATOR_AUTHORIZATION")

    def test_17_no_chvis192_runtime_authorization_exists(self):
        for i in range(1, 19):
            self.assertFalse((RUN / f"AUTHORIZATION_REQUEST_{i:03d}.json").exists())
            self.assertFalse((RUN / f"AUTHORIZATION_REQUEST_{i:03d}.json.sha256").exists())
        runtime = ROOT / "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_runtime_v2"
        self.assertFalse(runtime.exists())
        self.assertFalse(self.receipt["runtime_authorized"])
        self.assertFalse(self.receipt["p14_created"])

    def test_18_plan_controller_and_scene_pins_are_exact(self):
        plan = RUN / "PLAN_V1.json"
        self.assertEqual(sha_file(plan), EXPECTED_PLAN_SHA)
        verify_sidecar(plan, EXPECTED_PLAN_SHA)
        p = read_json(plan)
        self.assertEqual(p["plan_binding_sha256"], EXPECTED_PLAN_BINDING)
        self.assertEqual(p["integration"]["scene"], "res://tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn")
        self.assertEqual(p["integration"]["controller"], "res://tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd")
        self.assertEqual(sha_file(ROOT / "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd"), EXPECTED_CONTROLLER_SHA)
        self.assertEqual(sha_file(ROOT / "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn"), EXPECTED_SCENE_SHA)

    def test_19_no_outcome_record_on_committed_success(self):
        self.assertFalse((RUN / OUTCOME_NAME).exists())
        self.assertFalse(Path(str(RUN / OUTCOME_NAME) + ".sha256").exists())

    def test_20_receipt_keeps_all_runtime_authority_held(self):
        self.assertFalse(self.receipt["godot_launched"])
        self.assertFalse(self.receipt["qimage_invoked"])
        self.assertFalse(self.receipt["ffmpeg_invoked"])
        self.assertFalse(self.receipt["audio_processed"])
        self.assertFalse(self.receipt["runtime_authorized"])
        self.assertEqual(self.receipt["p13_approved"], 0)
        self.assertFalse(self.receipt["p14_created"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
