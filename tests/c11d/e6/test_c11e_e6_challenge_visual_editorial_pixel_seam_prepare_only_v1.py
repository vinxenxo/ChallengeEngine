import importlib.util
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
HELPER = REPO_ROOT / "tools" / "c11d" / "e6" / "c11e_e6_challenge_visual_editorial_pixel_seam_prepare_only_v1.py"
spec = importlib.util.spec_from_file_location("chvis180", HELPER)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def make_contract(sample_counts=None):
    sample_counts = sample_counts or [6, 7, 6, 7, 6, 7]
    phase_counts = {
        "CHALLENGE_001": (0, 420, 0, 120),
        "CHALLENGE_002": (180, 420, 0, 0),
        "CHALLENGE_004": (180, 420, 180, 120),
        "CHALLENGE_005": (0, 420, 0, 0),
        "CHALLENGE_006": (0, 420, 0, 120),
        "CHALLENGE_007": (180, 420, 0, 0),
    }
    rows = []
    seed_values = [193847, 987654, 314159, 998877, 884422, 7770001]
    frame_values = [540, 600, 900, 420, 540, 600]
    durations = [9.0, 10.0, 15.0, 7.0, 9.0, 10.0]
    for row_index, (selector, frames, seed, duration) in enumerate(zip(mod.SELECTORS, frame_values, seed_values, durations)):
        hook, game, reveal, cta = phase_counts[selector]
        boundaries = (0, hook, hook + game, hook + game + reveal, frames)
        phases = [
            {"phase": "HOOK", "start_frame": boundaries[0], "end_frame": boundaries[1], "timebase": "SOURCE_FPS_HALF_OPEN"},
            {"phase": "GAME", "start_frame": boundaries[1], "end_frame": boundaries[2], "timebase": "SOURCE_FPS_HALF_OPEN"},
            {"phase": "REVEAL", "start_frame": boundaries[2], "end_frame": boundaries[3], "timebase": "SOURCE_FPS_HALF_OPEN"},
            {"phase": "CTA", "start_frame": boundaries[3], "end_frame": boundaries[4], "timebase": "SOURCE_FPS_HALF_OPEN"},
        ]
        row_values = {
            "CHALLENGE_001": {"title": "", "subtitle": "", "call_to_action": "PROBAR DESAFÍO"},
            "CHALLENGE_002": {"title": "E6 · DESAFÍO EN PRUEBA", "subtitle": "RITMO Y PRECISIÓN EN PRUEBA", "call_to_action": ""},
            "CHALLENGE_004": {"title": "DESAFÍO", "subtitle": "PON A PRUEBA TU RITMO", "call_to_action": "PROBAR DESAFÍO"},
            "CHALLENGE_005": {"title": "", "subtitle": "", "call_to_action": ""},
            "CHALLENGE_006": {"title": "", "subtitle": "", "call_to_action": "PROBAR DESAFÍO"},
            "CHALLENGE_007": {"title": "E6 · RETO", "subtitle": "¿PUEDES SUPERARLO?", "call_to_action": ""},
        }[selector]
        field_specs = [
            ("title", "HEADER", ["HOOK"], row_values["title"]),
            ("subtitle", "HEADER", ["HOOK"], row_values["subtitle"]),
            ("player_name", "CHALLENGE_OVERLAY", ["HOOK", "GAME"], ""),
            ("challenge_label", "CHALLENGE_OVERLAY", ["HOOK", "GAME"], ""),
            ("call_to_action", "FOOTER", ["CTA"], row_values["call_to_action"]),
            ("language", "METADATA", [], ""),
        ]
        fields = []
        for name, region, windows, value in field_specs:
            ranges = [{"phase": p["phase"], "start_frame": p["start_frame"], "end_frame": p["end_frame"], "timebase": "SOURCE_FPS_HALF_OPEN"}
                      for p in phases if p["phase"] in windows]
            if name in ("player_name", "challenge_label"):
                disposition = "BLOCKED_GEOMETRY_UNRESOLVED"
            elif name == "language":
                disposition = "METADATA_ONLY"
            elif value == "":
                disposition = "OMITTED_EMPTY"
            else:
                disposition = "READY_FOR_ISOLATED_TEST_PIXEL_DRAW"
            fields.append({"field": name, "region": region, "source_phase_windows": windows, "source_frame_ranges": ranges,
                           "effective_value": value, "disposition": disposition})

        # A compact but valid subset of sample descriptors; count sums to 39 per selector triplet (117 total).
        frame_candidates = {0, frames - 1}
        for phase in phases:
            a, b = phase["start_frame"], phase["end_frame"]
            if b > a:
                frame_candidates.update((a, (a + b - 1) // 2, b - 1))
            frame_candidates.update((a - 1, a, b - 1, b))
        frame_candidates = sorted(x for x in frame_candidates if 0 <= x < frames)
        count = sample_counts[row_index]
        chosen = frame_candidates[:count]
        if len(chosen) < count:
            chosen.extend(x for x in range(frames) if x not in frame_candidates and len(chosen) < count)

        probes = []
        visual_sha = f"{row_index + 1:064x}"
        for variant in mod.VARIANTS:
            samples = []
            for i, frame in enumerate(chosen):
                phase = next((p["phase"] for p in phases if p["start_frame"] <= frame < p["end_frame"]), "OUTSIDE_PHASE_RANGE")
                header, footer = phase == "HOOK", phase == "CTA"
                visible = []
                for field in fields:
                    if field["disposition"] == "READY_FOR_ISOLATED_TEST_PIXEL_DRAW" and any(
                        r["start_frame"] <= frame < r["end_frame"] for r in field["source_frame_ranges"]
                    ):
                        visible.append(field["field"])
                samples.append({"source_frame": frame, "expected_phase": phase, "reasons": [f"SAMPLE_{i}"],
                                "expected_editorial_state": {"visible_fields": visible, "header_active": header, "footer_active": footer,
                                  "native_cta_owner": "D_C11C_SHARED_FOOTER" if footer else "C_CHALLENGE_PRESENTATION_UI",
                                  "reserved_header_background": "OPAQUE_BLACK", "reserved_footer_background": "OPAQUE_BLACK",
                                  "inactive_region_text_and_rule": "HIDDEN"}})
            probes.append({"variant": variant, "status": "PREPARED_NOT_EXECUTED", "target_id": f"E6-CH-{selector[-3:]}::{variant}",
                           "gameplay_seed": seed, "visual_projection": {"sha256": visual_sha, "triplet_equivalence_expected": True},
                           "timebase": {"fps": 60, "total_frames": frames, "duration_seconds": duration}, "phase_ranges": phases,
                           "seeds": {"gameplay_seed": seed, "music_seed_metadata_only": mod.MUSIC_SEEDS[variant], "music_seed_is_metadata_only": True},
                           "sampling_contract": {"samples": samples}, "field_contract": {"fields": fields},
                           "source": {"e6_bound_envelope": {"path": f"artifacts/envelopes/{selector}_{variant}.json", "sha256": "a" * 64, "bytes": 1024}}})
        rows.append({"selector": selector, "reuse_disposition": mod.ROW_REUSE[selector],
                     "source_timebase": {"fps": 60, "frames": frames, "duration_seconds": duration}, "gameplay_seed": seed,
                     "row_id": f"E6-CH-{selector[-3:]}", "canonical_definition": {"path": f"definitions/{selector}.json", "bytes": 100, "sha256": "b" * 64},
                     "nested_consumer_probes": probes})
    return {"schema": "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-CONTRACT-V1",
            "status": "PASS_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_PREPARE_ONLY_NO_MEDIA_TEST_ONLY", "rows": rows}


class ContractCardinalityTests(unittest.TestCase):
    def test_01_exact_six_rows_accepted(self):
        self.assertEqual(len(mod.validate_contract(make_contract())["rows"]), 6)

    def test_02_five_rows_rejected(self):
        c = make_contract(); c["rows"].pop()
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_03_seven_rows_rejected(self):
        c = make_contract(); c["rows"].append(dict(c["rows"][-1]))
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_04_selector_order_is_exact(self):
        c = make_contract(); c["rows"][0], c["rows"][1] = c["rows"][1], c["rows"][0]
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_05_exact_three_variants_per_row(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"].pop()
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_06_variant_order_is_exact(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"].reverse()
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_07_exact_eighteen_invocations(self):
        self.assertEqual(len(mod.validate_contract(make_contract())["invocations"]), 18)

    def test_08_sample_total_exactly_117(self):
        self.assertEqual(mod.validate_contract(make_contract())["counts"]["sample_frame_descriptors"], 117)

    def test_09_sample_total_mismatch_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"].pop()
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_10_one_invocation_per_envelope(self):
        plan = mod.validate_contract(make_contract())
        self.assertEqual(len({x["target_id"] for x in plan["invocations"]}), 18)


class SeedAndVisualProjectionTests(unittest.TestCase):
    def test_11_ab_repeat_seed_is_identical(self):
        self.assertEqual(mod.MUSIC_SEEDS["A"], mod.MUSIC_SEEDS["B_REPEAT"])

    def test_12_c_seed_is_distinct(self):
        self.assertNotEqual(mod.MUSIC_SEEDS["A"], mod.MUSIC_SEEDS["C_CHANGED_MUSIC_SEED"])

    def test_13_seed_is_metadata_only(self):
        self.assertTrue(all(p["seeds"]["music_seed_is_metadata_only"] for r in make_contract()["rows"] for p in r["nested_consumer_probes"]))

    def test_14_triplet_projection_equal(self):
        self.assertEqual(mod.validate_contract(make_contract())["counts"]["nested_probes"], 18)

    def test_15_visual_projection_mismatch_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][2]["visual_projection"]["sha256"] = "c" * 64
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_16_gameplay_seed_mismatch_rejected(self):
        c = make_contract(); c["rows"][1]["nested_consumer_probes"][0]["gameplay_seed"] = 123
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_17_music_seed_metadata_mismatch_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["seeds"]["music_seed_metadata_only"] = 999
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_18_non_metadata_seed_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["seeds"]["music_seed_is_metadata_only"] = False
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)


class TimebaseAndSamplingTests(unittest.TestCase):
    def test_19_source_duration_exact_from_frames(self):
        self.assertEqual([x["source_duration_seconds"] for x in mod.validate_contract(make_contract())["rows"]], [9.0, 10.0, 15.0, 7.0, 9.0, 10.0])

    def test_20_wrong_fps_rejected(self):
        c = make_contract(); c["rows"][0]["source_timebase"]["fps"] = 30
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_21_wrong_duration_rejected(self):
        c = make_contract(); c["rows"][0]["source_timebase"]["duration_seconds"] = 8.5
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_22_boolean_frame_index_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"][0]["source_frame"] = True
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_23_out_of_range_frame_rejected(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"][0]["source_frame"] = 540
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_24_duplicate_frame_rejected(self):
        c = make_contract(); s = c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"]; s[1]["source_frame"] = s[0]["source_frame"]
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_25_capture_count_is_234(self):
        self.assertEqual(mod.validate_contract(make_contract())["counts"]["future_image_captures"], 234)

    def test_26_each_sample_has_native_and_composed_pair(self):
        plan = mod.validate_contract(make_contract())
        self.assertTrue(all(x["capture_pairs_per_sample"] == ["NATIVE_PRE_D", "COMPOSED_POST_D"] for x in plan["invocations"]))


class LayoutMusicEditorialTests(unittest.TestCase):
    def test_27_music_bpm_remains_null(self):
        self.assertIsNone(mod.build_policy()["music_boundary"]["tempo_bpm"])

    def test_28_music_duration_remains_null(self):
        self.assertTrue(all(x["music_duration_seconds"] is None for x in mod.validate_contract(make_contract())["music_rows"]))

    def test_29_no_audio_engine_invocation(self):
        self.assertFalse(any(x["engine_invoked"] for x in mod.validate_contract(make_contract())["music_rows"]))

    def test_30_logical_canvas_exact(self):
        self.assertEqual(mod.build_layout_register()["source_canvas"], {"width": 540, "height": 960, "authority": "PROJECT_AND_D1_5_SOURCE_CONTRACT"})

    def test_31_three_regions_exact(self):
        r = mod.build_layout_register()["regions"]
        self.assertEqual(r["header"]["height"], 144); self.assertEqual(r["body"]["height"], 672); self.assertEqual(r["footer"]["y"], 816)

    def test_32_master_transform_unverified(self):
        self.assertEqual(mod.build_layout_register()["master_canvas"]["transform_status"], "NOT_RUNTIME_VERIFIED_DO_NOT_APPLY")

    def test_33_safe_area_stays_unknown(self):
        self.assertTrue(mod.build_layout_register()["safe_area"].startswith("UNKNOWN"))

    def test_34_blocked_fields_never_visible(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"][0]["expected_editorial_state"]["visible_fields"] = ["player_name"]
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_35_header_footer_backgrounds_are_required(self):
        c = make_contract(); c["rows"][0]["nested_consumer_probes"][0]["sampling_contract"]["samples"][0]["expected_editorial_state"]["reserved_header_background"] = "TRANSPARENT"
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_36_render_capture_not_authorized(self):
        self.assertFalse(mod.build_policy()["execution"]["runtime_authorized"])

    def test_37_native_cta_owner_must_match_cta_region(self):
        c = make_contract(); p = c["rows"][0]["nested_consumer_probes"][0]
        p["sampling_contract"]["samples"][-1]["expected_editorial_state"]["native_cta_owner"] = "C_CHALLENGE_PRESENTATION_UI"
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_38_hook_editorial_visibility_must_match_field_ranges(self):
        c = make_contract(); p = c["rows"][1]["nested_consumer_probes"][0]
        sample = next(x for x in p["sampling_contract"]["samples"] if x["expected_phase"] == "HOOK")
        sample["expected_editorial_state"]["visible_fields"].clear()
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)

    def test_39_phase_ranges_must_cover_source_exactly(self):
        c = make_contract(); p = c["rows"][0]["nested_consumer_probes"][0]
        p["phase_ranges"][1]["start_frame"] += 1
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)


class PathSafetyTests(unittest.TestCase):
    def test_40_safe_relative(self):
        self.assertEqual(str(mod.safe_relative("a/b.json")), "a/b.json")

    def test_41_parent_traversal_rejected(self):
        with self.assertRaises(mod.SeamError): mod.safe_relative("a/../b")

    def test_42_absolute_path_rejected(self):
        with self.assertRaises(mod.SeamError): mod.safe_relative("C:/temp/file")

    def test_43_wrong_schema_rejected(self):
        c = make_contract(); c["schema"] = "WRONG"
        with self.assertRaises(mod.SeamError): mod.validate_contract(c)


if __name__ == "__main__":
    unittest.main(verbosity=2)
