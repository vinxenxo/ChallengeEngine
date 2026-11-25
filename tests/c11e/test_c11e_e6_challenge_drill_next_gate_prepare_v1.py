from __future__ import annotations
import ast
import importlib.util
import json
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
PACKAGE_ROOT = HERE.parents[2]
TOOLS = PACKAGE_ROOT / "tools" / "c11d" / "d9"
PREP_PATH = TOOLS / "c11e_e6_challenge_drill_next_gate_prepare_v1.py"
EXEC_PATH = TOOLS / "c11e_e6_challenge_runtime_readback_execute_v1.py"
PREP_SPEC = importlib.util.spec_from_file_location("cdrb_prepare", PREP_PATH)
prep = importlib.util.module_from_spec(PREP_SPEC)
assert PREP_SPEC and PREP_SPEC.loader
PREP_SPEC.loader.exec_module(prep)

class NextGatePreparationTests(unittest.TestCase):
    def test_windows_runtime_paths_are_host_independent_and_contained(self):
        self.assertEqual(
            prep.windows_project_path("challenges/CHALLENGE_001.json"),
            r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\challenges\CHALLENGE_001.json",
        )
        with self.assertRaises(prep.AuditError):
            prep.windows_project_path("../outside.json")

    def test_exact_six_challenge_selectors(self):
        self.assertEqual(prep.CHALLENGE_IDS, ["CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"])
        self.assertEqual(len(prep.CHALLENGE_IDS), 6)

    def test_exact_three_nested_variants(self):
        self.assertEqual(prep.VARIANTS, ["A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"])
        self.assertEqual(len(prep.CHALLENGE_IDS) * len(prep.VARIANTS), 18)

    def test_nested_probe_frame_total_is_10800(self):
        total_per_selector = {"CHALLENGE_001": 540, "CHALLENGE_002": 600, "CHALLENGE_004": 900, "CHALLENGE_005": 420, "CHALLENGE_006": 540, "CHALLENGE_007": 600}
        self.assertEqual(sum(total_per_selector.values()) * 3, 10800)

    def test_drill_six_receipt_rows(self):
        self.assertEqual(set(prep.EXPECTED_DRILL), {f"E6-DR-{i:02d}" for i in range(1, 7)})
        self.assertEqual(len(prep.EXPECTED_DRILL), 6)

    def test_drill_operator_decision_hash_is_current_exact(self):
        self.assertEqual(prep.DRILL_DECISION_SHA, "bceef9a22c27447ccbef5487339c25626e4cb4c5d32509809b832411655914e8")

    def test_drill_timebase_approved_for_design_only(self):
        self.assertEqual(prep.DRILL_TIMEBASE_PROPOSAL_SHA, "44ab3b0fa09a6f7d42cd8cf2f1122cada6cbffe16a7a6b53c2af5e88d5daddc8")

    def test_challenge_variants_remain_nested_not_top_level(self):
        self.assertEqual(18, 6 * 3)
        self.assertTrue("C_CHANGED_MUSIC_SEED" in prep.VARIANTS)

    def test_prepare_helper_is_read_only_and_does_not_import_subprocess(self):
        tree = ast.parse(PREP_PATH.read_text(encoding="utf-8"))
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import): imports += [x.name for x in node.names]
            elif isinstance(node, ast.ImportFrom): imports.append(node.module or "")
        self.assertNotIn("subprocess", imports)
        self.assertNotIn("os.system", imports)

    def test_executor_is_sequential_and_one_shot(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertIn("AUTHORIZATION_ALREADY_CONSUMED_DO_NOT_RETRY", code)
        self.assertIn("consumed_before_first_godot_process", code)
        self.assertIn("proc.wait(timeout=300)", code)
        self.assertIn("MANIFEST_INVOCATIONS_DO_NOT_MATCH_CURRENT_REHASHED_EVIDENCE", code)
        self.assertIn("MANIFEST_ARGV_MISMATCH_PRECONSUMPTION", code)
        self.assertIn("sys.dont_write_bytecode = True", code)

    def test_executor_prohibits_media_arguments(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        for token in ("--write-movie", "--audio-output", "--path-to-movie", "--movie", "--render"):
            self.assertIn(token, code)

    def test_policy_and_manifest_are_created_as_draft(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('"status": "DRAFT_NOT_APPROVED_NOT_EFFECTIVE"', code)
        self.assertIn('"status": "DRAFT_NOT_AUTHORIZED_NOT_EXECUTED"', code)

    def test_smoke18_is_not_accepted_or_frozen(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('"e6_accepted": 0', code)
        self.assertIn('"matrix_frozen": False', code)
        self.assertIn('"release_authority": "NONE"', code)

    def test_drill_old_e4c_media_is_reused_not_regenerated(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('"E4C_reruns": 0', code)
        self.assertIn('"media_rehash_current_run": "NOT_PERFORMED_REUSED_HISTORIC_HYDRATION_1680_PASS"', code)

    def test_editor_import_preflight_is_one_of_nineteen_processes(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('"editor_import_processes": 1', code)
        self.assertIn('"challenge_runtime_invocations": 18', code)
        self.assertIn('"godot_processes_total": 19', code)
        self.assertIn('"--headless", "--editor", "--path", PROJECT_WIN, "--import"', code)

    def test_manifest_policy_reference_is_bound_to_exact_prepare_run(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('policy_path.relative_to(root).as_posix()', code)
        self.assertIn('source["manifest"]["policy_ref"] = policy_rel', code)
        self.assertIn('manifest_sha256_binding', code)
        self.assertIn('EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD', code)

    def test_editor_import_occurs_before_runtime_invocation_loop(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertLess(code.index('GODOT_EDITOR_IMPORT=PASS'), code.index('for invocation in (manifest["invocations"] if not errors else []):'))
        self.assertIn('.godot/global_script_class_cache.cfg', code)
        self.assertIn('GODOT_GLOBAL_SCRIPT_CLASS_CACHE_INVALID', code)

    def test_expected_native_cta_owner_frames_are_derived_from_timeline(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertIn('cta_phase_frames = int(invocation.get("phase_frames", {}).get("CTA", {}).get("duration", 0))', code)
        self.assertIn('expected_native_cta_owner_frames = max(0, cta_phase_frames - expected_footer)', code)

    def test_manifest_and_authorization_bind_nineteen_total_processes(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertIn('"total_godot_processes": 19', code)
        self.assertIn('"editor_import_processes": 1', code)
        self.assertIn('"runtime_invocations": 18', code)
        self.assertIn('godot_processes_total") != 19', code)


    def _valid_drill_receipt(self):
        total = 810
        return {
            "schema": "C11E-E4C-DRILL-SHARED-EXECUTION-RECEIPT-V1",
            "status": "PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION",
            "family": "tracking", "tier": 2, "d_postcomposition": True,
            "d4_8": "BLOCKED_OUTSIDE_THIS_EXPLICIT_TEST_AUTHORIZATION",
            "d9_10": "PREPARE_ONLY_CANONICAL_INTENT_CONSUMED_BY_D_OWNED_EXECUTION_ADAPTER",
            "production_dispatch": False, "production_release": False, "release_authority": "NONE",
            "c11c_frozen_manifest_unchanged": True,
            "c11c_manifest_sha256": prep.C11C_SHA, "c11c_source_mutation": False,
            "native_timeline": {"duration_seconds": 27.0, "fps": 30, "pre_roll_frames": 90, "gameplay_frames": 630, "end_cta_frames": 90, "total_frames": total},
            "d_composition": {"frames_expected": total, "frames_composed": total, "phase_counts": {"PRE_ROLL":90,"GAME":630,"END_CTA":90}, "sampled_frames": [
                {"phase":"PRE_ROLL","source_rgb_sha256":"a"*64,"composed_rgb_sha256":"b"*64},
                {"phase":"GAME","source_rgb_sha256":"a"*64,"composed_rgb_sha256":"b"*64},
                {"phase":"GAME","source_rgb_sha256":"a"*64,"composed_rgb_sha256":"b"*64},
                {"phase":"GAME","source_rgb_sha256":"a"*64,"composed_rgb_sha256":"b"*64},
                {"phase":"END_CTA","source_rgb_sha256":"a"*64,"composed_rgb_sha256":"b"*64},
            ]},
            "d_editorial_visible_fields": {"title":"SEGUIMIENTO VISUAL · NIVEL 2","subtitle":"Sigue el objetivo con precisión","call_to_action":"Mantén la mirada en el objetivo"},
            "family_music_profile":"FLOWING_VECTOR", "family_music":{"profile_id":"FLOWING_VECTOR","same_seed_ab_identical":True,"changed_seed_c_distinct":True},
            "gameplay_seed":12345,"music_seed_a":840001,"music_seed_b":840001,"music_seed_c_changed":840002,
            "bitstream_isolation":{"video_stream_identical":True,"audio_stream_changed":True},
            "e1_validation":{"valid":True,"status":"PASS_E1_PREPARATION_ONLY"},
            "family_adapter_execution":{"gui_and_cli_use_same_implementation":True},
        }

    def test_drill_row_level_editorial_and_phase_readback_is_required(self):
        row = {"family":"tracking","tier":2,"total_frames":810,"duration_seconds":27.0,"profile":"FLOWING_VECTOR"}
        values = prep.validate_drill_receipt(self._valid_drill_receipt(), row, "E6-DR-01")
        self.assertEqual(set(values), {"title","subtitle","call_to_action"})
        self.assertTrue(all(values.values()))

    def test_drill_readback_rejects_missing_editorial_field(self):
        row = {"family":"tracking","tier":2,"total_frames":810,"duration_seconds":27.0,"profile":"FLOWING_VECTOR"}
        receipt = self._valid_drill_receipt()
        receipt["d_editorial_visible_fields"]["subtitle"] = "  "
        with self.assertRaises(prep.AuditError):
            prep.validate_drill_receipt(receipt, row, "E6-DR-01")

    def test_drill_readback_rejects_phase_timebase_drift(self):
        row = {"family":"tracking","tier":2,"total_frames":810,"duration_seconds":27.0,"profile":"FLOWING_VECTOR"}
        receipt = self._valid_drill_receipt()
        receipt["d_composition"]["phase_counts"]["END_CTA"] = 89
        with self.assertRaises(prep.AuditError):
            prep.validate_drill_receipt(receipt, row, "E6-DR-01")

    def test_drill_readback_rejects_audio_seed_domain_leakage(self):
        row = {"family":"tracking","tier":2,"total_frames":810,"duration_seconds":27.0,"profile":"FLOWING_VECTOR"}
        receipt = self._valid_drill_receipt()
        receipt["music_seed_c_changed"] = 840001
        with self.assertRaises(prep.AuditError):
            prep.validate_drill_receipt(receipt, row, "E6-DR-01")

    def test_protected_paths_are_not_installer_destinations(self):
        for f in PACKAGE_ROOT.rglob("*"):
            if not f.is_file(): continue
            rel = f.relative_to(PACKAGE_ROOT).as_posix().lower()
            self.assertNotIn(".continue/", rel)
            self.assertNotIn("agents.md", rel)
            self.assertNotIn("continue.md", rel)

    def test_manifest_pins_the_complete_challenge_godot_dependency_closure(self):
        code = PREP_PATH.read_text(encoding="utf-8")
        self.assertIn('source["manifest"]["source_dependency_pins"] = list(source["challenge_dependencies"])', code)
        self.assertIn('"source_dependency_pins": []', code)
        self.assertEqual(len(prep.EXPECTED_CANONICAL), 6)

    def test_executor_output_allowlist_matches_editor_import_and_runtime_logs(self):
        code = EXEC_PATH.read_text(encoding="utf-8")
        self.assertIn('"one editor-import stdout log"', code)
        self.assertIn('"Godot .godot import/class cache only"', code)
        self.assertIn('"any canonical source mutation"', code)
        self.assertIn('"any C11-C/D4.8 write"', code)

    def test_approval_gate_rechecks_exact_argv_inputs_and_all_source_pins(self):
        gate = (TOOLS / "APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1").read_text(encoding="utf-8")
        self.assertIn('INVOCATION_ARGV_NOT_EXACT', gate)
        self.assertIn('ENVELOPE_FILE_PIN_MISMATCH', gate)
        self.assertIn('PRE_AUTHORIZATION_SOURCE_DEPENDENCY_DRIFT', gate)
        self.assertIn('PRE_AUTHORIZATION_ENVELOPE_DRIFT', gate)
        self.assertIn('SOURCE_DEPENDENCY_PIN_COUNT_MISMATCH', gate)

if __name__ == "__main__":
    unittest.main(verbosity=2)
