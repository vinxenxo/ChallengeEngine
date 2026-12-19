import json, hashlib, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DOC=ROOT/'docs/current/e/smoke18/20261219'
V3=DOC/'C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261219_V3.json'
VIS=DOC/'C11E_SMOKE18_D9_SILENT_VISUAL_SOURCE_MATERIALIZATION_MATRIX_CHVIS208_V1.json'
PIN=DOC/'C11E_SMOKE18_FFPROBE_BINARY_PIN_CHVIS208_V1.json'
PREF=ROOT/'tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis208_v1.py'
class TestCHVIS208(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.m=json.loads(V3.read_text(encoding='utf-8-sig'));cls.v=json.loads(VIS.read_text(encoding='utf-8-sig'));cls.p=json.loads(PIN.read_text(encoding='utf-8-sig'));cls.py=PREF.read_text(encoding='utf-8-sig')
 def test_v3_predecessor_v2_exact(self): self.assertEqual(self.m['predecessor_manifest']['sha256'],'a0199b81af31102d61d191058d16b0deb4229f459af8e8489435ad32b7bc4fee')
 def test_visual_matrix_has_18_rows_split_6_6_6(self):
  self.assertEqual(len(self.v['rows']),18)
  self.assertEqual([sum(x['family']==f for x in self.v['rows']) for f in ['challenge','visual_loop','visual_drill']],[6,6,6])
 def test_exact_306_review_png_inventory_preserved(self):
  self.assertEqual(self.v['review_png_inventory_count'],306)
  xs=self.v['review_png_inventory'];self.assertEqual(len(xs),306);self.assertEqual(len({x['path'] for x in xs}),306)
  self.assertTrue(all(x['sha256'] and x['bytes']>0 for x in xs))
 def test_all_visual_rows_share_one_video_across_abc(self): self.assertTrue(all(x['one_video_shared_by_abc'] for x in self.v['rows']))
 def test_all_video_specs_silent_h264_720x1280_30fps(self):
  for x in self.v['rows']:
   spec=x['expected_silent_review_video'] if x['family']=='challenge' else self.v['common_silent_video_contract']
   self.assertEqual((spec['codec'],spec['profile'],spec['width'],spec['height'],spec['fps'],spec['audio_streams']),('h264','High',720,1280,'30/1',0))
 def test_challenge_004_anchor_conditional_not_accepted(self):
  x=next(x for x in self.v['rows'] if x['selector']=='CHALLENGE_004')
  self.assertEqual(x['candidate_silent_visual_input']['sha256'],'841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f')
  self.assertIn('CONDITIONAL',x['candidate_silent_visual_input']['status'])
 def test_five_other_challenge_inputs_remain_null(self):
  xs=[x for x in self.v['rows'] if x['family']=='challenge' and x['selector']!='CHALLENGE_004']
  self.assertEqual(len(xs),5)
  self.assertTrue(all(x['candidate_silent_visual_input']['path'] is None and x['candidate_silent_visual_input']['sha256'] is None for x in xs))
 def test_loop_uses_lseq_direct_and_has_full_hash_ledger(self):
  xs=[x for x in self.v['rows'] if x['family']=='visual_loop']
  self.assertEqual(len(xs),6)
  for x in xs:
   self.assertEqual(x['source_frame_manifest']['branch'],'LSEQ_DIRECT_CAPTURE')
   self.assertEqual(x['g4_evidence']['frame_hashes_lines'],x['g4_evidence']['expected_frame_count'])
   self.assertEqual(x['candidate_silent_visual_input']['path'],None)
 def test_drill_video_file_not_written_and_hash_ledger_complete(self):
  xs=[x for x in self.v['rows'] if x['family']=='visual_drill']
  self.assertEqual(len(xs),6)
  for x in xs:
   self.assertFalse(x['g4_evidence']['video_file_written'])
   self.assertEqual(x['g4_evidence']['frame_hashes_lines'],x['g4_evidence']['expected_frame_count'])
   self.assertTrue(x['native_source_mp4']['sha256'])
 def test_output_paths_unique_and_relative(self):
  p=[x.get('planned_silent_visual_output') for x in self.v['rows'] if x.get('planned_silent_visual_output')]
  self.assertEqual(len(p),12);self.assertEqual(len(p),len(set(p)))
  for s in p:self.assertNotIn('..',Path(s).parts);self.assertFalse(s.startswith('/'));self.assertNotIn(':',s)
 def test_ffprobe_binary_identity_exact_and_no_cli(self):
  b=self.p['binary'];self.assertEqual(b['bytes'],222044160);self.assertEqual(b['sha256'],'51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b')
  self.assertFalse(b['live_cli_banner_obtained']);self.assertFalse(b['ffprobe_invoked_for_this_pin'])
 def test_ffprobe_version_corroboration_labeled(self): self.assertIn('HISTORICAL_E4A7',self.p['binary']['version_attestation_method'])
 def test_p14_is_g4_runtime_approval_not_human_review_acceptance(self):
  self.assertIn('P14 records G4 runtime approval, but E6 remains 0/18_PENDING_HUMAN_VISUAL_REVIEW',self.v['materialization_policy']['review_policy'])
  self.assertEqual(self.v['rows'][0]['g4_evidence']['visual_review_clearance'],'PENDING_OPERATOR_VISUAL_REVIEW')
 def test_no_runtime_authority(self):
  for k,v in self.v['runtime_boundary'].items():
   if isinstance(v,bool):self.assertFalse(v)
  self.assertEqual(self.m['approval']['status'],'NOT_REQUESTED_NOT_GRANTED')
  self.assertFalse(self.m['execution_boundary']['g5_execution_authorized'])
 def test_challenge_004_requests_all_share_same_conditional_input(self):
  xs=[x for x in self.m['challenge_music']['requests'] if x['selector']=='CHALLENGE_004']
  self.assertEqual(len(xs),3)
  self.assertEqual(len({x['visual_input']['sha256'] for x in xs}),1)
  self.assertTrue(all(x['visual_input']['binding_status']=='CONDITIONAL_HISTORICAL_REUSE_ONLY_NOT_E6_ACCEPTED' for x in xs))
 def test_other_challenge_requests_unbound(self):
  xs=[x for x in self.m['challenge_music']['requests'] if x['selector']!='CHALLENGE_004']
  self.assertEqual(len(xs),15)
  self.assertTrue(all(x['visual_input']['path'] is None and x['visual_input']['sha256'] is None for x in xs))
 def test_preflight_checks_v3_and_dependency_sha_pins(self):
  for token in ['V3_CANDIDATE_SHA_MISMATCH','VISUAL_MATRIX_SHA_LINK_MISMATCH','FFPROBE_PIN_RECORD_SHA_LINK_MISMATCH','V2_PREDECESSOR_SHA_MISMATCH','HISTORICAL_D_MUSIC_DECISION_SHA_MISMATCH','CHVIS207_LOOP_BINDING_REGISTER_SHA_MISMATCH','C11C_FREEZE_PIN_MISMATCH','D4_8_POLICY_PIN_MISMATCH','D_ONLY_COMPOSITOR_PIN_MISMATCH','D9_10_CONSUMER_CONTRACT_PIN_MISMATCH']:
   self.assertIn(token,self.py)
 def test_preflight_has_no_process_or_write_api(self):
  for token in ['subprocess','os.system','Popen(','write_bytes(','write_text(','mkdir(','unlink(','Start-Process','ffprobe.exe -version','ffmpeg.exe -']:
   self.assertNotIn(token,self.py)
 def test_v3_keeps_challenge_music_decision_fixture(self):
  self.assertTrue(all(r['tempo_bpm']==104 and r['variation_index']==0 for r in self.m['challenge_music']['requests']))
  self.assertEqual(self.m['challenge_music']['request_count'],18)
 def test_v3_paths_use_new_output_root(self):
  self.assertIn('CHVIS208_HISTORICAL_D_FIXTURE_20261219_V3',self.m['output_allowlist']['root'])
if __name__=='__main__': unittest.main(verbosity=2)
