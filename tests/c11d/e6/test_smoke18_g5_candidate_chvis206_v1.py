import json, pathlib, ast, unittest
ROOT=pathlib.Path(__file__).resolve().parents[3]
DECISION=ROOT/'docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_PARAMETER_DECISION_RECORD_HISTORICAL_D_20261218_V1.json'
MANIFEST=ROOT/'docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V1.json'
PREFLIGHT=ROOT/'tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis206_v1.py'
class TestCHVIS206HistoricalDDecision(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.d=json.loads(DECISION.read_text(encoding='utf-8'))
  cls.m=json.loads(MANIFEST.read_text(encoding='utf-8'))
 def test_global_tempo_is_104_test_only(self):
  x=self.d['decisions']['tempo']; self.assertEqual(x['tempo_bpm'],104); self.assertIn('TEST_ONLY',x['classification'])
 def test_variation_index_is_zero(self): self.assertEqual(self.d['decisions']['variation_index']['operator_decision'],0)
 def test_duration_policy_is_canonical_phase_sum_not_cli_default(self):
  self.assertEqual(self.d['decisions']['duration']['decision'],'MATCH_VERIFIED_CANONICAL_PHASE_SUM')
  self.assertEqual([x['canonical_phase_sum_seconds'] for x in self.d['selector_bindings']],[9,10,15,7,9,10])
 def test_exactly_18_challenge_requests(self): self.assertEqual(len(self.m['challenge_music']['requests']),18)
 def test_each_selector_has_a_b_c(self):
  for s in self.m['challenge_music']['selectors']:
   variants={x['variant'] for x in self.m['challenge_music']['requests'] if x['selector']==s['selector']}
   self.assertEqual(variants,{'A','B_REPEAT','C_CHANGED_MUSIC_SEED'})
 def test_ab_same_seed_c_changed_seed_and_params_same(self):
  for s in self.m['challenge_music']['selectors']:
   rows={x['variant']:x for x in self.m['challenge_music']['requests'] if x['selector']==s['selector']}
   self.assertEqual(rows['A']['music_seed'],840001); self.assertEqual(rows['B_REPEAT']['music_seed'],840001); self.assertEqual(rows['C_CHANGED_MUSIC_SEED']['music_seed'],840002)
   for k in ('gameplay_seed','tempo_bpm','duration_seconds','duration_policy','variation_index','profile_id','canonical_definition_sha256','expected_visual_timebase'):
    self.assertEqual(rows['A'][k],rows['B_REPEAT'][k]); self.assertEqual(rows['A'][k],rows['C_CHANGED_MUSIC_SEED'][k])
 def test_e1_defaults_remain_null(self):
  self.assertEqual(self.d['unchanged_fields']['E1_tempo_bpm'],'MUST_REMAIN_NULL')
  self.assertEqual(self.d['unchanged_fields']['E1_duration_seconds'],'MUST_REMAIN_NULL')
 def test_loop_and_drill_keep_family_music(self):
  self.assertTrue(all(x['generator_family']=='C11C_FAMILY_MUSIC_V4' for x in self.m['loop_audio_preservation']['rows']))
  self.assertEqual(len(self.m['drill_audio_preservation']['rows']),18)
 def test_history_evidence_is_pinned(self):
  self.assertGreaterEqual(len(self.d['historical_sources']),10)
  self.assertTrue(all(len(x['sha256'])==64 for x in self.d['historical_sources']))
 def test_output_allowlist_is_fully_enumerated_for_challenge(self):
  self.assertEqual(len(self.m['output_allowlist']['challenge_outputs']),162)
  self.assertTrue(all(x.startswith(self.m['output_allowlist']['root']) for x in self.m['output_allowlist']['challenge_outputs']))
 def test_no_runtime_authority(self):
  for key in ('d3_invoked','audio_generated','ffprobe_invoked','ffmpeg_invoked','mux_invoked','g5_execution_authorized'):
   self.assertIs(self.d['execution_boundary'][key],False)
  self.assertEqual(self.m['approval']['status'],'NOT_REQUESTED_NOT_GRANTED')
 def test_preflight_has_no_process_or_write_api(self):
  src=PREFLIGHT.read_text(encoding='utf-8'); tree=ast.parse(src)
  imported=[]
  for n in ast.walk(tree):
   if isinstance(n,ast.Import): imported += [x.name for x in n.names]
   elif isinstance(n,ast.ImportFrom): imported.append(n.module or '')
  self.assertNotIn('subprocess',imported); self.assertNotIn('shutil',imported)
  self.assertNotIn('os',imported)
  for forbidden in ('write_text(','write_bytes(','unlink(','mkdir(','replace(','rename('): self.assertNotIn(forbidden,src)
if __name__=='__main__': unittest.main(verbosity=2)
