#!/usr/bin/env python3
"""Read-only LSEQ full-sequence evidence verifier/exporter. PNG frames are not copied."""
from __future__ import annotations
import argparse, hashlib, json, re, sys, zipfile, uuid
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

RUN_ID = "LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF"
EXPECTED_REPORT_SHA = "6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6"
EXPECTED_RECEIPT_SHA = "054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f"
EXPECTED_COUNTS = {"E6-L-01":660,"E6-L-02":690,"E6-L-03":660,"E6-L-04":600,"E6-L-05":690,"E6-L-06":690}
EXPECTED_TIMEBASE = "1/15360"
EXPECTED_STEP = 512
EXPECTED_RGB24_BYTES = 2764800
class AuditError(RuntimeError): pass

def sha_bytes(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def sha_file(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def read_json(p: Path):
    try: return json.loads(p.read_text(encoding='utf-8-sig'))
    except Exception as e: raise AuditError(f"JSON_INVALID:{p}:{type(e).__name__}") from e
def safe_member(root: Path, rel: str) -> Path:
    pp=PurePosixPath(rel.replace('\\','/'))
    if pp.is_absolute() or '..' in pp.parts or not pp.parts: raise AuditError('UNSAFE_RELATIVE_PATH:'+rel)
    p=(root/Path(*pp.parts)).resolve()
    if root.resolve() not in p.parents: raise AuditError('PATH_ESCAPE:'+rel)
    return p

def verify_jsonl(path: Path, run_root: Path, sid: str, expected_count: int, role: str):
    if not path.is_file(): raise AuditError(f'{role}_MANIFEST_MISSING:{sid}')
    rows=0; first_pts=None; last_pts=None; first_rgb=None; last_rgb=None
    with path.open('r',encoding='utf-8') as f:
        for line_no,line in enumerate(f,1):
            if not line.strip(): continue
            try: row=json.loads(line)
            except Exception as e: raise AuditError(f'{role}_JSONL_INVALID:{sid}:{line_no}') from e
            idx=row.get('frame_index')
            if idx != rows: raise AuditError(f'{role}_FRAME_ORDER_MISMATCH:{sid}:{line_no}:{idx}:{rows}')
            pts=row.get('pts'); duration=row.get('duration_ticks'); tb=row.get('time_base')
            if pts != rows*EXPECTED_STEP or duration != EXPECTED_STEP or tb != EXPECTED_TIMEBASE:
                raise AuditError(f'{role}_PTS_TIMEBASE_MISMATCH:{sid}:{rows}')
            if first_pts is None: first_pts=pts
            last_pts=pts
            if role=='SOURCE':
                png_rel=row.get('source_png_path'); rgb_sha=row.get('source_rgb24_sha256'); rgb_bytes=row.get('source_rgb24_bytes')
            else:
                src=row.get('source',{}); comp=row.get('composite',{})
                png_rel=comp.get('png_path'); rgb_sha=comp.get('rgb24_sha256'); rgb_bytes=comp.get('rgb24_bytes')
                if row.get('geometry',{}).get('black_bands_and_gutters_verified') is not True: raise AuditError(f'{role}_GEOMETRY_CONTRACT_MISMATCH:{sid}:{rows}')
                if row.get('resampler')!='QImage_SmoothTransformation' or row.get('color_transform_applied') is not False or row.get('colorimetry')!='UNDECLARED': raise AuditError(f'{role}_COLOR_OR_RESAMPLER_METADATA_MISMATCH:{sid}:{rows}')
            if not isinstance(rgb_sha,str) or not re.fullmatch(r'[0-9a-f]{64}',rgb_sha):
                raise AuditError(f'{role}_RGB24_SHA_INVALID:{sid}:{rows}')
            if first_rgb is None: first_rgb=rgb_sha
            last_rgb=rgb_sha
            if rgb_bytes!=EXPECTED_RGB24_BYTES: raise AuditError(f'{role}_RGB24_BYTES_MISMATCH:{sid}:{rows}')
            if not png_rel: raise AuditError(f'{role}_PNG_PATH_MISSING:{sid}:{rows}')
            png=safe_member(path.parent if role=='SOURCE' else run_root,png_rel)
            if not png.is_file(): raise AuditError(f'{role}_PNG_MISSING:{sid}:{rows}')
            if role=='COMPOSITE':
                png_sha=comp.get('png_sha256')
                source_png= safe_member(run_root,src.get('png_path',''))
                if not source_png.is_file(): raise AuditError(f'{role}_SOURCE_PNG_MISSING:{sid}:{rows}')
                if not isinstance(src.get('rgb24_sha256'),str) or not re.fullmatch(r'[0-9a-f]{64}',src.get('rgb24_sha256','')) or src.get('rgb24_bytes')!=EXPECTED_RGB24_BYTES: raise AuditError(f'{role}_SOURCE_RGB24_CONTRACT_INVALID:{sid}:{rows}')
                if not isinstance(png_sha,str) or not re.fullmatch(r'[0-9a-f]{64}',png_sha): raise AuditError(f'{role}_PNG_SHA_INVALID:{sid}:{rows}')
            else:
                if row.get('source_width')!=720 or row.get('source_height')!=1280 or row.get('source_pixel_format')!='RGB24': raise AuditError(f'{role}_PIXEL_FORMAT_MISMATCH:{sid}:{rows}')
            rows+=1
    if rows!=expected_count: raise AuditError(f'{role}_FRAME_COUNT_MISMATCH:{sid}:{rows}/{expected_count}')
    return {'rows':rows,'first_pts':first_pts,'last_pts':last_pts,'first_rgb24_sha256':first_rgb,'last_rgb24_sha256':last_rgb,'sha256':sha_file(path)}

def audit(run_root: Path):
    run_root=run_root.resolve()
    report_path=run_root/'report.json'; receipt_path=run_root/'receipt.json'
    if not report_path.is_file() or sha_file(report_path)!=EXPECTED_REPORT_SHA: raise AuditError('REPORT_SHA_OR_PATH_MISMATCH')
    if not receipt_path.is_file() or sha_file(receipt_path)!=EXPECTED_RECEIPT_SHA: raise AuditError('RECEIPT_SHA_OR_PATH_MISMATCH')
    report=read_json(report_path); receipt=read_json(receipt_path)
    if report.get('run_id')!=RUN_ID or report.get('status')!='PASS_SIX_LOOP_FULL_TIMEBASE_SOURCE_AND_QIMAGE_PNG_SEQUENCES_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW': raise AuditError('REPORT_ID_OR_STATUS_MISMATCH')
    if receipt.get('run_id')!=RUN_ID or receipt.get('status')!=report.get('status'): raise AuditError('RECEIPT_ID_OR_STATUS_MISMATCH')
    if report.get('failure') is not None or report.get('source_png_frames')!=3990 or report.get('qimage_compositions')!=3990 or report.get('godot_processes')!=3: raise AuditError('REPORT_CARDINALITY_OR_FAILURE_MISMATCH')
    if receipt.get('source_png_frames')!=3990 or receipt.get('qimage_compositions')!=3990 or receipt.get('selector_count')!=6 or receipt.get('godot_processes')!=3: raise AuditError('RECEIPT_CARDINALITY_MISMATCH')
    auth_path=run_root/'input_authorities/authorization_record.json'
    auth=read_json(auth_path)
    if sha_file(auth_path)!='69ea855b0205aec33b0e3f6601ab31cf1b406d228846b473c080903608776650' or receipt.get('authorization_sha256')!=sha_file(auth_path): raise AuditError('AUTHORIZATION_SHA_OR_LINEAGE_MISMATCH')
    if auth.get('operator_identity')!='Vicente' or auth.get('status')!='APPROVED_ONE_SHOT_TEST_ONLY' or auth.get('scope',{}).get('total_frames')!=3990 or auth.get('scope',{}).get('godot_processes_max')!=3: raise AuditError('AUTHORIZATION_SCOPE_MISMATCH')
    if auth.get('approvals',{}).get('successor_policy',{}).get('sha256')!='cca01ed86870badca9b4ea5e7c5fd00953a5257f87e002bae3a07b9e67a948b9' or auth.get('approvals',{}).get('exact_execution_manifest',{}).get('sha256')!='8e5fe1e36eb4ca7085885c8537d85282cb7353cb82fe09efae08401db3865cc4': raise AuditError('AUTHORIZATION_APPROVAL_HASH_MISMATCH')
    if report.get('governance',{}).get('C11C_modified') is not False or report.get('governance',{}).get('D4_8_modified') is not False or report.get('governance',{}).get('source_files_modified') is not False or report.get('governance',{}).get('colorimetry')!='UNDECLARED' or report.get('governance',{}).get('release_authority')!='NONE': raise AuditError('GOVERNANCE_STATE_MISMATCH')
    if report.get('godot_import',{}).get('exit_code')!=0 or report.get('godot_script_check',{}).get('exit_code')!=0 or report.get('godot_capture',{}).get('exit_code')!=0: raise AuditError('GODOT_PROCESS_EXIT_MISMATCH')
    rows=report.get('completed_selectors',[])
    if len(rows)!=6: raise AuditError('SELECTOR_COUNT_MISMATCH')
    bundled=[]; summaries=[]
    for row in rows:
        sid=row.get('selector_id'); count=EXPECTED_COUNTS.get(sid)
        if count is None or row.get('frame_count')!=count: raise AuditError('SELECTOR_ID_OR_FRAME_COUNT_MISMATCH:'+str(sid))
        receipt_rel=row.get('receipt_path'); recp=safe_member(run_root,receipt_rel)
        if not recp.is_file() or sha_file(recp)!=row.get('receipt_sha256'): raise AuditError('SELECTOR_RECEIPT_SHA_MISMATCH:'+sid)
        sr=read_json(recp)
        if sr.get('selector',{}).get('selector_id')!=sid or sr.get('status')!='PASS_FULL_SOURCE_AND_QIMAGE_PNG_SEQUENCE_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW': raise AuditError('SELECTOR_RECEIPT_STATUS_MISMATCH:'+sid)
        src_manifest_rel=sr.get('source',{}).get('source_manifest_path'); comp_manifest_rel=sr.get('composite',{}).get('manifest_path')
        src_manifest=safe_member(run_root,src_manifest_rel); comp_manifest=safe_member(run_root,comp_manifest_rel)
        if sha_file(src_manifest)!=row.get('source_manifest_sha256'): raise AuditError('SOURCE_MANIFEST_SHA_MISMATCH:'+sid)
        if sha_file(comp_manifest)!=row.get('composite_manifest_sha256'): raise AuditError('COMPOSITE_MANIFEST_SHA_MISMATCH:'+sid)
        src_summary=verify_jsonl(src_manifest,run_root,sid,count,'SOURCE')
        comp_summary=verify_jsonl(comp_manifest,run_root,sid,count,'COMPOSITE')
        meta_rel=f'source/{sid}/source_sequence_metadata.json'; snap_rel=f'source/{sid}/isolated_authoring_snapshot.json'
        meta=safe_member(run_root,meta_rel); snap=safe_member(run_root,snap_rel)
        if not meta.is_file() or not snap.is_file(): raise AuditError('SOURCE_METADATA_OR_SNAPSHOT_MISSING:'+sid)
        md=read_json(meta)
        if md.get('selector_id')!=sid or md.get('frame_count')!=count or md.get('time_base')!=EXPECTED_TIMEBASE or md.get('pts_step')!=EXPECTED_STEP: raise AuditError('SOURCE_METADATA_CONTRACT_MISMATCH:'+sid)
        if src_summary['first_rgb24_sha256']!=sr.get('source',{}).get('first_rgb24_sha256') or src_summary['last_rgb24_sha256']!=sr.get('source',{}).get('last_rgb24_sha256'): raise AuditError('SOURCE_FIRST_LAST_RGB24_LINEAGE_MISMATCH:'+sid)
        if comp_summary['first_rgb24_sha256']!=sr.get('composite',{}).get('first_rgb24_sha256') or comp_summary['last_rgb24_sha256']!=sr.get('composite',{}).get('last_rgb24_sha256'): raise AuditError('COMPOSITE_FIRST_LAST_RGB24_LINEAGE_MISMATCH:'+sid)
        bundled.extend([recp,src_manifest,comp_manifest,meta,snap])
        summaries.append({'selector_id':sid,'frame_count':count,'selector_receipt_sha256':sha_file(recp),'source_manifest_sha256':sha_file(src_manifest),'composite_manifest_sha256':sha_file(comp_manifest),'source_manifest_rows':src_summary['rows'],'composite_manifest_rows':comp_summary['rows'],'first_pts':src_summary['first_pts'],'last_pts':src_summary['last_pts'],'first_source_rgb24_sha256':src_summary['first_rgb24_sha256'],'last_source_rgb24_sha256':src_summary['last_rgb24_sha256'],'first_composite_rgb24_sha256':comp_summary['first_rgb24_sha256'],'last_composite_rgb24_sha256':comp_summary['last_rgb24_sha256'],'time_base':EXPECTED_TIMEBASE,'pts_step':EXPECTED_STEP,'rgb24_bytes_per_frame':EXPECTED_RGB24_BYTES})
    if sum(x['frame_count'] for x in summaries)!=3990: raise AuditError('TOTAL_FRAME_COUNT_MISMATCH')
    # Add report, receipt, logs and exact input authority documents.
    for rel in ['report.json','receipt.json','receipt.json.sha256','godot_import.log','godot_script_check.log','godot_capture.log','godot_capture.live.log','godot_capture_summary.json',
                'input_authorities/authorization_record.json','input_authorities/execution_manifest.json','input_authorities/successor_policy.json',
                'input_authorities/project_closure_manifest.json','input_authorities/LOOP_SOURCE_CLOSURE_RECEIPT_V2.json','input_authorities/L4_VISUAL_ACCEPTANCE_V1.json']:
        p=safe_member(run_root,rel)
        if not p.is_file():
            if rel in ('receipt.json.sha256','godot_capture_summary.json'): continue
            raise AuditError('EVIDENCE_MEMBER_MISSING:'+rel)
        bundled.append(p)
    for rel in ['godot_import.log','godot_script_check.log','godot_capture.log','godot_capture.live.log']:
        content=safe_member(run_root,rel).read_text(encoding='utf-8',errors='replace')
        if any(token in content for token in ('SCRIPT ERROR','Parse Error','ERROR:','FAIL:')): raise AuditError('GODOT_LOG_FAILURE_MARKER:'+rel)
    summary={'schema':'C11E-E6-LSEQ-SEQUENCE-EVIDENCE-RECONCILIATION-V1','run_id':RUN_ID,'status':'PASS_EVIDENCE_RECONCILED_NO_PNG_COPIES','report_sha256':sha_file(report_path),'receipt_sha256':sha_file(receipt_path),'selector_count':6,'source_png_frames':3990,'qimage_compositions':3990,'selectors':summaries,'operator_full_sequence_visual_review':'CONFIRMED_BY_OPERATOR_IN_CHAT_2026-11-25','source_colorimetry':'UNDECLARED_NO_TRANSFORM','synthetic_resampler_gate':'SEPARATE_PENDING','smoke18':False,'e6_accepted':0,'release_authority':'NONE','pngs_copied':0,'created_utc':datetime.now(timezone.utc).isoformat()}
    return summary,sorted(set(bundled),key=lambda p:str(p.relative_to(run_root)))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--run-root',required=True,type=Path)
    ap.add_argument('--output',type=Path,default=None)
    a=ap.parse_args()
    try:
        summary,files=audit(a.run_root)
        out=a.output or (a.run_root.parent/'LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF_EVIDENCE_RECONCILIATION.zip')
        out=out.resolve(); out.parent.mkdir(parents=True,exist_ok=True)
        if out.exists(): raise AuditError('OUTPUT_COLLISION:'+str(out))
        temp=out.with_name(out.name+'.'+uuid.uuid4().hex+'.tmp')
        with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for p in files: z.write(p,p.relative_to(a.run_root).as_posix())
            raw=(json.dumps(summary,indent=2,sort_keys=True)+'\n').encode()
            z.writestr('E6_LSEQ_SEQUENCE_EVIDENCE_RECONCILIATION.json',raw)
            z.writestr('E6_LSEQ_SEQUENCE_EVIDENCE_RECONCILIATION.json.sha256',sha_bytes(raw)+'  E6_LSEQ_SEQUENCE_EVIDENCE_RECONCILIATION.json\n')
        temp.replace(out)
        print('LSEQ_EVIDENCE_RECONCILIATION=PASS; SELECTORS=6; SOURCE_PNG=3990; QIMAGE=3990; PNG_COPIES=0')
        print('EXPORT_ZIP='+str(out)); print('EXPORT_SHA256='+sha_file(out)); print('EXPORT_BYTES='+str(out.stat().st_size))
        return 0
    except Exception as e:
        print('LSEQ_EVIDENCE_RECONCILIATION=FAIL:'+str(e),file=sys.stderr); return 2
if __name__=='__main__': raise SystemExit(main())
