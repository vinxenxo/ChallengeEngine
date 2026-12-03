import importlib.util
import sys
import unittest
from pathlib import Path

HELPER = Path(__file__).resolve().parents[3] / "tools" / "c11d" / "d9" / "c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py"
spec = importlib.util.spec_from_file_location("challenge_visual_contract", HELPER)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def phase_ranges():
    return [
        {"phase": "HOOK", "start_frame": 0, "end_frame": 10, "timebase": "SOURCE_FPS_HALF_OPEN"},
        {"phase": "GAME", "start_frame": 10, "end_frame": 30, "timebase": "SOURCE_FPS_HALF_OPEN"},
        {"phase": "REVEAL", "start_frame": 30, "end_frame": 30, "timebase": "SOURCE_FPS_HALF_OPEN"},
        {"phase": "CTA", "start_frame": 30, "end_frame": 40, "timebase": "SOURCE_FPS_HALF_OPEN"},
    ]


def make_field(name, value, disposition=None):
    rule = mod.FIELD_RULES[name]
    ranges = phase_ranges()
    field_ranges = mod._ranges_for_windows(ranges, rule["windows"])
    if disposition is None:
        if name == "language":
            disposition = "OMITTED_EMPTY"
        elif value == "":
            disposition = "OMITTED_EMPTY"
        elif name in ("title", "subtitle", "call_to_action"):
            disposition = "READY_FOR_ISOLATED_TEST_PIXEL_DRAW"
        else:
            disposition = "BLOCKED_GEOMETRY_UNRESOLVED"
    return {
        "field": name, "kind": rule["kind"], "region": rule["region"],
        "source_phase_windows": list(rule["windows"]), "source_frame_ranges": field_ranges,
        "effective_value": value, "value_sha256": mod.sha256_bytes(str(value).encode("utf-8")),
        "policy_sha256": mod.POLICY_SHA, "layout_contract_sha256": mod.LAYOUT_SHA,
        "disposition": disposition,
    }


def make_envelope():
    fields = [
        make_field("title", "Heading"), make_field("subtitle", ""),
        make_field("player_name", ""), make_field("challenge_label", ""),
        make_field("call_to_action", "Go"), make_field("language", ""),
    ]
    return {"source_timebase": {"fps": 60, "total_frames": 40}, "source_phase_ranges": phase_ranges(), "fields": fields}


class PhaseRangeTests(unittest.TestCase):
    def test_01_valid_four_phase_coverage(self):
        self.assertEqual(mod.validate_phase_ranges(phase_ranges(), 40)[-1]["end_frame"], 40)

    def test_02_wrong_phase_count_rejected(self):
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(phase_ranges()[:3], 40)

    def test_03_phase_gap_rejected(self):
        ranges = phase_ranges(); ranges[1]["start_frame"] = 11
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(ranges, 40)

    def test_04_phase_order_rejected(self):
        ranges = phase_ranges(); ranges[0], ranges[1] = ranges[1], ranges[0]
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(ranges, 40)

    def test_05_wrong_timebase_rejected(self):
        ranges = phase_ranges(); ranges[2]["timebase"] = "SECONDS"
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(ranges, 40)

    def test_06_incomplete_total_coverage_rejected(self):
        ranges = phase_ranges(); ranges[3]["end_frame"] = 39
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(ranges, 40)


class SamplingTests(unittest.TestCase):
    def test_07_source_endpoints_are_included(self):
        frames = mod.sample_frame_targets(phase_ranges(), 40)
        indexes = {x["frame_index"] for x in frames}
        self.assertIn(0, indexes); self.assertIn(39, indexes)

    def test_08_phase_first_mid_last_are_included(self):
        frames = mod.sample_frame_targets(phase_ranges(), 40)
        indexes = {x["frame_index"] for x in frames}
        self.assertTrue({0, 4, 9, 10, 19, 29, 30, 34, 39}.issubset(indexes))
        states = mod.build_sample_states(phase_ranges(), mod.validate_editorial_fields(make_envelope()), 40)
        self.assertIn("source_frame", states[0])
        self.assertIn("expected_editorial_state", states[0])

    def test_09_boundary_both_sides_are_included(self):
        frames = mod.sample_frame_targets(phase_ranges(), 40)
        indexes = {x["frame_index"] for x in frames}
        self.assertTrue({9, 10, 29, 30}.issubset(indexes))

    def test_10_zero_phase_does_not_create_out_of_range_frame(self):
        ranges = phase_ranges(); ranges[0]["end_frame"] = 0
        ranges[1]["start_frame"] = 0
        frames = mod.sample_frame_targets(ranges, 40)
        self.assertTrue(all(0 <= x["frame_index"] < 40 for x in frames))
        bad = phase_ranges(); bad[0]["start_frame"] = True
        with self.assertRaises(mod.ContractError):
            mod.validate_phase_ranges(bad, 40)

    def test_11_duplicate_reasons_merge_by_frame(self):
        frames = mod.sample_frame_targets(phase_ranges(), 40)
        first = next(x for x in frames if x["frame_index"] == 0)
        self.assertGreaterEqual(len(first["reasons"]), 2)


class ContractPolicyTests(unittest.TestCase):
    def test_12_relative_path_safe(self):
        self.assertEqual(str(mod.safe_relative_path("a/b/c.json")), "a/b/c.json")

    def test_13_parent_traversal_rejected(self):
        with self.assertRaises(mod.ContractError):
            mod.safe_relative_path("a/../b")

    def test_14_field_allowlist_and_regions_validated(self):
        projected = mod.validate_editorial_fields(make_envelope())
        self.assertEqual(len(projected["fields"]), 6)
        self.assertEqual(projected["fields"][0]["region"], "HEADER")

    def test_15_field_window_mismatch_rejected(self):
        env = make_envelope(); env["fields"][0]["source_phase_windows"] = ["GAME"]
        with self.assertRaises(mod.ContractError):
            mod.validate_editorial_fields(env)


class ZeroWindowEditorialProjectionRegressionTests(unittest.TestCase):
    @staticmethod
    def _range(start, end, phase):
        return {"phase": phase, "start_frame": start, "end_frame": end, "timebase": "SOURCE_FPS_HALF_OPEN"}

    def test_ch001_a_only_header_fields_are_zero_window_suppressed(self):
        # Exact editorial shape observed in the verified 1-Dec snapshot CH001-A:
        # CTA is populated; title/subtitle have zero HOOK; player/challenge fields
        # are empty but retain non-zero GAME source ranges.
        fields = [
            {"field": "title", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK")]},
            {"field": "subtitle", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK")]},
            {"field": "player_name", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK"), self._range(0, 420, "GAME")]},
            {"field": "challenge_label", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK"), self._range(0, 420, "GAME")]},
            {"field": "call_to_action", "disposition": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "source_frame_ranges": [self._range(420, 540, "CTA")]},
            {"field": "language", "disposition": "OMITTED_EMPTY", "source_frame_ranges": []},
        ]
        visible, suppressed = mod.editorial_projection_field_sets(fields)
        self.assertEqual(visible, {"call_to_action"})
        self.assertEqual(suppressed, {"title", "subtitle"})

    def test_ch005_three_zero_window_display_fields_remain_suppressed(self):
        fields = [
            {"field": "title", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK")]},
            {"field": "subtitle", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK")]},
            {"field": "player_name", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK"), self._range(0, 420, "GAME")]},
            {"field": "challenge_label", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 0, "HOOK"), self._range(0, 420, "GAME")]},
            {"field": "call_to_action", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(420, 420, "CTA")]},
            {"field": "language", "disposition": "OMITTED_EMPTY", "source_frame_ranges": []},
        ]
        visible, suppressed = mod.editorial_projection_field_sets(fields)
        self.assertEqual(visible, set())
        self.assertEqual(suppressed, {"title", "subtitle", "call_to_action"})

    def test_empty_display_field_with_nonzero_window_is_not_zero_window_suppressed(self):
        fields = [
            {"field": "title", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 180, "HOOK")]},
            {"field": "subtitle", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(0, 180, "HOOK")]},
            {"field": "call_to_action", "disposition": "OMITTED_EMPTY", "source_frame_ranges": [self._range(420, 540, "CTA")]},
        ]
        visible, suppressed = mod.editorial_projection_field_sets(fields)
        self.assertEqual(visible, set())
        self.assertEqual(suppressed, set())


class V2ProducerSchemaCompatibilityTests(unittest.TestCase):
    def test_visual_projection_uses_derived_fields_not_nonexistent_v2_probe_key(self):
        envelope = make_envelope()
        editorial = mod.validate_editorial_fields(envelope)
        ranges = mod.validate_phase_ranges(envelope["source_phase_ranges"], 40)
        probe = {
            # This mirrors the actual V2 producer shape: editorial contains
            # visible/suppressed lists; no editorial_fields key is emitted.
            "phase_frame_counts": {r["phase"]: r["end_frame"] - r["start_frame"] for r in ranges},
            "editorial": {"visible_fields": ["title", "call_to_action"], "suppressed_zero_window_fields": []},
        }
        row = {
            "selector": "CHALLENGE_001",
            "canonical_definition": {"sha256": "a" * 64},
            "gameplay_seed": 193847,
            "source_timebase": {"fps": 60, "frames": 40, "duration_seconds": 40 / 60},
            "editorial_fixture": {"fixture_id": "E6_EDITORIAL_CHALLENGE_V1", **mod.FIXTURE_COPY},
        }
        digest = mod.visual_projection_hash(row, probe, envelope, editorial)
        self.assertRegex(digest, r"^[0-9a-f]{64}$")
        self.assertNotIn("editorial_fields", probe)



class SourceLineageCardinalityRegressionTests(unittest.TestCase):
    @staticmethod
    def _records(count=36, optional_absent=False):
        content = []
        sidecars = []
        for index in range(count):
            path = f"artifacts/source/{index:02d}.json"
            digest = f"{index + 1:064x}"
            content.append({"path": path, "bytes": 100 + index, "sha256": digest, "status": "PASS"})
            if optional_absent:
                sidecars.append({"path": path + ".sha256", "sha256": None,
                                 "expected_content_sha256": digest,
                                 "status": "OPTIONAL_ABSENT_NOT_SYNTHESIZED"})
            else:
                sidecars.append({"path": path + ".sha256", "bytes": 80,
                                 "sha256": f"{index + 101:064x}",
                                 "expected_content_sha256": digest, "status": "PASS"})
        return content + sidecars

    def test_20_36_content_files_plus_36_pass_sidecars_count_as_36_sources(self):
        records = self._records()
        self.assertEqual(len([r for r in records if r["status"] == "PASS"]), 72)
        content, sidecars = mod.validate_source_lineage_checks(records)
        self.assertEqual(len(content), 36)
        self.assertEqual(len(sidecars), 36)
        self.assertEqual(len({(r["path"], r["sha256"]) for r in content}), 36)

    def test_21_optional_absent_sidecars_are_checked_not_counted_as_content(self):
        content, sidecars = mod.validate_source_lineage_checks(self._records(optional_absent=True))
        self.assertEqual(len(content), 36)
        self.assertEqual(len(sidecars), 36)
        self.assertTrue(all(r["status"] == "OPTIONAL_ABSENT_NOT_SYNTHESIZED" for r in sidecars))

    def test_22_duplicate_source_content_path_is_rejected(self):
        records = self._records()
        records.append(dict(records[0]))
        with self.assertRaisesRegex(mod.ContractError, "SOURCE_LINEAGE_CONTENT_PATH_DUPLICATE"):
            mod.validate_source_lineage_checks(records)

    def test_23_sidecar_must_link_to_its_content_hash(self):
        records = self._records()
        records[-1]["expected_content_sha256"] = "f" * 64
        with self.assertRaisesRegex(mod.ContractError, "SOURCE_LINEAGE_SIDECAR_CONTENT_LINK_MISMATCH"):
            mod.validate_source_lineage_checks(records)

if __name__ == "__main__":
    unittest.main(verbosity=2)
