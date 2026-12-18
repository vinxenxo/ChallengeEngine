"""Focused CHVIS205 unit tests; standard-library only."""
from __future__ import annotations

import importlib.util
import json
import re
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
TOOL_PATH = PROJECT_ROOT / "tools/c11d/e6/c11e_smoke18_editor_layout_music_preflight_chvis205_v1.py"

spec = importlib.util.spec_from_file_location("chvis205_preflight", TOOL_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("Unable to load CHVIS205 preflight module")
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)

BASELINE_ZIP = "ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip"
G4_RECEIPT = json.loads(
    (PROJECT_ROOT / "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json").read_text(encoding="utf-8-sig")
)
MUSIC_REGISTER = json.loads(
    (PROJECT_ROOT / "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_MUSIC_PARAMETER_DECISION_REGISTER_V1.json").read_text(encoding="utf-8-sig")
)
D9_CONTRACT = json.loads(
    (PROJECT_ROOT / "definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json").read_text(encoding="utf-8-sig")
)

class TestCHVIS205PreflightContracts(unittest.TestCase):
    def test_exact_pins_include_protected_anchors(self):
        pin_map = {item["path"]: item["sha256"] for item in preflight.EXPECTED_PINS}
        self.assertEqual(
            pin_map["release/C11C_FREEZE_PACKAGE_MANIFEST.json"],
            "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
        )
        self.assertEqual(
            pin_map["definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json"],
            "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
        )
        self.assertEqual(pin_map["docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json"], "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f")

    def test_g4_historical_receipt_passes_contract(self):
        self.assertEqual(preflight.validate_g4_receipt(G4_RECEIPT), [])

    def test_g4_rejects_audio_side_effect(self):
        bad = json.loads(json.dumps(G4_RECEIPT))
        bad["d3_invoked"] = True
        self.assertIn("G4_SIDE_EFFECT_FLAG_MISMATCH:d3_invoked",
                      preflight.validate_g4_receipt(bad))

    def test_g4_rejects_mismatched_review_png_count(self):
        bad = json.loads(json.dumps(G4_RECEIPT))
        bad["counts"]["total_review_pngs"] = 305
        self.assertIn("G4_COUNT_MISMATCH:total_review_pngs",
                      preflight.validate_g4_receipt(bad))

    def test_music_register_is_pending_but_structurally_valid(self):
        self.assertEqual(preflight.validate_music_register(MUSIC_REGISTER), [])
        self.assertTrue(all(row["tempo_bpm"] is None for row in MUSIC_REGISTER["rows"]))
        self.assertTrue(all(row["music_duration_seconds"] is None for row in MUSIC_REGISTER["rows"]))

    def test_music_rejects_defaulted_or_inferred_bpm(self):
        bad = json.loads(json.dumps(MUSIC_REGISTER))
        bad["rows"][0]["tempo_bpm"] = 104
        self.assertIn("MUSIC_REGISTER_BPM_NO_LONGER_PENDING:CHALLENGE_001",
                      preflight.validate_music_register(bad))

    def test_music_rejects_duration_inference(self):
        bad = json.loads(json.dumps(MUSIC_REGISTER))
        bad["rows"][0]["music_duration_seconds"] = bad["rows"][0]["source_duration_seconds"]
        self.assertIn("MUSIC_REGISTER_DURATION_NO_LONGER_PENDING:CHALLENGE_001",
                      preflight.validate_music_register(bad))

    def test_music_rejects_gameplay_seed_collision(self):
        bad = json.loads(json.dumps(MUSIC_REGISTER))
        bad["rows"][1]["gameplay_seed"] = bad["rows"][0]["gameplay_seed"]
        self.assertTrue(any(x.startswith("GAMEPLAY_SEED_NOT_UNIQUE")
                            for x in preflight.validate_music_register(bad)))

    def test_music_rejects_A_B_seed_mismatch(self):
        bad = json.loads(json.dumps(MUSIC_REGISTER))
        bad["rows"][0]["music_seed_by_variant"]["B_REPEAT"] = 840002
        self.assertIn("MUSIC_SEED_A_B_MISMATCH:CHALLENGE_001",
                      preflight.validate_music_register(bad))

    def test_music_rejects_C_same_seed_as_A(self):
        bad = json.loads(json.dumps(MUSIC_REGISTER))
        bad["rows"][0]["music_seed_by_variant"]["C_CHANGED_MUSIC_SEED"] = 840001
        self.assertIn("MUSIC_SEED_C_NOT_DIFFERENT:CHALLENGE_001",
                      preflight.validate_music_register(bad))

    def test_D9_10_layout_contract_passes(self):
        self.assertEqual(preflight.validate_d9_contract(D9_CONTRACT), [])

    def test_D9_10_rejects_viewport_drift(self):
        bad = json.loads(json.dumps(D9_CONTRACT))
        bad["layout"]["visual_loop"]["source_viewport"]["width"] = 503
        self.assertIn("LOOP_VIEWPORT_MISMATCH", preflight.validate_d9_contract(bad))

    def test_preflight_has_no_runtime_or_filesystem_write_imports(self):
        source = TOOL_PATH.read_text(encoding="utf-8")
        self.assertNotRegex(source, r"(?m)^import\s+(subprocess|os|shutil|wave|time)\b")
        self.assertNotRegex(source, r"(?m)^from\s+(subprocess|os|shutil|wave|time)\b")
        self.assertIn("READ_ONLY_STATIC_BASELINE_NO_RUNTIME_NO_MEDIA", source)
        self.assertNotIn("subprocess.run(", source)
        self.assertNotIn("os.system(", source)

    def test_preflight_expected_side_effects_are_zero(self):
        src = TOOL_PATH.read_text(encoding="utf-8")
        self.assertRegex(src, r'"project_writes":\s*0')
        self.assertRegex(src, r'"d3_invocations":\s*0')
        self.assertRegex(src, r'"ffprobe_invocations":\s*0')

    def test_music_engine_default_values_are_not_authority(self):
        engine = (PROJECT_ROOT / "tools/c11d/d3/c11d_music_engine_v5.py").read_text(encoding="utf-8")
        self.assertIn('add_argument("--tempo",type=float,default=104)', engine)
        self.assertIn('add_argument("--duration",type=float,default=4)', engine)
        # Defaults are documented as non-authoritative; they are not read as decisions here.

    def test_expected_workload_totals_are_exact(self):
        self.assertEqual(preflight.EXPECTED_COUNTS["loop_frames"] + preflight.EXPECTED_COUNTS["drill_frames"], 8370)
        self.assertEqual(preflight.EXPECTED_COUNTS["challenge_png_images"] + preflight.EXPECTED_COUNTS["loop_review_pngs"] + preflight.EXPECTED_COUNTS["drill_review_pngs"], 306)

if __name__ == "__main__":
    unittest.main()
