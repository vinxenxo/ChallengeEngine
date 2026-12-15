"""In-memory integration tests for the Smoke18 Matrix V5 D-only consumer.

These tests exercise the existing D9.9 -> D9.10 -> D adapter -> binding preview
-> logical composition -> D9.11 metadata chain plus the new versioned consumer.
They do not render, draw pixels, decode media, invoke Godot, or write project files.
"""
from __future__ import annotations

import ast
import copy
import hashlib
import json
import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
PROJECT_ROOT = Path(os.environ.get("C11E_PROJECT_ROOT", HERE.parents[3])).resolve()
MATRIX_REL = Path("docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json")
CONTRACT_REL = Path("definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json")
MODULE_REL = Path("tools/c11d/d9/c11e_smoke18_d910_d_only_composition_consumer_v1.py")
D9_ROOT = PROJECT_ROOT / "tools/c11d/d9"
MODULE_PATH_FOR_IMPORT = Path(os.environ.get("C11E_CONSUMER_MODULE_PATH", PROJECT_ROOT / MODULE_REL)).resolve()
for _path in (str(MODULE_PATH_FOR_IMPORT.parent), str(D9_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import universal_producer as producer
from editorial_render_bridge import build_bridge_planning_record
from d_render_adapter import prepare_d_only_adapter_envelope
from d_renderer_candidate import build_renderer_binding_preview
from d_renderer_logical_composition import build_logical_composition_plan
import d_renderer_loop_drill_editorial_field_windows as field_windows

from c11e_smoke18_d910_d_only_composition_consumer_v1 import (
    MATRIX_FILE_SHA256,
    MATRIX_INTERNAL_SHA256,
    OUTPUT_STATUS,
    Smoke18DOnlyConsumerError,
    _make_provenance,
    _visible,
    build_smoke18_donly_composition_binding,
    canonical_json,
    sha256_json,
    validate_smoke18_donly_composition_binding,
)

LOOP_FAMILY = {
    "fractal_bloom": "c11c_fractal_bloom_v1",
    "geometric_waves": "c11c_geometric_waves_v1",
    "invisible_forces": "c11c_invisible_forces_v1",
    "living_particles": "c11c_living_particles_v1",
    "sacred_symmetry": "c11c_sacred_symmetry_v1",
}


def _build_request(row, matrix, root, contract_path):
    if row["family"] == "visual_loop":
        selection = {
            "content_type": "visual_loops",
            "family_id": LOOP_FAMILY[row["family_id"]],
            "subtype_id": row["selector"],
        }
        music_seed = int(row["music"]["music_seed"])
        fixture = row["e6_editorial_fixture"]
        local_frames = int(row["timebase"]["frames"])
        content_type = "visual_loops"
    elif row["family"] == "visual_drill":
        selection = {
            "content_type": "visual_drills",
            "family_id": row["family_id"],
            "variant_id": f"tier-{int(row['tier'])}",
        }
        music_seed = int(row["music"]["music_seed_A_B"])
        fixture = row["editorial"]["E6_family_fixture"]
        local_frames = int(row["timebase"]["phase_frames"]["GAME"])
        content_type = "visual_drills"
    else:
        raise AssertionError("Only Loop/Drill are handled by this consumer")

    raw = {
        "schema": "C11-D-D9.9-UNIVERSAL-PRODUCER-REQUEST-V1",
        "schema_version": "1.0",
        "request_id": row["scenario_id"] + "_SMOKE18_DONLY_V1_TEST",
        "mode": "REVIEW",
        "selection": selection,
        "seed": int(row["gameplay_seed"]),
        "music_seed": music_seed,
        "delivery_profile_id": "REVIEW_720",
        "presentation_profile_id": "social_default_v1",
        "variation_index": 0,
        "audio_enabled": False,
        "personalization_enabled": True,
        "production_override": {
            "title": fixture["title"],
            "subtitle": fixture["subtitle"],
            "call_to_action": fixture["call_to_action"],
            "language": "es",
        },
        "provenance": {"request_origin": "TEST"},
    }

    plan = producer.evaluate_universal_request(raw, root)
    bridge = build_bridge_planning_record(plan, root)
    envelope = prepare_d_only_adapter_envelope(plan, bridge, root)
    preview = build_renderer_binding_preview(envelope, root)
    logical = build_logical_composition_plan(preview, envelope, root)
    editorial = plan["plan"]["editorial"]
    proposal = field_windows.propose_field_windows(
        content_type,
        local_frames,
        {
            "title": editorial["title"],
            "subtitle": editorial["subtitle"],
            "call_to_action": editorial["call_to_action"],
            "language": editorial["language"],
        },
    )
    request = build_smoke18_donly_composition_binding(
        matrix, row, bridge, envelope, preview, logical, proposal, root, contract_path
    )
    validate_smoke18_donly_composition_binding(request)
    return {
        "raw": raw,
        "plan": plan,
        "bridge": bridge,
        "envelope": envelope,
        "preview": preview,
        "logical": logical,
        "proposal": proposal,
        "request": request,
    }


def _rehash(request):
    request["request_sha256"] = sha256_json({k: v for k, v in request.items() if k != "request_sha256"})
    return request


class Smoke18DOnlyConsumerIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = PROJECT_ROOT
        cls.matrix_path = cls.root / MATRIX_REL
        if os.environ.get("C11E_MATRIX_V5_PATH"):
            cls.matrix_path = Path(os.environ["C11E_MATRIX_V5_PATH"]).resolve()
        cls.contract_path = cls.root / CONTRACT_REL
        if os.environ.get("C11E_CONTRACT_PATH"):
            cls.contract_path = Path(os.environ["C11E_CONTRACT_PATH"]).resolve()
        cls.module_path = MODULE_PATH_FOR_IMPORT
        cls.matrix_bytes = cls.matrix_path.read_bytes()
        cls.matrix = json.loads(cls.matrix_bytes.decode("utf-8"))
        cls.rows = {
            row["scenario_id"]: row
            for row in cls.matrix["rows"]
            if row.get("family") in ("visual_loop", "visual_drill")
        }
        cls.results = {
            scenario_id: _build_request(row, cls.matrix, cls.root, cls.contract_path)
            for scenario_id, row in cls.rows.items()
        }
        cls.loop_ids = sorted(x for x in cls.results if x.startswith("E6-L-"))
        cls.drill_ids = sorted(x for x in cls.results if x.startswith("E6-DR-"))

    def test_exact_matrix_v5_file_and_internal_identity(self):
        self.assertEqual(hashlib.sha256(self.matrix_bytes).hexdigest(), MATRIX_FILE_SHA256)
        self.assertEqual(self.matrix["matrix_identity_sha256"], MATRIX_INTERNAL_SHA256)
        self.assertEqual(len(self.matrix["rows"]), 18)
        self.assertEqual(len(self.loop_ids), 6)
        self.assertEqual(len(self.drill_ids), 6)

    def test_all_twelve_rows_build_and_validate(self):
        self.assertEqual(len(self.results), 12)
        for scenario_id, result in self.results.items():
            with self.subTest(scenario_id=scenario_id):
                request = result["request"]
                self.assertEqual(request["status"], OUTPUT_STATUS)
                self.assertTrue(validate_smoke18_donly_composition_binding(request))
                self.assertEqual(len(request["editorial"]["visible_elements"]), 3)

    def test_six_loop_rows_use_lseq_source_frames_only(self):
        for scenario_id in self.loop_ids:
            request = self.results[scenario_id]["request"]
            source = request["source_binding"]
            self.assertEqual(source["branch"], "LSEQ_DIRECT_CAPTURE")
            self.assertEqual(source["canonical_D_input"], "source_frames")
            self.assertEqual(source["source_kind"], "LSEQ_SOURCE_FRAMES_MANIFEST")
            self.assertTrue(source["source_manifest_rehashed_by_this_call"])
            self.assertFalse(source["png_payloads_read_or_decoded_by_this_call"])
            self.assertEqual(source["frame_count"], request["timebase"]["total_frames"])
            self.assertEqual(source["historical_mp4_role"], "REFERENCE_ONLY_NOT_SOURCE")
            self.assertEqual(source["composited_frames_role"], "REFERENCE_ONLY_NOT_SOURCE")

    def test_loop_fields_span_full_sequence_in_approved_bands(self):
        for scenario_id in self.loop_ids:
            request = self.results[scenario_id]["request"]
            total = request["timebase"]["total_frames"]
            visible = {x["field_id"]: x for x in request["editorial"]["visible_elements"]}
            self.assertEqual(set(visible), {"title", "subtitle", "call_to_action"})
            for field in ("title", "subtitle", "call_to_action"):
                placement = visible[field]["placements"]
                self.assertEqual(len(placement), 1)
                self.assertEqual((placement[0]["start_frame"], placement[0]["end_frame"]), (0, total))
                self.assertEqual(
                    placement[0]["target_region"],
                    "BOTTOM_EDITORIAL_BAND" if field == "call_to_action" else "TOP_EDITORIAL_BAND",
                )
            self.assertEqual(request["family_layout"]["text_color"], "UNDECLARED")

    def test_l06_native_audio_pair_identity_is_preserved_in_metadata(self):
        request = self.results["E6-L-06"]["request"]
        audio = request["music_identity_metadata"]
        expected = "8f3c5276ad21cc6fb28f75cdab14fbc2877262b841348496a792eb900df6f874"
        self.assertEqual(audio["existing_a_sha256"], expected)
        self.assertEqual(audio["existing_b_sha256"], expected)
        self.assertEqual(audio["source_identity_status"], "PASS_NATIVE_SOURCE_WAV_IDENTITY_AND_RIFF_HEADER_NO_DECODE")
        self.assertFalse(audio["processing_in_this_call"])

    def test_drill_phases_are_row_global_and_sum_exactly(self):
        for scenario_id in self.drill_ids:
            request = self.results[scenario_id]["request"]
            phases = request["timebase"]["phase_frames"]
            total = request["timebase"]["total_frames"]
            self.assertEqual(phases["PRE_ROLL"] + phases["GAME"] + phases["END_CTA"], total)
            title = request["timebase"]["field_windows"]["title"]
            self.assertEqual(title, [
                {"phase": "PRE_ROLL", "start_frame": 0, "end_frame": phases["PRE_ROLL"]},
                {"phase": "GAME", "start_frame": phases["PRE_ROLL"], "end_frame": phases["PRE_ROLL"] + phases["GAME"]},
            ])
            self.assertEqual(request["timebase"]["field_windows"]["subtitle"], [
                {"phase": "GAME", "start_frame": phases["PRE_ROLL"], "end_frame": phases["PRE_ROLL"] + phases["GAME"]}
            ])
            self.assertEqual(request["timebase"]["field_windows"]["call_to_action"], request["timebase"]["field_windows"]["subtitle"])

    def test_drill_pre_roll_title_is_only_native_replacement_exception(self):
        for scenario_id in self.drill_ids:
            request = self.results[scenario_id]["request"]
            title = next(x for x in request["editorial"]["visible_elements"] if x["field_id"] == "title")
            pre = title["placements"][0]
            self.assertEqual(pre["phase"], "PRE_ROLL")
            self.assertEqual(pre["target_slot"], "drill.pre_roll.reserved_title_mask")
            self.assertEqual(pre["native_content_exception"], "ONLY_RESERVED_PRE_ROLL_TITLE_SLOT_MAY_BE_REPLACED")
            self.assertEqual(pre["rect"], {"x": 184, "y": 64, "width": 352, "height": 102})

    def test_drill_game_is_additive_full_native_frame_not_crop(self):
        for scenario_id in self.drill_ids:
            request = self.results[scenario_id]["request"]
            policy = request["native_content_policy"]
            self.assertEqual(
                policy["GAME"],
                "FULL_NATIVE_FRAME_PRESERVED; D_TEXT_IS_ADDITIVE; NO_NATIVE_HEADER_FOOTER_CROP_OR_MASK",
            )
            self.assertEqual(request["visual_clearance"]["drill_native_overlay_occlusion"], "NOT_VERIFIED_NO_PIXEL_READ_G4_VISUAL_REVIEW_REQUIRED")

    def test_drill_end_cta_is_unmodified_native_passthrough(self):
        for scenario_id in self.drill_ids:
            request = self.results[scenario_id]["request"]
            self.assertEqual(request["native_content_policy"]["END_CTA"], "FULL_NATIVE_FRAME_PASSTHROUGH_NO_D_OVERLAY")
            for item in request["editorial"]["visible_elements"]:
                self.assertFalse(any(p["phase"] == "END_CTA" for p in item["placements"]))
            self.assertTrue(request["preservation"]["end_cta_native_frame_passthrough"])

    def test_drill_source_and_plan_only_evidence_remain_unmodified(self):
        for scenario_id in self.drill_ids:
            request = self.results[scenario_id]["request"]
            self.assertEqual(request["source_binding"]["visual_fixture_consumption"], "NOT_PROVEN_NO_FRAMES_COMPOSED")
            self.assertTrue(request["source_binding"]["fixture_bound_in_plan"])
            self.assertFalse(request["source_binding"]["native_gameplay_source_rehash_in_this_call"])
            self.assertEqual(request["source_binding"]["historical_matrix_binding"], "V4_CANDIDATE_ONLY")

    def test_unknown_and_empty_are_suppressed_without_losing_provenance(self):
        self.assertEqual(_visible("UNKNOWN"), (False, "CANONICAL_UNKNOWN_SENTINEL"))
        self.assertEqual(_visible(" unknown "), (False, "CANONICAL_UNKNOWN_SENTINEL"))
        self.assertEqual(_visible("  \t"), (False, "EMPTY_OR_WHITESPACE"))
        self.assertEqual(_visible("E6 · BUCLE EN PRUEBA")[0], True)
        values = {
            "title": {"value": "UNKNOWN", "sha256_utf8": sha256_json("UNKNOWN"), "role": "EDITORIAL_SOURCE"},
            "subtitle": {"value": "", "sha256_utf8": sha256_json(""), "role": "EDITORIAL_SOURCE"},
            "call_to_action": {"value": "CONTINUAR", "sha256_utf8": sha256_json("CONTINUAR"), "role": "EDITORIAL_SOURCE"},
            "language": {"value": "es", "sha256_utf8": sha256_json("es"), "role": "METADATA_ONLY"},
        }
        provenance = _make_provenance(values)
        self.assertEqual(provenance["title"]["value"], "UNKNOWN")
        self.assertEqual(provenance["title"]["sha256_utf8"], sha256_json("UNKNOWN"))
        self.assertEqual(provenance["subtitle"]["value"], "")
        self.assertEqual(provenance["subtitle"]["sha256_utf8"], sha256_json(""))

    def test_language_is_metadata_only_in_all_twelve_rows(self):
        for scenario_id, result in self.results.items():
            request = result["request"]
            self.assertEqual(request["editorial"]["language"]["visibility"], "METADATA_ONLY")
            self.assertNotIn("language", {x["field_id"] for x in request["editorial"]["visible_elements"]})
            self.assertIn("language", request["editorial"]["canonical_provenance"])

    def test_d911_source_policy_remains_proposed_not_approved(self):
        for result in self.results.values():
            request = result["request"]
            projection = request["upstream_lineage"]["d911_projection"]
            self.assertEqual(projection["source_policy_state"], "PROPOSED_NOT_APPROVED")
            self.assertTrue(projection["operator_approved_consumer_mapping"])
            self.assertFalse(projection["source_d911_policy_file_mutated"])

    def test_execution_governance_is_locked_for_all_requests(self):
        for result in self.results.values():
            request = result["request"]
            self.assertTrue(validate_smoke18_donly_composition_binding(request))
            boundary = request["execution_boundary"]
            for key in (
                "renderer_input_emitted", "renderer_dispatch_invoked", "renderer_activation", "qimage_invoked",
                "pixel_read_or_draw", "godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_decode_or_generation",
                "mux_invoked", "dispatch_invoked", "media_output_created", "c11c_source_mutation",
            ):
                self.assertFalse(boundary[key], (request["identity"]["scenario_id"], key))
            self.assertEqual(boundary["g4"], "BLOCKED")
            self.assertEqual(boundary["g5"], "NOT_AUTHORIZED")
            self.assertEqual(boundary["release_authority"], "NONE")

    def test_output_hash_detects_any_change(self):
        request = copy.deepcopy(self.results["E6-DR-01"]["request"])
        request["native_content_policy"]["GAME"] = "CROP_NATIVE_FRAME"
        with self.assertRaises(Smoke18DOnlyConsumerError):
            validate_smoke18_donly_composition_binding(request)

    def test_rehashed_output_still_rejects_destructive_drill_crop(self):
        request = copy.deepcopy(self.results["E6-DR-01"]["request"])
        request["native_content_policy"]["GAME"] = "PIXEL_EXACT_BODY_CROP_DURING_GAME_ONLY"
        _rehash(request)
        with self.assertRaises(Smoke18DOnlyConsumerError):
            validate_smoke18_donly_composition_binding(request)

    def test_rehashed_output_rejects_d_overlay_during_end_cta(self):
        request = copy.deepcopy(self.results["E6-DR-02"]["request"])
        title = next(x for x in request["editorial"]["visible_elements"] if x["field_id"] == "title")
        title["placements"].append({"phase": "END_CTA", "start_frame": 600, "end_frame": 690, "target_region": "BOTTOM_EDITORIAL_BAND"})
        _rehash(request)
        with self.assertRaises(Smoke18DOnlyConsumerError):
            validate_smoke18_donly_composition_binding(request)

    def test_rehashed_output_rejects_unknown_in_visible_elements(self):
        request = copy.deepcopy(self.results["E6-L-01"]["request"])
        request["editorial"]["canonical_provenance"]["title"]["value"] = "UNKNOWN"
        request["editorial"]["canonical_provenance"]["title"]["sha256_utf8"] = sha256_json("UNKNOWN")
        request["editorial"]["visible_elements"][0]["text_value"] = "UNKNOWN"
        request["editorial"]["visible_elements"][0]["text_sha256"] = sha256_json("UNKNOWN")
        _rehash(request)
        with self.assertRaises(Smoke18DOnlyConsumerError):
            validate_smoke18_donly_composition_binding(request)

    def test_rehashed_output_rejects_wrong_loop_source_branch(self):
        request = copy.deepcopy(self.results["E6-L-01"]["request"])
        request["source_binding"]["branch"] = "HISTORICAL_MP4"
        _rehash(request)
        with self.assertRaises(Smoke18DOnlyConsumerError):
            validate_smoke18_donly_composition_binding(request)

    def test_matrix_challenge_rows_are_rejected_by_loop_drill_consumer(self):
        challenge = next(x for x in self.matrix["rows"] if x["family"] == "challenge")
        with self.assertRaises(Smoke18DOnlyConsumerError):
            build_smoke18_donly_composition_binding(
                self.matrix, challenge, {}, {}, {}, {}, {}, self.root, self.contract_path
            )

    def test_module_has_no_qt_media_or_process_execution_imports(self):
        tree = ast.parse(self.module_path.read_text(encoding="utf-8"))
        forbidden = {"PySide6", "PyQt5", "PyQt6", "subprocess", "ffmpeg", "av", "cv2"}
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
        self.assertFalse(forbidden & imports, forbidden & imports)

    def test_contract_approval_and_exact_25_source_pins(self):
        contract = json.loads(self.contract_path.read_text(encoding="utf-8"))
        self.assertEqual(len(contract["source_pins"]), 25)
        approval = contract["operator_approval"]
        self.assertEqual(approval["authority"], "EXPLICIT_OPERATOR_APPROVAL_IN_CONVERSATION")
        self.assertEqual(approval["matrix_v5_file_sha256"], MATRIX_FILE_SHA256)
        self.assertEqual(sha256_json(approval), contract["operator_approval_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
