#!/usr/bin/env python3
"""Read-only CHVIS206 candidate reconciliation. Never invokes media/runtime tools."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

DECISION_REL = Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_PARAMETER_DECISION_RECORD_HISTORICAL_D_20261218_V1.json')
MANIFEST_REL = Path('docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V1.json')
EXPECTED_DECISION_SHA = '2c9772099db5e2c9c3406d76f1addbf27e8fd4d869aee4b1aaa9680bb06984e2'
EXPECTED_MANIFEST_SHA = 'a9a9ec8d7061d45c53b0fcdbb756895a76003d52db9d6e2ea526a6b4af0a3993'
EXPECTED_BASELINE_SHA = 'ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e'

def file_sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def emit(k, v): print(f'{k}={v}')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--project-root',required=True)
    args=ap.parse_args()
    root=Path(args.project_root).resolve()
    blockers=[]
    dpath=root/DECISION_REL; mpath=root/MANIFEST_REL
    if not dpath.is_file() or not mpath.is_file():
        emit('CHVIS206_DECISION_RECORD','MISSING' if not dpath.is_file() else 'PRESENT')
        emit('CHVIS206_CANDIDATE_MANIFEST','MISSING' if not mpath.is_file() else 'PRESENT')
        emit('G5_CANDIDATE_PREFLIGHT','BLOCKED_MISSING_OVERLAY_FILES')
        return 2
    decision_bytes=dpath.read_bytes(); manifest_bytes=mpath.read_bytes()
    if hashlib.sha256(decision_bytes).hexdigest()!=EXPECTED_DECISION_SHA: blockers.append('DECISION_RECORD_SHA_MISMATCH')
    if hashlib.sha256(manifest_bytes).hexdigest()!=EXPECTED_MANIFEST_SHA: blockers.append('CANDIDATE_MANIFEST_SHA_MISMATCH')
    try:
        d=json.loads(decision_bytes); m=json.loads(manifest_bytes)
    except Exception as exc:
        emit('G5_CANDIDATE_PREFLIGHT',f'BLOCKED_JSON_PARSE:{type(exc).__name__}')
        return 2
    emit('CHVIS206_DECISION_RECORD','PASS' if not blockers else 'FAIL')
    requests=m.get('challenge_music',{}).get('requests',[])
    good=(len(requests)==18 and len({x.get('selector') for x in requests})==6)
    for selector in m.get('challenge_music',{}).get('selectors',[]):
        rs=[x for x in requests if x.get('selector')==selector.get('selector')]
        by={x.get('variant'):x for x in rs}
        good=good and set(by)=={'A','B_REPEAT','C_CHANGED_MUSIC_SEED'}
        if set(by)=={'A','B_REPEAT','C_CHANGED_MUSIC_SEED'}:
            a,b,c=by['A'],by['B_REPEAT'],by['C_CHANGED_MUSIC_SEED']
            good=good and a.get('music_seed')==b.get('music_seed')==840001
            good=good and c.get('music_seed')==840002
            for key in ('gameplay_seed','tempo_bpm','duration_seconds','duration_policy','variation_index','profile_id','canonical_definition_sha256','expected_visual_timebase'):
                good=good and a.get(key)==b.get(key)==c.get(key)
    good=good and d.get('decisions',{}).get('tempo',{}).get('tempo_bpm')==104
    good=good and d.get('decisions',{}).get('variation_index',{}).get('operator_decision')==0
    good=good and d.get('execution_boundary',{}).get('g5_execution_authorized') is False
    emit('CHVIS206_G5_CHALLENGE_REQUESTS','18/18_PASS' if good else 'FAIL')
    if not good: blockers.append('CHALLENGE_REQUEST_MATRIX_INVALID')

    # Re-hash all historical evidence that supports the adopted D-derived decisions.
    history_failed=[]
    for item in d.get('historical_sources',[]):
        p=root/item['path']
        if not p.is_file(): history_failed.append(item['path']+':MISSING')
        elif file_sha(p)!=item['sha256']: history_failed.append(item['path']+':SHA_MISMATCH')
    emit('CHVIS206_HISTORICAL_D_EVIDENCE',f'PASS_{len(d.get("historical_sources",[]))}/{len(d.get("historical_sources",[]))}' if not history_failed else 'FAIL_'+str(len(history_failed)))
    if history_failed: blockers.extend(history_failed)

    # Re-hash all 18 existing G4 row receipts without reopening their visual review.
    row_failed=[]
    row_receipts=m.get('g4_authority',{}).get('row_receipts',[])
    for item in row_receipts:
        p=root/item['path']
        if not p.is_file(): row_failed.append(item['path']+':MISSING')
        elif file_sha(p)!=item['sha256']: row_failed.append(item['path']+':SHA_MISMATCH')
    emit('CHVIS206_G4_ROW_RECEIPTS',f'PASS_{len(row_receipts)}/18' if len(row_receipts)==18 and not row_failed else 'FAIL_'+str(len(row_failed)))
    if len(row_receipts)!=18 or row_failed: blockers.extend(row_failed or ['G4_ROW_RECEIPT_COUNT_NOT_18'])

    # Verify pinned source contracts and G4 evidence without invoking FFprobe or media tools.
    source_checks=[
      ('release/C11C_FREEZE_PACKAGE_MANIFEST.json','e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'),
      ('docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json','aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f'),
      ('definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json','af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f'),
      ('tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py','89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae'),
      ('tools/c11d/d3/c11d_music_engine_v5.py','03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1'),
      ('definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json','8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2'),
      ('definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json','0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de'),
      ('definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json','12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8'),
      ('artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json','bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74'),
      ('docs/current/e/smoke18/20261218/C11E_SMOKE18_G4_HUMAN_REVIEW_OPERATOR_ATTESTATION_20261218_V1.json','2dd57711216dccd463d526e2d205f9dfa6165f0b82870f0d622e83c2c0130396'),
      ('docs/current/e/smoke18/20261210/C11E_SMOKE18_LOOP_DRILL_OUTPUT_CONTRACT_V2_20261212.json','cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a'),
      ('docs/current/e/smoke18/20261214/C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json','3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52'),
    ]
    failed=[]
    for rel,expected in source_checks:
        p=root/rel
        if not p.is_file(): failed.append(rel+':MISSING')
        elif file_sha(p)!=expected: failed.append(rel+':SHA_MISMATCH')
    emit('CHVIS206_PROTECTED_AND_G4_PINS',f'PASS_{len(source_checks)}/{len(source_checks)}' if not failed else 'FAIL_'+str(len(failed)))
    if failed: blockers.extend(failed)

    # Explicit blockers that cannot be inferred from a representative ZIP snapshot.
    visual_unbound=[x['selector'] for x in m.get('challenge_music',{}).get('selectors',[]) if not any(r['selector']==x['selector'] and r['visual_input'].get('path') and r['visual_input'].get('sha256') for r in requests)]
    emit('CHVIS206_CHALLENGE_VISUAL_INPUTS',f'BLOCKED_UNBOUND_{len(visual_unbound)}/6')
    if visual_unbound: blockers.append('CHALLENGE_FINAL_D_COMPOSITED_SILENT_MP4_PATHS_AND_HASHES_UNBOUND')

    loop=m.get('loop_audio_preservation',{})
    loop_unbound=[r['row_id'] for r in loop.get('rows',[]) if 'source_path_binding' in r and r['source_path_binding']!='BOUND']
    emit('CHVIS206_LOOP_AUDIO_PATHS',f'BLOCKED_UNBOUND_{len(loop_unbound)}/6')
    if loop_unbound: blockers.append('LOOP_SOURCE_WAV_PATHS_NOT_BOUND')

    drill_rows=m.get('drill_audio_preservation',{}).get('rows',[])
    drill_missing=[]
    for r in drill_rows:
        p=root/r['path']
        if not p.is_file() or file_sha(p)!=r['sha256']: drill_missing.append(r['row_id']+':'+r['variant'])
    emit('CHVIS206_DRILL_AUDIO_SOURCE_BYTES',f'PASS_18/18' if not drill_missing else f'BLOCKED_{len(drill_missing)}/18_MISSING_OR_SHA_MISMATCH')
    if drill_missing: blockers.append('DRILL_ACTIVE_WAV_SOURCE_REVALIDATION_FAILED:'+','.join(drill_missing))

    ffprobe=m.get('toolchain',{}).get('ffprobe',{})
    if not ffprobe.get('path') or not ffprobe.get('sha256') or not ffprobe.get('version'):
        emit('CHVIS206_FFPROBE_PIN','BLOCKED_PATH_VERSION_SHA_REQUIRED')
        blockers.append('FFPROBE_EXACT_PATH_VERSION_SHA_NOT_BOUND')
    else:
        p=Path(ffprobe['path'])
        if not p.is_file() or file_sha(p)!=ffprobe['sha256']:
            emit('CHVIS206_FFPROBE_PIN','FAIL_FILE_MISSING_OR_SHA_MISMATCH'); blockers.append('FFPROBE_PIN_MISMATCH')
        else: emit('CHVIS206_FFPROBE_PIN','PASS_HASH_ONLY_VERSION_REQUIRES_PRIOR_RECORDED_EVIDENCE')

    out_root=root/m.get('output_allowlist',{}).get('root','__INVALID__')
    if out_root.exists():
        emit('CHVIS206_OUTPUT_ROOT','BLOCKED_ALREADY_EXISTS'); blockers.append('OUTPUT_ROOT_ALREADY_EXISTS')
    else: emit('CHVIS206_OUTPUT_ROOT','PASS_ABSENT')

    emit('G5_EXECUTION','NOT_AUTHORIZED_NOT_RUN')
    emit('PROJECT_WRITES','0')
    emit('RUNTIME_INVOCATIONS','D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; DISPATCH=0')
    if blockers:
        emit('G5_CANDIDATE_PREFLIGHT','BLOCKED_FINAL_MANIFEST_NOT_READY')
        emit('BLOCKER_COUNT',len(blockers))
        for i,b in enumerate(blockers,1): emit(f'BLOCKER_{i:02d}',b)
        return 2
    emit('G5_CANDIDATE_PREFLIGHT','PASS_CANDIDATE_RECONCILED_NOT_FINAL_G5_AUTHORITY')
    return 0

if __name__=='__main__': raise SystemExit(main())
