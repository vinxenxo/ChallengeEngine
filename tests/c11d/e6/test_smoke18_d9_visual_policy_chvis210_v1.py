#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
POLICY=ROOT/'definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json'
GAPS=ROOT/'definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS210_V1.json'

def load(p): return json.loads(p.read_text(encoding='utf-8'))
class TestCHVIS210(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.p=load(POLICY); cls.g=load(GAPS)
 def test_policy_is_not_approved(self): self.assertEqual(self.p['status'],'DRAFT_PENDING_EXPLICIT_OPERATOR_AND_GOVERNANCE_APPROVAL_NOT_AUTHORIZED')
 def test_d4_8_v2_pin_and_immutability(self):
  a=self.p['protected_authority']['d4_8_r1v_v2']; self.assertEqual(a['sha256'],'0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'); self.assertFalse(self.p['conflict_resolution_candidate']['original_d4_8_v2_mutated'])
 def test_c11c_freeze_pin(self): self.assertEqual(self.p['protected_authority']['c11c_freeze']['sha256'],'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953')
 def test_exact_18_rows_and_family_counts(self):
  rows=self.p['bounded_visual_scope']['rows']; self.assertEqual(len(rows),18)
  self.assertEqual(sum(r['family']=='challenge' for r in rows),6); self.assertEqual(sum(r['family']=='visual_loop' for r in rows),6); self.assertEqual(sum(r['family']=='visual_drill' for r in rows),6)
 def test_exact_10170_frame_total(self): self.assertEqual(sum(r['output_frame_count'] for r in self.p['bounded_visual_scope']['rows']),10170)
 def test_challenge_mapping_is_candidate_not_authority(self):
  m=self.p['challenge_timebase_mapping_candidate']; self.assertEqual(m['candidate_status'],'HISTORICAL_PRECEDENT_SUPPORTED_NOT_YET_ADOPTED_FOR_ALL_SIX_SELECTORS'); self.assertIn('2 * output_frame_index',m['candidate_rule'])
 def test_historical_mapping_boundaries(self):
  pairs=self.p['challenge_timebase_mapping_candidate']['historical_precedent']['boundary_pairs']; self.assertEqual(pairs,[[0,0],[89,178],[90,180],[299,598],[300,600],[389,778],[390,780],[449,898]])
 def test_no_audio_or_mux_authority(self):
  forbidden=' '.join(self.p['explicitly_forbidden_operations']).lower(); self.assertIn('audio',forbidden); self.assertIn('mux',forbidden); self.assertIn('g5',forbidden)
 def test_one_silent_video_shared_by_abc(self): self.assertTrue(self.p['bounded_visual_scope']['one_silent_video_shared_by_abc'])
 def test_review_pngs_preserved(self): self.assertEqual(self.p['bounded_visual_scope']['review_assets']['existing_png_count'],306); self.assertIn('DO NOT REGENERATE',self.p['bounded_visual_scope']['review_assets']['status'])
 def test_exact_argv_and_counts_remain_unbound(self):
  x=self.p['execution_and_authorization']; self.assertFalse(x['execution_authorized']); self.assertIn('UNBOUND',x['exact_argv']); self.assertIn('UNBOUND',x['exact_process_counts'])
 def test_gaps_register_covers_policy_and_one_shot(self):
  ids={x['id'] for x in self.g['gaps']}; self.assertTrue({'GAP-01','GAP-06','GAP-07','GAP-08'}.issubset(ids))
 def test_governance_zero_runtime(self):
  g=self.p['governance']; self.assertEqual(sum(g['runtime_invocations'].values()),0); self.assertFalse(g['g5_authorized']); self.assertEqual(g['release_authority'],'NONE')
 def test_no_materializer_or_runtime_launcher_payload(self):
  # This candidate contains only policy, docs, static preflight/tests and continuity prompts.
  self.assertNotIn('runner',self.p['status'].lower())
  self.assertFalse(self.p['execution_and_authorization']['d9_one_shot_authorization_exists'])
 def test_gap_register_is_still_open(self): self.assertEqual(self.g['status'],'BLOCKED_PREPARE_ONLY_EXECUTION_ADAPTER_AND_GOVERNANCE_APPROVAL_PENDING')
 def test_policy_record_self_hash(self):
  candidate=dict(self.p); expected=candidate.pop('record_sha256'); actual=hashlib.sha256(json.dumps(candidate,ensure_ascii=False,indent=2).encode('utf-8')).hexdigest(); self.assertEqual(actual,expected)
 def test_gap_record_self_hash(self):
  candidate=dict(self.g); expected=candidate.pop('record_sha256'); actual=hashlib.sha256(json.dumps(candidate,ensure_ascii=False,indent=2).encode('utf-8')).hexdigest(); self.assertEqual(actual,expected)

if __name__=='__main__': unittest.main(verbosity=2)
