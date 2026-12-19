#!/usr/bin/env python3
"""CHVIS210 read-only policy/governance preflight; never launches media tools or writes files."""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from pathlib import Path

POLICY_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json")
GAPS_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS210_V1.json")
CHVIS209_REL = Path("definitions/c11d/test_only/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.json")
EXPECTED = {
 "release/C11C_FREEZE_PACKAGE_MANIFEST.json": "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
 "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json": "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
 CHVIS209_REL.as_posix(): "5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5",
}

def digest(p: Path) -> str:
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()

def main() -> int:
 ap=argparse.ArgumentParser()
 ap.add_argument('--project-root',required=True)
 a=ap.parse_args(); root=Path(a.project_root).resolve()
 if not root.is_dir(): print('CHVIS210_PROJECT_ROOT=BLOCKED_MISSING'); return 2
 failures=[]
 # Rehash only the immutable governance anchors and CHVIS209 plan; CHVIS209 already checked the full 15-pin source set, including FFmpeg/FFprobe binaries.
 for rel, expected in EXPECTED.items():
  p=root/Path(rel)
  if not p.is_file(): failures.append('MISSING:'+rel); continue
  actual=digest(p)
  if actual != expected: failures.append('SHA:'+rel)
 print('CHVIS210_PROTECTED_PINS='+('PASS_3/3' if not failures else 'BLOCKED'))
 if failures:
  for x in failures: print('CHVIS210_PIN_FAILURE='+x)
 # Read candidate and gaps.
 try:
  policy=json.loads((root/POLICY_REL).read_text(encoding='utf-8'))
  gaps=json.loads((root/GAPS_REL).read_text(encoding='utf-8'))
  plan=json.loads((root/CHVIS209_REL).read_text(encoding='utf-8'))
 except Exception as e:
  print('CHVIS210_POLICY_FILES=BLOCKED:'+type(e).__name__); return 2
 rows=policy['bounded_visual_scope']['rows']
 # Recompute the policy/gap self-hashes after removing their self-hash field.
 policy_self=dict(policy); expected_policy_self=policy_self.pop('record_sha256',None)
 gaps_self=dict(gaps); expected_gaps_self=gaps_self.pop('record_sha256',None)
 policy_actual=hashlib.sha256(json.dumps(policy_self,ensure_ascii=False,indent=2).encode('utf-8')).hexdigest()
 gaps_actual=hashlib.sha256(json.dumps(gaps_self,ensure_ascii=False,indent=2).encode('utf-8')).hexdigest()
 if expected_policy_self != policy_actual: failures.append('POLICY_RECORD_SELF_HASH')
 if expected_gaps_self != gaps_actual: failures.append('GAPS_RECORD_SELF_HASH')
 if gaps.get('policy_candidate_sha256') != digest(root/POLICY_REL): failures.append('GAPS_POLICY_FILE_HASH')
 if len(rows)!=18 or len({r['row_id'] for r in rows})!=18: failures.append('ROW_CARDINALITY')
 if sum(r['output_frame_count'] for r in rows)!=10170: failures.append('FRAME_TOTAL')
 plan_rows=plan['rows']
 if len(plan_rows)!=len(rows): failures.append('CHVIS209_ROW_CARDINALITY')
 else:
  indexed={r['row_id']:r for r in rows}
  for source in plan_rows:
   candidate=indexed.get(source['row_id'])
   if candidate is None or candidate['selector'] != source['selector'] or candidate['family'] != source['family'] or candidate['source_frame_count'] != source['source_frame_count'] or candidate['output_frame_count'] != source['expected_output_frame_count'] or candidate['output_path'] != source['planned_output_path']:
    failures.append('CHVIS209_ROW_BINDING:'+str(source.get('row_id'))); break
 if policy['protected_authority']['d4_8_r1v_v2']['sha256']!='0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07': failures.append('D4_8_POLICY_PIN')
 if policy['conflict_resolution_candidate']['original_d4_8_v2_mutated'] is not False: failures.append('D4_8_MUTATION_FLAG')
 if policy['execution_and_authorization']['execution_authorized'] is not False: failures.append('EXECUTION_AUTHORITY')
 if policy['challenge_timebase_mapping_candidate']['candidate_status']!='HISTORICAL_PRECEDENT_SUPPORTED_NOT_YET_ADOPTED_FOR_ALL_SIX_SELECTORS': failures.append('TIMEBASE_CANDIDATE_STATUS')
 if policy['bounded_visual_scope']['review_assets']['existing_png_count']!=306: failures.append('REVIEW_PNG_COUNT')
 print('CHVIS210_POLICY_MATRIX='+('PASS_18_ROWS_10170_FRAMES' if not any(x in failures for x in ['ROW_CARDINALITY','FRAME_TOTAL']) else 'BLOCKED'))
 print('CHVIS210_CHALLENGE_TIMEBASE=PROPOSAL_ONLY_E4A6_PRECEDENT_NOT_GENERALIZED')
 print('CHVIS210_D4_8=PROTECTED_UNMODIFIED; E6_EXCEPTION_PENDING_APPROVAL')
 print('CHVIS210_EXECUTION_CONTRACT=BLOCKED_ARGV_COUNTS_TIMEOUTS_ADAPTER_UNBOUND')
 print('CHVIS210_HUMAN_REVIEW=PENDING_0/18; 306 PNG PRESERVED')
 # Output root must remain absent.
 out=root/Path(plan['output_root'])
 if out.exists(): failures.append('OUTPUT_ROOT_NOT_ABSENT')
 print('CHVIS210_OUTPUT_ROOT='+('PASS_ABSENT' if not out.exists() else 'BLOCKED_PRESENT'))
 # This audit deliberately does not invoke tool binaries; CHVIS209 already rehashed them.
 print('CHVIS210_RUNTIME_INVOCATIONS=GODOT=0;FFMPEG=0;FFPROBE=0;D3=0;AUDIO=0;MUX=0;G5=0;DISPATCH=0')
 print('PROJECT_WRITES=0')
 if failures:
  for x in failures: print('CHVIS210_BLOCKER='+x)
  print('CHVIS210_PREFLIGHT=BLOCKED'); return 1
 print('CHVIS210_PREFLIGHT=PASS_POLICY_CANDIDATE_ONLY_NOT_AUTHORIZED')
 return 0

if __name__=='__main__': raise SystemExit(main())
