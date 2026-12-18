#!/usr/bin/env python3
"""CHVIS207 read-only preflight for recovered Loop paths and toolchain discovery."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

BINDING_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json')
V2_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V2.json')
DECISION_REL=Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_PARAMETER_DECISION_RECORD_HISTORICAL_D_20261218_V1.json')
G4_REL=Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json')
G4_SHA='bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74'
DRILL_ROWS=[
 ('E6-DR-01','A','artifacts/production/c11e/E4C-TRK-T2-6239dd21/qualification/family_music_A_seed_840001.wav','e54b960c799102fb104a99ccd7b94c4a41b5b22d54665acda72106b36646f277',4762844),
 ('E6-DR-01','B','artifacts/production/c11e/E4C-TRK-T2-6239dd21/qualification/family_music_B_repeat_seed_840001.wav','e54b960c799102fb104a99ccd7b94c4a41b5b22d54665acda72106b36646f277',4762844),
 ('E6-DR-01','C','artifacts/production/c11e/E4C-TRK-T2-6239dd21/qualification/family_music_C_changed_seed_840002.wav','5e81b6426f7915c7cad4c658fc24b90cd17c870a4497f45136a53e43b71efd40',4762844),
]

def sha(p:Path)->str:
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def emit(k,v): print(f'{k}={v}')
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--project-root',required=True); a=ap.parse_args(); root=Path(a.project_root).resolve(); blockers=[]
 def load(rel):
  p=root/rel
  if not p.is_file(): blockers.append('MISSING:'+rel.as_posix()); return None
  return json.loads(p.read_text(encoding='utf-8-sig'))
 binding=load(BINDING_REL); m=load(V2_REL); d=load(DECISION_REL); g4=load(G4_REL)
 if None in (binding,m,d,g4):
  emit('CHVIS207_PREFLIGHT','BLOCKED_MISSING_INPUTS'); emit('PROJECT_WRITES',0); return 2
 loop_ok=0; loop_total=0
 for row in binding.get('rows',[]):
  for asset in row.get('assets',[]):
   loop_total+=1; p=root/asset['path']
   if p.is_file() and p.stat().st_size==asset['bytes'] and sha(p)==asset['sha256']: loop_ok+=1
   else: blockers.append(f"LOOP:{row.get('row_id')}:{asset.get('variant')}:MISSING_OR_HASH_MISMATCH")
 emit('CHVIS207_LOOP_WAV_PATH_BINDINGS',f'PASS_{loop_ok}/{loop_total}' if loop_ok==12 and loop_total==12 else f'BLOCKED_{loop_ok}/{loop_total}')
 # Existing Drill readback sources: V2 already carries exact 18 paths/hashes.
 drill_ok=0; drill_total=len(m.get('drill_audio_preservation',{}).get('rows',[]))
 for r in m.get('drill_audio_preservation',{}).get('rows',[]):
  p=root/r['path']
  if p.is_file() and p.stat().st_size==r['bytes'] and sha(p)==r['sha256']: drill_ok+=1
  else: blockers.append(f"DRILL:{r.get('row_id')}:{r.get('variant')}:MISSING_OR_HASH_MISMATCH")
 emit('CHVIS207_DRILL_AUDIO_SOURCE_BYTES',f'PASS_{drill_ok}/{drill_total}' if drill_total==18 and drill_ok==18 else f'BLOCKED_{drill_ok}/{drill_total}')
 # G4 receipt proves its Challenge work was sample PNG capture, not MP4 video encoding.
 g4ok=sha(root/G4_REL)==G4_SHA and g4.get('video_encode_invoked') is False and len(g4.get('challenge_invocation_results',[]))==18
 png_only=all(bool(x.get('png_records')) for x in g4.get('challenge_invocation_results',[]))
 emit('CHVIS207_G4_CAPTURE_PROVENANCE','PASS_PNG_ONLY_NO_VIDEO_ENCODE' if g4ok and png_only else 'FAIL_RECEIPT_CONFLICT')
 if not (g4ok and png_only): blockers.append('G4_RECEIPT_EXPECTED_PNG_ONLY_NO_VIDEO_ENCODE')
 visual_unbound=[x.get('selector') for x in m.get('challenge_music',{}).get('selectors',[]) if not any(r.get('selector')==x.get('selector') and r.get('visual_input',{}).get('path') and r.get('visual_input',{}).get('sha256') for r in m.get('challenge_music',{}).get('requests',[]))]
 emit('CHVIS207_CHALLENGE_VISUAL_INPUTS',f'BLOCKED_UNBOUND_{len(visual_unbound)}/6')
 if visual_unbound: blockers.append('CHALLENGE_SILENT_MP4_PATH_SHA_STILL_UNBOUND')
 # Conditional CH004 prior silent anchor only; not promoted to current E6 input.
 ch4='artifacts/tests/c11e/e4a6_reserved_bands_black/RECOVERY_V1_2/CHALLENGE_004_D_BLACK_BANDS_720x1280_30FPS_SILENT.mp4'
 ch4p=root/ch4
 if ch4p.is_file() and sha(ch4p)=='841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f': emit('CHVIS207_CH004_HISTORICAL_ANCHOR','PASS_HASH_CONDITIONAL_ONLY')
 else: emit('CHVIS207_CH004_HISTORICAL_ANCHOR','NOT_PRESENT_OR_HASH_MISMATCH')
 # Discover FFprobe path/hash from the pinned FFmpeg sibling without invoking either executable.
 ffmpeg=m.get('toolchain',{}).get('ffmpeg',{}).get('path')
 if ffmpeg:
  ffp=Path(ffmpeg)
  if ffp.is_file() and sha(ffp)==m['toolchain']['ffmpeg']['sha256']:
   emit('CHVIS207_FFMPEG_BINARY','PASS_PATH_SHA')
   probe=ffp.with_name('ffprobe.exe')
   if probe.is_file(): emit('CHVIS207_FFPROBE_DISCOVERY',f'FOUND|{probe}|{probe.stat().st_size}|{sha(probe)}')
   else: emit('CHVIS207_FFPROBE_DISCOVERY','MISSING_SIBLING_EXECUTABLE')
  else: emit('CHVIS207_FFMPEG_BINARY','MISSING_OR_SHA_MISMATCH')
 else: emit('CHVIS207_FFMPEG_BINARY','PATH_NOT_BOUND')
 ffprobe=m.get('toolchain',{}).get('ffprobe',{})
 if not ffprobe.get('sha256') or not ffprobe.get('version'):
  emit('CHVIS207_FFPROBE_PIN','BLOCKED_VERSION_AND_SHA_NOT_ADOPTED_IN_MANIFEST')
  blockers.append('FFPROBE_FINAL_PIN_NOT_BOUND')
 out=root/m.get('output_allowlist',{}).get('root','__INVALID__')
 emit('CHVIS207_OUTPUT_ROOT','PASS_ABSENT' if not out.exists() else 'BLOCKED_EXISTS')
 if out.exists(): blockers.append('OUTPUT_ROOT_ALREADY_EXISTS')
 emit('G5_EXECUTION','NOT_AUTHORIZED_NOT_RUN'); emit('PROJECT_WRITES',0)
 emit('RUNTIME_INVOCATIONS','D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; GODOT=0; DISPATCH=0')
 if blockers:
  emit('CHVIS207_PREFLIGHT','BLOCKED_FINAL_MANIFEST_NOT_READY'); emit('BLOCKER_COUNT',len(blockers))
  for i,b in enumerate(blockers,1): emit(f'BLOCKER_{i:02d}',b)
  return 2
 emit('CHVIS207_PREFLIGHT','PASS_CANDIDATE_RECONCILED_NOT_FINAL_G5_AUTHORITY'); return 0
if __name__=='__main__': raise SystemExit(main())
