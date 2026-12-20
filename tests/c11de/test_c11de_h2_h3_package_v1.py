from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MATRIX = PROJECT_ROOT / "tools" / "c11d" / "e6" / "fixtures" / "smoke18_h3" / "C11DE_H3_CHALLENGE_PREPARE_MATRIX_V1.json"
H2_MODULE = PROJECT_ROOT / "tools" / "c11d" / "e6" / "c11de_family_dispatcher_h2_v1.py"
BATCH_MODULE = PROJECT_ROOT / "tools" / "c11d" / "e6" / "c11de_h3_challenge_prepare_batch_v1.py"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class H2H3PackageTests(unittest.TestCase):
    def test_matrix_has_exact_six_challenge_selectors(self):
        data = json.loads(MATRIX.read_text(encoding="utf-8"))
        self.assertEqual(data["schema"], "C11DE-H3-CHALLENGE-PREPARE-MATRIX-V1")
        self.assertEqual(data["top_level_smoke18_challenge_rows"], 6)
        self.assertEqual(len(data["rows"]), 6)
        self.assertEqual({row["selector"] for row in data["rows"]}, {
            "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
            "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
        })

    def test_gameplay_seed_and_timebase_frozen_values(self):
        data = json.loads(MATRIX.read_text(encoding="utf-8"))
        expected = {
            "CHALLENGE_001": (193847, 9, 270),
            "CHALLENGE_002": (987654, 10, 300),
            "CHALLENGE_004": (314159, 15, 450),
            "CHALLENGE_005": (998877, 7, 210),
            "CHALLENGE_006": (884422, 9, 270),
            "CHALLENGE_007": (7770001, 10, 300),
        }
        for row in data["rows"]:
            self.assertEqual((row["gameplay_seed"], row["duration_seconds"], row["delivery_frames"]), expected[row["selector"]])
            self.assertEqual(row["source_frames"], row["duration_seconds"] * 60)
            self.assertEqual(row["delivery_frames"], row["duration_seconds"] * 30)
            self.assertEqual(row["music_seed"], 840001)
            self.assertFalse(row["runtime_authorized"])

    def test_music_probe_variants_are_nested_and_not_top_level_rows(self):
        data = json.loads(MATRIX.read_text(encoding="utf-8"))
        self.assertEqual(data["nested_challenge_music_probe_requests"], 18)
        variants = {x["variant"]: x["music_seed"] for x in data["probe_variants"]}
        self.assertEqual(variants, {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002})

    def test_request_fixtures_match_manifest_hashes_and_seeds(self):
        data = json.loads(MATRIX.read_text(encoding="utf-8"))
        for row in data["rows"]:
            name = row["request_path"].split("/")[-1]
            p = MATRIX.parent / name
            self.assertTrue(p.is_file(), row["selector"])
            blob = p.read_bytes()
            self.assertEqual(hashlib.sha256(blob).hexdigest(), row["request_sha256"])
            request = json.loads(blob)
            self.assertEqual(request["selection"]["variant_id"], row["selector"])
            self.assertEqual(request["seed"], row["gameplay_seed"])
            self.assertEqual(request["music_seed"], row["music_seed"])
            self.assertFalse(request["audio_enabled"])

    def test_dispatcher_declares_no_runtime_execution(self):
        h2 = load_module(H2_MODULE, "h2_package_contract")
        for route in h2.ROUTES.values():
            self.assertFalse(route["runtime_dispatch_enabled"])
            self.assertFalse(route["audio_mux_enabled_here"])
            self.assertTrue(route["runtime_requires_separate_sha_bound_authorization"])


    def test_loop_route_uses_add_only_v1_8_receipt_schema_fix(self):
        h2 = load_module(H2_MODULE, "h2_loop_route_v18_contract")
        route = h2.ROUTES["visual_loops"]
        self.assertTrue(route["prepare_entrypoint"].endswith("v1_8.py"))
        self.assertIn("tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py", {x["path"] for x in route["supporting_sources"]})

    def test_batch_has_only_validate_and_prepare_modes(self):
        batch = load_module(BATCH_MODULE, "h3_batch_contract")
        self.assertEqual(batch.FACTORY_REL, "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py")
        self.assertEqual(batch.MATRIX_REL, "tools/c11d/e6/fixtures/smoke18_h3/C11DE_H3_CHALLENGE_PREPARE_MATRIX_V1.json")


if __name__ == "__main__":
    unittest.main(verbosity=2)
