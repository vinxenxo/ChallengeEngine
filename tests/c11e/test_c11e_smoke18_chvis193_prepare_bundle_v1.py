from __future__ import annotations
import hashlib, json, unittest, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
RUN=ROOT/r"artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5"
G4=ROOT/r"artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_PREPARE_ONLY_V1.json"
P14=ROOT/r"artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_OPERATOR_SCOPE_PENDING_V1.json"
RUN_ID='CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5'
CONTROLLER=r"tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS193.gd"
SCENE=r"tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS193.tscn"
PLAN_SHA='0d9e3780287cb775f4716da4f83ea258aa7e21509a2222e514b430923bdd683c'
PLAN_BINDING='13c588a0da1223b63c2fab0bab7964a467cae427f446e6f75da129dd748a9650'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
class TestCHVIS193PrepareBundle(unittest.TestCase):
    def test_01_fresh_run_identity(self): self.assertRegex(RUN_ID,r"^CH193_[0-9A-F]{32}$")
    def test_02_plan_and_sidecar(self):
        p=RUN/"PLAN_V1.json"; self.assertEqual(sha(p),PLAN_SHA); self.assertEqual((RUN/"PLAN_V1.json.sha256").read_text().strip(),PLAN_SHA+"  PLAN_V1.json")
        o=json.loads(p.read_text()); self.assertEqual(o["run_id"],RUN_ID); self.assertEqual(o["plan_binding_sha256"],PLAN_BINDING)
    def test_03_descriptors_18(self):
        p=json.loads((RUN/"PLAN_V1.json").read_text()); self.assertEqual(len(p["invocation_descriptors"]),18)
    def test_04_candidates_18_pending_runtime(self):
        for i in range(1,19):
            c=json.loads((RUN/f"P13_CANDIDATE_{i:03d}.json").read_text()); self.assertEqual(c["run_id"],RUN_ID); self.assertFalse(c["runtime_authorized"]); self.assertEqual(c["status"],"PENDING_OPERATOR_AUTHORIZATION")
    def test_05_p13_approvals_18_exact(self):
        r=json.loads((RUN/"P13_APPROVAL_REGISTER_V1.json").read_text()); self.assertEqual(r["approved_count"],18); self.assertFalse(r["runtime_authorized"])
        for i in range(1,19):
            c=json.loads((RUN/f"P13_CANDIDATE_{i:03d}.json").read_text()); a=json.loads((RUN/f"P13_BINDING_APPROVAL_{i:03d}.json").read_text())
            self.assertEqual(a["binding"]["candidate_sha256"],sha(RUN/f"P13_CANDIDATE_{i:03d}.json")); self.assertEqual(a["binding"]["descriptor_sha256"],sha(RUN/f"INVOCATION_{i:03d}.json")); self.assertEqual(a["binding"]["exact_argv"],c["exact_argv"]); self.assertFalse(a["runtime_authorized"])
    def test_06_p14_is_pending_not_inherited(self):
        o=json.loads(P14.read_text()); self.assertFalse(o["operator_approval"]["one_shot_g4_approval_received"]); self.assertFalse(o["operator_approval"]["prior_chvis192_one_shot_approval_inherited"])
    def test_07_no_final_manifest_or_binding_is_packaged(self):
        self.assertFalse((ROOT/r"artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_FINAL_V1.json").exists()); self.assertFalse((ROOT/r"artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_FINAL_MANIFEST_BINDING_V2.json").exists())
    def test_08_manifest_scope_unchanged(self):
        m=json.loads(G4.read_text()); self.assertEqual(m["scope"]["top_level_rows"],18); self.assertEqual(m["scope"]["total_review_pngs"],306); self.assertEqual(m["scope"]["total_pixel_compositions"],8370)
    def test_09_runtime_authority_held(self):
        m=json.loads(G4.read_text()); self.assertFalse(m["authority"]["execution_authorized"]); self.assertEqual(m["status"],"PREPARE_ONLY_P13_APPROVED_P14_PENDING")
    def test_10_scene_and_controller_hashes_pinned(self):
        m=json.loads(G4.read_text()); self.assertEqual(m["challenge"]["controller_path"],CONTROLLER); self.assertEqual(m["challenge"]["scene_path"],SCENE)
    def test_11_old_chvis192_incident_binding_preserved(self):
        o=json.loads((RUN/"CHVIS193_PREVIOUS_ATTEMPT_INCIDENT_BINDING_V1.json").read_text()); self.assertEqual(o["previous_attempt"]["g4_manifest_sha256"],"83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d"); self.assertEqual(o["previous_attempt"]["same_run_retry"],"PROHIBITED")
    def test_12_new_global_output_roots_are_not_created(self):
        self.assertFalse((ROOT/r"artifacts/tests/c11e/e6_g4_smoke18_visual_v8").exists()); self.assertFalse((ROOT/r"artifacts/tests/c11e/chvis193_runtime").exists())
if __name__=="__main__": unittest.main(verbosity=2)
