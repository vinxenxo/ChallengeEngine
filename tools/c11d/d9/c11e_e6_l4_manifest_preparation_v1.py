#!/usr/bin/env python3
"""Read-only audit for the accepted L2/L3 resampler decision and L4 manifest preparation."""
from __future__ import annotations
import argparse, hashlib, json, re, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
DECISION_SHA = "f2aee8bf32e0c5931ffaa95609bca8434d00d15d8129bc70ddb43681d5ee655a"
MANIFEST_SHA = "2b6c8068271e0d987f18a86640fffba515c78c04840caf5eebe5b186b993cd14"
POLICY_SHA = "fc7e72b50ac4f7853c526c542676675086d91da315c26fb7391df2852f6f7122"
L4_INSTALL_SHA = "d3146f2cc7460a1bb6f455f4bdde95634bac36030c6c933c7669ae33ca6488c7"
L4_RECEIPT_SHA = "6e80c6a2bbf55a9358a999e32177c3a8ee225d7dda6b34d2b8b8eec6d020895f"
L4_REPORT_SHA = "683b19049058ed672d9a07b587537ff49fee7c91b48db36e4a185c491aeb1e9e"
L3_RECEIPT_SHA = "da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52"
L2_RECEIPT_SHA = "192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340"
SOURCE_CLOSURE_SHA = "4763bf2e9b7e23ece40801407d615b80a58d84b91b33353c668d70d06502da4b"
QIMAGE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"
QIMAGE_PATH = "tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
DECISION_PATH = "definitions/c11e/test_only/C11E_E6_L3_OPERATOR_VISUAL_RESAMPLER_DECISION_V2.json"
MANIFEST_PATH = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_2.json"
POLICY_PATH = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V1_2.json"
L4_RUN_ID = "E6L4READYV1_1_20261120T183329Z_AC1A17CC"
L4_INSTALL_ID = "E6L4READYV1_1INST_20261120T183306Z_82FB3934"
L3_RUN_ID = "E6L3NCV1_20261120T115843Z_14E0F410"
L2_RUN_ID = "E6L2QIMGV5_20261120T104658Z_1B5CBDC6"
SRC_RUN_ID = "E6LOOPSRCV2_20261120T073829Z_F66E421D"
SELECTOR_IDS = ["E6-L-01","E6-L-02","E6-L-03","E6-L-04","E6-L-05","E6-L-06"]
EXPECTED_SELECTORS = [
 {"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"duration_seconds":22,"fps":30,"r1p_index":6,"origin":"R1V","scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd"},
 {"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"duration_seconds":23,"fps":30,"r1p_index":1,"origin":"R1V","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"},
 {"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"duration_seconds":22,"fps":30,"r1p_index":21,"origin":"R1V","scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd"},
 {"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"duration_seconds":20,"fps":30,"r1p_index":16,"origin":"R1V","scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd"},
 {"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"duration_seconds":23,"fps":30,"r1p_index":11,"origin":"R1V","scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd"},
 {"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"duration_seconds":23,"fps":30,"r1p_index":2,"origin":"LOOP22","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"},
]
class AuditError(RuntimeError): pass

def sha_bytes(b: bytes)->str: return hashlib.sha256(b).hexdigest()
def sha_file(p: Path)->str:
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
 return h.hexdigest()
def safe_rel(s:str)->bool:
 s=str(s).replace('\\','/')
 return bool(s) and not s.startswith('/') and not re.match(r'^[A-Za-z]:',s) and all(x not in ('','.','..') for x in s.split('/'))
def resolve(root:Path,rel:str)->Path:
 if not safe_rel(rel): raise AuditError('UNSAFE_RELATIVE_PATH:'+rel)
 p=(root/rel.replace('\\','/')).resolve()
 try:p.relative_to(root.resolve())
 except ValueError as e:raise AuditError('PATH_ESCAPE:'+rel) from e
 return p
def pin(root:Path,rel:str,digest:str,size:int|None=None)->dict:
 p=resolve(root,rel)
 if not p.is_file():raise AuditError('PINNED_SOURCE_MISSING:'+rel)
 actual=sha_file(p); n=p.stat().st_size
 if actual!=digest or (size is not None and n!=size):raise AuditError('PINNED_SOURCE_MISMATCH:'+rel+':'+actual+':'+str(n))
 return {'path':rel,'sha256':actual,'bytes':n}
def json_file(root:Path,rel:str)->dict:
 try:return json.loads(resolve(root,rel).read_text(encoding='utf-8-sig'))
 except Exception as e:raise AuditError('JSON_INVALID:'+rel+':'+str(e)) from e
def verify_predecessor(root:Path,rel:str,digest:str,expected_status:str|None=None)->dict:
 info=pin(root,rel,digest)
 obj=json_file(root,rel)
 if expected_status and obj.get('status')!=expected_status:raise AuditError('PREDECESSOR_STATUS_MISMATCH:'+rel)
 return {**info,'status':obj.get('status')}
def audit(root:Path)->dict:
 root=root.resolve(); checks=[]; protected=[]
 checks.append({'id':'c11c_freeze','result':pin(root,'release/C11C_FREEZE_PACKAGE_MANIFEST.json',C11C_SHA,796318)})
 checks.append({'id':'d4_8_v2_unchanged','result':pin(root,'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json',D48_SHA,12996)})
 l4base=f'artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1/{L4_RUN_ID}/'
 l4rec=verify_predecessor(root,l4base+'C11E_E6_L4_LOOP_SELECTOR_READINESS_RECEIPT_V1_1.json',L4_RECEIPT_SHA,'PASS_L4_SOURCE_READINESS_PREPARED_NOT_EXECUTION_AUTHORIZED')
 l4obj=json_file(root,l4base+'C11E_E6_L4_LOOP_SELECTOR_READINESS_RECEIPT_V1_1.json')
 if l4obj.get('l4_ready') is not False or l4obj.get('execution_authorized') is not False or l4obj.get('godot_invocations')!=0 or l4obj.get('qimage_compositions')!=0:raise AuditError('L4_V1_1_RECEIPT_SCOPE_MISMATCH')
 checks.append({'id':'l4_v1_1_readiness_receipt','result':l4rec})
 l4report=pin(root,l4base+'L4_SELECTOR_READINESS_REPORT_V1_1.json',L4_REPORT_SHA)
 l4report_obj=json_file(root,l4base+'L4_SELECTOR_READINESS_REPORT_V1_1.json')
 if l4report_obj.get('selector_count')!=6 or l4report_obj.get('r1p_unique_transitive_source_pin_count')!=30 or l4report_obj.get('source_immutability',{}).get('protected_inputs')!=59 or l4report_obj.get('l4_ready') is not False:raise AuditError('L4_V1_1_REPORT_SEMANTICS_MISMATCH')
 checks.append({'id':'l4_v1_1_report','result':l4report})
 l4inst_rel=f'artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1_install/{L4_INSTALL_ID}/C11E_E6_L4_LOOP_SELECTOR_READINESS_V1_1_INSTALL_RECEIPT.json'
 checks.append({'id':'l4_v1_1_install_receipt','result':pin(root,l4inst_rel,L4_INSTALL_SHA)})
 l3rel=f'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/{L3_RUN_ID}/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json'
 checks.append({'id':'l3_technical_receipt','result':verify_predecessor(root,l3rel,L3_RECEIPT_SHA)})
 l2base=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5/{L2_RUN_ID}/'
 checks.append({'id':'l2_v5_composition_receipt','result':verify_predecessor(root,l2base+'C11E_E6_L2_QIMAGE_COMPOSITION_RECEIPT_V5.json',L2_RECEIPT_SHA)})
 src_rel=f'artifacts/tests/c11e/e6_loop_source_closure_v2/{SRC_RUN_ID}/C11E_E6_LOOP_SOURCE_CLOSURE_RECEIPT_V2.json'
 checks.append({'id':'loop_source_closure_v2','result':verify_predecessor(root,src_rel,SOURCE_CLOSURE_SHA)})
 # Exact reviewed image bytes are bound to the operator decision.
 decision=json_file(root,DECISION_PATH)
 decision_pin=pin(root,DECISION_PATH,DECISION_SHA)
 if decision.get('decision')!='ACCEPT_SMOOTH_TRANSFORMATION' or decision.get('status')!='ACCEPTED_VISUAL_RESAMPLER_ONLY' or decision.get('effects',{}).get('l4_execution_authorized') is not False:raise AuditError('OPERATOR_VISUAL_DECISION_INVALID')
 if decision.get('review_scope',{}).get('qimage_composition_receipt_sha256')!=L2_RECEIPT_SHA:raise AuditError('DECISION_NOT_BOUND_TO_L2_V5_RECEIPT')
 for item in decision['review_scope']['reviewed_images']:
  checks.append({'id':'reviewed_image_'+item['role'].replace(' ','_'),'result':pin(root,item['path'],item['sha256'],item['bytes'])})
 checks.append({'id':'operator_visual_decision','result':decision_pin})
 # L2/L3/R1P/QImage immutable sources are independently anchored by their existing receipts.
 checks.append({'id':'qimage_nested_module','result':pin(root,QIMAGE_PATH,QIMAGE_SHA,6483)})
 # Validate the accepted V1.1 readiness implementation is still the exact audited source.
 checks.append({'id':'l4_v1_1_auditor_source','result':pin(root,'tools/c11d/d9/c11e_e6_l4_loop_selector_readiness_v1_1.py','0377216d81d151f28d3c8e2f9efbc137f3b1137f2343393d65b0937ac99383e7')})
 manifest=json_file(root,MANIFEST_PATH); m_pin=pin(root,MANIFEST_PATH,MANIFEST_SHA)
 if manifest.get('execution_authorized') is not False or manifest.get('status')!='DRAFT_UNARMED_VISUAL_RESAMPLER_ACCEPTED_EXECUTOR_AND_TOOLCHAIN_PINS_PENDING':raise AuditError('L4_MANIFEST_NOT_FAIL_CLOSED')
 if manifest.get('approval',{}).get('l2_l3_visual_resampler',{}).get('decision_record_sha256')!=DECISION_SHA:raise AuditError('MANIFEST_DECISION_PIN_MISMATCH')
 if manifest.get('executor',{}).get('status')!='NOT_IMPLEMENTED_NOT_PINNED':raise AuditError('EXECUTOR_PENDING_STATUS_MISSING')
 if manifest.get('tool_identity',{}).get('godot',{}).get('executable_path') is not None:raise AuditError('GODOT_PATH_MUST_REMAIN_UNRESOLVED')
 if manifest.get('approval',{}).get('successor_policy')!='DRAFT_NOT_APPROVED':raise AuditError('SUCCESSOR_POLICY_MUST_REMAIN_UNAPPROVED')
 if manifest.get('approval',{}).get('operator_execution_authorization')!='NOT_GRANTED':raise AuditError('EXECUTION_AUTHORIZATION_MUST_REMAIN_NOT_GRANTED')
 if manifest.get('selectors')!=EXPECTED_SELECTORS:raise AuditError('SIX_SELECTOR_MATRIX_MISMATCH')
 if manifest.get('process_budget',{}).get('godot_total_max')!=2 or manifest.get('process_budget',{}).get('qimage_compositions_max')!=6:raise AuditError('L4_PROCESS_BUDGET_MISMATCH')
 checks.append({'id':'l4_execution_manifest_draft','result':m_pin})
 policy=json_file(root,POLICY_PATH); p_pin=pin(root,POLICY_PATH,POLICY_SHA)
 if policy.get('execution_authorized') is not False or policy.get('status')!='DRAFT_UNARMED_NOT_APPROVED' or policy.get('approval')!='NOT_GRANTED':raise AuditError('SUCCESSOR_POLICY_MUST_REMAIN_UNAPPROVED')
 if policy.get('d4_8_v2_sha256')!=D48_SHA:raise AuditError('SUCCESSOR_POLICY_D48_REFERENCE_MISMATCH')
 checks.append({'id':'l4_successor_policy_draft','result':p_pin})
 protected_paths=[x['result']['path'] for x in checks if x.get('result',{}).get('path')]
 # Final source rehash before writing the report: no predecessor is modified.
 for rel in protected_paths:
  p=resolve(root,rel); actual=sha_file(p)
  expected=next(x['result']['sha256'] for x in checks if x.get('result',{}).get('path')==rel)
  if actual!=expected:raise AuditError('POST_AUDIT_SOURCE_CHANGE:'+rel)
 run_id='E6L4PREPV1_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8].upper()
 out_rel=f'artifacts/tests/c11e/e6_l4_manifest_preparation_v1/{run_id}'
 out=(root/out_rel).resolve()
 if out.exists():raise AuditError('OUTPUT_COLLISION')
 out.mkdir(parents=True,exist_ok=False)
 pending=list(manifest.get('unresolved_execution_pins',[]))
 report={
  'schema':'C11E-E6-L4-MANIFEST-PREPARATION-REPORT-V1','run_id':run_id,'created_utc':datetime.now(timezone.utc).isoformat(),
  'status':'PASS_VISUAL_DECISION_RECORDED_EXECUTION_PREPARATION_ONLY','checks_passed':len(checks),'checks_failed':0,'checks':checks,
  'operator_visual_decision':{'decision':decision['decision'],'status':decision['status'],'record_sha256':decision_pin['sha256'],'scope':'resampler-quality gate only'},
  'l4_execution_manifest':{'path':MANIFEST_PATH,'sha256':m_pin['sha256'],'status':manifest['status'],'execution_authorized':False},
  'pending_execution_pins':pending,
  'governance':{'l4_ready':False,'execution_authorized':False,'godot_invocations':0,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,'dispatch':False,'batch_id':0,'c11c_modified':False,'d4_8_v2_modified':False,'d4_8_v2':'BLOCKED_UNCHANGED','e6_accepted':0,'release_authority':'NONE','git_checks':'SKIPPED','commits':'OPERATOR_MANAGED','source_file_pins':'ENFORCED'}
 }
 rb=(json.dumps(report,indent=2,ensure_ascii=False)+'\n').encode(); rp=out/'L4_MANIFEST_PREPARATION_REPORT_V1.json'; rp.write_bytes(rb)
 receipt={'schema':'C11E-E6-L4-MANIFEST-PREPARATION-RECEIPT-V1','run_id':run_id,'created_utc':report['created_utc'],'status':report['status'],'checks':f'{len(checks)}/{len(checks)}_PASS','execution_authorized':False,'l4_ready':False,'godot_invocations':0,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,'report':{'path':rp.name,'bytes':len(rb),'sha256':sha_bytes(rb)},'governance':report['governance']}
 recb=(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode(); recp=out/'C11E_E6_L4_MANIFEST_PREPARATION_RECEIPT_V1.json'; recp.write_bytes(recb); rsha=sha_bytes(recb)
 (out/(recp.name+'.sha256')).write_text(rsha+'  '+recp.name+'\n',encoding='ascii')
 return report,receipt,out_rel,sha_bytes(rb),rsha

def main()->int:
 ap=argparse.ArgumentParser();ap.add_argument('--project-root',required=True);a=ap.parse_args()
 try:
  report,receipt,out_rel,rh,ch=audit(Path(a.project_root))
  print('C11C_FROZEN_PIN=PASS');print('D4_8_V2=PASS/UNCHANGED')
  print('L2_V5_RECEIPT_AND_REVIEWED_PNGS=PASS');print('L3_TECHNICAL_RECEIPT=PASS')
  print('L4_V1_1_RECEIPT_REPORT_INSTALL=PASS');print('QIMAGE_NESTED_MODULE=PASS')
  print('OPERATOR_VISUAL_DECISION=PASS/ACCEPT_SMOOTH_TRANSFORMATION')
  print('SIX_SELECTOR_MATRIX=PASS/6_OF_6');print('L4_EXECUTION_DRAFT=PASS/UNARMED')
  print('SUCCESSOR_POLICY=PASS/DRAFT_NOT_APPROVED')
  print('L4_MANIFEST_PREPARATION=PASS_VISUAL_DECISION_RECORDED_EXECUTION_PREPARATION_ONLY')
  print('PENDING_EXECUTION_PINS='+str(len(report['pending_execution_pins'])))
  print('L4_READY=FALSE; L4_EXECUTION_AUTHORIZED=FALSE')
  print('GODOT=0; QIMAGE=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; DISPATCH=0; BATCH_ID=0')
  print('E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE')
  print('OUTPUT_ROOT='+out_rel);print('REPORT_SHA256='+rh);print('RECEIPT_SHA256='+ch)
  return 0
 except Exception as e:
  print('L4_MANIFEST_PREPARATION_BLOCKED='+type(e).__name__+':'+str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
