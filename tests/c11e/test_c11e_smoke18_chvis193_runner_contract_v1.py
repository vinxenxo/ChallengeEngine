from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[2]
RUNNER=ROOT/r"tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis193_v1.py"
G4_RUN_ID='SMOKE18G4_20261216_CHVIS193_DONLYV3'
MANIFEST='artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_FINAL_V1.json'
ACTIVATION='artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_FINAL_MANIFEST_BINDING_V2.json'
CHVIS='artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5'
class TestCHVIS193RunnerContract(unittest.TestCase):
    def test_01_runner_is_new_successor(self):
        s=RUNNER.read_text(encoding="utf-8"); self.assertIn("CHVIS193",s); self.assertNotIn("CHVIS192_PRE_RUNTIME_BLOCK",s)
    def test_02_new_run_and_paths(self):
        s=RUNNER.read_text(encoding="utf-8"); self.assertIn(f"RUN_ID = {G4_RUN_ID!r}",s); self.assertIn(MANIFEST,s); self.assertIn(ACTIVATION,s); self.assertIn(CHVIS,s)
    def test_03_structured_version_auth(self):
        s=RUNNER.read_text(encoding="utf-8"); self.assertIn("GODOT_VERSION_FIELDS",s); self.assertIn('"godot_version_fields": c["godot_version_fields"]',s)
    def test_04_no_old_p14_statement_hardcoding(self):
        s=RUNNER.read_text(encoding="utf-8"); self.assertNotIn("ya tenemos el pass verde",s); self.assertIn('activation.get("operator_approval_statement")',s)
    def test_05_p14_binding_is_new_v2_path(self):
        s=RUNNER.read_text(encoding="utf-8"); self.assertIn("P14_G4_OPERATOR_APPROVAL_RECEIPT_V2.json",s); self.assertIn("P14_FINAL_MANIFEST_BINDING_V2.json",s)
if __name__=="__main__": unittest.main(verbosity=2)
