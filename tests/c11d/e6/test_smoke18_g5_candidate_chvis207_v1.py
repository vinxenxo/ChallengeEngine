import json, re, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
BINDING=ROOT/'docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json'
MANIFEST=ROOT/'docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V2.json'
AUDIT_PS=ROOT/'tools/c11d/e6/c11e_smoke18_asset_toolchain_audit_chvis207_v1.ps1'
PREFLIGHT=ROOT/'tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis207_v1.py'
class TestCHVIS207(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.b=json.loads(BINDING.read_text(encoding='utf-8-sig'))
  cls.m=json.loads(MANIFEST.read_text(encoding='utf-8-sig'))
  cls.ps=AUDIT_PS.read_text(encoding='utf-8-sig')
  cls.py=PREFLIGHT.read_text(encoding='utf-8-sig')
 def test_binding_register_has_six_loop_rows(self): self.assertEqual(len(self.b['rows']),6)
 def test_binding_register_has_twelve_exact_assets(self): self.assertEqual(sum(len(x['assets']) for x in self.b['rows']),12)
 def test_all_loop_hashes_are_sha256(self):
  for r in self.b['rows']:
   for a in r['assets']: self.assertRegex(a['sha256'],r'^[0-9a-f]{64}$')
 def test_paths_are_project_relative_and_contained(self):
  for r in self.b['rows']:
   for a in r['assets']:
    self.assertFalse(a['path'].startswith('/')); self.assertNotIn('..',Path(a['path']).parts); self.assertNotIn(':',a['path'])
 def test_a_b_identity_matches_each_loop_row(self):
  for r in self.b['rows']:
   a,b={x['variant']:x for x in r['assets']}.values()
   self.assertEqual((a['bytes'],a['sha256']),(b['bytes'],b['sha256']))
 def test_v5_source_pin_exact(self): self.assertEqual(self.b['authority']['source_matrix_sha256'],'aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f')
 def test_candidate_v2_contains_historical_paths_but_marks_live_rehash_pending(self):
  self.assertEqual(len(self.m['loop_audio_preservation']['rows']),6)
  for r in self.m['loop_audio_preservation']['rows']:
   self.assertEqual(r['source_path_binding'],'HISTORICAL_PATHS_BOUND_LIVE_REHASH_PENDING')
   self.assertTrue(r['A']['path'] and r['B']['path'])
 def test_challenge_visual_inputs_remain_null(self):
  for r in self.m['challenge_music']['requests']:
   self.assertIsNone(r['visual_input']['path']); self.assertIsNone(r['visual_input']['sha256'])
 def test_ch004_anchor_is_conditional_not_auto_bound(self):
  a=self.m['challenge_music']['historical_visual_candidate_inventory']['CHALLENGE_004_conditional_silent_anchor']
  self.assertEqual(a['sha256'],'841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f')
  self.assertTrue(a['status'].startswith('CONDITIONAL_HISTORICAL_ANCHOR_ONLY'))
 def test_ffprobe_candidate_path_bound_but_hash_version_still_null(self):
  f=self.m['toolchain']['ffprobe']; self.assertTrue(f['path'].lower().endswith('ffprobe.exe')); self.assertIsNone(f['sha256']); self.assertIsNone(f['version'])
 def test_audit_has_no_process_launch_or_file_write_calls(self):
  bad=['Start-Process','Invoke-Expression','Remove-Item','Copy-Item','Move-Item','Set-Content','Out-File','[System.IO.File]::Write','New-Item','ffprobe.exe -version','ffmpeg.exe -']
  for token in bad: self.assertNotIn(token,self.ps)
 def test_preflight_has_no_process_or_write_apis(self):
  for token in ['subprocess','os.system','Popen(','write_bytes(','write_text(','mkdir(','unlink(']: self.assertNotIn(token,self.py)
 def test_all_runtime_authority_remains_false(self): self.assertFalse(self.m['execution_boundary']['g5_execution_authorized']); self.assertEqual(self.m['approval']['status'],'NOT_REQUESTED_NOT_GRANTED')
if __name__=='__main__': unittest.main(verbosity=2)
