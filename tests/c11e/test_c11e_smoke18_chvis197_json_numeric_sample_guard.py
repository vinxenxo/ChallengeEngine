from __future__ import annotations
import hashlib, importlib.util, pathlib, tempfile, unittest
RUNNER = pathlib.Path(__file__).resolve().parents[2] / "tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis197_v1.py"
NEW_RUN = "CH197_3E3B3CBA69FB4334BF0CE03C342DD756"
spec=importlib.util.spec_from_file_location("chvis196_runner",RUNNER); runner=importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
class TestCHVIS197OutputRootContract(unittest.TestCase):
 def fixture(self):
  td=tempfile.TemporaryDirectory(); root=pathlib.Path(td.name)
  rel="tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS197.gd"; p=root/rel; p.parent.mkdir(parents=True); p.write_text('const RuntimeOutputRootRel := "artifacts/tests/c11e/chvis197_runtime"\n',encoding='utf-8')
  approvals={}
  for i in range(1,19):
   output=f"artifacts/tests/c11e/chvis197_runtime/CH197_3E3B3CBA69FB4334BF0CE03C342DD756/{i:03d}_CHALLENGE_001_A"
   argv=[f"--c11e-pixel-seam-output=res://{output}"]
   cand={"output_root":"artifacts/tests/c11e/chvis197_runtime","output_relative_path":output,"run_id":NEW_RUN,"exact_argv":argv,"process_argv_candidate":["godot","--path","project","--scene","scene","--"]+argv}
   inv={"output_relative_path":output}
   appr={"binding":{"exact_argv":argv}}
   approvals[i]={"candidate":cand,"invocation":inv,"approval":appr}
  manifest={"challenge":{"output_root":"artifacts/tests/c11e/chvis197_runtime","controller_path":rel}}
  return td,root,manifest,approvals
 def test_all_18_paths_match_controller_manifest_and_argv(self):
  td,root,m,a=self.fixture()
  try: runner.verify_runtime_output_root_contract(root,m,a)
  finally: td.cleanup()
 def test_controller_constant_drift_fails_before_godot(self):
  td,root,m,a=self.fixture()
  try:
   p=root/m["challenge"]["controller_path"]; p.write_text('const RuntimeOutputRootRel := "artifacts/tests/c11e/chvis193_runtime"\n',encoding='utf-8')
   with self.assertRaisesRegex(RuntimeError,"CHVIS197_CONTROLLER_OUTPUT_ROOT_MISMATCH"): runner.verify_runtime_output_root_contract(root,m,a)
  finally: td.cleanup()
 def test_single_candidate_output_root_drift_fails(self):
  td,root,m,a=self.fixture()
  try:
   a[18]["candidate"]["output_root"]="artifacts/tests/c11e/chvis193_runtime"
   with self.assertRaisesRegex(RuntimeError,"CHVIS197_P13_OUTPUT_ROOT_OR_DESCRIPTOR_MISMATCH:18"): runner.verify_runtime_output_root_contract(root,m,a)
  finally: td.cleanup()
if __name__=="__main__": unittest.main(verbosity=2)
