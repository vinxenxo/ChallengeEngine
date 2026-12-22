import json
import unittest
from pathlib import Path

HERE=Path(__file__).resolve().parent
_candidates=[HERE.parent/'SMOKE18_FULL_LAUNCH_CONTROL_MATRIX_V1.json',
             HERE.parents[1]/'docs'/'current'/'e'/'smoke18'/'20261222_full_launch_control'/'SMOKE18_FULL_LAUNCH_MATRIX_V1.json']
MATRIX_PATH=next((p for p in _candidates if p.is_file()),_candidates[0])
M=json.loads(MATRIX_PATH.read_text(encoding='utf-8'))

class Smoke18FullLaunchControlTests(unittest.TestCase):
    def test_exact_18_rows(self): self.assertEqual(len(M['rows']),18)
    def test_unique_row_ids(self): self.assertEqual(len({r['row_id'] for r in M['rows']}),18)
    def test_family_partition_6_6_6(self):
        self.assertEqual(sum(r['family']=='challenge' for r in M['rows']),6)
        self.assertEqual(sum(r['family']=='visual_loop' for r in M['rows']),6)
        self.assertEqual(sum(r['family']=='visual_drill' for r in M['rows']),6)
    def test_silent_frame_sum_10170(self): self.assertEqual(sum(r['expected_output_frames'] for r in M['rows']),10170)
    def test_d9_paths_unique(self): self.assertEqual(len({r['silent_visual']['output_path'] for r in M['rows']}),18)
    def test_new_d9_output_paths_within_220_chars(self):
        root='C:' + chr(92) + chr(92).join(['Users','vinxe','Projects','ChallengeEngineV01_STATELESS']) + chr(92)
        self.assertTrue(all(len(root+r['silent_visual']['output_path'].replace('/',chr(92)))<=220 for r in M['rows']))
    def test_48_audio_slots(self): self.assertEqual(len(M['audio_variant_slots']),48)
    def test_challenge_d3_18(self): self.assertEqual(sum(len(r['audio_slots']) for r in M['rows'] if r['family']=='challenge'),18)
    def test_loop_ab_only(self):
        loops=[r for r in M['rows'] if r['family']=='visual_loop']
        self.assertTrue(all([s['variant'] for s in r['audio_slots']]==['A','B'] for r in loops))
    def test_l04_l05_use_operator_verified_r1v_root(self):
        by_id={r['row_id']:r for r in M['rows']}
        for row_id,family,stem in [('E6-L-04','living_particles','Q5_040414_B6BE4D_LIVING_PARTICLES'),('E6-L-05','sacred_symmetry','Q5_040414_B6BE4D_SACRED_SYMMETRY')]:
            for slot in by_id[row_id]['audio_slots']:
                letter='A' if slot['variant']=='A' else 'B'
                self.assertIn(f'/Q5_040414_B6BE4D/audio/{family}/{letter}/{stem}_{letter}_family_music.wav',slot['wav_path'])
    def test_drill_abc_only(self):
        drills=[r for r in M['rows'] if r['family']=='visual_drill']
        self.assertTrue(all([s['variant'] for s in r['audio_slots']]==['A','B','C'] for r in drills))
    def test_d3_forbidden_loop_drill(self):
        for r in M['rows']:
            if r['family']!='challenge': self.assertTrue(all(s['d3']=='FORBIDDEN_FOR_'+('LOOP' if r['family']=='visual_loop' else 'DRILL') for s in r['audio_slots']))
    def test_editorial_30_targets(self): self.assertEqual(len(M['editorial_fixture']['targets']),30)
    def test_editorial_is_test_only(self): self.assertTrue(all(x['classification']=='TEST_ONLY_SENTINEL_COPY_NOT_APPROVED_PRODUCTION_COPY' for x in M['editorial_fixture']['targets']))
    def test_family_layouts_remain_distinct(self): self.assertEqual(set(M['layout_profiles']),{'challenge','visual_loop','visual_drill'})
    def test_challenge_mapping_not_adopted(self): self.assertIn('NOT_ADOPTED',next(g for g in M['gates'] if g['id']=='G4_CHALLENGE_TIMEBASE')['status'])
    def test_no_execution_authority(self):
        self.assertFalse(M['governance']['d9_execution_authorized'])
        self.assertFalse(M['governance']['g5_execution_authorized'])
        self.assertEqual(M['governance']['release_authority'],'NONE')
    def test_d4_8_immutable(self):
        self.assertFalse(M['governance']['d4_8_modified'])
        self.assertFalse(M['governance']['d4_8_superseded'])
    def test_no_output_allowlist_for_g5(self): self.assertIsNone(M['final_allowlist']['g5_final_av_paths'])
    def test_stop_first_failure_policy(self): self.assertTrue(M['execution_policy_candidate']['stop_first_failure'])
    def test_no_same_run_retry(self): self.assertFalse(M['execution_policy_candidate']['same_run_retry'])
    def test_total_rows_matches_matrix(self): self.assertEqual(M['scope']['rows'],len(M['rows']))

if __name__=='__main__': unittest.main(verbosity=2)
