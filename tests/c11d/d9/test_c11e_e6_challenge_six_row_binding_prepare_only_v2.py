from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

_LOCAL_SCRIPT = Path(__file__).resolve().parents[1] / "src" / "c11e_e6_challenge_six_row_binding_prepare_only_v2.py"
_REPO_ROOT = Path(__file__).resolve().parents[3] if len(Path(__file__).resolve().parents) > 3 else Path(__file__).resolve().parents[1]
_INSTALLED_SCRIPT = _REPO_ROOT / "tools" / "c11d" / "d9" / "c11e_e6_challenge_six_row_binding_prepare_only_v2.py"
SCRIPT = _LOCAL_SCRIPT if _LOCAL_SCRIPT.is_file() else _INSTALLED_SCRIPT
if not SCRIPT.is_file():
    raise FileNotFoundError(f"Challenge reconciler source not found from test location: {SCRIPT}")
SPEC = importlib.util.spec_from_file_location("challenge_six_row_binding_v1", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class RelativePathTests(unittest.TestCase):
    def test_safe_relative_path_accepts_project_relative_posix_path(self):
        self.assertEqual(MODULE.safe_relative_path("artifacts/tests/c11e/report.json").as_posix(), "artifacts/tests/c11e/report.json")

    def test_safe_relative_path_rejects_parent_traversal(self):
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.safe_relative_path("artifacts/../outside.json")

    def test_safe_relative_path_rejects_windows_separator(self):
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.safe_relative_path(r"artifacts\tests\file.json")

    def test_safe_relative_path_rejects_absolute_path(self):
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.safe_relative_path("C:/outside/file.json")


class MatrixIdentityTests(unittest.TestCase):
    def test_row_identity_recomputes(self):
        row = {"scenario_id": "E6-CH-01", "family": "challenge", "selector": "CHALLENGE_001"}
        row["row_identity_sha256"] = MODULE.sha256_bytes(MODULE.canonical_json_bytes(row))
        self.assertEqual(MODULE.validate_matrix_row_identity(row), row["row_identity_sha256"])

    def test_row_identity_mismatch_fails_closed(self):
        row = {"scenario_id": "E6-CH-01", "family": "challenge", "selector": "CHALLENGE_001", "row_identity_sha256": "0" * 64}
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_matrix_row_identity(row)


class VariantRelationshipTests(unittest.TestCase):
    def _row(self):
        return {
            "selector": "CHALLENGE_001",
            "gameplay_seed": 193847,
        }

    def _nested(self):
        return [
            {"variant": "A", "gameplay_seed": 193847, "music_seed": 840001},
            {"variant": "B_REPEAT", "gameplay_seed": 193847, "music_seed": 840001},
            {"variant": "C_CHANGED_MUSIC_SEED", "gameplay_seed": 193847, "music_seed": 840002},
        ]

    def test_ab_repeat_and_c_changed_music_seed_relation_passes(self):
        MODULE.validate_triplet_relations(self._row(), self._nested())

    def test_gameplay_seed_must_be_shared(self):
        nested = self._nested()
        nested[2] = dict(nested[2], gameplay_seed=999)
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_triplet_relations(self._row(), nested)

    def test_a_and_b_music_seed_must_match(self):
        nested = self._nested()
        nested[1] = dict(nested[1], music_seed=840002)
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_triplet_relations(self._row(), nested)

    def test_c_music_seed_must_be_distinct(self):
        nested = self._nested()
        nested[2] = dict(nested[2], music_seed=840001)
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_triplet_relations(self._row(), nested)

    def test_three_variants_are_required_exactly(self):
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_triplet_relations(self._row(), self._nested()[:2])


class EditorialProjectionTests(unittest.TestCase):
    def _envelope(self):
        return {
            "fields": [
                {"field": "title", "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "effective_value": MODULE.FIXTURE_COPY["title"], "source_frame_ranges": [{"start_frame": 0, "end_frame": 180}]},
                {"field": "subtitle", "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "effective_value": MODULE.FIXTURE_COPY["subtitle"], "source_frame_ranges": [{"start_frame": 0, "end_frame": 180}]},
                {"field": "call_to_action", "disposition": "OMITTED_EMPTY", "effective_value": "", "source_frame_ranges": [{"start_frame": 420, "end_frame": 420}], "source_phase_windows": ["CTA"]},
            ]
        }

    def test_visible_copy_projection_passes(self):
        envelope = self._envelope()
        binding = {"visible_fields": ["title", "subtitle"], "suppressed_zero_window_fields": ["call_to_action"]}
        result = MODULE.validate_field_projection(envelope, binding, "CHALLENGE_005")
        self.assertEqual(result["visible_fields"], ["title", "subtitle"])

    def test_zero_window_fields_remain_empty(self):
        envelope = self._envelope()
        binding = {"visible_fields": ["title", "subtitle"], "suppressed_zero_window_fields": ["call_to_action"]}
        MODULE.validate_field_projection(envelope, binding, "CHALLENGE_005")

    def test_zero_window_fields_cannot_fallback_to_game(self):
        envelope = self._envelope()
        envelope["fields"][2]["source_phase_windows"] = ["GAME"]
        binding = {"visible_fields": ["title", "subtitle"], "suppressed_zero_window_fields": ["call_to_action"]}
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_field_projection(envelope, binding, "CHALLENGE_005")

    def test_suppressed_field_with_nonzero_draw_range_is_rejected(self):
        envelope = self._envelope()
        envelope["fields"][2]["source_frame_ranges"] = [{"start_frame": 0, "end_frame": 1}]
        binding = {"visible_fields": ["title", "subtitle"], "suppressed_zero_window_fields": ["call_to_action"]}
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_field_projection(envelope, binding, "CHALLENGE_005")

    def test_unexpected_visible_field_is_rejected(self):
        envelope = self._envelope()
        binding = {"visible_fields": ["player_name"], "suppressed_zero_window_fields": []}
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_field_projection(envelope, binding, "CHALLENGE_001")


class EvidenceIndexTests(unittest.TestCase):
    def test_binding_output_requires_eighteen_unique_targets(self):
        rows = [{"target_id": f"E6-CH-{i:03d}::A"} for i in range(18)]
        self.assertEqual(len(MODULE.index_outputs({"outputs": rows})), 18)

    def test_duplicate_binding_target_is_rejected(self):
        rows = [{"target_id": f"E6-CH-{i:03d}::A"} for i in range(17)]
        rows.append(rows[0])
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.index_outputs({"outputs": rows})

    def test_runtime_rows_require_eighteen_unique_selector_variant_pairs(self):
        rows = [{"selector": f"CHALLENGE_{i:03d}", "variant": "A"} for i in range(18)]
        self.assertEqual(len(MODULE.index_runtime({"nested_probe_rows": rows})), 18)

    def test_runtime_media_boundary_is_fail_closed(self):
        report = {
            "run_id": MODULE.G2_RUN_ID,
            "status": "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY",
            "policy_sha256": MODULE.EXPECTED["g2_policy_sha256"],
            "manifest_sha256": MODULE.EXPECTED["g2_manifest_sha256"],
            "runtime_processes_planned": 18,
            "runtime_processes_completed": 18,
            "godot_processes_planned_total": 19,
            "godot_processes_completed_total": 19,
            "max_concurrent_processes": 1,
            "media_outputs_created": 0,
            "renderer_input_emitted": False,
            "audio_generated": False,
            "ffmpeg_invoked": False,
            "ffprobe_invoked": False,
            "mux_invoked": False,
            "new_batch_id_consumed": False,
            "production_dispatch": False,
            "release_authority": "NONE",
            "d4_8_v2": "BLOCKED_UNCHANGED",
            "e6_accepted": 0,
        }
        receipt = {
            "run_id": MODULE.G2_RUN_ID,
            "report_sha256": MODULE.EXPECTED["g2_report_sha256"],
            "status": "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY",
            "processes_completed": 18,
        }
        MODULE.validate_g2_governance(report, receipt)
        report["audio_generated"] = True
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_g2_governance(report, receipt)


class PinAndSidecarTests(unittest.TestCase):
    def test_embedded_sha256_constants_are_all_64_hex_characters(self):
        MODULE.validate_embedded_sha_constants()
        for key, value in MODULE.EXPECTED.items():
            if key.endswith("sha256"):
                self.assertRegex(value, r"^[0-9a-f]{64}$")

    def test_optional_missing_sidecar_is_recorded_without_synthesis(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "input.json"
            source.write_text("{}", encoding="utf-8")
            digest = MODULE.sha256_file(source)
            record = MODULE.verify_optional_sidecar(root, "input.json", digest)
            self.assertEqual(record["status"], "OPTIONAL_ABSENT_NOT_SYNTHESIZED")
            self.assertFalse((root / "input.json.sha256").exists())

    def test_optional_present_sidecar_must_match_exact_identity(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "input.json"
            source.write_text("{}", encoding="utf-8")
            digest = MODULE.sha256_file(source)
            (root / "input.json.sha256").write_text("0" * 64 + "  input.json\n", encoding="ascii")
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.verify_optional_sidecar(root, "input.json", digest)


class BindingSourceComponentCountTests(unittest.TestCase):
    def _records(self, present=54, absent=0):
        rows = []
        for i in range(54):
            rows.append({"path": f"artifacts/source_{i:02d}.json", "status": "PASS"})
        for i in range(present):
            rows.append({"path": f"artifacts/source_{i:02d}.json.sha256", "status": "PASS"})
        for i in range(absent):
            rows.append({"path": f"artifacts/source_{present+i:02d}.json.sha256", "status": "OPTIONAL_ABSENT_NOT_SYNTHESIZED"})
        return rows

    def test_all_54_present_sidecars_are_valid(self):
        result = MODULE.validate_binding_source_component_counts(self._records(present=54, absent=0))
        self.assertEqual(result["mandatory_content_files"], 54)
        self.assertEqual(result["optional_sidecars_present_and_verified"], 54)
        self.assertEqual(result["optional_sidecars_absent_not_synthesized"], 0)
        self.assertEqual(result["component_records_total"], 108)

    def test_all_54_absent_sidecars_are_recorded_without_synthesis(self):
        result = MODULE.validate_binding_source_component_counts(self._records(present=0, absent=54))
        self.assertEqual(result["mandatory_content_files"], 54)
        self.assertEqual(result["optional_sidecars_present_and_verified"], 0)
        self.assertEqual(result["optional_sidecars_absent_not_synthesized"], 54)

    def test_mixed_optional_sidecar_presence_is_valid(self):
        result = MODULE.validate_binding_source_component_counts(self._records(present=32, absent=22))
        self.assertEqual(result["optional_sidecars_present_and_verified"], 32)
        self.assertEqual(result["optional_sidecars_absent_not_synthesized"], 22)

    def test_wrong_mandatory_content_count_fails_closed(self):
        records = self._records()
        records = [r for r in records if r["path"] != "artifacts/source_00.json"]
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_binding_source_component_counts(records)

    def test_wrong_optional_sidecar_count_fails_closed(self):
        records = self._records()
        records = [r for r in records if r["path"] != "artifacts/source_00.json.sha256"]
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_binding_source_component_counts(records)

    def test_invalid_optional_sidecar_state_fails_closed(self):
        records = self._records()
        records[-1] = dict(records[-1], status="MISMATCH")
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.validate_binding_source_component_counts(records)


if __name__ == "__main__":
    unittest.main(verbosity=2)
