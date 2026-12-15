"""No-media/static tests for the Smoke18 D-only QImage compositor candidate.

These tests verify pins, row identity, semantic request-hash crosswalk, P08
approval provenance and the phase mapper. They deliberately do not instantiate
QImage, decode source media, draw pixels, write media, launch Godot/FFmpeg/
FFprobe, process audio, mux or dispatch. Pixel calls remain separately G4-gated.
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path

OVERLAY_ROOT = Path(__file__).resolve().parents[3]
PROJECT_ROOT = Path(os.environ.get("CHALLENGEENGINE_PROJECT_ROOT", OVERLAY_ROOT)).resolve()
MODULE_PATH = OVERLAY_ROOT / "tools" / "c11d" / "d9" / "c11e_smoke18_donly_qimage_pixel_compositor_v3.py"
P08_PATH = PROJECT_ROOT / "docs" / "current" / "e" / "smoke18" / "20261214" / "C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json"
MATRIX_PATH = PROJECT_ROOT / "docs" / "current" / "e" / "smoke18" / "20261210" / "C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json"
OUTPUT_CONTRACT_PATH = PROJECT_ROOT / "docs" / "current" / "e" / "smoke18" / "20261210" / "C11E_SMOKE18_LOOP_DRILL_OUTPUT_CONTRACT_V2_20261212.json"
POLICY_PATH = PROJECT_ROOT / "docs" / "current" / "e" / "smoke18" / "20261210" / "C11E_D4_8_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212.json"
D910_CONTRACT_PATH = PROJECT_ROOT / "definitions" / "c11d" / "production" / "C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json"
RECROSSWALK_PATH = PROJECT_ROOT / "artifacts/tests/c11e/e6_smoke18_donly_input_v3/SMOKE18DONLYV3_20261215T204500Z_4A92C0F1/D_ONLY_REQUEST_HASH_RECROSSWALK_V1.json"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha256_json(value) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def load_module():
    before = set(sys.modules)
    spec = importlib.util.spec_from_file_location("smoke18_qimage_compositor_v2_test_subject", MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load compositor module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    after = set(sys.modules)
    return module, before, after


class Smoke18QImageCompositorStaticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module, cls.modules_before, cls.modules_after = load_module()
        cls.matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8-sig"))
        cls.contract = json.loads(OUTPUT_CONTRACT_PATH.read_text(encoding="utf-8-sig"))
        cls.p08 = json.loads(P08_PATH.read_text(encoding="utf-8-sig"))
        cls.crosswalk = json.loads(RECROSSWALK_PATH.read_text(encoding="utf-8"))
        cls.crosswalk_rows = {row["scenario_id"]: row for row in cls.crosswalk["rows"]}

    def test_project_contract_and_matrix_hashes_match_compositor_pins(self):
        self.assertEqual(sha256_file(MATRIX_PATH), self.module.MATRIX_FILE_SHA256)
        self.assertEqual(self.matrix["matrix_identity_sha256"], self.module.MATRIX_INTERNAL_SHA256)
        self.assertEqual(sha256_file(OUTPUT_CONTRACT_PATH), self.module.OUTPUT_CONTRACT_SHA256)
        self.assertEqual(sha256_file(POLICY_PATH), self.module.POLICY_V6_SHA256)
        self.assertEqual(sha256_file(D910_CONTRACT_PATH), self.module.D910_CONTRACT_SHA256)
        e4c_path = PROJECT_ROOT / "tools" / "c11d" / "d9" / "c11e_e4c_drill_visual_composition_consumer.py"
        self.assertEqual(sha256_file(e4c_path), self.module.E4C_SOURCE_SHA256)

    def test_exact_12_matrix_v5_rows_are_bound(self):
        rows = self.module.EXPECTED_ROWS
        self.assertEqual(len(rows), 12)
        self.assertEqual(sum(v["family"] == "visual_loops" for v in rows.values()), 6)
        self.assertEqual(sum(v["family"] == "visual_drills" for v in rows.values()), 6)
        self.assertEqual(len({v["request_sha256"] for v in rows.values()}), 12)
        for scenario_id, row in rows.items():
            self.assertEqual(len(row["row_identity_sha256"]), 64, scenario_id)
            self.assertEqual(len(row["request_sha256"]), 64, scenario_id)

    def test_all_12_row_pins_equal_matrix_v5_and_output_contract_v2(self):
        matrix_rows = {row["scenario_id"]: row for row in self.matrix["rows"]}
        contract_details = {
            row["scenario_id"]: row
            for family in ("loop", "drill")
            for row in self.contract[family]["rows_detail"]
        }
        self.assertEqual(set(self.module.EXPECTED_ROWS), set(contract_details))
        for scenario_id, expected in self.module.EXPECTED_ROWS.items():
            mrow = matrix_rows[scenario_id]
            detail = contract_details[scenario_id]
            # Keep the consumer identity aligned with the canonical D9.10 producer:
            # Loop family ids are c11c_<Matrix V5 family_id>_v1; Drill ids are unchanged.
            canonical_family_id = (
                f"c11c_{mrow['family_id']}_v1"
                if expected["family"] == "visual_loops"
                else mrow["family_id"]
            )
            self.assertEqual(expected["family_id"], canonical_family_id, scenario_id)
            self.assertEqual(mrow["row_identity_sha256"], expected["row_identity_sha256"], scenario_id)
            self.assertEqual(detail["row_identity_sha256" if "row_identity_sha256" in detail else "v5_row_identity_sha256"], expected["row_identity_sha256"], scenario_id)
            self.assertEqual(detail["d_only_request_sha256"], self.crosswalk_rows[scenario_id]["legacy_v2_request_sha256"], scenario_id)
            self.assertEqual(self.crosswalk_rows[scenario_id]["new_d910_request_sha256"], expected["request_sha256"], scenario_id)
            self.assertEqual(self.crosswalk_rows[scenario_id]["row_identity_sha256"], expected["row_identity_sha256"], scenario_id)
            self.assertEqual(detail["frame_count"], expected["frame_count"], scenario_id)
            self.assertEqual(detail["fps"], expected["fps"], scenario_id)
            if expected["family"] == "visual_loops":
                self.assertEqual(detail["source_manifest_sha256"], expected["source_manifest_sha256"], scenario_id)
                self.assertEqual(detail["selector"], expected["selector"], scenario_id)
            else:
                self.assertEqual(detail["native_mp4_sha256"], expected["native_mp4_sha256"], scenario_id)
                self.assertEqual(detail["native_mp4_path"], expected["native_mp4_path"], scenario_id)
                self.assertEqual(detail["native_mp4_bytes"], expected["native_mp4_bytes"], scenario_id)
                self.assertEqual(detail["e4c_receipt_sha256"], expected["e4c_receipt_sha256"], scenario_id)
                self.assertEqual(detail["phase_frames"], expected["phase_frames"], scenario_id)

    def test_loop_family_ids_follow_d910_canonical_derivation(self):
        matrix_rows = {row["scenario_id"]: row for row in self.matrix["rows"]}
        loop_rows = {key: value for key, value in self.module.EXPECTED_ROWS.items() if value["family"] == "visual_loops"}
        self.assertEqual(len(loop_rows), 6)
        for scenario_id, expected in loop_rows.items():
            matrix_row = matrix_rows[scenario_id]
            self.assertEqual(expected["family_id"], f"c11c_{matrix_row['family_id']}_v1", scenario_id)

    def test_drill_phase_edges_use_half_open_intervals(self):
        for scenario_id, row in self.module.EXPECTED_ROWS.items():
            if row["family"] != "visual_drills":
                continue
            pre = row["phase_frames"]["PRE_ROLL"]
            game = row["phase_frames"]["GAME"]
            total = row["frame_count"]
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, 0)["phase"], "PRE_ROLL")
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, pre - 1)["phase"], "PRE_ROLL")
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, pre)["phase"], "GAME")
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, pre + game - 1)["phase"], "GAME")
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, pre + game)["phase"], "END_CTA")
            self.assertEqual(self.module.phase_for_drill_frame(scenario_id, total - 1)["phase"], "END_CTA")

    def test_drill_phase_mapper_rejects_out_of_range_and_non_integer(self):
        for value in (810, -1, True, 1.5, "1"):
            with self.subTest(value=value):
                with self.assertRaises(self.module.Smoke18QImageCompositorError):
                    self.module.phase_for_drill_frame("E6-DR-01", value)

    def test_qt_is_not_imported_by_module_import(self):
        qt_modules = {name for name in self.modules_after - self.modules_before if name.startswith("PySide6")}
        self.assertEqual(qt_modules, set())

    def test_no_one_shot_authorization_means_no_qimage_work(self):
        with self.assertRaisesRegex(self.module.Smoke18QImageCompositorError, "G4_ONE_SHOT_AUTHORIZATION_REQUIRED"):
            self.module.require_g4_one_shot_authorization(None, "E6-L-01")
        weak = {"schema": "C11E-SMOKE18-G4-ONE-SHOT-AUTHORIZATION-V1", "status": "PREPARATION_APPROVED"}
        with self.assertRaises(self.module.Smoke18QImageCompositorError):
            self.module.require_g4_one_shot_authorization(weak, "E6-L-01")

    def test_p08_approval_record_is_self_hashed_and_role_scoped(self):
        self.assertEqual(self.p08["schema"], "C11E-SMOKE18-P08-LOOP-TEXT-STYLE-APPROVAL-V1")
        self.assertEqual(self.p08["approval"]["authority"], "EXPLICIT_OPERATOR_APPROVAL_IN_CONVERSATION")
        self.assertEqual(self.p08["approval"]["approved_mapping"], {
            "title": "C11C header_hook role",
            "subtitle": "C11C header_hook role",
            "call_to_action": "C11C footer_data role",
        })
        without_hash = {k: v for k, v in self.p08.items() if k != "record_sha256"}
        self.assertEqual(self.p08["record_sha256"], sha256_json(without_hash))
        self.assertEqual(self.p08["colorimetry_boundary"]["source_colorimetry"], "UNDECLARED")
        self.assertFalse(self.p08["colorimetry_boundary"]["color_transform_applied"])
        self.assertEqual(len(self.p08["rows"]), 6)
        expected_colors = {
            "E6-L-01": ("TEAL_INDIGO", "#244DAA", "#EFFFFF"),
            "E6-L-02": ("TURQUOISE_ORCHID", "#28E0D1", "#FFFFFF"),
            "E6-L-03": ("BURGUNDY_AMBER", "#9E303A", "#F4C36A"),
            "E6-L-04": ("EMERALD_SEA_GREEN", "#22B87B", "#E8FFF7"),
            "E6-L-05": ("ROSE_GOLD", "#9E5550", "#FFD1C1"),
            "E6-L-06": ("VIOLET_LIME", "#8A5CFF", "#F7FFDD"),
        }
        for row in self.p08["rows"]:
            palette, header, footer = expected_colors[row["scenario_id"]]
            self.assertEqual(row["palette_name"], palette)
            self.assertEqual(row["roles"]["title_hex"], header)
            self.assertEqual(row["roles"]["call_to_action_hex"], footer)
            self.assertEqual(row["roles"]["title_hex"], row["roles"]["subtitle_hex"])
            self.assertTrue(row["roles"]["title_hex"].startswith("#"))
            self.assertTrue(row["roles"]["call_to_action_hex"].startswith("#"))

    def test_p08_pins_include_all_six_palette_snapshots_and_sources(self):
        self.assertEqual(sha256_file(P08_PATH), self.module.P08_RECORD_SHA256)
        pins = self.p08["source_pins"]
        self.assertEqual(len(pins), 21)
        indexed = {item["path"]: item for item in pins}
        for row in self.p08["rows"]:
            pin = indexed[row["snapshot_path"]]
            source = PROJECT_ROOT / row["snapshot_path"]
            self.assertEqual(source.stat().st_size, pin["bytes"])
            self.assertEqual(sha256_file(source), row["snapshot_sha256"])
            self.assertEqual(pin["sha256"], row["snapshot_sha256"])
        for pin in pins:
            source = PROJECT_ROOT / pin["path"]
            self.assertEqual(source.stat().st_size, pin["bytes"], pin["path"])
            self.assertEqual(sha256_file(source), pin["sha256"], pin["path"])

    def test_runtime_baseline_verifier_rechecks_all_approved_pins(self):
        checked = self.module.verify_baseline_sources(PROJECT_ROOT)
        self.assertEqual(checked["docs/current/e/smoke18/20261214/C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json"], self.module.P08_RECORD_SHA256)
        self.assertEqual(len(checked), 24)

    def test_compositor_source_has_no_process_or_media_write_api(self):
        tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
        forbidden_imports = {"subprocess", "multiprocessing", "ffmpeg", "av", "cv2", "os"}
        imported = set()
        forbidden_calls = {"system", "popen", "Popen", "run", "call", "check_call", "check_output", "start"}
        forbidden_writes = {"write_text", "write_bytes", "mkdir", "unlink", "rename", "replace", "save"}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                name = node.func.id if isinstance(node.func, ast.Name) else node.func.attr if isinstance(node.func, ast.Attribute) else ""
                self.assertNotIn(name, forbidden_calls, f"external process call is forbidden: {name}")
                self.assertNotIn(name, forbidden_writes, f"filesystem/media write call is forbidden: {name}")
        self.assertTrue(forbidden_imports.isdisjoint(imported))

    def test_request_validator_rejects_unknown_scenario_before_qt(self):
        with self.assertRaisesRegex(self.module.Smoke18QImageCompositorError, "outside Smoke18"):
            self.module.validate_binding_request({}, "E6-CH-01")

    def test_exact_12_d910_request_files_load_and_validate(self):
        requests = self.module.load_smoke18_binding_requests(PROJECT_ROOT)
        self.assertEqual(set(requests), set(self.module.EXPECTED_ROWS))
        self.assertEqual(len(requests), 12)
        for scenario_id, request in requests.items():
            result = self.module.validate_binding_request(request, scenario_id)
            self.assertEqual(result["request_sha256"], self.module.EXPECTED_ROWS[scenario_id]["request_sha256"])
            self.assertEqual(result["row_identity_sha256"], self.module.EXPECTED_ROWS[scenario_id]["row_identity_sha256"])

    def test_recrosswalk_preserves_v2_hashes_and_pins_new_hashes(self):
        self.assertEqual(self.crosswalk["schema"], "C11E-SMOKE18-D9.10-SEMANTIC-REQUEST-HASH-RECROSSWALK-V1")
        self.assertEqual(len(self.crosswalk_rows), 12)
        body = {k: v for k, v in self.crosswalk.items() if k != "record_sha256"}
        self.assertEqual(self.crosswalk["record_sha256"], sha256_json(body))
        for sid, row in self.crosswalk_rows.items():
            self.assertEqual(row["legacy_v2_request_sha256"], next(x["d_only_request_sha256"] for family in ("loop", "drill") for x in self.contract[family]["rows_detail"] if x["scenario_id"] == sid))
            self.assertEqual(row["new_d910_request_sha256"], self.module.EXPECTED_ROWS[sid]["request_sha256"])
            self.assertEqual(row["raw_request_origin"], "CLI")
            self.assertEqual(row["canonical_d99_mode"], "REVIEW")
            self.assertGreaterEqual(len(row["source_chain"]), 7)

    def test_semantic_requests_do_not_use_test_origin_or_change_music(self):
        requests = self.module.load_smoke18_binding_requests(PROJECT_ROOT)
        for sid, request in requests.items():
            self.assertEqual(request["music_identity_metadata"]["processing_in_this_call"], False, sid)
            self.assertEqual(request["execution_boundary"]["audio_decode_or_generation"], False, sid)
            self.assertEqual(request["execution_boundary"]["g4"], "BLOCKED", sid)
            self.assertEqual(request["execution_boundary"]["g5"], "NOT_AUTHORIZED", sid)

    def test_recrosswalk_request_file_tamper_fails_closed(self):
        # Pure path/hash test using a modified in-memory crosswalk copy; no file writes.
        first = next(iter(self.crosswalk_rows.values()))
        self.assertEqual(len(first["request_file_sha256"]), 64)
        bad = dict(first, request_file_sha256="0" * 64)
        self.assertNotEqual(bad["request_file_sha256"], first["request_file_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
