from __future__ import annotations

import importlib.util
import json
import unittest
import tempfile
from pathlib import Path
from unittest import mock

TEST_FILE = Path(__file__).resolve()
LOCAL_HELPER = TEST_FILE.with_name("c11e_e6_challenge_visual_runtime_route_prepare_only_v3.py")
PROJECT_ROOT_CANDIDATE = TEST_FILE.parents[3]
PROJECT_HELPER = PROJECT_ROOT_CANDIDATE / "tools/c11d/d9/c11e_e6_challenge_visual_runtime_route_prepare_only_v3.py"
HELPER_PATH = LOCAL_HELPER if LOCAL_HELPER.is_file() else PROJECT_HELPER
if not HELPER_PATH.is_file():
    raise FileNotFoundError(f"Challenge route helper not found at {LOCAL_HELPER} or {PROJECT_HELPER}")
spec = importlib.util.spec_from_file_location("challenge_visual_runtime_route", HELPER_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Cannot load Challenge visual runtime route helper")
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


def valid_d17_mapping() -> dict:
    rows = []
    for number in range(1, 10):
        rows.append({
            "challenge_id": f"CHALLENGE_{number:03d}",
            "canonical_layout": {
                "layout_profile_id": "instagram_reels_v1",
                "logical_canvas": "540x960",
                "delivery": "720x1280",
                "challenge_override_allowed": False,
            },
            "visual_binding": {
                "video_status": "UNKNOWN",
                "presentation_status": "UNKNOWN",
                "delivery_profile_status": "UNKNOWN",
                "timing_status": "UNKNOWN",
                "geometry_status": "UNKNOWN",
                "editorial_copy": {"status": "UNKNOWN"},
                "typography": {"status": "UNKNOWN"},
                "safe_areas": {"status": "UNKNOWN"},
                "cta": {"status": "UNKNOWN"},
                "asset_fit": {"status": "UNKNOWN"},
            },
        })
    return {
        "schema": "C11-D-D1.7-CHALLENGE-VISUAL-EDITORIAL-MAPPING-V1",
        "status": "PASS", "challenge_count": 9, "mappings": rows,
    }


def valid_d1_1_mapping() -> list[dict]:
    return [
        {
            "challenge_id": f"CHALLENGE_{number:03d}",
            "visual_mapping": {
                "source_video": {"status": "RECOVERED"},
                "source_presentation": {"status": "RECOVERED"},
                "delivery_profile": {"status": "RECOVERED" if number <= 4 else "UNKNOWN"},
                "native_timing": {"status": "UNKNOWN", "value": None},
                "logical_geometry": {"status": "UNKNOWN", "value": None},
                "assets": {"status": "RECOVERED"},
            },
        }
        for number in range(1, 10)
    ]


def valid_renderer_docs() -> tuple[str, str, str]:
    consumption = "review_chain_parity=14/14; visual_payload_consumed=0/14. The current Godot visual-payload harnesses do not consume the D9.9 editorial values"
    routing = "Challenge D9.9 universal fields: title subtitle call_to_action player_name challenge_label. Challenge D9.9 field-window mapping is not declared. Current visual payload consumption | 0/14. Evaluated visibility windows | 0"
    windows = "proposed, not approved. No editorial field-window mapping is declared for Visual Loops or Visual Drills. Challenge D9.9 universal-field windows remain undeclared. The Challenge-only phase mapping (`hook`, `reveal`, `cta`) is distinct from D9.9 universal producer fields"
    return consumption, routing, windows


def valid_route_sources() -> tuple[str, str, str, str]:
    consumer = '''
const ApprovedPolicyPath := "res://definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json"
const ApprovedPolicySha := "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5"
const ExpectedWindows := {
"title": ["HOOK"], "subtitle": ["HOOK"],
"player_name": ["HOOK", "GAME"], "challenge_label": ["HOOK", "GAME"],
"call_to_action": ["CTA"]
}
func configure_from_file(): pass
func apply_after_native_bind(): pass
314159,
'''
    generator = '''
get_cli_arg_value("--c11e-editorial-envelope")
_configure_c11e_live_editorial_consumer()
configure_from_file(
_apply_c11e_live_editorial_after_native_bind(rm)
if not _process_audio_export_pipeline():
if validate_only and not has_user_flag("--c11b-visibility-audit")
if validate_only or timeline == null:
func _process(_delta: float) -> void:
func _process_audio_export_pipeline() -> bool:
if validate_only:
{"audio_enabled": false}
'''
    adapter = '''
if field_name == "title" and region == "HEADER":
elif field_name == "subtitle" and region == "HEADER":
elif field_name == "call_to_action" and region == "FOOTER":
Unapproved Challenge visual field/region reached the shared layer
'''
    e4a = "CHALLENGE_004 APPROVED_POLICY_SHA materialize_challenge_visual_payload_in_memory.gd pixel_artifacts"
    return consumer, generator, adapter, e4a


class ChallengeVisualRuntimeRoutePrepareOnlyTests(unittest.TestCase):
    def analyze_valid_route(self, d9_candidates=()):
        consumer, generator, adapter, e4a = valid_route_sources()
        renderer_gaps = helper.derive_renderer_gap_findings(*valid_renderer_docs())
        return helper.analyze_route_sources(consumer, generator, adapter, e4a, list(d9_candidates), renderer_gaps)

    def test_exact_six_selectors_and_three_variants(self):
        self.assertEqual(len(helper.SELECTORS), 6)
        self.assertEqual(helper.VARIANTS, ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"))

    def test_route_and_execution_source_pins_are_valid_sha256(self):
        for _, _, digest in helper.ROUTE_PINS:
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
        for _, _, digest in helper.EXECUTION_ROUTE_PINS:
            if digest is not None:
                self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_route_source_pin_verifier_passes_sha_and_size_in_api_order(self):
        with mock.patch.object(helper, "verify_file", return_value={"status": "PASS"}) as verify:
            route_records, execution_records = helper.verify_route_source_pins(Path("."))
        self.assertEqual(len(route_records), len(helper.ROUTE_PINS))
        self.assertEqual(len(execution_records), len([row for row in helper.EXECUTION_ROUTE_PINS if row[2] is not None]))
        expected_calls = [
            (relative, expected_sha, expected_bytes)
            for relative, expected_bytes, expected_sha in (*helper.ROUTE_PINS, *helper.EXECUTION_ROUTE_PINS)
            if expected_sha is not None
        ]
        actual_calls = [(call.args[1], call.args[2], call.args[3]) for call in verify.call_args_list]
        self.assertEqual(actual_calls, expected_calls)

    def test_route_source_pin_verifier_rejects_real_size_or_sha_drift(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            relative = "source.bin"
            content = b"source-pin-order-regression"
            (root / relative).write_bytes(content)
            digest = helper.sha256_bytes(content)
            records = ((relative, len(content), digest),)
            verified = helper.verify_source_pin_group(root, records)
            self.assertEqual(verified[0]["bytes"], len(content))
            self.assertEqual(verified[0]["sha256"], digest)
            with self.assertRaisesRegex(helper.RouteAuditError, "SOURCE_BYTES_MISMATCH"):
                helper.verify_source_pin_group(root, ((relative, len(content) + 1, digest),))
            with self.assertRaisesRegex(helper.RouteAuditError, "SOURCE_SHA256_MISMATCH"):
                helper.verify_source_pin_group(root, ((relative, len(content), "0" * 64),))

    def test_policy_file_matches_policy_builder_and_pin(self):
        candidates = [
            HELPER_PATH.parents[4] / helper.POLICY_REL,
            PROJECT_ROOT_CANDIDATE / helper.POLICY_REL,
        ]
        policy_path = next((candidate for candidate in candidates if candidate.is_file()), None)
        self.assertIsNotNone(policy_path, "policy.json must be present in build or active package tree")
        raw = policy_path.read_bytes()
        self.assertEqual(helper.sha256_bytes(raw), helper.POLICY_SHA256)
        self.assertEqual(json.loads(raw.decode("utf-8")), helper.build_policy_proposal())

    def test_json_reader_accepts_d11_array_root_but_dict_reader_stays_strict(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "mapping.json").write_text('[{"challenge_id":"CHALLENGE_001"}]', encoding="utf-8")
            value = helper.read_json_value(root, "mapping.json")
            self.assertIsInstance(value, list)
            self.assertEqual(value[0]["challenge_id"], "CHALLENGE_001")
            with self.assertRaises(helper.RouteAuditError):
                helper.read_json(root, "mapping.json")

    def test_d11_maps_nine_and_keeps_native_timing_and_geometry_unknown(self):
        result = helper.derive_d1_1_findings(valid_d1_1_mapping(), helper.SELECTORS)
        self.assertEqual(result["total_d1_1_mappings"], 9)
        self.assertEqual(result["selected_mappings"], 6)
        self.assertTrue(all(row["native_timing"].startswith("UNKNOWN") for row in result["rows"]))
        self.assertTrue(all(row["logical_geometry"].startswith("UNKNOWN") for row in result["rows"]))

    def test_d11_rejects_recovered_logical_geometry(self):
        rows = valid_d1_1_mapping()
        rows[0]["visual_mapping"]["logical_geometry"]["status"] = "RECOVERED"
        with self.assertRaises(helper.RouteAuditError):
            helper.derive_d1_1_findings(rows, helper.SELECTORS)

    def test_renderer_gap_audit_preserves_zero_consumption_and_windows(self):
        result = helper.derive_renderer_gap_findings(*valid_renderer_docs())
        self.assertEqual(result["canonical_to_review_chain_parity"], "14/14")
        self.assertEqual(result["visual_payload_consumption"], "0/14")
        self.assertEqual(result["challenge_d9_9_universal_fields_with_approved_windows"], 0)

    def test_renderer_gap_audit_rejects_fabricated_payload_consumption(self):
        consumption, routing, windows = valid_renderer_docs()
        consumption = consumption.replace("0/14", "14/14")
        with self.assertRaises(helper.RouteAuditError):
            helper.derive_renderer_gap_findings(consumption, routing, windows)

    def test_d17_maps_nine_and_preserves_six_selected_unknowns(self):
        report = helper.derive_d1_7_findings(valid_d17_mapping(), helper.SELECTORS)
        self.assertEqual(report["total_d1_7_mappings"], 9)
        self.assertEqual(report["selected_mappings"], 6)
        self.assertTrue(all(row["timing"] == "UNKNOWN" and row["geometry"] == "UNKNOWN" for row in report["rows"]))

    def test_d17_rejects_challenge_layout_override(self):
        mapping = valid_d17_mapping()
        mapping["mappings"][0]["canonical_layout"]["challenge_override_allowed"] = True
        with self.assertRaises(helper.RouteAuditError):
            helper.derive_d1_7_findings(mapping, helper.SELECTORS)

    def test_d17_rejects_unknown_geometry_normalization(self):
        mapping = valid_d17_mapping()
        mapping["mappings"][1]["visual_binding"]["geometry_status"] = "RECOVERED"
        with self.assertRaises(helper.RouteAuditError):
            helper.derive_d1_7_findings(mapping, helper.SELECTORS)

    def test_d17_requires_nine_unique_mappings(self):
        mapping = valid_d17_mapping()
        mapping["mappings"][8]["challenge_id"] = "CHALLENGE_001"
        with self.assertRaises(helper.RouteAuditError):
            helper.derive_d1_7_findings(mapping, helper.SELECTORS)

    def test_current_consumer_is_selector_generic_but_legacy_policy_pinned(self):
        report = self.analyze_valid_route()
        self.assertEqual(report["consumer_policy"], "LEGACY_E4A_CHALLENGE_004_POLICY_HASH_HARD_PINNED")
        self.assertEqual(report["consumer_identity"], "GENERIC_CHALLENGE_IDENTITY_AND_NATIVE_TIMEBASE_CHECKS_PRESENT")
        self.assertFalse(report["d9_six_selector_movie_orchestrator"] == "FOUND")

    def test_current_consumer_rejects_policy_pin_drift(self):
        consumer, generator, adapter, e4a = valid_route_sources()
        consumer = consumer.replace("764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5", "0" * 64)
        with self.assertRaises(helper.RouteAuditError):
            renderer_gaps = helper.derive_renderer_gap_findings(*valid_renderer_docs())
            helper.analyze_route_sources(consumer, generator, adapter, e4a, [], renderer_gaps)

    def test_generator_requires_envelope_argument_and_native_bind_hook(self):
        consumer, generator, adapter, e4a = valid_route_sources()
        generator = generator.replace("get_cli_arg_value(\"--c11e-editorial-envelope\")", "")
        with self.assertRaises(helper.RouteAuditError):
            renderer_gaps = helper.derive_renderer_gap_findings(*valid_renderer_docs())
            helper.analyze_route_sources(consumer, generator, adapter, e4a, [], renderer_gaps)

    def test_adapter_only_allows_three_fields_and_rejects_others(self):
        report = self.analyze_valid_route()
        self.assertEqual(report["adapter_supported_branch_fields"], ["title", "subtitle", "call_to_action"])
        self.assertEqual(report["actual_d9_9_visual_payload_consumption"], "0/14_CONFIRMED_BY_PINNED_D_RENDERER_AUDIT")
        self.assertTrue(report["adapter_rejects_other_visual_fields"])

    def test_e4a_pixel_runner_is_not_six_selector_policy(self):
        report = self.analyze_valid_route()
        self.assertEqual(report["runtime_route_status"], "BLOCKED_E4A_CH004_ONLY_PIXEL_SCOPE_NO_APPROVED_SIX_SELECTOR_FIELD_WINDOWS_OR_PIXEL_COORDINATOR")
        self.assertEqual(report["legacy_pixel_backend"], "EXISTS_E4A_CHALLENGE_004_ONLY")

    def test_unknown_d9_movie_maker_runner_means_not_found(self):
        report = self.analyze_valid_route()
        self.assertEqual(report["d9_movie_maker_invocation_candidates"], [])
        self.assertEqual(report["d9_six_selector_movie_orchestrator"], "NOT_FOUND")

    def test_d9_scanner_ignores_forbidden_token_reference(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "tools" / "c11d" / "d9"
            target.mkdir(parents=True)
            (target / "audit.py").write_text('forbidden = ("--write-movie", "--render")\n', encoding="utf-8")
            result = helper.scan_d9_movie_maker_invokers(root)
            self.assertEqual(result["token_reference_files"][0]["classification"], "FORBIDDEN_TOKEN_REFERENCE_ONLY")
            self.assertEqual(result["movie_maker_invocation_candidates"], [])

    def test_d9_scanner_detects_actual_movie_maker_argv_candidate(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "tools" / "c11d" / "d9"
            target.mkdir(parents=True)
            (target / "run.py").write_text('argv = ["godot.exe", "--write-movie"]\nsubprocess.run(argv)\n', encoding="utf-8")
            result = helper.scan_d9_movie_maker_invokers(root)
            self.assertEqual(len(result["movie_maker_invocation_candidates"]), 1)

    def test_existing_d9_movie_flag_is_review_not_auto_accepted(self):
        consumer, generator, adapter, e4a = valid_route_sources()
        report = self.analyze_valid_route(["tools/c11d/d9/candidate.ps1"])
        self.assertEqual(report["d9_six_selector_movie_orchestrator"], "REQUIRES_REVIEW")

    def test_validate_only_is_not_pixel_capture(self):
        report = self.analyze_valid_route()
        self.assertIn("AUDIO_DISABLED", report["validate_only_behavior"])
        self.assertIn("BEFORE_FRAME_PROCESSING", report["validate_only_behavior"])

    def test_envelope_invocation_cardinality_is_eighteen_and_one_per_process(self):
        rows = []
        descriptor_number = 0
        for selector in helper.SELECTORS:
            probes = []
            for variant in helper.VARIANTS:
                sample_count = 7 if descriptor_number < 9 else 6
                probes.append({
                    "variant": variant,
                    "envelope": {"path": f"artifacts/{selector}_{variant}.json", "sha256": "a" * 64, "bytes": 20},
                    "canonical_definition": {"path": f"challenges/{selector}.json", "sha256": "b" * 64, "bytes": 20},
                    "timebase": {"fps": 60, "total_frames": 540},
                    "sample_frame_descriptors": list(range(sample_count)), "sample_frame_count": sample_count,
                })
                descriptor_number += 1
            rows.append({"row_id": f"E6-CH-{selector[-3:]}", "selector": selector, "probe_descriptors": probes})
        built = helper.build_future_invocation_plan({"rows": rows})
        self.assertEqual(len(built), 18)
        self.assertEqual(len({x["consumer_instance_id"] for x in built}), 18)
        self.assertTrue(all(x["process_contract"]["one_envelope_per_process"] for x in built))
        self.assertTrue(all(x["process_contract"]["max_concurrency"] == 1 for x in built))

    def test_invocation_plan_rejects_duplicate_samples_total_mismatch(self):
        rows = []
        for selector in helper.SELECTORS:
            probes = []
            for variant in helper.VARIANTS:
                probes.append({"variant": variant, "envelope": {"path": "e.json", "sha256": "a" * 64},
                    "canonical_definition": {"path": f"challenges/{selector}.json", "sha256": "b" * 64},
                    "timebase": {"fps": 60, "total_frames": 5},
                    "sample_frame_descriptors": [0], "sample_frame_count": 1})
            rows.append({"row_id": "row", "selector": selector, "probe_descriptors": probes})
        with self.assertRaises(helper.RouteAuditError):
            helper.build_future_invocation_plan({"rows": rows})

    def test_policy_proposal_keeps_unknown_fields_blocked(self):
        policy = helper.build_policy_proposal()
        self.assertEqual(policy["status"], "DRAFT_NOT_APPROVED_NOT_EXECUTABLE")
        self.assertEqual(policy["editorial_fields"]["player_name"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN")
        self.assertEqual(policy["editorial_fields"]["challenge_label"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN")

    def test_policy_proposal_does_not_alias_phase_names(self):
        policy = helper.build_policy_proposal()
        self.assertIn("NOT aliases", policy["namespace_rule"])

    def test_policy_proposal_distinguishes_three_canvas_sizes(self):
        policy = helper.build_policy_proposal()
        self.assertEqual(policy["layout_authority"]["logical_source_canvas"], [540, 960])
        self.assertEqual(policy["layout_authority"]["delivery_canvas"], [720, 1280])
        self.assertEqual(policy["layout_authority"]["master_output_canvas"], [1080, 1920])
        self.assertIn("NOT_RUNTIME_VERIFIED", policy["layout_authority"]["master_transform"])

    def test_policy_proposal_never_authorizes_runtime_or_media(self):
        policy = helper.build_policy_proposal()
        self.assertFalse(policy["execution"]["runtime_authorized"])
        self.assertFalse(policy["execution"]["pixel_capture"])
        self.assertFalse(policy["execution"]["audio"])
        self.assertEqual(policy["governance"]["g4"], "BLOCKED")
        self.assertEqual(policy["governance"]["g5"], "NOT_AUTHORIZED")

    def test_safe_relative_rejects_traversal_and_absolute(self):
        for value in ("../escape", "C:/absolute", "/absolute", "a\\b"):
            with self.assertRaises(helper.RouteAuditError):
                helper.safe_relative(value)

    def test_safe_relative_accepts_scoped_path(self):
        self.assertEqual(helper.safe_relative("tools/c11d/d9/a.py").as_posix(), "tools/c11d/d9/a.py")

    def test_report_and_plan_schemas_are_distinct(self):
        self.assertEqual(helper.OUTPUT_REL.as_posix(), "artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2")
        self.assertEqual(helper.MARKER_NAME, "PREPARE_ONLY_CONSUMPTION_MARKER_V2.json")
        self.assertEqual(helper.RUN_ID_PREFIX, "CHVISROUTEPREP3_")
        self.assertNotEqual("C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-REPORT-V1", "C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-PREPARE-ONLY-PLAN-V1")

    def test_output_root_v2_is_distinct_from_v1(self):
        self.assertEqual(
            helper.OUTPUT_REL.as_posix(),
            "artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2",
        )
        self.assertNotEqual(
            helper.OUTPUT_REL.as_posix(),
            "artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v1",
        )

    def test_marker_v2_contract_is_bound_to_v2_root(self):
        self.assertEqual(helper.MARKER_NAME, "PREPARE_ONLY_CONSUMPTION_MARKER_V2.json")
        self.assertEqual(helper.RUN_ID_PREFIX, "CHVISROUTEPREP3_")
        self.assertEqual(
            (helper.OUTPUT_REL / helper.MARKER_NAME).as_posix(),
            "artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2/PREPARE_ONLY_CONSUMPTION_MARKER_V2.json",
        )

    def test_d9_scanner_ignores_v3_helper_self_reference(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            d9 = root / "tools" / "c11d" / "d9"
            d9.mkdir(parents=True)
            (d9 / helper.HELPER_FILE_NAME).write_text('''# --write-movie is a token reference, not an argv invocation
''', encoding="utf-8")
            result = helper.scan_d9_movie_maker_invokers(root)
            self.assertEqual(result["movie_maker_invocation_candidates"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
