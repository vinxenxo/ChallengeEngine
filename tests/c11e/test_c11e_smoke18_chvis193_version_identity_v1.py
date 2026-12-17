from __future__ import annotations
import hashlib, json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / r"artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5"
CONTROLLER = ROOT / r"tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS193.gd"
SCENE = ROOT / r"tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS193.tscn"
RUNNER = ROOT / r"tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis193_v1.py"
PROBE = ROOT / r"tools/c11d/e6/CHVIS193GodotVersionIdentityProbe.gd"
PLAN_SHA = '0d9e3780287cb775f4716da4f83ea258aa7e21509a2222e514b430923bdd683c'
PLAN_BINDING = '13c588a0da1223b63c2fab0bab7964a467cae427f446e6f75da129dd748a9650'
VERSION_FIELDS = {'major': 4, 'minor': 7, 'patch': 1, 'status': 'stable', 'build': 'official'}
HASH_PREFIX = 'a13da4feb'
EXE_SHA = '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d'

def validate(info: dict, expected: dict, hash_prefix: str, executable_sha: str) -> bool:
    keys=("major","minor","patch","status","build")
    if any(k not in info or k not in expected for k in keys): return False
    if type(info["major"]) is not int or type(info["minor"]) is not int or type(info["patch"]) is not int: return False
    if type(info["status"]) is not str or type(info["build"]) is not str: return False
    if expected != VERSION_FIELDS: return False
    if any(info[k] != expected[k] for k in keys): return False
    prefix=hash_prefix.lower(); actual=str(info.get("hash","")).lower()
    if len(prefix)<9 or not actual.startswith(prefix): return False
    if executable_sha != EXE_SHA: return False
    return True

class TestGodotStructuredVersionIdentity(unittest.TestCase):
    def setUp(self):
        self.info={"major":4,"minor":7,"patch":1,"status":"stable","build":"official","string":"4.7.1-stable (official)","hash":"a13da4feb0123456789012345678901234567890"}
    def test_accepts_real_47_typed_identity(self): self.assertTrue(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_string_field_is_diagnostic_not_authority(self):
        self.info["string"]="4.7.1.stable.mono.official.a13da4feb"
        self.assertTrue(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_major(self): self.info["major"]=3; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_minor(self): self.info["minor"]=6; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_patch(self): self.info["patch"]=0; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_status(self): self.info["status"]="dev"; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_build(self): self.info["build"]="custom"; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_missing_hash(self): del self.info["hash"]; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_wrong_hash_prefix(self): self.info["hash"]="fffffffff0123456789012345678901234567890"; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_short_prefix(self): self.assertFalse(validate(self.info,VERSION_FIELDS,"a13d",EXE_SHA))
    def test_rejects_binary_sha_mismatch(self): self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,"0"*64))
    def test_rejects_wrong_field_types(self): self.info["major"]="4"; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_missing_build(self): del self.info["build"]; self.assertFalse(validate(self.info,VERSION_FIELDS,HASH_PREFIX,EXE_SHA))
    def test_rejects_unpinned_expected_fields(self): self.assertFalse(validate(self.info,{**VERSION_FIELDS,"build":"mono"},HASH_PREFIX,EXE_SHA))

class TestCHVIS193SourceContract(unittest.TestCase):
    def test_controller_reads_all_typed_fields(self):
        s=CONTROLLER.read_text(encoding="utf-8")
        for f in ("major","minor","patch","status","build","hash"): self.assertIn(f'get("{f}"',s)
    def test_controller_never_compares_engine_string_to_authorized_version(self):
        s=CONTROLLER.read_text(encoding="utf-8")
        self.assertNotIn('actual_version_string != authorized_version_string',s)
        self.assertIn('GODOT_VERSION_COMPONENT_AUTHORIZATION_MISMATCH',s)
    def test_controller_retains_full_binary_sha_pin(self):
        s=CONTROLLER.read_text(encoding="utf-8")
        self.assertIn('FileAccess.get_sha256(OS.get_executable_path())',s)
        self.assertIn('GODOT_EXECUTABLE_SHA256_AUTHORIZATION_MISMATCH',s)
    def test_runner_passes_structured_version_fields(self):
        s=RUNNER.read_text(encoding="utf-8")
        self.assertIn('GODOT_VERSION_FIELDS',s)
        self.assertIn('"godot_version_fields": c["godot_version_fields"]',s)
    def test_scene_points_to_chvis193_controller(self): self.assertIn('C11EChallengeVisualPixelCaptureController_CHVIS193.gd',SCENE.read_text(encoding="utf-8"))
    def test_probe_is_headless_identity_only(self):
        s=PROBE.read_text(encoding="utf-8")
        self.assertIn('Engine.get_version_info()',s); self.assertIn('FileAccess.get_sha256',s)
        self.assertNotIn('get_tree().change_scene',s); self.assertNotIn('Image.save',s)

if __name__=="__main__": unittest.main(verbosity=2)
