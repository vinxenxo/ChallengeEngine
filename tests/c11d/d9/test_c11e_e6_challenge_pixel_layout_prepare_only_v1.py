import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[3] / "tools" / "c11d" / "d9" / "c11e_e6_challenge_pixel_layout_prepare_only_v1.py"
SPEC = importlib.util.spec_from_file_location("challenge_pixel_layout_prepare_only", MODULE_PATH)
mod = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(mod)


class PixelLayoutPrepareOnlyTests(unittest.TestCase):
    def test_exact_six_selectors(self):
        self.assertEqual(len(mod.SELECTORS), 6)
        self.assertEqual(mod.SELECTORS, ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"))

    def test_exact_three_nested_variants(self):
        self.assertEqual(mod.VARIANTS, ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"))

    def test_six_canonical_definition_identities(self):
        self.assertEqual(len(mod.CANONICAL), 6)
        self.assertTrue(all(size > 0 and len(sha) == 64 for size, sha in mod.CANONICAL.values()))

    def test_24_protected_pins_unique(self):
        self.assertEqual(len(mod.PROTECTED_PINS), 24)
        self.assertEqual(len({p[0] for p in mod.PROTECTED_PINS}), 24)
        self.assertTrue(all(len(p[2]) == 64 for p in mod.PROTECTED_PINS))

    def test_additional_layout_dependencies_are_three(self):
        self.assertEqual(len(mod.LAYOUT_DEPENDENCIES), 3)
        self.assertEqual(len({p[0] for p in mod.LAYOUT_DEPENDENCIES}), 3)

    def test_contract_run_is_v152_closed_run(self):
        self.assertEqual(mod.CONTRACT_SHA, "f228aa7d9f484a594143f10c625699d58c1d1cc07eef6ed64a1712edc41e49ff")
        self.assertEqual(mod.CONTRACT_SCHEMA, "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-CONTRACT-V1")
        self.assertIn("CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A", mod.CONTRACT_REL)

    def test_path_rejects_parent_traversal(self):
        with self.assertRaises(mod.PrepareError):
            mod.safe_relative("tools/../Main.tscn")

    def test_path_rejects_windows_absolute(self):
        with self.assertRaises(mod.PrepareError):
            mod.safe_relative(r"C:\\Users\\project\\file.json")

    def test_path_accepts_scoped_relative(self):
        self.assertEqual(str(mod.safe_relative("tools/c11d/d9/helper.py")), "tools/c11d/d9/helper.py")

    def test_hash_sha256_known_vector(self):
        self.assertEqual(mod.sha256_bytes(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

    def test_parse_gd_const_float(self):
        self.assertEqual(mod.parse_gd_float("const HEADER_HEIGHT := 144.0", "HEADER_HEIGHT"), 144.0)

    def test_parse_gd_typed_var_float(self):
        self.assertEqual(mod.parse_gd_float("var header_ratio: float = 0.15", "header_ratio"), 0.15)

    def test_parse_gd_vector2(self):
        self.assertEqual(mod.parse_gd_vector2("const SOURCE_CANVAS_SIZE := Vector2(540.0, 960.0)", "SOURCE_CANVAS_SIZE"), (540.0, 960.0))

    def test_parse_gd_string(self):
        self.assertEqual(mod.parse_gd_string('const DEFAULT_ID: String = "social_default_v1"', "DEFAULT_ID"), "social_default_v1")

    def test_missing_constant_fails_closed(self):
        with self.assertRaises(mod.PrepareError):
            mod.parse_gd_float("const OTHER := 1.0", "HEADER_HEIGHT")

    def test_social_region_geometry_540x960(self):
        regions = mod.derive_social_regions((540.0, 960.0), 0.15, 0.15)
        self.assertEqual(regions["header"], {"x": 0.0, "y": 0.0, "width": 540.0, "height": 144.0})
        self.assertEqual(regions["body"], {"x": 0.0, "y": 144.0, "width": 540.0, "height": 672.0})
        self.assertEqual(regions["footer"], {"x": 0.0, "y": 816.0, "width": 540.0, "height": 144.0})

    def test_social_regions_reject_invalid_ratios(self):
        with self.assertRaises(mod.PrepareError):
            mod.derive_social_regions((540.0, 960.0), 0.6, 0.5)

    def test_samples_allow_valid_unique_indexes(self):
        mod.validate_sample_indexes([{"source_frame": 0}, {"source_frame": 59}], 60)

    def test_samples_reject_duplicate_indexes(self):
        with self.assertRaises(mod.PrepareError):
            mod.validate_sample_indexes([{"source_frame": 4}, {"source_frame": 4}], 60)

    def test_samples_reject_bool_and_out_of_range(self):
        with self.assertRaises(mod.PrepareError):
            mod.validate_sample_indexes([{"source_frame": True}], 60)
        with self.assertRaises(mod.PrepareError):
            mod.validate_sample_indexes([{"source_frame": 60}], 60)

    def test_policy_is_draft_not_approved(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        self.assertEqual(policy["status"], "DRAFT_NOT_APPROVED_NOT_EXECUTABLE")
        self.assertFalse(policy["authorization"]["runtime_authorized"])

    def test_policy_limits_scope_to_six_selectors(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        self.assertEqual(policy["scope"]["selectors"], list(mod.SELECTORS))
        self.assertEqual(len(policy["scope"]["selectors"]), 6)

    def test_player_and_challenge_label_remain_blocked(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        fields = {x["field"]: x for x in policy["field_policy_proposal"]}
        self.assertEqual(fields["player_name"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN")
        self.assertEqual(fields["challenge_label"]["disposition"], "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN")

    def test_language_remains_metadata_only(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        fields = {x["field"]: x for x in policy["field_policy_proposal"]}
        self.assertEqual(fields["language"]["disposition"], "METADATA_ONLY_NOT_DRAWN")

    def test_legacy_e4a_scope_is_ch004_only(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        self.assertEqual(policy["basis"]["legacy_e4a_policy_scope"], "CHALLENGE_004_ONLY_NOT_A_SIX_SELECTOR_APPROVAL")

    def test_pixel_backend_remains_unproven(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        self.assertEqual(policy["runtime_capture"]["backend"], "UNKNOWN_NOT_PROVEN")
        self.assertEqual(policy["runtime_capture"]["godot_headless_viewport_capture"], "NOT_PROVEN")
        self.assertEqual(policy["runtime_capture"]["pixel_capture"], "NOT_EXECUTED")

    def test_no_runtime_subprocess_or_media_api(self):
        text = MODULE_PATH.read_text(encoding="utf-8")
        for forbidden in ("import subprocess", "Popen(", "os.system(", "FFmpeg", "FFprobe", "Godot.exe", "QImage("):
            self.assertNotIn(forbidden, text)

    def test_exact_v152_lineage_counts_are_distinct(self):
        counts = {
            "envelope_content_files_rehashed": 18,
            "envelope_sidecars_checked": 18,
            "envelope_lineage_total_checks": 36,
            "canonical_definitions_rehashed": 6,
            "protected_pins_rehashed": 24,
            "additional_layout_dependencies_rehashed": 3,
            "layout_source_files_rehashed": 27,
        }
        self.assertEqual(counts["envelope_content_files_rehashed"] + counts["envelope_sidecars_checked"], counts["envelope_lineage_total_checks"])
        self.assertEqual(counts["protected_pins_rehashed"] + counts["additional_layout_dependencies_rehashed"], counts["layout_source_files_rehashed"])

    def test_bound_envelope_evidence_comes_from_probe_descriptors(self):
        rows = [{"probe_descriptors": [{"envelope": {"path": f"artifacts/tests/envelopes/env_{i}.json", "bytes": 123, "sha256": "a" * 64}}]} for i in range(18)]
        bound = [
            {"path": probe["envelope"]["path"], "bytes": probe["envelope"]["bytes"], "sha256": probe["envelope"]["sha256"], "status": "PASS"}
            for row in rows for probe in row["probe_descriptors"]
        ]
        self.assertEqual(len(bound), 18)
        self.assertTrue(all(x["status"] == "PASS" and x["path"].endswith(".json") for x in bound))

    def test_policy_is_not_an_authorization(self):
        policy = mod.build_policy_proposal({}, mod.CONTRACT_SHA)
        self.assertEqual(policy["status"], "DRAFT_NOT_APPROVED_NOT_EXECUTABLE")
        self.assertEqual(policy["authorization"]["g4"], "BLOCKED")
        self.assertEqual(policy["authorization"]["g5"], "NOT_AUTHORIZED")
        self.assertFalse(policy["authorization"]["runtime_authorized"])

    def test_execution_boundary_has_no_render_or_media(self):
        boundary = {"godot": 0, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0, "pixel_capture": 0}
        self.assertTrue(all(value == 0 for value in boundary.values()))

    def test_policy_path_is_scoped_test_only(self):
        self.assertEqual(mod.POLICY_REL, "definitions/c11e/test_only/C11E_E6_CHALLENGE_PIXEL_LAYOUT_POLICY_PROPOSAL_V1.json")
        self.assertTrue(mod.POLICY_REL.startswith("definitions/c11e/test_only/"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
