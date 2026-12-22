from __future__ import annotations
import importlib.util
import tempfile
import unittest
from pathlib import Path

TEST_FILE = Path(__file__).resolve()
MODULE_PATH = None
for candidate_root in (TEST_FILE.parents[1], TEST_FILE.parents[2], TEST_FILE.parents[3]):
    candidate = candidate_root / "tools" / "c11de_challenge_c_factory_h1_v2_r4_3_prepare_only.py"
    if candidate.is_file():
        MODULE_PATH = candidate
        break
if MODULE_PATH is None:
    raise RuntimeError("R4_3_CANDIDATE_MODULE_NOT_FOUND_FROM_TEST_LOCATION")
SPEC = importlib.util.spec_from_file_location("c11de_h1_r43_under_test", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

class H1R43PrepareOnlyTests(unittest.TestCase):
    def test_all_pinned_hash_constants_are_sha256_length(self):
        for value in (MODULE.H1_R3_SHA, MODULE.H1_R42_SHA, MODULE.CHVIS210_POLICY_SHA,
                      MODULE.CHVIS210_GAPS_SHA, MODULE.D4_8_SHA, MODULE.C11C_FREEZE_SHA):
            self.assertEqual(len(value), 64)

    def test_selector_set_is_exact_six(self):
        self.assertEqual(MODULE.EXPECTED_SELECTORS, [
            "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
            "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"])

    def test_d4_8_pin_is_canonical_64_character_value(self):
        self.assertEqual(MODULE.D4_8_SHA, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07")

    def test_exact_d9_one_shot_gates_are_separate_and_bound(self):
        self.assertEqual(MODULE.D9_ONE_SHOT_MANIFEST_SCHEMA, "C11E-SMOKE18-D9-ONE-SHOT-MANIFEST-V1")
        self.assertEqual(MODULE.D9_ONE_SHOT_APPROVAL_SCHEMA, "C11E-SMOKE18-D9-ONE-SHOT-APPROVAL-V1")
        self.assertEqual(len(MODULE.EXPECTED_SMOKE18_ROW_IDS), 18)
        self.assertEqual(len(set(MODULE.EXPECTED_SMOKE18_ROW_IDS)), 18)
        self.assertTrue(MODULE.D9_ONE_SHOT_MANIFEST_REL.endswith("SMOKE18_D9_ONE_SHOT_MANIFEST_V1.json"))
        self.assertTrue(MODULE.D9_ONE_SHOT_APPROVAL_REL.endswith("D9_ONE_SHOT_APPROVAL_V1.json"))

    def test_runtime_forbidden_scopes_are_zero(self):
        self.assertEqual(MODULE.FORBIDDEN, {"d3":0,"audio":0,"mux":0,"dispatch":0,"production":0})

    def test_timebase_accepts_even_phase_boundaries_and_candidate_mapping(self):
        row = {"selector":"CHALLENGE_001", "source_frames":540, "delivery_frames":270}
        envelope = {"source_timebase":{"fps":60,"total_frames":540},
                    "source_phase_ranges":[
                        {"phase":"A","start_frame":0,"end_frame":100},
                        {"phase":"B","start_frame":100,"end_frame":220},
                        {"phase":"C","start_frame":220,"end_frame":500},
                        {"phase":"D","start_frame":500,"end_frame":540}]}
        result = MODULE._validate_row_timebase(row, envelope)
        self.assertEqual(result["candidate_mapping"], "source_index=2*output_index")
        self.assertEqual(result["mapping_status"], "PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_POLICY_ADOPTED")
        self.assertEqual(sum(p["delivery_frames"] for p in result["phase_boundary_audit"]),270)

    def test_timebase_rejects_odd_source_frames(self):
        row = {"selector":"CHALLENGE_001", "source_frames":541, "delivery_frames":270}
        env = {"source_timebase":{"fps":60,"total_frames":541},
               "source_phase_ranges":[{"phase":"A","start_frame":0,"end_frame":541}]}
        with self.assertRaisesRegex(MODULE.R43Error,"CHALLENGE_SOURCE_TIMEBASE_INVALID"):
            MODULE._validate_row_timebase(row,env)

    def test_timebase_rejects_odd_phase_boundary(self):
        row = {"selector":"CHALLENGE_001", "source_frames":540, "delivery_frames":270}
        env = {"source_timebase":{"fps":60,"total_frames":540},
               "source_phase_ranges":[{"phase":"A","start_frame":0,"end_frame":101},
                                      {"phase":"B","start_frame":101,"end_frame":540}]}
        with self.assertRaisesRegex(MODULE.R43Error,"CHALLENGE_PHASE_BOUNDARY_ODD"):
            MODULE._validate_row_timebase(row,env)

    def test_timebase_rejects_phase_gap(self):
        row = {"selector":"CHALLENGE_001", "source_frames":540, "delivery_frames":270}
        env = {"source_timebase":{"fps":60,"total_frames":540},
               "source_phase_ranges":[{"phase":"A","start_frame":0,"end_frame":200},
                                      {"phase":"B","start_frame":202,"end_frame":540}]}
        with self.assertRaisesRegex(MODULE.R43Error,"CHALLENGE_PHASE_RANGE_INVALID"):
            MODULE._validate_row_timebase(row,env)

    def test_timebase_rejects_delivery_cardinality_mismatch(self):
        row = {"selector":"CHALLENGE_001", "source_frames":540, "delivery_frames":269}
        env = {"source_timebase":{"fps":60,"total_frames":540},
               "source_phase_ranges":[{"phase":"A","start_frame":0,"end_frame":540}]}
        with self.assertRaisesRegex(MODULE.R43Error,"CHALLENGE_DELIVERY_FRAME_CARDINALITY_INVALID"):
            MODULE._validate_row_timebase(row,env)

    def test_safe_file_accepts_in_root_file(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/"ok.txt").write_text("ok",encoding="utf-8")
            self.assertEqual(MODULE.safe_file(root,"ok.txt"),(root/"ok.txt"))

    def test_safe_file_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(MODULE.R43Error,"UNSAFE_RELATIVE_PATH"):
                MODULE.safe_file(Path(td),"../outside.txt")

    def test_canonical_json_is_stable_and_sorted(self):
        self.assertEqual(MODULE.canonical_json({"b":2,"a":1}), b'{"a":1,"b":2}')

    def test_prepare_payloads_include_sha256_sidecars(self):
        import hashlib
        payload = {"e1_bytes":b'{"intent":1}\n',"envelope_bytes":b'{"env":1}\n',
                   "launch_spec_bytes":b'{"spec":1}\n',"derived_launcher_bytes":b"Write-Host 'held'\r\n",
                   "diff_bytes":b'{"diff":1}\n',"authorization_template_bytes":b'{"runtime_authorized":false}\n'}
        result=MODULE._payloads(payload)
        for name,data in list(result.items()):
            if name.endswith('.sha256'):
                target=name[:-7]
                self.assertEqual(data.decode('ascii'), f"{hashlib.sha256(result[target]).hexdigest()}  {target}\n")
        self.assertEqual(len(result),12)

if __name__ == "__main__":
    unittest.main(verbosity=2)
