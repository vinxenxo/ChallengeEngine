from __future__ import annotations
import hashlib, json, unittest, ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN_ID = "CH192_F1A69E6DDED9204903F32E07DCB8DE43"
CHVIS = ROOT / "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3" / RUN_ID
MANIFEST = ROOT / "artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json"
ACTIVATION = CHVIS / "P14_FINAL_MANIFEST_BINDING_V1.json"
P14 = CHVIS / "P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json"
REGISTER = CHVIS / "P13_APPROVAL_REGISTER_V1.json"
RUNNER = ROOT / "tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis192_v1.py"
STATEMENT = "ya tenemos el pass verde, tienes aproved para continuar y lanzar smoke18 completo con godot"

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def sidecar_ok(path: Path):
    side = Path(str(path) + ".sha256")
    return side.is_file() and side.read_text(encoding="ascii").strip() == sha(path) + "  " + path.name

class TestCHVIS192G4AuthorizedBundleV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = read(MANIFEST)
        cls.activation = read(ACTIVATION)
        cls.p14 = read(P14)
        cls.register = read(REGISTER)

    def test_01_final_manifest_and_sidecar_hash_bind_to_p14(self):
        self.assertTrue(MANIFEST.is_file())
        self.assertTrue(sidecar_ok(MANIFEST))
        self.assertTrue(sidecar_ok(ACTIVATION))
        self.assertEqual(self.activation["final_g4_manifest_sha256"], sha(MANIFEST))
        self.assertEqual(self.activation["final_g4_manifest_path"], "artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json")

    def test_02_fresh_chvis192_run_identity_and_schema(self):
        self.assertEqual(self.manifest["manifest_id"], "SMOKE18G4_20261215_CHVIS192_DONLYV3")
        self.assertEqual(self.manifest["challenge"]["run_id"], RUN_ID)
        self.assertEqual(self.manifest["status"], "FINAL_EXECUTION_READY_OPERATOR_APPROVED")
        self.assertEqual(self.manifest["p14_approval_id"], self.activation["approval_id"])

    def test_03_p13_register_has_exactly_18_approved_bindings(self):
        self.assertTrue(sidecar_ok(REGISTER))
        self.assertEqual(self.register["record_count"], 18)
        self.assertEqual(self.register["approved_count"], 18)
        self.assertEqual(self.register["runtime_authorized"], False)
        self.assertEqual({r["ordinal"] for r in self.register["records"]}, set(range(1, 19)))

    def test_04_each_candidate_descriptor_and_approval_hashes_match(self):
        for ordinal in range(1, 19):
            n = f"{ordinal:03d}"
            candidate = CHVIS / f"P13_CANDIDATE_{n}.json"
            descriptor = CHVIS / f"INVOCATION_{n}.json"
            approval = CHVIS / f"P13_BINDING_APPROVAL_{n}.json"
            self.assertTrue(sidecar_ok(candidate), n)
            self.assertTrue(sidecar_ok(descriptor), n)
            self.assertTrue(sidecar_ok(approval), n)
            c, d, a = read(candidate), read(descriptor), read(approval)
            self.assertEqual(c["schema"], "C11E-CHVIS192-P13-BINDING-CANDIDATE-V1")
            self.assertEqual(c["runtime_authorized"], False)
            self.assertEqual(c["godot_git_hash_prefix"], "a13da4feb")
            self.assertEqual(c["invocation_sha256"], sha(descriptor))
            self.assertEqual(a["binding"]["candidate_sha256"], sha(candidate))
            self.assertEqual(a["binding"]["descriptor_sha256"], sha(descriptor))
            self.assertEqual(a["binding"]["exact_argv"], c["exact_argv"])
            self.assertEqual(a["status"], "APPROVED_FOR_EXACT_CHVIS192_P13_BINDING_RUNTIME_HELD")
            self.assertEqual(a["runtime_authorized"], False)
            self.assertEqual(a["operator_approval"]["statement"], STATEMENT)

    def test_05_process_prefix_is_exact_chvis192_scene_for_all_18(self):
        expected = self.manifest["challenge"]["actual_process_argv_prefix"]
        self.assertEqual(expected[4], "res://tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn")
        for i in range(1, 19):
            c = read(CHVIS / f"P13_CANDIDATE_{i:03d}.json")
            self.assertEqual(c["process_argv_candidate"][:6], expected)
            self.assertEqual(c["process_argv_candidate"][6:], c["exact_argv"])

    def test_06_p14_receipt_matches_operator_scope_and_statement(self):
        self.assertTrue(sidecar_ok(P14))
        self.assertEqual(self.p14["approval_id"], self.activation["approval_id"])
        self.assertTrue(self.p14["operator_approval"]["one_shot_g4_approval_received"])
        self.assertTrue(self.p14["operator_approval"]["no_reapproval_required_for_identical_scope_after_final_manifest_binding"])
        self.assertEqual(self.p14["operator_approval"]["statement"], STATEMENT)
        for k in ("scope_id","top_level_rows","challenge_nested_invocations","challenge_expected_processes","challenge_expected_native_composed_sample_pairs","challenge_expected_pngs","loop_expected_frame_compositions","loop_expected_review_pngs","drill_expected_frame_compositions","drill_expected_review_pngs","execution_order","max_concurrency","failure_policy","automatic_retries","challenge_timeout_seconds_per_process","challenge_timeout_operator_approved","total_pixel_compositions","total_review_pngs","row_receipts"):
            self.assertEqual(self.manifest["scope"][k], self.p14["scope"][k], k)

    def test_07_exact_g4_scope_totals(self):
        self.assertEqual(self.manifest["scope"]["top_level_rows"], 18)
        self.assertEqual(self.manifest["scope"]["challenge_expected_processes"], 18)
        self.assertEqual(self.manifest["scope"]["loop_expected_frame_compositions"], 3990)
        self.assertEqual(self.manifest["scope"]["drill_expected_frame_compositions"], 4380)
        self.assertEqual(self.manifest["scope"]["total_pixel_compositions"], 8370)
        self.assertEqual(self.manifest["scope"]["total_review_pngs"], 306)
        self.assertEqual(self.manifest["scope"]["execution_order"], ["CHALLENGE","LOOP","DRILL"])
        self.assertEqual(self.manifest["scope"]["failure_policy"], "STOP_FIRST_FAILURE")
        self.assertFalse(self.manifest["scope"]["automatic_retries"])
        self.assertEqual(self.manifest["scope"]["max_concurrency"], 1)

    def test_08_runtime_prohibitions_and_acceptance_boundary(self):
        for k in ("audio_decode","audio_generation","audio_playback","wav_mutation","d3_audio","ffprobe","video_encode","mux","dispatch","batch_id","g5","release"):
            self.assertTrue(self.manifest["prohibited_operations"][k], k)
        self.assertEqual(self.manifest["governance"]["E6_ACCEPTED"], "0/18_PENDING_HUMAN_VISUAL_REVIEW")
        self.assertEqual(self.manifest["governance"]["G5"], "NOT_AUTHORIZED")
        self.assertEqual(self.manifest["governance"]["release_authority"], "NONE")

    def test_09_runtime_authorization_files_and_output_roots_are_absent(self):
        for i in range(1, 19):
            self.assertFalse((CHVIS / f"AUTHORIZATION_REQUEST_{i:03d}.json").exists())
            self.assertFalse((CHVIS / f"AUTHORIZATION_REQUEST_{i:03d}.json.sha256").exists())
        self.assertFalse((ROOT / "artifacts/tests/c11e/e6_g4_smoke18_visual_v7").exists())
        self.assertFalse((ROOT / "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_runtime_v2" / RUN_ID).exists())

    def test_10_runner_source_hash_and_preflight_mode_are_bound(self):
        self.assertTrue(RUNNER.is_file())
        self.assertEqual(sha(RUNNER), self.manifest["runner"]["sha256"])
        source = RUNNER.read_text(encoding="utf-8")
        compile(source, str(RUNNER), "exec")
        self.assertIn("--preflight-only", source)
        self.assertIn("--execute", source)
        self.assertIn("if args.preflight_only", source)
        self.assertIn('"godot_git_hash_prefix": c["godot_git_hash_prefix"]', source)
        self.assertNotIn("args[4] =", source)

    def test_11_controller_and_scene_pins_are_exact(self):
        controller = ROOT / "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd"
        scene = ROOT / "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn"
        self.assertEqual(sha(controller), self.manifest["challenge"]["chvis192_controller_sha256"])
        self.assertEqual(sha(scene), self.manifest["challenge"]["chvis192_scene_sha256"])

    def test_12_matrix_v5_and_protected_anchors_remain_pinned(self):
        pins = self.manifest["pins"]
        self.assertEqual(pins["matrix_v5_sha256"], "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f")
        self.assertEqual(pins["protected_c11c_freeze_manifest_sha256"], "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953")
        self.assertEqual(pins["protected_d48_v2_sha256"], "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07")

    def test_13_chvis191_failed_one_shot_is_still_separate(self):
        self.assertEqual(self.manifest["manifest_id"], "SMOKE18G4_20261215_CHVIS192_DONLYV3")
        self.assertNotEqual(self.manifest["manifest_id"], "SMOKE18G4_20261215_CHVIS191_DONLYV3")
        self.assertEqual(self.manifest["challenge"]["source_run_id"], "CHVIS180PREP_20261203T203720Z_AE90D82D")

    def test_14_chvis191_consumed_attempt_is_not_reused(self):
        self.assertEqual(self.manifest["manifest_id"], "SMOKE18G4_20261215_CHVIS192_DONLYV3")
        self.assertNotEqual(self.manifest["manifest_id"], "SMOKE18G4_20261215_CHVIS191_DONLYV3")
        self.assertEqual(self.activation["approval_id"], "P14-SMOKE18-G4-ONE-SHOT-20261215-CHVIS192")
        source = RUNNER.read_text(encoding="utf-8")
        self.assertNotIn("SMOKE18G4_20261215_CHVIS191_DONLYV3", source)
        self.assertIn("same_run_retry", self.manifest["governance"])
        # Live V4 receipt, transaction journal and CHVIS191 incident file hashes are checked by the ADD_ONLY installer on target.


    def test_15_all_p13_register_paths_match_g4_manifest_approval_pins(self):
        approvals = {x["path"]: x for x in self.manifest["challenge"]["approvals"]}
        self.assertEqual(len(approvals), 18)
        self.assertEqual(len(self.register["records"]), 18)
        for ordinal, rec in enumerate(self.register["records"], 1):
            n = f"{ordinal:03d}"
            leaf = f"P13_BINDING_APPROVAL_{n}.json"
            self.assertEqual(rec["approval_path"], leaf)
            self.assertIn(leaf, approvals)
            pin = approvals[leaf]
            self.assertEqual(pin["path"], leaf)
            self.assertEqual(pin["sha256"], rec["approval_sha256"])
            approval_file = CHVIS / leaf
            self.assertEqual(sha(approval_file), rec["approval_sha256"])
            self.assertEqual(pin["sidecar_sha256"], sha(Path(str(approval_file) + ".sha256")))
            self.assertEqual(Path(str(approval_file) + ".sha256").read_text(encoding="ascii").strip(), rec["approval_sha256"] + "  " + leaf)

    def test_16_v2_incident_and_current_continuity_docs_record_the_failed_closed_boundary(self):
        incident = ROOT / "docs/current/e/smoke18/20261216/C11E_CHVIS192_AUTHORIZED_APPLY_V1_INCIDENT_AND_V2_CORRECTIVE_RECORD.md"
        master = ROOT / "docs/current/e/C11E_MASTER_HANDOVER_20261216_V51.md"
        start = ROOT / "docs/current/e/prompts/C11E_NEXT_WINDOW_START_PROMPT_20261216_V277.md"
        for p in (incident, master, start):
            self.assertTrue(p.is_file())
        body = incident.read_text(encoding="utf-8")
        self.assertIn("P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001", body)
        self.assertIn("forward-slash", body)
        self.assertIn("before", body.lower())
        self.assertIn("V2", body)
        self.assertIn("FAILED_CLOSED_BEFORE_TRANSACTION", body)
        self.assertIn("failed before transaction", master.read_text(encoding="utf-8").lower())
        self.assertIn("G4", start.read_text(encoding="utf-8"))

    def test_17_authorization_is_bound_but_no_runtime_consumption_marker_is_packaged(self):
        self.assertIs(self.manifest["authority"]["execution_authorized"], True)
        self.assertEqual(self.manifest["status"], "FINAL_EXECUTION_READY_OPERATOR_APPROVED")
        for i in range(1, 19):
            self.assertFalse((CHVIS / f"AUTHORIZATION_REQUEST_{i:03d}.json").exists())
            self.assertFalse((CHVIS / f"AUTHORIZATION_REQUEST_{i:03d}.json.sha256").exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
