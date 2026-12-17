import json, hashlib, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[2]
RUN=pathlib.Path(r"artifacts/tests/c11e/chvis194_p13/CH194_81E289B7E148B599720A766DADC9B875")
class TestCHVIS194AuthorizationTokenCanonicalization(unittest.TestCase):
    def test_all_18_signed_tokens_match_controller_globalized_root(self):
        plan=json.loads((ROOT/RUN/"PLAN_V1.json").read_text(encoding="utf-8"))
        plan_sha=hashlib.sha256((ROOT/RUN/"PLAN_V1.json").read_bytes()).hexdigest()
        for ordinal in range(1,19):
            c=json.loads((ROOT/RUN/f"P13_CANDIDATE_{ordinal:03d}.json").read_text(encoding="utf-8"))
            dpath=ROOT/RUN/f"INVOCATION_{ordinal:03d}.json"
            dsha=hashlib.sha256(dpath.read_bytes()).hexdigest()
            root_token=c["project_root"].replace("\\","/").rstrip("/").lower()
            expected=(f"AUTHORIZE_CHVIS190_18_SEQUENTIAL_TEST_ONLY|{plan_sha}|{plan['plan_binding_sha256']}|{dsha}|{c['godot_executable_sha256']}|{root_token}|ORD={ordinal}|AUDIO=0|MEDIA=0|RELEASE=NONE")
            self.assertEqual(c["authorization_text"],expected,f"ordinal={ordinal}")
            token_root=c["authorization_text"].split("|")[5]
            self.assertNotIn("\\",token_root)
            self.assertEqual(c["process_argv_candidate"][1],"--path")
            self.assertEqual(c["process_argv_candidate"][2],c["project_root"])
    def test_new_run_is_not_chvis193(self):
        self.assertTrue(str(RUN).find("chvis194_p13")>=0)
        self.assertNotEqual(json.loads((ROOT/RUN/"PLAN_V1.json").read_text())['run_id'],"CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5")
if __name__=="__main__": unittest.main(verbosity=2)
