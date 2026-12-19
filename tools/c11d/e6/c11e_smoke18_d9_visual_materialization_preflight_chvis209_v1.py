#!/usr/bin/env python3
"""CHVIS209 read-only D9 silent visual materialization preflight.

This preflight audits source identities, all Loop source PNGs, G4 frame ledgers,
Drill native video-only inputs, Challenge capture plan, exact tool pins and an
absent output root. It never imports Qt, launches processes, decodes media,
creates media, or writes project files.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path

PLAN_REL=Path("definitions/c11d/test_only/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.json")
PLAN_SHA="5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5"
PLAN_SELF="df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2"
MATRIX_REL=Path("docs/current/e/smoke18/20261219/C11E_SMOKE18_D9_SILENT_VISUAL_SOURCE_MATERIALIZATION_MATRIX_CHVIS208_V1.json")
D9_REL=Path("artifacts/tests/c11e/e6_d9_capture_orchestration_prepare_only/E6CAPPLAN_20261118T082416Z_68342FCD/E6_D9_CAPTURE_ORCHESTRATION_PREPARE_ONLY_MANIFEST_V1.json")
D9_RECEIPT_REL=Path("artifacts/tests/c11e/e6_d9_capture_orchestration_prepare_only/E6CAPPLAN_20261118T082416Z_68342FCD/E6_D9_CAPTURE_ORCHESTRATION_PREPARE_ONLY_RECEIPT_V1.json")
G4_REL=Path("artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json")
FFMPEG_REL=Path("C:/Users/vinxe/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0-full_build/bin/ffmpeg.exe")
FFPROBE_REL=Path("C:/Users/vinxe/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0-full_build/bin/ffprobe.exe")

def sha_file(path:Path)->str:
 h=hashlib.sha256()
 with path.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
 return h.hexdigest()

def read_json(path:Path):
 return json.loads(path.read_text(encoding='utf-8-sig'))

def safe_path(root:Path, raw:str)->Path:
 p=Path(raw)
 if p.is_absolute() or '..' in p.parts: raise ValueError('UNSAFE_PROJECT_RELATIVE_PATH:'+raw)
 out=(root/p).resolve()
 if not out.is_relative_to(root.resolve()): raise ValueError('PATH_ESCAPES_PROJECT:'+raw)
 return out

def emit(k,v): print(f'{k}={v}')

def main(argv=None):
 ap=argparse.ArgumentParser();ap.add_argument('--project-root',required=True);args=ap.parse_args(argv)
 root=Path(args.project_root).resolve(); blockers=[]
 if not root.is_dir(): emit('CHVIS209_PREFLIGHT','BLOCKED_PROJECT_ROOT_MISSING');emit('PROJECT_WRITES',0);return 2
 try:
  plan_path=root/PLAN_REL; raw=plan_path.read_bytes(); plan=json.loads(raw.decode('utf-8-sig'))
  matrix_path=root/MATRIX_REL; matrix=read_json(matrix_path)
  d9=read_json(root/D9_REL); d9r=read_json(root/D9_RECEIPT_REL); g4=read_json(root/G4_REL)
  p14=read_json(safe_path(root,plan['authority_pins']['p14_g4_approval_receipt']['path']))
  g5_candidate=read_json(safe_path(root,plan['authority_pins']['chvis208_g5_candidate_v3']['path']))
 except Exception as exc:
  emit('CHVIS209_PREFLIGHT','BLOCKED_REQUIRED_INPUT:'+str(exc));emit('PROJECT_WRITES',0);return 2
 if sha_file(plan_path)!=PLAN_SHA: blockers.append('PLAN_FILE_SHA_MISMATCH')
 body={k:v for k,v in plan.items() if k!='record_sha256'}
 canonical=json.dumps(_canonical(body),ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')
 if hashlib.sha256(canonical).hexdigest()!=PLAN_SELF or plan.get('record_sha256')!=PLAN_SELF: blockers.append('PLAN_SELF_HASH_MISMATCH')
 if matrix.get('schema')!='C11E-SMOKE18-D9-SILENT-VISUAL-SOURCE-MATERIALIZATION-MATRIX-V1' or sha_file(matrix_path)!=plan['authority_pins']['chvis208_visual_matrix']['sha256']: blockers.append('CHVIS208_MATRIX_PIN_MISMATCH')
 if len(plan.get('rows',[]))!=18 or len(matrix.get('rows',[]))!=18: blockers.append('ROW_CARDINALITY_MISMATCH')
 # Rehash the full authority chain (including protected sources), but never invoke binaries.
 pin_ok=0
 for key,item in plan.get('authority_pins',{}).items():
  try:
   raw=item['path']; candidate=Path(raw)
   pp=candidate.resolve() if candidate.is_absolute() else safe_path(root,raw)
   valid=pp.is_file() and (item.get('bytes') is None or pp.stat().st_size==item['bytes']) and sha_file(pp)==item['sha256']
   if valid: pin_ok+=1
   else: blockers.append('AUTHORITY_PIN_MISMATCH:'+key)
  except Exception: blockers.append('AUTHORITY_PIN_UNAVAILABLE:'+key)
 emit('CHVIS209_AUTHORITY_PINS',f'PASS_{pin_ok}/{len(plan.get("authority_pins",{}))}' if pin_ok==len(plan.get('authority_pins',{})) else f'BLOCKED_{pin_ok}/{len(plan.get("authority_pins",{}))}')
 if p14.get('governance',{}).get('e6_accepted')!='0/18_PENDING_HUMAN_VISUAL_REVIEW' or p14.get('operator_approval',{}).get('one_shot_g4_approval_received') is not True: blockers.append('P14_G4_SCOPE_OR_HUMAN_REVIEW_STATE_MISMATCH')
 if g4.get('video_encode_invoked') is not False: blockers.append('G4_VIDEO_ENCODE_STATE_CHANGED')
 if g5_candidate.get('execution_boundary',{}).get('g5_execution_authorized') is not False or g5_candidate.get('approval',{}).get('status')!='NOT_REQUESTED_NOT_GRANTED': blockers.append('CHVIS208_G5_AUTHORITY_FENCE_CHANGED')
 # Recheck D9 plan and CH004's no-waiver fresh-capture disposition.
 d9_pin=plan['authority_pins']['d9_challenge_capture_plan']
 if sha_file(root/Path(d9_pin['path']))!=d9_pin['sha256'] or d9.get('status')!='PASS_D9_MULTISELECTOR_CAPTURE_GROUP_PLAN_READY_EXECUTION_HELD': blockers.append('D9_CAPTURE_PLAN_PIN_OR_STATUS_MISMATCH')
 receipt_pin=plan['authority_pins']['d9_challenge_capture_receipt']
 if sha_file(root/Path(receipt_pin['path']))!=receipt_pin['sha256'] or d9r.get('historical_ch004_reuse')!='DISALLOWED_PENDING_ADJUDICATION': blockers.append('D9_RECEIPT_PIN_OR_CH004_HOLD_MISMATCH')
 groups={g.get('challenge_id'):g for g in d9.get('capture_groups',[])}
 challenge_rows=[r for r in plan['rows'] if r['family']=='challenge']
 challenge_ok=0
 for row in challenge_rows:
  g=groups.get(row['selector'])
  if not g: continue
  source=g.get('visual_source',{})
  expected=r_source=row['challenge_capture_plan']
  fresh=('FRESH_SOURCE_CAPTURE_REQUIRED' in g.get('reuse_disposition',''))
  if (g.get('scenario_id')==expected.get('scenario_id') and source.get('capture_authorized') is False
      and source.get('path_status')=='PROPOSED_NOT_CREATED' and fresh
      and expected.get('reuse_disposition')==g.get('reuse_disposition')
      and g.get('review_timebase_proposal',{}).get('fps')==30
      and g.get('source_timebase',{}).get('fps')==60): challenge_ok+=1
 if challenge_ok!=6: blockers.append('CHALLENGE_FRESH_CAPTURE_GROUPS_NOT_6_OF_6')
 emit('CHVIS209_CHALLENGE_CAPTURE_PLAN',f'PASS_{challenge_ok}/6_FRESH; CH004_FRESH_NO_WAIVER' if challenge_ok==6 else f'BLOCKED_{challenge_ok}/6')
 # Revalidate every Loop source PNG using the per-frame G4 source-file digest and every composed-frame ledger line.
 loop_rows=[r for r in plan['rows'] if r['family']=='visual_loop']; loop_png_ok=0;loop_ledger_ok=0;loop_total=0
 for row in loop_rows:
  rid=row['row_id']; mid=next((x for x in matrix['rows'] if x.get('row_id')==rid),None)
  if mid is None: continue
  ev=mid['g4_evidence']; ledger_path=safe_path(root,ev['frame_hashes_path'])
  if not ledger_path.is_file() or sha_file(ledger_path)!=ev['frame_hashes_sha256']: continue
  lines=ledger_path.read_text(encoding='utf-8').splitlines()
  source_ok=0;ledger_valid=(len(lines)==row['expected_output_frame_count'])
  for idx,line in enumerate(lines):
   try: item=json.loads(line)
   except Exception: ledger_valid=False;continue
   if (item.get('schema')!='C11E-SMOKE18-G4-FRAME-HASH-V1' or item.get('scenario_id')!=rid
       or item.get('frame_index_zero_based')!=idx or not re.fullmatch(r'[0-9a-f]{64}',str(item.get('composed_rgba8888_sha256','')))):
    ledger_valid=False
   ref=item.get('source_reference'); digest=item.get('source_file_sha256_or_manifest_entry_sha256')
   try:
    source=safe_path(root,ref)
    if source.is_file() and sha_file(source)==digest: source_ok+=1
   except Exception: pass
  loop_total+=len(lines)
  if ledger_valid: loop_ledger_ok+=len(lines)
  loop_png_ok+=source_ok
 expected_loop=sum(r['expected_output_frame_count'] for r in loop_rows)
 emit('CHVIS209_LOOP_G4_FRAME_LEDGER',f'PASS_{loop_ledger_ok}/{expected_loop}' if loop_ledger_ok==expected_loop else f'BLOCKED_{loop_ledger_ok}/{expected_loop}')
 emit('CHVIS209_LOOP_SOURCE_PNGS',f'PASS_{loop_png_ok}/{expected_loop}' if loop_png_ok==expected_loop else f'BLOCKED_{loop_png_ok}/{expected_loop}')
 if loop_ledger_ok!=expected_loop: blockers.append('LOOP_G4_COMPOSED_FRAME_LEDGER_INTEGRITY_INCOMPLETE')
 if loop_png_ok!=expected_loop: blockers.append('LOOP_SOURCE_PNG_HASHES_NOT_ALL_REVALIDATED')
 # Revalidate all six Drill native MP4 identities and all 4,380 composed-frame ledger rows.
 drill_rows=[r for r in plan['rows'] if r['family']=='visual_drill']; drill_source_ok=0;drill_ledger_ok=0;drill_expected=0
 for row in drill_rows:
  mid=next((x for x in matrix['rows'] if x.get('row_id')==row['row_id']),None)
  if mid is None: continue
  src=mid['native_source_mp4']; sp=safe_path(root,src['path'])
  if sp.is_file() and sp.stat().st_size==src['bytes'] and sha_file(sp)==src['sha256'] and src.get('decoder_policy')=='VIDEO_ONLY; NO AUDIO STREAM MAPPED': drill_source_ok+=1
  ev=mid['g4_evidence']; lp=safe_path(root,ev['frame_hashes_path']); count=ev['expected_frame_count'];drill_expected+=count
  valid=lp.is_file() and sha_file(lp)==ev['frame_hashes_sha256']
  if valid:
   lines=lp.read_text(encoding='utf-8').splitlines();valid=(len(lines)==count)
   for idx,line in enumerate(lines):
    try: item=json.loads(line)
    except Exception: valid=False;continue
    if item.get('scenario_id')!=row['row_id'] or item.get('frame_index_zero_based')!=idx or not re.fullmatch(r'[0-9a-f]{64}',str(item.get('composed_rgba8888_sha256',''))):valid=False
  if valid and ev.get('video_file_written') is False: drill_ledger_ok+=count
 emit('CHVIS209_DRILL_NATIVE_MP4',f'PASS_{drill_source_ok}/6_VIDEO_ONLY_PINNED' if drill_source_ok==6 else f'BLOCKED_{drill_source_ok}/6')
 emit('CHVIS209_DRILL_G4_FRAME_LEDGER',f'PASS_{drill_ledger_ok}/{drill_expected}' if drill_ledger_ok==drill_expected else f'BLOCKED_{drill_ledger_ok}/{drill_expected}')
 if drill_source_ok!=6: blockers.append('DRILL_NATIVE_SOURCE_MP4_IDENTITY_INCOMPLETE')
 if drill_ledger_ok!=drill_expected: blockers.append('DRILL_G4_COMPOSED_FRAME_LEDGER_INTEGRITY_INCOMPLETE')
 # Exact tool file pins. Hash files only; never execute binaries.
 tool_results=[]
 for name,key in [('FFMPEG','ffmpeg_binary'),('FFPROBE','ffprobe_binary')]:
  item=plan['authority_pins'][key]; tool=Path(item['path'])
  ok=tool.is_file() and tool.stat().st_size==item['bytes'] and sha_file(tool)==item['sha256']
  tool_results.append(ok);emit('CHVIS209_'+name+'_PIN','PASS_PATH_BYTES_SHA_NO_CLI' if ok else 'BLOCKED_PATH_BYTES_SHA')
 if not all(tool_results): blockers.append('FFMPEG_OR_FFPROBE_BINARY_PIN_DRIFT')
 # All 18 output destinations and root must remain absent. Never create them here.
 outroot=root/plan['output_root']
 outputs=[safe_path(root,r['planned_output_path']) for r in plan['rows']]
 absent=sum(1 for p in outputs if not p.exists())
 outputs_unique=len({str(p).casefold() for p in outputs})==18
 root_absent=not outroot.exists()
 emit('CHVIS209_OUTPUT_TARGETS',f'PASS_18/18_ABSENT' if absent==18 and outputs_unique and root_absent else f'BLOCKED_{absent}/18_ABSENT')
 if absent!=18 or not outputs_unique or not root_absent: blockers.append('OUTPUT_ROOT_OR_TARGET_COLLISION')
 # Governance: the operator must separately authorize this new D9 visual operation.
 if plan['runtime_and_governance'].get('execution_authorized') is not False or plan['runtime_and_governance'].get('g5_execution_authorized') is not False: blockers.append('RUNTIME_OR_G5_AUTHORITY_NOT_HELD')
 if d9.get('runtime_boundary',{}).get('processes_started') is not False or d9.get('runtime_boundary',{}).get('media_created') is not False: blockers.append('D9_PREDECESSOR_RUNTIME_BOUNDARY_CHANGED')
 emit('CHVIS209_REVIEW_STATE','PENDING_0/18; 306 PNG PACKAGE PRESERVED; DO_NOT_REGENERATE')
 emit('CHVIS209_GOVERNANCE','D9_ONE_SHOT_AUTH_REQUIRED; D4_8_PROTECTED; D3/AUDIO/MUX/G5_NOT_AUTHORIZED')
 emit('G5_EXECUTION','NOT_AUTHORIZED_NOT_RUN')
 emit('PROJECT_WRITES',0)
 emit('RUNTIME_INVOCATIONS','D9=0; GODOT=0; FFMPEG=0; FFPROBE=0; VIDEO_ENCODE=0; D3=0; AUDIO=0; MUX=0; DISPATCH=0')
 if blockers:
  emit('CHVIS209_PREFLIGHT','BLOCKED_MATERIALIZATION_AUTHORIZATION_NOT_READY')
  emit('BLOCKER_COUNT',len(blockers))
  for i,b in enumerate(blockers,1):emit(f'BLOCKER_{i:02d}',b)
  return 2
 emit('CHVIS209_PREFLIGHT','PASS_ALL_18_SOURCES_PINNED; D9_MATERIALIZATION_STILL_HELD')
 return 0

def _canonical(value):
 if isinstance(value,dict): return {str(k):_canonical(value[k]) for k in sorted(value,key=lambda x:str(x))}
 if isinstance(value,(list,tuple)): return [_canonical(x) for x in value]
 return value

if __name__=='__main__': raise SystemExit(main())
