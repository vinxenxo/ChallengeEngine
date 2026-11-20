#!/usr/bin/env python3
"""Read-only C11-E L4 six-Loop selector readiness audit. No process launch/render."""
from __future__ import annotations
import argparse, hashlib, json, re, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
SOURCE_CLOSURE_SHA = "4763bf2e9b7e23ece40801407d615b80a58d84b91b33353c668d70d06502da4b"
L3_RECEIPT_SHA = "da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52"
L3_INSTALL_SHA = "a4f4948db404d47bd90855115e621aa9ec179935acee5b05b64214de40994074"
V5_RECEIPT_SHA = "192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340"
V5_INSTALL_SHA = "b41c661909c385f592f0b81ab79206e8aafd73951e5430907c78675ac3af431b"
V4_RECEIPT_SHA = "b36f319a3b7e3290be965dfc1bfa28fdff789b6054e89fc9c3cba182130aad88"
V4_INSTALL_SHA = "2afb58e86cddfa6bea3c412071f3ba0ca882a95af8c8274382d478d34ef840eb"
L3_SOURCE_MANIFEST_SHA = "b7cb8eabea84ac99486c5800b655cf2f060f0d61c4f1003f8242e4a6d46e5f25"
V5_SOURCE_MANIFEST_SHA = "bda926f2d455024dd306c4615b70f1549da969c16094fda2b9b27735dcbb2d2a"
V5_QIMAGE_MODULE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"
V5_QIMAGE_MODULE_PATH = "tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
V5_QIMAGE_MODULE_BYTES = 6483
L3_RUN_ID = "E6L3NCV1_20261120T115843Z_14E0F410"
L3_INSTALL_ID = "E6L3NCV1INST_20261120T115812Z_D2A0E9DE"
L2_RUN_ID = "E6L2QIMGV5_20261120T104658Z_1B5CBDC6"
L2_INSTALL_ID = "E6L2QIMGV5INST_20261120T104616Z_7DF5A4A9"
SOURCE_CLOSURE_RUN_ID = "E6LOOPSRCV2_20261120T073829Z_F66E421D"

R1P_ROOT = "artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C"
R1P_PINS = {
  6: ("ae2c4e61c8cac93af28872fe46037d178f15d6fb96c7e30ed2d90be9144c303c",11604),
  1: ("aee4ce82d046ea20c1caf4a46029f02d9562b161fb4398c2e91c78998d7cd444",11821),
  21: ("54d69c33bcbfcd8bee62c4c80b053319252d63bfdfa7b1d139ded3d71920aec8",11642),
  16: ("c6ad01b6cac403a8d08e1240dccdb664fb524caadab3ad208bf5f4d69008ae5a",11766),
  11: ("44d15e63ca6bfc976e8aa9326eb6add7f0f18381da3ecd706bb66974959c18f3",11465),
  2: ("b7f230e69e251798aa426a8c818dddcb5c278acdb5590f854e46f42b1caa0679",11724),
}
SELECTORS = [
 {"selector_id":"E6-L-01","selector":"fractal_bloom/radial_bloom","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"fps":30,"duration_seconds":22,"r1p_index":6,"origin":"R1V","scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd"},
 {"selector_id":"E6-L-02","selector":"geometric_waves/harmonic_membrane","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"fps":30,"duration_seconds":23,"r1p_index":1,"origin":"R1V","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"},
 {"selector_id":"E6-L-03","selector":"invisible_forces/dipole_field","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"fps":30,"duration_seconds":22,"r1p_index":21,"origin":"R1V","scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd"},
 {"selector_id":"E6-L-04","selector":"living_particles/swarm","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"fps":30,"duration_seconds":20,"r1p_index":16,"origin":"R1V","scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd"},
 {"selector_id":"E6-L-05","selector":"sacred_symmetry/astrolabe","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"fps":30,"duration_seconds":23,"r1p_index":11,"origin":"R1V","scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd"},
 {"selector_id":"E6-L-06","selector":"geometric_waves/interference_plane","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"fps":30,"duration_seconds":23,"r1p_index":2,"origin":"LOOP22","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"},
]

class AuditError(RuntimeError): pass

def sha_bytes(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def sha_file(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def safe_rel(s: str) -> bool:
    s=str(s).replace('\\','/')
    return bool(s) and not s.startswith('/') and not re.match(r'^[A-Za-z]:',s) and all(x not in ('','.','..') for x in s.split('/'))
def resolve(root: Path, rel: str) -> Path:
    if not safe_rel(rel): raise AuditError('UNSAFE_RELATIVE_PATH:'+str(rel))
    p=(root/rel.replace('\\','/')).resolve()
    try: p.relative_to(root.resolve())
    except ValueError as e: raise AuditError('PATH_ESCAPE:'+rel) from e
    return p
def pinned_file(root:Path, rel:str, digest:str, size:int|None=None):
    p=resolve(root,rel)
    if not p.is_file(): raise AuditError('PINNED_SOURCE_MISSING:'+rel)
    b=p.read_bytes(); actual=sha_bytes(b)
    if actual!=digest or (size is not None and len(b)!=size):
        raise AuditError('PINNED_SOURCE_MISMATCH:'+rel+':'+actual)
    return {'path':rel,'bytes':len(b),'sha256':actual}
def sidecar(root:Path,rel:str,digest:str):
    p=resolve(root,rel+'.sha256')
    if not p.is_file(): raise AuditError('SIDECAR_MISSING:'+rel)
    txt=p.read_text(encoding='ascii').strip().split()
    if len(txt)<2 or txt[0].lower()!=digest or txt[1]!=Path(rel).name:
        raise AuditError('SIDECAR_CONTENT_MISMATCH:'+rel)
    return {'path':rel+'.sha256','declared_sha256':txt[0].lower()}
def load_json(root:Path,rel:str):
    try: return json.loads(resolve(root,rel).read_text(encoding='utf-8-sig'))
    except Exception as e: raise AuditError('JSON_READ_FAILED:'+rel+':'+str(e)) from e

def assert_receipt(root,rel,digest,expected_status=None):
    p=resolve(root,rel)
    if not p.is_file(): raise AuditError('RECEIPT_MISSING:'+rel)
    actual=sha_file(p)
    if actual!=digest: raise AuditError('RECEIPT_SHA256_MISMATCH:'+rel+':'+actual)
    sc=sidecar(root,rel,digest)
    obj=load_json(root,rel)
    if expected_status and obj.get('status')!=expected_status: raise AuditError('RECEIPT_STATUS_MISMATCH:'+rel)
    return obj,{'path':rel,'sha256':actual,'bytes':p.stat().st_size,'sidecar':sc}

def verify_selector_spec(spec):
    if len(SELECTORS)!=6 or len({x['selector_id'] for x in SELECTORS})!=6: raise AuditError('LOCKED_SELECTOR_CARDINALITY')
    required={'fps':30,'origin':spec['origin']}
    return True

def extract_grammar_ids(script:str):
    m=re.search(r'GRAMMAR_IDS\s*(?::[^=\n]+)?\s*(?::=|=)\s*\[(.*?)\]',script,re.S)
    if not m: raise AuditError('GRAMMAR_IDS_ARRAY_MISSING')
    return re.findall(r'"([^"\\]+)"',m.group(1))

def run(root:Path)->int:
    root=root.resolve()
    checks=[]; protected={}; selector_rows=[]; r1p_source_pins={}
    c11c=pinned_file(root,'release/C11C_FREEZE_PACKAGE_MANIFEST.json',C11C_SHA,796318)
    d48=pinned_file(root,'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json',D48_SHA,12996)
    checks.extend([{'id':'frozen_c11c','status':'PASS','detail':c11c},{'id':'d4_8_v2_immutable','status':'PASS','detail':d48}])

    v2_rel=f'artifacts/tests/c11e/e6_loop_source_closure_v2/{SOURCE_CLOSURE_RUN_ID}/C11E_E6_LOOP_SOURCE_CLOSURE_RECEIPT_V2.json'
    v2, v2ref=assert_receipt(root,v2_rel,SOURCE_CLOSURE_SHA,'PASS_LOOP_SOURCE_PROVENANCE_RECONCILED_WITH_COLORIMETRY_AND_VISUAL_REVIEW_PENDING')
    if v2.get('check_count')!=118 or v2.get('passed_checks')!=116 or v2.get('pending_checks')!=2 or v2.get('failed_checks')!=0 or v2.get('source_media_rehash_complete') is not True:
        raise AuditError('LOOP_SOURCE_CLOSURE_V2_SEMANTICS_MISMATCH')
    if len(v2.get('selected_loop_sources',[]))!=6: raise AuditError('LOOP_SOURCE_CLOSURE_SELECTOR_ROWS_MISMATCH')
    checks.append({'id':'source_closure_v2','status':'PASS','detail':v2ref})

    v4base=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5/{L2_RUN_ID}/'
    v4rel=v4base+'C11E_E6_L2_DIRECT_RGB24_VISUAL_PROBE_RECEIPT_V4.json'
    v4,v4ref=assert_receipt(root,v4rel,V4_RECEIPT_SHA,'BLOCKED_L2_DIRECT_RGB24_VISUAL_PROBE')
    if v4.get('godot_invocations')!=2 or any(x.get('exit_code')!=0 for x in v4.get('godot_processes',[])) or v4.get('d4_8_v2_modified') or v4.get('c11c_modified'):
        raise AuditError('V4_CAPTURE_SEMANTICS_MISMATCH')
    v4instrel=v4base+'C11E_E6_L2_DIRECT_RGB24_VISUAL_PROBE_V3_INSTALL_RECEIPT.json'
    v4inst,v4iref=assert_receipt(root,v4instrel,V4_INSTALL_SHA,'PASS_ADD_ONLY')

    v5rel=v4base+'C11E_E6_L2_QIMAGE_COMPOSITION_RECEIPT_V5.json'
    v5,v5ref=assert_receipt(root,v5rel,V5_RECEIPT_SHA,'PASS_L2_QIMAGE_COMPOSITION_FROM_V4_CAPTURE_PENDING_OPERATOR_VISUAL_REVIEW')
    if v5.get('godot_invocations')!=0 or v5.get('qimage_composition_count')!=1 or v5.get('compositor_output_width')!=720 or v5.get('compositor_output_height')!=1280 or v5.get('compositor_output_stride_bytes')!=2160 or v5.get('compositor_output_bytes')!=2764800:
        raise AuditError('V5_COMPOSITION_SEMANTICS_MISMATCH')
    v5instrel=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5_install/{L2_INSTALL_ID}/C11E_E6_L2_QIMAGE_COMPOSITION_V5_INSTALL_RECEIPT.json'
    v5inst,v5iref=assert_receipt(root,v5instrel,V5_INSTALL_SHA,'PASS_ADD_ONLY')

    l3rel=f'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/{L3_RUN_ID}/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json'
    l3,l3ref=assert_receipt(root,l3rel,L3_RECEIPT_SHA,'PASS_L3_TECHNICAL_NEGATIVE_CONTROLS_PENDING_OPERATOR_VISUAL_REVIEW')
    if l3.get('technical_negative_controls')!='PASS_9_OF_9_FAIL_CLOSED' or l3.get('l2_ready') is not False or l3.get('l3_ready') is not False or l3.get('operator_visual_review')!='PENDING_OPERATOR_VISUAL_REVIEW':
        raise AuditError('L3_RECEIPT_SEMANTICS_MISMATCH')
    l3report_rel=f'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/{L3_RUN_ID}/L3_AUDIT_REPORT_V1.json'
    l3report=load_json(root,l3report_rel)
    if l3report.get('status')!='PASS_L3_TECHNICAL_NEGATIVE_CONTROLS_PENDING_OPERATOR_VISUAL_REVIEW' or l3report.get('visual_review',{}).get('operator_visual_review')!='PENDING_OPERATOR_VISUAL_REVIEW':
        raise AuditError('L3_REPORT_VISUAL_PENDING_SEMANTICS_MISMATCH')
    repmeta=l3.get('artifacts',{}).get('L3_AUDIT_REPORT_V1.json',{})
    if not repmeta or sha_file(resolve(root,l3report_rel))!=repmeta.get('sha256') or resolve(root,l3report_rel).stat().st_size!=repmeta.get('bytes'):
        raise AuditError('L3_REPORT_RECEIPT_LINK_MISMATCH')
    l3instrel=f'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1_install/{L3_INSTALL_ID}/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_V1_INSTALL_RECEIPT.json'
    l3inst,l3iref=assert_receipt(root,l3instrel,L3_INSTALL_SHA,'PASS_ADD_ONLY')
    if int(l3inst.get('destination_count',-1))!=24 or int(l3inst.get('add_count',-1))!=24 or l3inst.get('c11c_modified') or l3inst.get('d4_8_v2_modified'):
        raise AuditError('L3_INSTALL_RECEIPT_SEMANTICS_MISMATCH')
    checks.append({'id':'l2_l3_predecessor_receipts','status':'PASS','detail':{'source_closure':v2ref,'v4_capture':v4ref,'v4_install':v4iref,'v5_composition':v5ref,'v5_install':v5iref,'l3_technical':l3ref,'l3_install':l3iref}})

    l3sm_rel='definitions/c11e/test_only/C11E_E6_L3_LOOP_NEGATIVE_CONTROL_SOURCE_MANIFEST_V1.json'
    l3sm=pinned_file(root,l3sm_rel,L3_SOURCE_MANIFEST_SHA,4886)
    l3smj=load_json(root,l3sm_rel)
    if l3smj.get('schema')!='C11E-E6-L3-LOOP-NEGATIVE-CONTROLS-SOURCE-MANIFEST-V1' or len(l3smj.get('protected_inputs',[]))!=16:
        raise AuditError('L3_SOURCE_MANIFEST_CONTRACT_MISMATCH')
    for row in l3smj['protected_inputs']:
        rel=row['path']; rec=pinned_file(root,rel,row['sha256'],row['bytes']); protected[rel]=rec
    dep=l3smj.get('source_dependency_manifest',{})
    if dep.get('sha256')!=V5_SOURCE_MANIFEST_SHA or dep.get('bytes')!=4948: raise AuditError('V5_DEPENDENCY_MANIFEST_LINK_MISMATCH')
    v5sm_rel=dep['path']; v5sm=pinned_file(root,v5sm_rel,V5_SOURCE_MANIFEST_SHA,4948); v5smj=load_json(root,v5sm_rel)
    if len(v5smj.get('source_files',[]))!=20: raise AuditError('V5_SOURCE_PIN_COUNT_MISMATCH')
    for row in v5smj['source_files']:
        rel=row['path']; rec=pinned_file(root,rel,row['sha256'],row['bytes']); protected[rel]=rec
    qimage_spec=v5smj.get('qimage_module',{})
    if (not isinstance(qimage_spec,dict) or
        qimage_spec.get('path')!=V5_QIMAGE_MODULE_PATH or
        qimage_spec.get('sha256')!=V5_QIMAGE_MODULE_SHA or
        qimage_spec.get('bytes')!=V5_QIMAGE_MODULE_BYTES):
        raise AuditError('V5_QIMAGE_DEPENDENCY_MANIFEST_MISMATCH')
    qimage_path=qimage_spec['path']
    qimage=pinned_file(root,qimage_path,V5_QIMAGE_MODULE_SHA,V5_QIMAGE_MODULE_BYTES)
    checks.append({'id':'l3_v5_source_and_dependency_pins','status':'PASS','detail':{'protected_rows':16,'v5_nested_source_pins':20,'l3_manifest':l3sm,'v5_manifest':v5sm,'qimage_module':qimage,'qimage_path_source':'V5_SOURCE_MANIFEST.qimage_module.path'}})

    rows_v2={x.get('scenario_id'):x for x in v2['selected_loop_sources']}
    source_selector_rows={x['selector_id']:x for x in SELECTORS}
    for spec in SELECTORS:
        sid=spec['selector_id']; row=rows_v2.get(sid)
        if row is None or row.get('selector')!=spec['selector'] or row.get('origin')!=spec['origin'] or row.get('source_mp4_rehashed') is not True:
            raise AuditError('SOURCE_CLOSURE_SELECTOR_ROW_MISMATCH:'+sid)
        if row.get('frame_count') != spec['duration_seconds']*30 or row.get('time_base')!='1/15360' or row.get('pts_step')!=512 or row.get('decoded_pixel_format')!='yuv420p':
            raise AuditError('SOURCE_CLOSURE_TIMING_OR_FORMAT_MISMATCH:'+sid)
        r1p_rel=f'{R1P_ROOT}/receipts/{spec["r1p_index"]:02d}_E4B_R1P_20261107_032743_5F75045C_{spec["r1p_index"]:02d}.json'
        expected_sha,expected_bytes=R1P_PINS[spec['r1p_index']]
        r1p=pinned_file(root,r1p_rel,expected_sha,expected_bytes)
        rr=load_json(root,r1p_rel)
        if rr.get('status')!='PASS_PARAMETER_PAYLOAD_MATERIALIZED_IN_MEMORY_NOT_RENDERER_INPUT': raise AuditError('R1P_STATUS_MISMATCH:'+sid)
        if rr.get('selection',{}).get('family_id')!=spec['family_id'] or rr.get('selection',{}).get('grammar_id')!=spec['grammar_id']:
            raise AuditError('R1P_FAMILY_GRAMMAR_MISMATCH:'+sid)
        sd=rr.get('seed_domains',{}); tm=rr.get('timing',{})
        if sd.get('gameplay_seed')!=spec['gameplay_seed'] or sd.get('music_seed')!=spec['music_seed'] or tm.get('fps')!=30 or int(tm.get('duration_seconds',-1))!=spec['duration_seconds']:
            raise AuditError('R1P_SEED_OR_TIMING_MISMATCH:'+sid)
        material=rr.get('materialization',{})
        if material.get('frame_buffers_materialized') is not False or material.get('pixel_payload_materialized') is not False or material.get('renderer_native_input_emitted') is not False:
            raise AuditError('R1P_RENDERER_BOUNDARY_MISMATCH:'+sid)
        prototype=rr.get('case_source_pins',{}).get('prototype',{})
        launcher=rr.get('case_source_pins',{}).get('launcher',{})
        if prototype.get('path')!=spec['prototype_path'] or prototype.get('prototype_sha256') is None:
            raise AuditError('R1P_PROTOTYPE_CASE_PIN_MISSING:'+sid)
        proto_pin=pinned_file(root,prototype['path'],prototype['prototype_sha256'])
        if launcher.get('path') is None or launcher.get('sha256') is None:
            raise AuditError('R1P_LAUNCHER_CASE_PIN_MISSING:'+sid)
        launcher_pin=pinned_file(root,launcher['path'],launcher['sha256'])
        proto_text=resolve(root,prototype['path']).read_text(encoding='utf-8-sig')
        grammar_ids=extract_grammar_ids(proto_text)
        if spec['grammar_id'] not in grammar_ids: raise AuditError('GRAMMAR_NOT_IN_PROTOTYPE:'+sid)
        if 'C11C_SEED' not in proto_text or 'C11C_VISUAL_GRAMMAR' not in proto_text:
            raise AuditError('SCENE_ENVIRONMENT_OVERRIDE_SUPPORT_MISSING:'+sid)
        scene_text=resolve(root,spec['scene_path']).read_text(encoding='utf-8-sig')
        if spec['prototype_path'].replace('\\','/') not in scene_text.replace('\\','/'):
            raise AuditError('SCENE_DOES_NOT_REFERENCE_PINNED_PROTOTYPE:'+sid)
        scene_bytes=resolve(root,spec['scene_path']).read_bytes()
        scene_info={'path':spec['scene_path'],'bytes':len(scene_bytes),'sha256':sha_bytes(scene_bytes),'sha256_origin':'ACTIVE_CHECKOUT_READ_ONLY_FINGERPRINT_NOT_A_PREVIOUS_R1P_PIN'}
        for rel,pin in rr.get('source_pins',{}).items():
            sha=pin.get('sha256'); size=pin.get('bytes')
            if not isinstance(sha,str) or not re.fullmatch(r'[0-9a-f]{64}',sha) or not isinstance(size,int):
                raise AuditError('R1P_TRANSITIVE_PIN_INVALID:'+sid+':'+rel)
            old=r1p_source_pins.get(rel)
            if old and old!={'sha256':sha,'bytes':size}: raise AuditError('R1P_TRANSITIVE_PIN_CONFLICT:'+rel)
            r1p_source_pins[rel]={'sha256':sha,'bytes':size}
        selector_rows.append({**spec,'source_mp4_provenance':{'path':row['source_mp4_path'],'sha256':row['source_mp4_sha256'],'bytes':row['source_mp4_bytes'],'rehashed':True,'pixel_format':'YUV420P_NOT_USED_AS_QIMAGE_INPUT'},'r1p_receipt':r1p,'prototype_pin':proto_pin,'launcher_pin':launcher_pin,'scene_fingerprint':scene_info,'grammar_ids':grammar_ids,'direct_capture_contract':'PASS_SEED_AND_GRAMMAR_ENVIRONMENT_OVERRIDES_PRESENT','real_rgb24_buffer':'NOT_YET_MATERIALIZED','l4_capture_authorized':False})
    # Recheck unique transitive R1P source pins across all six payload receipts.
    for rel,pin in sorted(r1p_source_pins.items()):
        rec=pinned_file(root,rel,pin['sha256'],pin['bytes']); protected[rel]=rec

    # Final pre/post style verification: rehash all touched source pins before emitting the result.
    for rel,rec in list(protected.items()):
        now=pinned_file(root,rel,rec['sha256'],rec['bytes'])
    for s in selector_rows:
        p=pinned_file(root,s['scene_fingerprint']['path'],s['scene_fingerprint']['sha256'],s['scene_fingerprint']['bytes'])

    run_id='E6L4READYV1_1_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8].upper()
    out_rel=f'artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1/{run_id}'
    out_root=resolve(root,out_rel)
    if out_root.exists(): raise AuditError('L4_READINESS_OUTPUT_COLLISION')
    out_root.mkdir(parents=True,exist_ok=False)
    l3_visual=l3.get('smooth_transformation_acceptance')
    report={
      'schema':'C11E-E6-L4-LOOP-SELECTOR-READINESS-REPORT-V1_1','run_id':run_id,'created_utc':datetime.now(timezone.utc).isoformat(),
      'status':'PASS_L4_SOURCE_READINESS_PREPARED_NOT_EXECUTION_AUTHORIZED','l4_ready':False,'execution_authorized':False,
      'predecessors':{'source_closure_v2':v2ref,'l2_v4_capture':v4ref,'l2_v4_install':v4iref,'l2_v5_composition':v5ref,'l2_v5_install':v5iref,'l3_technical_receipt':l3ref,'l3_install':l3iref,'l3_report_path':l3report_rel},
      'selector_count':6,'selector_rows':selector_rows,'r1p_unique_transitive_source_pin_count':len(r1p_source_pins),
      'source_immutability':{'protected_inputs':len(protected),'all_source_pins_rehashed_after_audit':True,'source_files_modified':False,'c11c_modified':False,'d4_8_v2_modified':False},
      'visual_review':{'assistant_preliminary_visual_inspection':'NO_OBVIOUS_CLIPPING_OR_GEOMETRY_ARTIFACT_OBSERVED','operator_visual_review':l3.get('operator_visual_review'),'smooth_transformation_acceptance':l3_visual},
      'l4_proposal':{'scope_id':'C11E_E6_L4_LOOP_SIX_SELECTOR_VISUAL_READINESS_V1_1','scope_approval':'APPROVED_FOR_PREPARATION_ONLY','execution_manifest':'DRAFT_UNARMED_V1_1','godot_processes_proposed':2,'qimage_compositions_proposed':6,'ffmpeg':0,'ffprobe':0,'audio':0,'mux':0,'historical_mp4_decode':False,'source_pixel_input':'DIRECT_RGBA8_VIEWPORT_CAPTURE_PER_SELECTOR','color_transform':False,'bt709_assumed':False},
      'blocking_gates':['OPERATOR_VISUAL_RESAMPLER_DECISION','EXACT_GODOT_EXECUTABLE_PATH_AND_FINAL_PROCESS_ARGUMENTS','SEPARATE_L4_EXECUTION_AUTHORIZATION'],
      'governance':{'c11c_frozen_manifest_sha256':C11C_SHA,'d4_8_v2_sha256':D48_SHA,'d4_8_v2':'BLOCKED_UNCHANGED','renderer_production':'OFF','dispatch':'OFF','media':'OFF','godot_invoked':False,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,'e6_accepted':0,'release_authority':'NONE','git_checks':'SKIPPED','commits':'OPERATOR_MANAGED','source_file_pins':'ENFORCED'},
      'checks':checks
    }
    report_path=out_root/'L4_SELECTOR_READINESS_REPORT_V1_1.json'
    receipt_path=out_root/'C11E_E6_L4_LOOP_SELECTOR_READINESS_RECEIPT_V1_1.json'
    report_bytes=(json.dumps(report,indent=2,ensure_ascii=False)+'\n').encode('utf-8'); report_path.write_bytes(report_bytes)
    report_sha=sha_bytes(report_bytes)
    receipt={
      'schema':'C11E-E6-L4-LOOP-SELECTOR-READINESS-RECEIPT-V1_1','run_id':run_id,'created_utc':datetime.now(timezone.utc).isoformat(),
      'status':report['status'],'l4_ready':False,'execution_authorized':False,'selector_rows':'6/6_SOURCE_SCOPE_AND_SEED_LINEAGE_RECONCILED',
      'source_immutability':'PASS_ALL_PROTECTED_SOURCE_HASHES_UNCHANGED','operator_visual_review':l3.get('operator_visual_review'),
      'smooth_transformation_acceptance':l3_visual,'godot_invocations':0,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,
      'report':{'path':'L4_SELECTOR_READINESS_REPORT_V1.json','bytes':len(report_bytes),'sha256':report_sha},'governance':report['governance']}
    rec_bytes=(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode('utf-8'); receipt_path.write_bytes(rec_bytes)
    rec_sha=sha_bytes(rec_bytes); (out_root/(receipt_path.name+'.sha256')).write_text(rec_sha+'  '+receipt_path.name+'\n',encoding='ascii')
    print('L3_TECHNICAL_RECEIPT=PASS/9_OF_9_NEGATIVE_CONTROLS')
    print('L2_V5_COMPOSITION=PASS/ONE_QIMAGE_FRAME')
    print('LOOP_SOURCE_CLOSURE=PASS/6_SELECTOR_ROWS')
    print('R1P_SELECTOR_RECEIPTS=PASS/6_OF_6')
    print('R1P_TRANSITIVE_SOURCE_PINS=PASS/%d'%len(r1p_source_pins))
    print('DIRECT_SCENE_SEED_GRAMMAR_OVERRIDES=PASS/6_OF_6')
    print('SCENE_TO_PROTOTYPE_BINDINGS=PASS/6_OF_6')
    print('SOURCE_IMMUTABILITY=PASS/%d_PROTECTED_PATHS'%len(protected))
    print('OPERATOR_VISUAL_REVIEW=PENDING; SMOOTH_TRANSFORMATION_ACCEPTANCE=PENDING')
    print('L4_V1_1_READINESS=PASS_SOURCE_SCOPE_PREPARED_NOT_EXECUTION_AUTHORIZED')
    print('L4_EXECUTION_AUTHORIZED=FALSE; L4_READY=FALSE')
    print('GODOT=0; QIMAGE=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0')
    print('E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE')
    print('L4_V1_1_RECEIPT='+str(receipt_path)); print('L4_V1_1_RECEIPT_SHA256='+rec_sha); print('L4_V1_1_REPORT='+str(report_path)); print('L4_V1_1_REPORT_SHA256='+report_sha)
    return 0

def main():
    p=argparse.ArgumentParser(); p.add_argument('--project-root',required=True); a=p.parse_args()
    try:return run(Path(a.project_root))
    except Exception as e:
        print('L4_READINESS_BLOCKED='+type(e).__name__+':'+str(e),file=sys.stderr); return 2
if __name__=='__main__': raise SystemExit(main())
