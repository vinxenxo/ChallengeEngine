from __future__ import annotations
import hashlib, json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / r"artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/CH192_F1A69E6DDED9204903F32E07DCB8DE43"
CONTROLLER = ROOT / r"tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd"
SCENE = ROOT / r"tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn"
PLAN_SHA = "4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970"
PLAN_BINDING = "48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3"
VERSION_STRING = "4.7.1.stable.mono.official"
HASH_PREFIX = "a13da4feb"

def validate(info, expected_string, expected_prefix):
    actual_string = str(info.get("string", ""))
    actual_hash = str(info.get("hash", "")).lower()
    prefix = expected_prefix.lower()
    return actual_string == expected_string and len(prefix) >= 9 and len(actual_hash) >= len(prefix) and actual_hash.startswith(prefix)

class TestCHVIS192GodotVersionIdentity(unittest.TestCase):
    def test_accepts_separate_version_string_and_git_hash(self):
        self.assertTrue(validate({"string": VERSION_STRING, "hash": "a13da4feb0123456789012345678901234567890"}, VERSION_STRING, HASH_PREFIX))
    def test_rejects_banner_string_with_hash_suffix_in_string_field(self):
        self.assertFalse(validate({"string": "4.7.1.stable.mono.official.a13da4feb", "hash": "a13da4feb0123456789012345678901234567890"}, VERSION_STRING, HASH_PREFIX))
    def test_rejects_different_engine_version(self):
        self.assertFalse(validate({"string": "4.7.0.stable.mono.official", "hash": "a13da4feb0123456789012345678901234567890"}, VERSION_STRING, HASH_PREFIX))
    def test_rejects_wrong_git_hash_prefix(self):
        self.assertFalse(validate({"string": VERSION_STRING, "hash": "fffffffff0123456789012345678901234567890"}, VERSION_STRING, HASH_PREFIX))
    def test_rejects_missing_hash(self):
        self.assertFalse(validate({"string": VERSION_STRING}, VERSION_STRING, HASH_PREFIX))
    def test_rejects_short_authorized_prefix(self):
        self.assertFalse(validate({"string": VERSION_STRING, "hash": "a13da4feb0123456789012345678901234567890"}, VERSION_STRING, "a13d"))

class TestCHVIS192Artifacts(unittest.TestCase):
    def test_run_id_contains_128_bit_random_component(self):
        plan=json.loads((RUN/'PLAN_V1.json').read_text())
        self.assertRegex(plan['run_id'], r'^CH192_[0-9A-F]{32}$')
        self.assertEqual(len(plan['run_id'].split('_', 1)[1]), 32)
    def test_plan_and_sidecar(self):
        p=RUN/'PLAN_V1.json'; raw=p.read_bytes(); self.assertEqual(hashlib.sha256(raw).hexdigest(),PLAN_SHA)
        self.assertEqual((RUN/'PLAN_V1.json.sha256').read_text().strip(),PLAN_SHA+'  PLAN_V1.json')
        plan=json.loads(raw); self.assertEqual(plan['plan_binding_sha256'],PLAN_BINDING)
        binding_obj=dict(plan); binding_obj.pop('plan_binding_sha256'); binding_obj.pop('invocation_descriptors')
        binding_raw=(json.dumps(binding_obj,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+chr(10)).encode('utf-8')
        self.assertEqual(hashlib.sha256(binding_raw).hexdigest(),PLAN_BINDING)
        self.assertEqual(plan['run_id'],'CH192_F1A69E6DDED9204903F32E07DCB8DE43')
        self.assertEqual(plan['integration']['scene'],'res://tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn')
        self.assertEqual(plan['integration']['controller'],'res://tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd')
    def test_all_18_candidates_bind_new_scene_and_no_authorization(self):
        for i in range(1,19):
            d=json.loads((RUN/f'INVOCATION_{i:03d}.json').read_text())
            c=json.loads((RUN/f'P13_CANDIDATE_{i:03d}.json').read_text())
            self.assertEqual(d['run_id'],'CH192_F1A69E6DDED9204903F32E07DCB8DE43'); self.assertEqual(c['run_id'],'CH192_F1A69E6DDED9204903F32E07DCB8DE43')
            self.assertEqual(c['invocation_sha256'],hashlib.sha256((RUN/f'INVOCATION_{i:03d}.json').read_bytes()).hexdigest())
            self.assertEqual(c['process_argv_candidate'][4],'res://tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn')
            self.assertEqual(c['process_argv_candidate'][6:],c['exact_argv'])
            self.assertFalse(c['runtime_authorized'])
            self.assertEqual(c['status'],'PENDING_OPERATOR_AUTHORIZATION')
            self.assertFalse((RUN/f'AUTHORIZATION_REQUEST_{i:03d}.json').exists())
    def test_controller_uses_split_identity_not_banner_comparison(self):
        s=CONTROLLER.read_text(encoding='utf-8')
        self.assertIn('version_info.get("string", "")',s)
        self.assertIn('version_info.get("hash", "")',s)
        self.assertIn('godot_git_hash_prefix',s)
        self.assertIn('actual_git_hash.begins_with(authorized_git_hash_prefix)',s)
        self.assertNotIn('Engine.get_version_info().string) != str(_authorization.get("godot_version", ""))',s)
    def test_scene_points_to_chvis192_controller(self):
        s=SCENE.read_text(encoding='utf-8')
        self.assertIn('C11EChallengeVisualPixelCaptureController_CHVIS192.gd',s)
    def test_register_has_18_exact_pending_candidate_hashes(self):
        reg=json.loads((RUN/'P13_CANDIDATE_REGISTER_V1.json').read_text())
        self.assertEqual(reg['candidate_count'],18); self.assertEqual(reg['approved_count'] if 'approved_count' in reg else reg['approval_boundary']['p13_approved_count'],0)
        self.assertFalse(reg['runtime_boundary']['runtime_authorized'])
        for row in reg['records']:
            c=RUN/row['candidate_path']; d=RUN/row['descriptor_path']
            self.assertEqual(hashlib.sha256(c.read_bytes()).hexdigest(),row['candidate_sha256'])
            self.assertEqual(hashlib.sha256(d.read_bytes()).hexdigest(),row['descriptor_sha256'])

if __name__=='__main__': unittest.main(verbosity=2)
