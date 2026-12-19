#!/usr/bin/env python3
"""CHVIS208 active-checkout preflight; read-only, no process launches, no writes."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
BASE_SHA='ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e'
V3_SHA='ce442f0d0963735b993e10e2443aec3c3ab158eb97771c409d80d5c8857fc9a8'
VIS_SHA='da85f364cd1322f5491bcf7d823efcf9e4e107087919f73281fc6bbef26686ab'
PIN_SHA='aab48cd313a405962b29e02650d175a66504184bbe640cf9190a02e1979611b8'
V2_SHA='a0199b81af31102d61d191058d16b0deb4229f459af8e8489435ad32b7bc4fee'
DECISION_SHA='2c9772099db5e2c9c3406d76f1addbf27e8fd4d869aee4b1aaa9680bb06984e2'
LOOP_REGISTER_SHA='2574069f0bf39b0cc197a2cee4f34010f2870fe8e213f3bed1fd8043c5afc113'
MATRIX_SHA='aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f'
G4_SHA='bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74'
E4A7_SHA='102cf07a0b8920318c3ba211a3bd4374c3e080018486363d701f81e65613aaa0'
P14_REL='artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json'
P14_SHA='2e3a073878af1eb00f11b939fd602b0b7aa0321f6b47946e0e92447084317ae0'
D9_PLAN_SHA='144470d16a222a1f01f0b7a9edec699af18d18bac614f7db938021e1acc0db2d'
D9_RECEIPT_SHA='2233fcda43861d7c2bf1d933f1270b84976d315b6f2439bb46d1d2e237653b74'
FFPROBE_SHA='51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b'
FFPROBE_BYTES=222044160
FFMPEG_SHA='05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740'
CH004_SHA='841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f'
V3_REL=Path('docs/current/e/smoke18/20261219/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261219_V3.json')
VIS_REL=Path('docs/current/e/smoke18/20261219/C11E_SMOKE18_D9_SILENT_VISUAL_SOURCE_MATERIALIZATION_MATRIX_CHVIS208_V1.json')
PIN_REL=Path('docs/current/e/smoke18/20261219/C11E_SMOKE18_FFPROBE_BINARY_PIN_CHVIS208_V1.json')
LOOP_BIND_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json')
V2_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V2.json')
DECISION_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_PARAMETER_DECISION_RECORD_HISTORICAL_D_20261218_V1.json')
G4_REL=Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json')
E4A7_REL=Path('artifacts/tests/c11e/e4a_d_composited_av_review/RUN_20261106T070808Z-62F31F9C/C11E_E4A7_D_COMPOSITED_CHALLENGE_AV_RECEIPT.json')
P14_REL=Path('artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json')
D9_PLAN_REL=Path('artifacts/tests/c11e/e6_d9_capture_orchestration_prepare_only/E6CAPPLAN_20261118T082416Z_68342FCD/E6_D9_CAPTURE_ORCHESTRATION_PREPARE_ONLY_MANIFEST_V1.json')
D9_RECEIPT_REL=Path('artifacts/tests/c11e/e6_d9_capture_orchestration_prepare_only/E6CAPPLAN_20261118T082416Z_68342FCD/E6_D9_CAPTURE_ORCHESTRATION_PREPARE_ONLY_RECEIPT_V1.json')
MATRIX_REL=Path('docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json')
CH004_REL=Path('artifacts/tests/c11e/e4a6_reserved_bands_black/RECOVERY_V1_2/CHALLENGE_004_D_BLACK_BANDS_720x1280_30FPS_SILENT.mp4')
C11C_REL=Path('release/C11C_FREEZE_PACKAGE_MANIFEST.json')
D48_REL=Path('definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json')
COMPOSITOR_REL=Path('tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py')
D910_REL=Path('definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json')

def sha(p:Path)->str:
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def load(root,rel):
 p=root/rel
 if not p.is_file(): raise FileNotFoundError(rel.as_posix())
 return json.loads(p.read_text(encoding='utf-8-sig'))
def pin(root,rel,expected,expected_bytes=None):
 p=root/rel
 return p.is_file() and (expected_bytes is None or p.stat().st_size==expected_bytes) and sha(p)==expected

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--project-root',required=True);a=ap.parse_args();root=Path(a.project_root).resolve(); blockers=[]
 def emit(k,v): print(f'{k}={v}')
 try:
  m=load(root,V3_REL); vis=load(root,VIS_REL); fpin=load(root,PIN_REL); v2=load(root,V2_REL); dec=load(root,DECISION_REL); bind=load(root,LOOP_BIND_REL); g4=load(root,G4_REL); e4=load(root,E4A7_REL); p14=load(root,P14_REL); d9=load(root,D9_PLAN_REL); d9r=load(root,D9_RECEIPT_REL); matrix=load(root,MATRIX_REL)
 except Exception as e:
  emit('CHVIS208_PREFLIGHT','BLOCKED_MISSING_INPUTS:'+str(e));emit('PROJECT_WRITES',0);return 2
 # Protected authorities / exact predecessor chain.
 checks=[('V2_CANDIDATE',root/V2_REL,V2_REL),('V5_MATRIX',root/MATRIX_REL,MATRIX_REL)]
 if sha(root/V3_REL)!=V3_SHA: blockers.append('V3_CANDIDATE_SHA_MISMATCH')
 if sha(root/VIS_REL)!=VIS_SHA or vis.get('schema')!='C11E-SMOKE18-D9-SILENT-VISUAL-SOURCE-MATERIALIZATION-MATRIX-V1' or m.get('visual_source_matrix',{}).get('sha256')!=VIS_SHA: blockers.append('VISUAL_MATRIX_SHA_LINK_MISMATCH')
 if sha(root/PIN_REL)!=PIN_SHA or m.get('ffprobe_binary_pin',{}).get('sha256')!=PIN_SHA: blockers.append('FFPROBE_PIN_RECORD_SHA_LINK_MISMATCH')
 if sha(root/V2_REL)!=V2_SHA: blockers.append('V2_PREDECESSOR_SHA_MISMATCH')
 if sha(root/DECISION_REL)!=DECISION_SHA: blockers.append('HISTORICAL_D_MUSIC_DECISION_SHA_MISMATCH')
 if sha(root/LOOP_BIND_REL)!=LOOP_REGISTER_SHA: blockers.append('CHVIS207_LOOP_BINDING_REGISTER_SHA_MISMATCH')
 if sha(root/C11C_REL)!='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953': blockers.append('C11C_FREEZE_PIN_MISMATCH')
 if sha(root/D48_REL)!='0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07': blockers.append('D4_8_POLICY_PIN_MISMATCH')
 if sha(root/COMPOSITOR_REL)!='89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae': blockers.append('D_ONLY_COMPOSITOR_PIN_MISMATCH')
 if sha(root/D910_REL)!='af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f': blockers.append('D9_10_CONSUMER_CONTRACT_PIN_MISMATCH')
 if sha(root/MATRIX_REL)!=MATRIX_SHA: blockers.append('MATRIX_V5_SHA_MISMATCH')
 if sha(root/G4_REL)!=G4_SHA or g4.get('video_encode_invoked') is not False: blockers.append('G4_RECEIPT_PIN_OR_VIDEO_ENCODE_STATE_MISMATCH')
 if sha(root/E4A7_REL)!=E4A7_SHA: blockers.append('E4A7_RECEIPT_SHA_MISMATCH')
 if sha(root/P14_REL)!=P14_SHA or p14.get('governance',{}).get('e6_accepted')!='0/18_PENDING_HUMAN_VISUAL_REVIEW' or p14.get('operator_approval',{}).get('one_shot_g4_approval_received') is not True or p14.get('allowed_visual_operations',{}).get('review_pngs')!=306: blockers.append('P14_G4_APPROVAL_OR_HUMAN_REVIEW_STATE_MISMATCH')
 emit('CHVIS208_HUMAN_VISUAL_REVIEW','PENDING_0/18; 306 PNG PACKAGE PRESERVED; DO_NOT_REGENERATE')
 # Revalidate the exact P14 review set by active path, byte count and SHA; this checks availability, not human acceptance.
 review_inventory=vis.get('review_png_inventory',[]); review_ok=0; review_paths=set()
 for item in review_inventory:
  rp=Path(item['path'])
  if not rp.is_absolute(): rp=root/rp
  if rp.is_file() and rp.stat().st_size==item['bytes'] and sha(rp)==item['sha256'] and str(rp).casefold() not in review_paths:
   review_ok+=1; review_paths.add(str(rp).casefold())
 emit('CHVIS208_REVIEW_PNG_INVENTORY',f'PASS_{review_ok}/306' if review_ok==306 and len(review_inventory)==306 else f'BLOCKED_{review_ok}/{len(review_inventory)}')
 if review_ok!=306 or len(review_inventory)!=306: blockers.append('P14_REVIEW_PNG_PATH_BYTES_SHA_INVENTORY_INCOMPLETE_OR_DUPLICATED')
 if sha(root/D9_PLAN_REL)!=D9_PLAN_SHA or sha(root/D9_RECEIPT_REL)!=D9_RECEIPT_SHA or d9r.get('historical_ch004_reuse')!='DISALLOWED_PENDING_ADJUDICATION' or d9r.get('execution',{}).get('media_created') is not False: blockers.append('D9_CAPTURE_PLAN_RECEIPT_PIN_MISMATCH_OR_CH004_HOLD_MISSING')
 if len(vis.get('rows',[]))!=18 or vis.get('counting_contract',{}).get('silent_visual_sources_required')!=18: blockers.append('VISUAL_MATRIX_ROW_COUNT_MISMATCH')
 emit('CHVIS208_VISUAL_MATRIX',f"PASS_{len(vis.get('rows',[]))}/18" if len(vis.get('rows',[]))==18 else 'BLOCKED')
 # CHALLENGE sample capture provenance: exactly 18 variant invocations; no full MP4s encoded.
 challenge_receipt_ok=0
 for row in [x for x in vis.get('rows',[]) if x.get('family')=='challenge']:
  ev=row.get('g4_evidence',{}); rp=root/ev.get('receipt_path','')
  if rp.is_file() and sha(rp)==ev.get('receipt_sha256'):
   rd=json.loads(rp.read_text(encoding='utf-8-sig'))
   if rd.get('visual_review_clearance')=='PENDING_OPERATOR_VISUAL_REVIEW' and len(rd.get('review_samples',[]))==ev.get('sample_png_records'): challenge_receipt_ok+=1
 emit('CHVIS208_CHALLENGE_G4_ROW_RECEIPTS',f'PASS_{challenge_receipt_ok}/6' if challenge_receipt_ok==6 else f'BLOCKED_{challenge_receipt_ok}/6')
 if challenge_receipt_ok!=6: blockers.append('CHALLENGE_G4_ROW_RECEIPT_HASH_OR_REVIEW_STATE_MISMATCH')
 inv=g4.get('challenge_invocation_results',[])
 challenge_sample_ok=(len(inv)==18 and g4.get('video_encode_invoked') is False and all(x.get('png_records') for x in inv))
 pngs=[p for x in inv for p in x.get('png_records',[])]
 challenge_png_ok=challenge_sample_ok
 png_ok=0
 for rec in pngs:
  p=root/rec['path']
  if p.is_file() and p.stat().st_size==rec['bytes'] and sha(p)==rec['sha256']: png_ok+=1
 if png_ok!=len(pngs): challenge_png_ok=False
 emit('CHVIS208_CHALLENGE_G4_PNG_SAMPLES',f'PASS_{png_ok}/{len(pngs)}' if challenge_png_ok else f'BLOCKED_{png_ok}/{len(pngs)}')
 if not challenge_png_ok: blockers.append('CHALLENGE_G4_SAMPLE_PNG_PROVENANCE_MISSING_OR_DRIFTED')
 # All six LSEQ source manifests + G4 row receipts + every composed frame hash ledger.
 loop_ok=0;loop_total=0
 for row in [x for x in vis['rows'] if x['family']=='visual_loop']:
  loop_total+=1; ok=True
  for part in ['source_frame_manifest','g4_evidence']:
   data=row.get(part,{})
   rel=Path(data.get('path') or data.get('receipt_path') or '')
   if not rel.parts or not pin(root,rel,data.get('sha256') or data.get('receipt_sha256',''),data.get('bytes')): ok=False
  fh=Path(row['g4_evidence']['frame_hashes_path'])
  if not pin(root,fh,row['g4_evidence']['frame_hashes_sha256']): ok=False
  else:
   lines=(root/fh).read_bytes().splitlines()
   if len(lines)!=row['g4_evidence']['expected_frame_count']: ok=False
  if ok: loop_ok+=1
 if loop_ok!=6: blockers.append('LOOP_SILENT_VIDEO_MATERIALIZATION_INPUT_PROVENANCE_INCOMPLETE')
 emit('CHVIS208_LOOP_FRAME_PROVENANCE',f'PASS_{loop_ok}/6' if loop_ok==6 else f'BLOCKED_{loop_ok}/6')
 # All six Drill native source MP4s + G4 row receipts + every composed frame hash ledger.
 drill_ok=0;drill_total=0
 for row in [x for x in vis['rows'] if x['family']=='visual_drill']:
  drill_total+=1;ok=True
  for part in ['native_source_mp4','g4_evidence']:
   data=row.get(part,{})
   rel=Path(data.get('path') or data.get('receipt_path') or '')
   if not rel.parts or not pin(root,rel,data.get('sha256') or data.get('receipt_sha256',''),data.get('bytes')): ok=False
  fh=Path(row['g4_evidence']['frame_hashes_path'])
  if not pin(root,fh,row['g4_evidence']['frame_hashes_sha256']): ok=False
  else:
   lines=(root/fh).read_bytes().splitlines()
   if len(lines)!=row['g4_evidence']['expected_frame_count']: ok=False
  if row['g4_evidence'].get('video_file_written') is not False: ok=False
  if ok: drill_ok+=1
 if drill_ok!=6: blockers.append('DRILL_SILENT_VIDEO_MATERIALIZATION_INPUT_PROVENANCE_INCOMPLETE')
 emit('CHVIS208_DRILL_FRAME_PROVENANCE',f'PASS_{drill_ok}/6' if drill_ok==6 else f'BLOCKED_{drill_ok}/6')
 # Loop WAVs are live-rehashed by CHVIS207; repeat at this gate and verify all twelve.
 loop_wav_ok=0;loop_wav_total=0
 for row in bind.get('rows',[]):
  for asset in row.get('assets',[]):
   loop_wav_total+=1;p=root/asset['path']
   if p.is_file() and p.stat().st_size==asset['bytes'] and sha(p)==asset['sha256']:loop_wav_ok+=1
 emit('CHVIS208_LOOP_WAV_PRESERVATION',f'PASS_{loop_wav_ok}/12' if loop_wav_ok==12 and loop_wav_total==12 else f'BLOCKED_{loop_wav_ok}/{loop_wav_total}')
 if loop_wav_ok!=12: blockers.append('LOOP_WAV_BYTES_SHA_DRIFT')
 drill_wav_ok=0;drill_wav_total=len(m.get('drill_audio_preservation',{}).get('rows',[]))
 for row in m.get('drill_audio_preservation',{}).get('rows',[]):
  p=root/row['path']
  if p.is_file() and p.stat().st_size==row['bytes'] and sha(p)==row['sha256']:drill_wav_ok+=1
 emit('CHVIS208_DRILL_WAV_PRESERVATION',f'PASS_{drill_wav_ok}/18' if drill_wav_ok==18 and drill_wav_total==18 else f'BLOCKED_{drill_wav_ok}/{drill_wav_total}')
 if drill_wav_ok!=18: blockers.append('DRILL_WAV_BYTES_SHA_DRIFT')
 # CH004 conditional anchor: exact bytes/hash and receipt proves a silent video stream; never auto-promote.
 ch4=root/CH004_REL; anchor_ok=ch4.is_file() and ch4.stat().st_size==671647 and sha(ch4)==CH004_SHA
 e4_probe=e4.get('source_identity',{}).get('video_probe',{})
 receipt_proves_silent=(e4.get('source_identity',{}).get('base_video_sha256')==CH004_SHA and e4_probe.get('audio_stream_count')==0 and e4_probe.get('codec')=='h264' and e4_probe.get('profile')=='High' and e4_probe.get('frames')==450 and e4_probe.get('fps')==30.0)
 emit('CHVIS208_CH004_HISTORICAL_ANCHOR','PASS_HASH_ZERO_AUDIO_CONDITIONAL_ONLY' if anchor_ok and receipt_proves_silent else 'BLOCKED_ANCHOR_OR_RECEIPT_MISMATCH')
 if not (anchor_ok and receipt_proves_silent): blockers.append('CH004_HISTORICAL_ANCHOR_OR_ZERO_AUDIO_RECEIPT_MISMATCH')
 # FFmpeg + FFprobe file identity only; do not invoke either executable.
 fp=fpin['binary'];fpath=Path(fp['path']);mf=m.get('toolchain',{}).get('ffprobe',{});pin_link_ok=(mf.get('path')==fp.get('path') and mf.get('bytes')==fp.get('bytes') and mf.get('sha256')==fp.get('sha256') and mf.get('version')==fp.get('version'));ff_ok=pin_link_ok and fpath.is_file() and fpath.stat().st_size==FFPROBE_BYTES and sha(fpath)==FFPROBE_SHA and 'ffmpeg-9.0-full_build' in str(fpath)
 hist_banner=e4.get('tools',{}).get('ffprobe','')
 banner_ok=('ffprobe version 9.0-full_build-www.gyan.dev' in hist_banner)
 emit('CHVIS208_FFPROBE_BINARY','PASS_PATH_BYTES_SHA_RELEASE_FAMILY_CORROBORATED_NO_CLI' if ff_ok and banner_ok else 'BLOCKED_BINARY_IDENTITY_OR_VERSION_CORROBORATION')
 if not (ff_ok and banner_ok): blockers.append('FFPROBE_BINARY_PIN_OR_VERSION_FAMILY_CORROBORATION_FAILED')
 fmpath=Path(m['toolchain']['ffmpeg']['path'])
 ffmpeg_ok=fmpath.is_file() and fmpath.stat().st_size==222248960 and sha(fmpath)==FFMPEG_SHA
 emit('CHVIS208_FFMPEG_BINARY','PASS_PATH_BYTES_SHA_NOT_INVOKED' if ffmpeg_ok else 'BLOCKED_FFMPEG_PIN_DRIFT')
 if not ffmpeg_ok: blockers.append('FFMPEG_BINARY_PIN_DRIFT')
 # V3 references and governance.
 if m.get('baseline',{}).get('sha256')!=BASE_SHA or m.get('predecessor_manifest',{}).get('sha256')!='a0199b81af31102d61d191058d16b0deb4229f459af8e8489435ad32b7bc4fee': blockers.append('V3_BASELINE_OR_PREDECESSOR_CHAIN_INVALID')
 if not all(m.get('execution_boundary',{}).get(k) is False for k in ['g5_execution_authorized','d3_invoked','ffmpeg_invoked','ffprobe_invoked','mux_invoked','video_encode_invoked']): blockers.append('EXECUTION_BOUNDARY_NOT_HELD')
 if m.get('approval',{}).get('status')!='NOT_REQUESTED_NOT_GRANTED': blockers.append('FINAL_MANIFEST_APPROVAL_STATE_CHANGED')
 if m.get('governance',{}).get('d4_8_status')!='PROTECTED_POLICY_NOT_SUPERSEDED': blockers.append('D4_8_POLICY_GATE_STATE_CHANGED')
 output_root=root/m.get('output_allowlist',{}).get('root','__INVALID__')
 emit('CHVIS208_G5_OUTPUT_ROOT','PASS_ABSENT' if not output_root.exists() else 'BLOCKED_EXISTS')
 if output_root.exists(): blockers.append('G5_OUTPUT_ROOT_ALREADY_EXISTS')
 # 17 silent inputs still require materialization and CH004 is conditional; Loop/Drill full-frame parity will be checked by the future materializer.
 emit('CHVIS208_SILENT_VIDEO_INPUTS','BLOCKED_5_CHALLENGE+6_LOOP+6_DRILL_MATERIALIZATION; CH004_CONDITIONAL')
 emit('CHVIS208_D4_8_AND_GOVERNANCE','BLOCKED_PROTECTED_POLICY_NOT_SUPERSEDED_AND_NO_G5_ONE_SHOT_AUTH')
 emit('G5_EXECUTION','NOT_AUTHORIZED_NOT_RUN')
 emit('PROJECT_WRITES',0)
 emit('RUNTIME_INVOCATIONS','D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; GODOT=0; DISPATCH=0')
 if blockers:
  emit('CHVIS208_PREFLIGHT','BLOCKED_PRE_G5_VISUAL_MATERIALIZATION_AND_POLICY_GATES')
  emit('BLOCKER_COUNT',len(blockers))
  for i,b in enumerate(blockers,1):emit(f'BLOCKER_{i:02d}',b)
  return 2
 emit('CHVIS208_PREFLIGHT','PASS_SOURCE_PROVENANCE_RECONCILED; MEDIA_MATERIALIZATION_AND_GOVERNANCE_STILL_HELD')
 return 0
if __name__=='__main__': raise SystemExit(main())
