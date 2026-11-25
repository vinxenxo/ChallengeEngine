from __future__ import annotations

import copy
import json
import os
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(os.environ.get("C11E_AUDIT_TEST_PROJECT_ROOT", str(Path(__file__).resolve().parents[3]))).resolve()
MODULE_ROOT = Path(__file__).resolve().parents[3]
TOOL_DIR = MODULE_ROOT / "tools" / "c11d" / "d9"
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))

import c11e_e6_challenge_drill_readback_audit_v1 as audit  # noqa: E402


class ChallengeDrillReadbackAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.root = PROJECT_ROOT.resolve()

    def test_challenge_plan_exact_18_envelopes_117_vectors(self) -> None:
        plan, _ = audit.read_json(self.root, audit.CHALLENGE_PLAN, audit.CHALLENGE_PLAN_SHA)
        result = audit.validate_challenge_plan(plan)
        self.assertEqual(result["vectors"], 117)
        self.assertEqual(result["selector_count"], 6)
        self.assertEqual(len(result["rows"]), 18)

    def test_challenge_plan_rejects_cardinality_drift(self) -> None:
        plan, _ = audit.read_json(self.root, audit.CHALLENGE_PLAN, audit.CHALLENGE_PLAN_SHA)
        altered = copy.deepcopy(plan)
        altered["counts"]["probes"] = 17
        with self.assertRaisesRegex(ValueError, "CARDINALITY"):
            audit.validate_challenge_plan(altered)

    def test_challenge_readback_is_static_and_runtime_held(self) -> None:
        result = audit.verify_challenge(self.root)
        self.assertEqual(result["status"], "PASS_STATIC_EVIDENCE_RECONCILED_RUNTIME_HELD")
        self.assertEqual(result["bound_envelope_checks"], 18)
        self.assertEqual(result["plan_contract"]["vectors"], 117)
        self.assertEqual(result["runtime_readback"], "NOT_PERFORMED")
        self.assertTrue(result["missing_d9_multi_selector_orchestrator"])

    def test_six_drill_receipts_match_exact_sha_and_family_contract(self) -> None:
        self.assertEqual(len(audit.DRILL_ROWS), 6)
        for row in audit.DRILL_ROWS:
            receipt, info = audit.read_json(self.root, row["path"], row["sha256"])
            self.assertEqual(info["status"], "PASS")
            core = audit.validate_drill_receipt_core(receipt, row)
            self.assertEqual(core["status"], "E4C_REUSE_EVIDENCE_CONTRACT_PASS")

    def test_drill_hydration_report_has_1680_passes_and_only_two_ch004_failures(self) -> None:
        result = audit.verify_drill_hydration_history(self.root)
        self.assertEqual(result["drill_receipts"], 6)
        self.assertEqual(result["drill_nested_file_checks"], 1680)
        self.assertEqual(result["drill_nested_file_checks_passed"], 1680)
        self.assertEqual(result["overall_failures"], 2)
        self.assertEqual(len(result["unrelated_ch004_historical_source_pin_divergences"]), 2)
        self.assertFalse(result["binary_media_rehashed_in_this_run"])

    def test_all_91_unique_drill_source_pins_match_current_checkout(self) -> None:
        receipts = []
        for row in audit.DRILL_ROWS:
            receipt, _ = audit.read_json(self.root, row["path"], row["sha256"])
            receipts.append((receipt, row))
        count, checks = audit.verify_drill_source_pins(self.root, receipts)
        self.assertEqual(count, 91)
        self.assertEqual(len(checks), 91)
        self.assertTrue(all(x["status"] == "PASS" for x in checks))

    def test_operator_timebase_decision_supersedes_stale_source_audit_field(self) -> None:
        result = audit.validate_drill_decision(self.root)
        self.assertEqual(result["decision"], "USER_DIRECTED_APPROVE_D_OWNED_V2")
        self.assertEqual(result["mapping"], "final_presentation_frame_index = pre_roll_frames + game_payload_frame_index")
        self.assertFalse(result["godot_invocation_authorized"])
        self.assertFalse(result["media_creation_authorized"])

    def test_protected_c11c_and_d48_authorities_match(self) -> None:
        result = audit.verify_protected_authorities(self.root)
        self.assertEqual(result["c11c_manifest"]["sha256"], audit.C11C_SHA)
        self.assertEqual(result["d4_8_policy"]["sha256"], audit.D48_SHA)

    def test_windows_receipt_paths_resolve_inside_checkout(self) -> None:
        path = audit.project_path_from_receipt(
            self.root,
            r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS" + "\\" + audit.DRILL_ROWS[0]["path"].replace("/", "\\"),
        )
        self.assertEqual(path, (self.root / audit.DRILL_ROWS[0]["path"]).resolve())

    def test_path_traversal_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            audit.safe_relative_path(self.root, "artifacts/../../outside.txt")


if __name__ == "__main__":
    unittest.main(verbosity=2)
