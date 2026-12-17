import pathlib, unittest
class TestCHVIS194SourceFix(unittest.TestCase):
 def test_controller_globalizes_project_root_before_token(self):
  p=pathlib.Path(__file__).resolve().parents[2]/"tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS194.gd"
  s=p.read_text(encoding="utf-8")
  self.assertIn('replace("\\\\", "/")',s)
  self.assertIn('RUNTIME_AUTHORIZATION_TEXT_MISMATCH',s)
 def test_candidate_schema_is_successor(self):
  p=pathlib.Path(__file__).resolve().parents[2]/"artifacts/tests/c11e/chvis194_p13/CH194_81E289B7E148B599720A766DADC9B875/P13_CANDIDATE_001.json"
  import json
  c=json.loads(p.read_text(encoding="utf-8"))
  self.assertEqual(c['schema'],'C11E-CHVIS194-P13-BINDING-CANDIDATE-V1')
if __name__=="__main__": unittest.main(verbosity=2)
