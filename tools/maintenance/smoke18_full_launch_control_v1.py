#!/usr/bin/env python3
"""Read-only Smoke18 full-launch control-plane validator. No media/runtime calls."""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from pathlib import Path

EXPECTED_PYTHON_SHA = "ef8f51028ac5329641985112f8efb1c2d4c47c86b8011ddf7e6fae21e2b4e5a1"
EXPECTED_H2 = {
 "main.py":"b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4",
 "cli":"5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64",
 "apply_receipt":"605e877299dc23013d9338b099332634200719c39dde88d9d99877f0ecf1f7c6",
 "recovery_receipt":"5398762a4c9524eb67dcdd69d108fa7e910374f29ddcc07fa30a9b7ba8329765",
}
EXPECTED_R43 = {
 "module":"da5ec39cc1b3e9c6e493fe327d79431a9db4a45b42684305a7a5f2f1a97dd20c",
 "master_receipt":"b24ece04b960812fc3e3b1ea92bb00c2767aea7c6fcdb242e34d8ebc8d794d1c",
 "operator_receipt":"d7f26bce0f100bbb65de7bf8f51fbadc24181840bcf2ccb4eaaeb19ec04ac445",
}

def sha(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def safe(root: Path, rel: str) -> Path:
    p=(root/rel).resolve()
    if root.resolve() not in p.parents and p != root.resolve():
        raise ValueError(f"PATH_ESCAPE:{rel}")
    return p

def load(path: Path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument('--project-root',required=True)
    ap.add_argument('--matrix',required=True)
    ap.add_argument('--report-out',required=True)
    args=ap.parse_args()
    root=Path(args.project_root).resolve()
    matrix=load(Path(args.matrix))
    checks=[]; blockers=[]; errors=[]
    def check(label,rel,expected_sha=None,expected_bytes=None):
        p=safe(root,rel)
        if not p.is_file():
            errors.append(f"MISSING:{label}:{rel}"); checks.append({'label':label,'status':'MISSING','path':rel}); return
        size=p.stat().st_size
        actual=sha(p)
        ok=(expected_sha is None or actual==expected_sha) and (expected_bytes is None or size==expected_bytes)
        checks.append({'label':label,'status':'PASS' if ok else 'MISMATCH','path':rel,'bytes':size,'sha256':actual})
        if not ok: errors.append(f"PIN_MISMATCH:{label}:{rel}:expected={expected_sha}:actual={actual}:bytes={size}")
    # Active H2 and R4.3 proof from the operator-run checkout.
    check('H2_MAIN','c11c-suite/c11c-producer/main.py',EXPECTED_H2['main.py'])
    check('H2_CLI','c11c-suite/c11c-producer/c11e_production_cli.py',EXPECTED_H2['cli'])
    check('H2_E1_IMMUTABLE','c11c-suite/c11c-producer/c11e_production_service.py','e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87')
    check('H2_RESOLVER_IMMUTABLE','tools/c11d/e6/c11de_family_dispatcher_h2_v1.py','36f7b866a079ada7753b0d6c865d99796b05e95bdcd21623e442dab84a63b597')
    h2root='artifacts/tests/c11de_h2_gui_cli_wiring/H2_GUI_CLI_WIRING_20261220_V1/'
    check('H2_APPLY_RECEIPT',h2root+'H2_APPLY_RECEIPT_V1.json',EXPECTED_H2['apply_receipt'])
    check('H2_RECOVERY_RECEIPT',h2root+'H2_APPLY_RECOVERY_RECEIPT_V1.json',EXPECTED_H2['recovery_receipt'])
    check('R43_MODULE','tools/c11d/e6/c11de_challenge_c_factory_h1_v2_r4_3_prepare_only.py',EXPECTED_R43['module'])
    r43root='artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/'
    check('R43_MASTER_RECEIPT',r43root+'R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json',EXPECTED_R43['master_receipt'])
    check('R43_OPERATOR_RECEIPT',r43root+'R4_3_OPERATOR_WINDOWS_PREPARE_ONLY_RECEIPT_V1.json',EXPECTED_R43['operator_receipt'])
    # Matrix's exact source artifact identities.
    for item in matrix.get('source_artifacts',[]):
        check('SOURCE:'+item['path'],item['path'],item['sha256'],item['bytes'])
    for item in matrix.get('row_live_pins',[]):
        check('ROW_LIVE:'+item['path'],item['path'],item.get('sha256'),item.get('bytes'))
    # Check WAV presence only; never rehash the 30 already verified WAVs here.
    wav_checks=0
    for row in matrix['rows']:
        for slot in row.get('audio_slots',[]):
            pth=slot.get('wav_path')
            if pth:
                p=safe(root,pth)
                if not p.is_file(): errors.append(f"WAV_SOURCE_MISSING:{row['row_id']}:{slot['variant']}:{pth}")
                else: wav_checks+=1
    # Verify all 18 D9 output targets are still absent; do not inspect the 255 legacy MP4s.
    outputs=[]
    for row in matrix['rows']:
        rel=row['silent_visual']['output_path']; p=safe(root,rel)
        if len(str(p))>220: errors.append(f"NEW_D9_OUTPUT_PATH_BUDGET_EXCEEDED:{row['row_id']}:{len(str(p))}:{rel}")
        exists=p.exists()
        outputs.append({'row_id':row['row_id'],'path':rel,'exists':exists,'absolute_path_characters':len(str(p))})
        if exists: errors.append(f"D9_OUTPUT_TARGET_ALREADY_EXISTS_REQUIRES_RECONCILIATION:{row['row_id']}:{rel}")
    # Structural and governance invariants.
    if len(matrix['rows'])!=18 or len({r['row_id'] for r in matrix['rows']})!=18: errors.append('ROW_CARDINALITY_INVALID')
    if sum(r['expected_output_frames'] for r in matrix['rows'])!=10170: errors.append('FRAME_TOTAL_INVALID')
    if len(matrix['audio_variant_slots'])!=48: errors.append('AUDIO_SLOT_CARDINALITY_INVALID')
    if len(matrix['editorial_fixture']['targets'])!=30: errors.append('EDITORIAL_TARGET_CARDINALITY_INVALID')
    d4=safe(root,'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json')
    if d4.is_file():
        d4j=load(d4)
        if d4j.get('schema')!='C11E-D4.8-R1V-QUALIFICATION-ONLY-POLICY-V2' or d4j.get('status')!='APPROVED_BOUNDED_R1V_QUALIFICATION_ONLY': errors.append('D4_8_POLICY_IDENTITY_STATUS_INVALID')
    # Explicit blockers are expected, not integrity failures.
    for g in matrix['gates']:
        if g['status'].startswith('BLOCKED') or g['status'].startswith('PENDING') or 'PROPOSAL_ONLY' in g['status']:
            blockers.append({'gate':g['id'],'status':g['status'],'source':g.get('source','')})
    report={
      'schema':'C11E-SMOKE18-FULL-LAUNCH-CONTROL-VALIDATION-RECEIPT-V1',
      'status':'PASS_MANIFEST_RECONCILED_EXECUTION_GATES_BLOCKED' if not errors else 'BLOCKED_INTEGRITY_OR_DRIFT',
      'project_root':str(root), 'matrix_id':matrix['matrix_id'],
      'matrix_sha256':sha(Path(args.matrix)),
      'checks':checks,'check_count':len(checks),'wav_sources_presence_only':wav_checks,
      'd9_output_targets':outputs,'d9_targets_absent':sum(1 for x in outputs if not x['exists']),
      'errors':errors,'expected_open_gates':blockers,
      'execution_boundary':{'godot':0,'ffmpeg':0,'ffprobe':0,'d3':0,'audio':0,'pcm':0,'mux':0,'dispatch':0,'media_created':False,'release_authority':'NONE'},
      'notes':['WAV bytes were not rehashed; prior operator CHVIS207 12/12 Loop and 18/18 Drill rehash evidence is reused.','No G4 review PNGs regenerated or re-reviewed.','No old MP4 global inventory performed.','This receipt validates control-plane identities, not runtime authorization.']
    }
    out=Path(args.report_out)
    out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists():
        print('REPORT_TARGET_EXISTS_STOP_NO_OVERWRITE',file=sys.stderr); return 3
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    out.with_suffix(out.suffix+'.sha256').write_text(sha(out)+'  '+out.name+'\n',encoding='ascii')
    print('SMOKE18_CONTROL_CHECKS='+str(len(checks)))
    print('SMOKE18_WAV_SOURCE_PRESENCE_ONLY='+str(wav_checks)+'/30')
    print('SMOKE18_D9_OUTPUT_TARGETS_ABSENT='+str(report['d9_targets_absent'])+'/18')
    print('SMOKE18_EXPECTED_OPEN_GATES='+str(len(blockers)))
    print('SMOKE18_FULL_LAUNCH_CONTROL='+report['status'])
    print('SMOKE18_CONTROL_RECEIPT='+str(out))
    print('SMOKE18_CONTROL_RECEIPT_SHA256='+sha(out))
    if errors:
        for e in errors: print('ERROR='+e,file=sys.stderr)
        return 2
    return 0
if __name__=='__main__': raise SystemExit(main())
