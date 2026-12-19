#!/usr/bin/env python3
"""Static tests for CHVIS209; never accesses media or launches processes."""
from __future__ import annotations
import ast, json, re, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
PLAN=ROOT/'definitions/c11d/test_only/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.json'
PREFLIGHT=ROOT/'tools/c11d/e6/c11e_smoke18_d9_visual_materialization_preflight_chvis209_v1.py'
class TestCHVIS209(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.plan=json.loads(PLAN.read_text(encoding='utf-8'))
  cls.source=PREFLIGHT.read_text(encoding='utf-8')
  cls.tree=ast.parse(cls.source)
 def test_exact_18_top_level_rows(self): self.assertEqual(len(self.plan['rows']),18)
 def test_six_rows_per_family(self):
  self.assertEqual({k:sum(r['family']==k for r in self.plan['rows']) for k in ('challenge','visual_loop','visual_drill')},{'challenge':6,'visual_loop':6,'visual_drill':6})
 def test_total_output_frame_count_10170(self): self.assertEqual(self.plan['counting_contract']['total_output_frames'],10170)
 def test_challenge_004_must_be_fresh(self):
  r=next(x for x in self.plan['rows'] if x['selector']=='CHALLENGE_004')
  self.assertIn('FRESH_SOURCE_CAPTURE_REQUIRED',r['challenge_capture_plan']['reuse_disposition'])
  self.assertFalse(r['challenge_capture_plan']['capture_authorized'])
 def test_all_challenge_captures_are_held(self):
  rows=[r for r in self.plan['rows'] if r['family']=='challenge']
  self.assertTrue(all(r['challenge_capture_plan']['path_status']=='PROPOSED_NOT_CREATED' for r in rows))
  self.assertTrue(all(r['challenge_capture_plan']['capture_authorized'] is False for r in rows))
 def test_every_abc_triplet_shares_one_video(self): self.assertTrue(all(r['a_b_c_share_one_visual_source'] for r in self.plan['rows']))
 def test_all_output_targets_unique(self): self.assertEqual(len({r['planned_output_path'].casefold() for r in self.plan['rows']}),18)
 def test_all_outputs_have_zero_audio_contract(self): self.assertTrue(all(r['output_video']['audio_streams']==0 for r in self.plan['rows']))
 def test_loop_uses_lseq_direct_source_only(self):
  self.assertTrue(all(r['identity_gate']['historical_mp4_reuse']=='FORBIDDEN_REFERENCE_ONLY_NOT_FEED' for r in self.plan['rows'] if r['family']=='visual_loop'))
 def test_drill_video_only_source_policy(self):
  self.assertTrue(all(r['identity_gate']['native_source_decode_policy']=='VIDEO_ONLY; NO AUDIO STREAM MAPPED' for r in self.plan['rows'] if r['family']=='visual_drill'))
 def test_audio_and_g5_authority_remain_false(self):
  g=self.plan['runtime_and_governance']
  for k in ('execution_authorized','d9_capture_authorized','godot_invoked','ffmpeg_invoked','ffprobe_invoked','video_encode_invoked','d3_invoked','audio_generated','mux_invoked','dispatch_invoked','g5_execution_authorized'): self.assertIs(g[k],False,k)
 def test_d4_8_is_not_superseded(self): self.assertEqual(self.plan['runtime_and_governance']['d4_8_status'],'PROTECTED_POLICY_NOT_SUPERSEDED; D3/PCM/AUDIO/MUX REMAIN BLOCKED')
 def test_challenge_timebase_mapping_not_guessed(self):
  p=self.plan['challenge_timebase_policy'];self.assertTrue(p['do_not_infer_ffmpeg_fps_filter_or_drop_pattern']);self.assertIn('MUST_BE_EXPLICITLY_PINNED',p['status'])
 def test_review_pngs_are_preserved(self): self.assertEqual(self.plan['runtime_and_governance']['human_visual_review'],'PENDING_0/18; PRESERVE_306_EXISTING_PNGS; DO_NOT_REGENERATE_OR_REPEAT_G4')
 def test_preflight_has_no_process_launch_or_file_write_apis(self):
  self.assertNotRegex(self.source,r'\b(subprocess|Popen|os\.system|Popen|QImage|QPainter)\b')
  for node in ast.walk(self.tree):
   if isinstance(node,ast.Call):
    name=ast.unparse(node.func)
    self.assertNotIn(name,{'Path.write_text','Path.write_bytes','Path.mkdir','Path.unlink','Path.touch','open'},name)
 def test_preflight_is_read_only_and_prints_zero_writes(self): self.assertIn("emit('PROJECT_WRITES',0)",self.source)
 def test_plan_self_hash_exists(self): self.assertRegex(self.plan['record_sha256'],r'^[0-9a-f]{64}$')
 def test_exact_ffmpeg_and_ffprobe_hashes_bound(self):
  self.assertEqual(self.plan['authority_pins']['ffmpeg_binary']['sha256'],'05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740')
  self.assertEqual(self.plan['authority_pins']['ffprobe_binary']['sha256'],'51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b')
 def test_no_historical_challenge_anchor_promoted(self): self.assertIn('not consumed',self.plan['materialization_groups']['challenge'])
if __name__=='__main__': unittest.main(verbosity=2)
