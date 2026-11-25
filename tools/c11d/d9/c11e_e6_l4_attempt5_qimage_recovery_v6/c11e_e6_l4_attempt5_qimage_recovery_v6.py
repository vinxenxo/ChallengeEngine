#!/usr/bin/env python3
"""C11-E E6 L4 Attempt 5 QImage-only recovery V6.
Reuses the six source SubViewport frames from the completed Attempt 5 V5 capture.
No Godot process is launched. The pinned QImage compositor is called using its
actual, pinned public signature: compose_rgb24_image(source_rgb24, source_width, source_height).
"""
from __future__ import annotations
import argparse, ast, hashlib, importlib.util, inspect, json, os, sys, uuid, re
from datetime import datetime, timezone
from pathlib import Path

C11C_REL='release/C11C_FREEZE_PACKAGE_MANIFEST.json'; C11C_SHA='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'; C11C_BYTES=796318
D48_REL='definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json'; D48_SHA='0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07'; D48_BYTES=12996
POLICY_REL='definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json'; POLICY_SHA='1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535'
MANIFEST_REL='definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json'; MANIFEST_SHA='9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e'
EXEC_REL='tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py'; EXEC_SHA='4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249'; EXEC_BYTES=26967
QIMAGE_REL='tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py'; QIMAGE_SHA='850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1'; QIMAGE_BYTES=6483
V5_AUTH_REL='definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5.json'; V5_AUTH_SHA='bd635c636de505771c64b069866766e1eebebc63f339bdba0a1cee749ccdb7f2'
V5_INSTALL_RECEIPT_REL='artifacts/tests/c11e/e6_l4_attempt5_runtime_evidence_contract_v4_install/ATT5EVIDENCEV4INST_20261124T155013Z_646521F5/C11E_E6_L4_ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4_INSTALL_RECEIPT.json'; V5_INSTALL_RECEIPT_SHA='73fb0ab830861cf313d1baeb523b3b7af51ea0e4a1e2fe428a7ee74e1d78ce84'
V5_RUN_REL='artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/E6L4EXECV1_20261124T160455Z_2A2F7CE3'
AUTH_REL='definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_QIMAGE_RECOVERY_V6.json'
OUTPUT_NAMESPACE='artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1'
ACK_TOKEN='ACKNOWLEDGE_ATTEMPT_5_V5_QIMAGE_SIGNATURE_GUARD_REJECTED_AFTER_SIX_SUBVIEWPORT_FRAMES_CAPTURED'; CONSENT_TOKEN='AUTHORIZE_ATTEMPT5_QIMAGE_RECOVERY_V6_SIX_QIMAGE_ONLY_REUSE_EXISTING_SIX_SUBVIEWPORT_FRAMES'
SELECTORS=[{"selector_id": "E6-L-01", "family_id": "c11c_fractal_bloom_v1", "grammar_id": "radial_bloom", "gameplay_seed": 100006, "music_seed": 500006, "duration_seconds": 22, "fps": 30, "r1p_index": 6, "origin": "R1V", "r1p_receipt_sha256": "ae2c4e61c8cac93af28872fe46037d178f15d6fb96c7e30ed2d90be9144c303c", "scene_path": "tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn", "prototype_path": "tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd"}, {"selector_id": "E6-L-02", "family_id": "c11c_geometric_waves_v1", "grammar_id": "harmonic_membrane", "gameplay_seed": 100001, "music_seed": 500001, "duration_seconds": 23, "fps": 30, "r1p_index": 1, "origin": "R1V", "r1p_receipt_sha256": "aee4ce82d046ea20c1caf4a46029f02d9562b161fb4398c2e91c78998d7cd444", "scene_path": "tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn", "prototype_path": "tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"}, {"selector_id": "E6-L-03", "family_id": "c11c_invisible_forces_v1", "grammar_id": "dipole_field", "gameplay_seed": 100021, "music_seed": 500021, "duration_seconds": 22, "fps": 30, "r1p_index": 21, "origin": "R1V", "r1p_receipt_sha256": "54d69c33bcbfcd8bee62c4c80b053319252d63bfdfa7b1d139ded3d71920aec8", "scene_path": "tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn", "prototype_path": "tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd"}, {"selector_id": "E6-L-04", "family_id": "c11c_living_particles_v1", "grammar_id": "swarm", "gameplay_seed": 100016, "music_seed": 500016, "duration_seconds": 20, "fps": 30, "r1p_index": 16, "origin": "R1V", "r1p_receipt_sha256": "c6ad01b6cac403a8d08e1240dccdb664fb524caadab3ad208bf5f4d69008ae5a", "scene_path": "tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn", "prototype_path": "tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd"}, {"selector_id": "E6-L-05", "family_id": "c11c_sacred_symmetry_v1", "grammar_id": "astrolabe", "gameplay_seed": 100011, "music_seed": 500011, "duration_seconds": 23, "fps": 30, "r1p_index": 11, "origin": "R1V", "r1p_receipt_sha256": "44d15e63ca6bfc976e8aa9326eb6add7f0f18381da3ecd706bb66974959c18f3", "scene_path": "tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn", "prototype_path": "tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd"}, {"selector_id": "E6-L-06", "family_id": "c11c_geometric_waves_v1", "grammar_id": "interference_plane", "gameplay_seed": 100002, "music_seed": 500002, "duration_seconds": 23, "fps": 30, "r1p_index": 2, "origin": "LOOP22", "r1p_receipt_sha256": "b7f230e69e251798aa426a8c818dddcb5c278acdb5590f854e46f42b1caa0679", "scene_path": "tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn", "prototype_path": "tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd"}]
FATAL_EXPECTED='QIMAGE_API_SIGNATURE_MISMATCH_EXPECTED_source_bytes_width_height'
class RecoveryError(RuntimeError): pass

def sha_bytes(data:bytes)->str: return hashlib.sha256(data).hexdigest()
def sha_file(path:Path)->str: return sha_bytes(path.read_bytes())
def read_json(path:Path):
    if not path.is_file(): raise RecoveryError('REQUIRED_JSON_MISSING:'+str(path))
    d=json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(d,dict): raise RecoveryError('JSON_NOT_OBJECT:'+str(path))
    return d

def pin_file(root:Path,rel:str,digest:str,size:int|None=None)->Path:
    if Path(rel).is_absolute() or '..' in Path(rel.replace('\\','/')).parts: raise RecoveryError('UNSAFE_PATH:'+rel)
    p=root/rel.replace('\\','/')
    if not p.is_file(): raise RecoveryError('PINNED_FILE_MISSING:'+rel)
    if size is not None and p.stat().st_size!=size: raise RecoveryError('PINNED_BYTES_MISMATCH:'+rel)
    got=sha_file(p)
    if got!=digest: raise RecoveryError('PINNED_SHA256_MISMATCH:'+rel+':'+got)
    return p

def annotation_name(value):
    if isinstance(value,str): return value
    return getattr(value,'__name__',str(value))

def validate_qimage_function_signature(fn):
    if not callable(fn): raise RecoveryError('PINNED_QIMAGE_FUNCTION_MISSING')
    sig=inspect.signature(fn); params=list(sig.parameters.values())
    expected_names=['source_rgb24','source_width','source_height']
    if [p.name for p in params]!=expected_names:
        raise RecoveryError('QIMAGE_API_PARAMETER_NAMES_MISMATCH:'+str(sig))
    if any(p.kind not in (inspect.Parameter.POSITIONAL_ONLY,inspect.Parameter.POSITIONAL_OR_KEYWORD) for p in params):
        raise RecoveryError('QIMAGE_API_PARAMETER_KIND_MISMATCH:'+str(sig))
    if any(p.default is not inspect.Parameter.empty for p in params):
        raise RecoveryError('QIMAGE_API_DEFAULTS_NOT_ALLOWED:'+str(sig))
    anns=[annotation_name(p.annotation) for p in params]
    ret=annotation_name(sig.return_annotation)
    if anns!=['bytes','int','int'] or ret!='QImage':
        raise RecoveryError('QIMAGE_API_ANNOTATION_MISMATCH:'+str(sig))
    return {'signature':str(sig),'parameter_names':expected_names,'annotations':anns,'return_annotation':ret}

def compose_qimage_contract(module,source_rgb24:bytes,result_converter):
    """Bridge the exact pinned module API; positional semantics are unchanged."""
    fn=getattr(module,'compose_rgb24_image',None)
    validate_qimage_function_signature(fn)
    if not isinstance(source_rgb24,bytes) or len(source_rgb24)!=2764800:
        raise RecoveryError('SOURCE_RGB24_INPUT_CONTRACT_INVALID')
    try: result=fn(source_rgb24,720,1280)
    except Exception as exc: raise RecoveryError('QIMAGE_COMPOSITION_CALL_FAILED:'+type(exc).__name__+':'+str(exc)) from exc
    return result_converter(module,result)

def validate_rgb_content(raw:bytes)->dict:
    if len(raw)!=2764800: raise RecoveryError('SOURCE_RGB24_BYTE_COUNT_INVALID')
    samples=[]; chromatic=0; nonblack=0; total=720*1280
    for pix in range(0,total,37):
        i=pix*3; r,g,b=raw[i],raw[i+1],raw[i+2]; samples.append((r,g,b))
        if max(r,g,b)-min(r,g,b)>=10: chromatic+=1
        if max(r,g,b)>=24: nonblack+=1
    unique=len(set(samples))
    result={'sample_step_pixels':37,'sampled_pixels':len(samples),'unique_rgb_samples':unique,'chromatic_samples':chromatic,'nonblack_samples':nonblack,'spread_min':10}
    if unique<16 or chromatic<50 or nonblack<50: raise RecoveryError('SOURCE_FRAME_FLAT_GREY_OR_BLANK:'+json.dumps(result,sort_keys=True))
    return result

def import_pinned_module(path:Path,name:str):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None: raise RecoveryError('MODULE_IMPORT_SPEC_FAILED:'+str(path))
    mod=importlib.util.module_from_spec(spec); sys.modules[name]=mod
    try: spec.loader.exec_module(mod)
    except Exception:
        if sys.modules.get(name) is mod: del sys.modules[name]
        raise
    return mod

def validate_qimage_source_ast(path:Path):
    tree=ast.parse(path.read_text(encoding='utf-8'),filename=str(path))
    funcs=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='compose_rgb24_image']
    if len(funcs)!=1: raise RecoveryError('QIMAGE_COMPOSER_FUNCTION_CARDINALITY:'+str(len(funcs)))
    f=funcs[0]
    names=[x.arg for x in f.args.args]
    anns=[getattr(x.annotation,'id',None) if isinstance(x.annotation,ast.Name) else None for x in f.args.args]
    ret=getattr(f.returns,'id',None) if isinstance(f.returns,ast.Name) else None
    if names!=['source_rgb24','source_width','source_height'] or anns!=['bytes','int','int'] or ret!='QImage':
        raise RecoveryError('QIMAGE_SOURCE_AST_SIGNATURE_CONTRACT_MISMATCH')
    if f.args.defaults or f.args.kwonlyargs or f.args.vararg or f.args.kwarg: raise RecoveryError('QIMAGE_SOURCE_AST_DEFAULTS_OR_KWARGS_FORBIDDEN')
    return {'function':'compose_rgb24_image','parameters':names,'annotations':anns,'return':ret}

def verify_previous_v5_attempt(root:Path,executor)->dict:
    auth_path=pin_file(root,V5_AUTH_REL,V5_AUTH_SHA)
    auth=read_json(auth_path)
    auth_scope=auth.get('scope',{})
    if auth.get('schema')!='C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1' or auth.get('record_id')!='C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5' or auth.get('execution_authorized') is not True:
        raise RecoveryError('V5_PREDECESSOR_AUTHORIZATION_SEMANTIC_MISMATCH')
    if auth_scope.get('selector_ids')!=[x['selector_id'] for x in SELECTORS] or auth_scope.get('frame_index')!=0 or auth_scope.get('godot_processes_max')!=2 or auth_scope.get('qimage_compositions')!=6 or auth_scope.get('smoke18') is not False or auth_scope.get('release_authority')!='NONE':
        raise RecoveryError('V5_PREDECESSOR_AUTHORIZATION_SCOPE_MISMATCH')
    approvals=auth.get('approvals',{})
    if approvals.get('successor_policy',{}).get('sha256')!=POLICY_SHA or approvals.get('exact_execution_manifest',{}).get('sha256')!=MANIFEST_SHA:
        raise RecoveryError('V5_PREDECESSOR_AUTHORIZATION_APPROVAL_MISMATCH')
    install=pin_file(root,V5_INSTALL_RECEIPT_REL,V5_INSTALL_RECEIPT_SHA)
    install_obj=read_json(install)
    if install_obj.get('status')!='PASS_ADD_ONLY' or install_obj.get('payload_count')!=17: raise RecoveryError('V4_INSTALL_RECEIPT_SEMANTIC_MISMATCH')
    run=root/V5_RUN_REL
    report=read_json(run/'report.json'); receipt=read_json(run/'receipt.json')
    if report.get('run_id')!=run.name or receipt.get('run_id')!=run.name or report.get('selector_ids')!=[x['selector_id'] for x in SELECTORS]: raise RecoveryError('V5_PREDECESSOR_RUN_ID_OR_SELECTOR_LINKAGE_MISMATCH')
    if report.get('status')!='BLOCKED_PARTIAL_EVIDENCE_PRESERVED': raise RecoveryError('V5_PREDECESSOR_REPORT_STATUS_MISMATCH')
    if report.get('failure',{}).get('message','').find(FATAL_EXPECTED)<0: raise RecoveryError('V5_PREDECESSOR_FAILURE_NOT_EXPECTED_QIMAGE_SIGNATURE')
    if report.get('godot_processes')!=2 or report.get('godot_capture_status')!='PASS/6_OF_6': raise RecoveryError('V5_GODOT_CAPTURE_DID_NOT_COMPLETE_SIX_FRAMES')
    if report.get('qimage_composition_attempts')!=1 or report.get('qimage_compositions')!=0 or report.get('completed_selectors')!=[]: raise RecoveryError('V5_QIMAGE_FAILURE_SEMANTICS_MISMATCH')
    if receipt.get('status')!='BLOCKED_PARTIAL_EVIDENCE_PRESERVED' or receipt.get('qimage_composition_attempts')!=1 or receipt.get('qimage_compositions')!=0 or receipt.get('completed_selector_ids')!=[]: raise RecoveryError('V5_PREDECESSOR_RECEIPT_SEMANTICS_MISMATCH')
    if receipt.get('authorization_sha256')!=V5_AUTH_SHA or receipt.get('report_sha256')!=sha_file(run/'report.json'): raise RecoveryError('V5_PREDECESSOR_RECEIPT_LINKAGE_MISMATCH')
    if receipt.get('smoke18') is not False or receipt.get('e6_accepted')!=0 or receipt.get('release_authority')!='NONE': raise RecoveryError('V5_PREDECESSOR_GOVERNANCE_MISMATCH')
    launch=read_json(run/'godot_capture_launch.json')
    if launch.get('headless') is not False or launch.get('display_driver')!='windows' or launch.get('rendering_method')!='gl_compatibility' or launch.get('audio_driver')!='Dummy' or launch.get('window_resolution')!='320x240': raise RecoveryError('V5_CAPTURE_LAUNCH_CONTRACT_MISMATCH')
    launch_argv=launch.get('argv',[])
    if not isinstance(launch_argv,list) or not any(str(x).endswith('CaptureLoopSelectorsAttempt5.gd') for x in launch_argv): raise RecoveryError('V5_CAPTURE_LAUNCH_SCRIPT_MISMATCH')
    summary=read_json(run/'captures'/'godot_capture_summary.json')
    ids=[x['selector_id'] for x in SELECTORS]
    if summary.get('status')!='PASS_CAPTURED_SIX_DIRECT_RGB24_FRAMES' or summary.get('selector_ids')!=ids or summary.get('captured_count')!=6 or summary.get('godot_capture_processes')!=1 or summary.get('qimage_compositions')!=0 or summary.get('historical_mp4_consumed') is not False or summary.get('audio_generated') is not False or summary.get('ffmpeg_invoked') is not False or summary.get('ffprobe_invoked') is not False or summary.get('mux_invoked') is not False: raise RecoveryError('V5_SUBVIEWPORT_CAPTURE_SUMMARY_NOT_SIX_OF_SIX')
    from PySide6.QtGui import QImage
    source_audit=[]
    for spec in SELECTORS:
        sid=spec['selector_id']; d=run/'captures'/sid
        png=d/'source_frame.png'; rawp=d/'source_frame.rgb24'; meta=read_json(d/'capture_metadata.json')
        if not png.is_file() or not rawp.is_file(): raise RecoveryError('V5_SOURCE_FRAME_MISSING:'+sid)
        raw=rawp.read_bytes()
        if len(raw)!=2764800 or sha_bytes(raw)!=meta.get('rgb_sha256'): raise RecoveryError('V5_SOURCE_RGB24_PIN_MISMATCH:'+sid)
        expected={'schema':'C11E-E6-L4-DIRECT-RGB24-LOOP-SELECTOR-CAPTURE-V2','status':'PASS_CAPTURED_ONE_DIRECT_RGB24_FRAME','selector_id':sid,'family_id':spec['family_id'],'grammar_id':spec['grammar_id'],'gameplay_seed':spec['gameplay_seed'],'music_seed':spec['music_seed'],'duration_seconds':spec['duration_seconds'],'fps':30,'expected_video_frames':spec['duration_seconds']*30,'origin':spec['origin'],'r1p_index':spec['r1p_index'],'r1p_receipt_sha256':spec['r1p_receipt_sha256'],'source_scene':spec['scene_path'],'prototype_script':spec['prototype_path'],'source_origin':'C11C_SCENE_DIRECT_VIEWPORT_RECAPTURE_NOT_HISTORICAL_MP4_FRAME','frame_index':0,'viewport_source':'FIXED_SUBVIEWPORT_NO_WINDOW_DPI_DEPENDENCY','viewport_width':720,'viewport_height':1280,'source_image_format':'RGBA8','source_rgba_bytes':720*1280*4,'alpha_all_opaque':True,'rgb_pixel_format':'RGB24','rgb_stride_bytes':2160,'rgb_bytes':2764800,'color_space':'UNDECLARED','color_primaries':'UNDECLARED','color_transfer':'UNDECLARED','color_transform_applied':False,'channel_operation':'BYTE_EXACT_RGBA8_TO_RGB24_CHANNEL_EXTRACTION_ALPHA_VERIFIED_OPAQUE','historical_mp4_consumed':False,'audio_generated':False,'ffmpeg_invoked':False,'ffprobe_invoked':False,'mux_invoked':False}
        for k,v in expected.items():
            if meta.get(k)!=v: raise RecoveryError('V5_CAPTURE_METADATA_MISMATCH:'+sid+':'+k)
        qimage=QImage(str(png))
        if qimage.isNull() or (qimage.width(),qimage.height())!=(720,1280): raise RecoveryError('V5_SOURCE_PNG_INVALID:'+sid)
        decoded=executor.qimage_png_to_rgb24(png)
        if decoded!=raw: raise RecoveryError('V5_SOURCE_PNG_RGB24_IDENTITY_MISMATCH:'+sid)
        chroma=validate_rgb_content(raw)
        if (run/'captures'/sid/'composited_frame.png').exists() or (run/'captures'/sid/'composited_frame.rgb24').exists():
            raise RecoveryError('V5_PARTIAL_COMPOSITE_ALREADY_EXISTS_REQUIRES_REVIEW:'+sid)
        source_audit.append({'selector_id':sid,'source_rgb24_sha256':sha_bytes(raw),'source_png_sha256':sha_file(png),'metadata_sha256':sha_file(d/'capture_metadata.json'),'content':chroma})
    return {'v5_auth_sha256':V5_AUTH_SHA,'v5_run_root':V5_RUN_REL,'godot_capture':'PASS/6_OF_6','qimage_attempts':1,'qimage_compositions':0,'source_frames':source_audit,'v4_install_receipt_sha256':V5_INSTALL_RECEIPT_SHA}

def verify_preflight(root:Path):
    pin_file(root,C11C_REL,C11C_SHA,C11C_BYTES); pin_file(root,D48_REL,D48_SHA,D48_BYTES)
    pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES); pin_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)
    polp=pin_file(root,POLICY_REL,POLICY_SHA); manp=pin_file(root,MANIFEST_REL,MANIFEST_SHA)
    policy=read_json(polp); manifest=read_json(manp)
    if policy.get('execution_authorized') is not False or policy.get('status')!='DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED': raise RecoveryError('POLICY_V4_NOT_UNARMED')
    if manifest.get('execution_authorized') is not False or manifest.get('status')!='DRAFT_UNARMED_EXECUTOR_SOURCE_PINNED_RUNTIME_TOOL_IDENTITY_AND_SEPARATE_APPROVALS_PENDING': raise RecoveryError('MANIFEST_V4_NOT_UNARMED')
    if [x.get('selector_id') for x in manifest.get('selectors',[])]!=[x['selector_id'] for x in SELECTORS]: raise RecoveryError('MANIFEST_V4_SELECTOR_ROWS_MISMATCH')
    if manifest.get('qimage',{}).get('module_sha256')!=QIMAGE_SHA or manifest.get('qimage',{}).get('composition_count')!=6: raise RecoveryError('MANIFEST_V4_QIMAGE_CONTRACT_MISMATCH')
    qpath=pin_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)
    ast_contract=validate_qimage_source_ast(qpath)
    qmod=import_pinned_module(qpath,'c11e_attempt5_qimage_recovery_v6_pinned_qimage')
    runtime_contract=validate_qimage_function_signature(qmod.compose_rgb24_image)
    # Import the pinned executor only to reuse its validated PNG/RGB24 and QImage output validators.
    ep=pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES)
    executor=import_pinned_module(ep,'c11e_attempt5_qimage_recovery_v6_pinned_executor')
    prev=verify_previous_v5_attempt(root,executor)
    if (root/AUTH_REL).exists(): raise RecoveryError('ATTEMPT5_QIMAGE_RECOVERY_V6_AUTH_ALREADY_EXISTS_NO_OVERWRITE')
    return {'policy_sha256':POLICY_SHA,'manifest_sha256':MANIFEST_SHA,'qimage_sha256':QIMAGE_SHA,'qimage_ast_contract':ast_contract,'qimage_runtime_contract':runtime_contract,'previous_v5_attempt':prev,'godot_processes_to_launch':0,'qimage_compositions_to_run':6}

def create_authorization(root:Path,operator:str,approval_policy:str,approval_manifest:str,source_audit:dict)->str:
    if not operator.strip(): raise RecoveryError('OPERATOR_IDENTITY_REQUIRED')
    if approval_policy!='APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:'+POLICY_SHA: raise RecoveryError('POLICY_V4_EXACT_HASH_APPROVAL_MISMATCH')
    if approval_manifest!='APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:'+MANIFEST_SHA: raise RecoveryError('MANIFEST_V4_EXACT_HASH_APPROVAL_MISMATCH')
    p=root/AUTH_REL
    record={'schema':'C11E-E6-L4-QIMAGE-RECOVERY-AUTHORIZATION-V1','record_id':'C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_QIMAGE_RECOVERY_V6',
      'created_at_utc':datetime.now(timezone.utc).isoformat().replace('+00:00','Z'),'operator_identity':operator.strip(),'execution_authorized':True,
      'scope':{'source_capture_run_root':V5_RUN_REL,'qimage_output_namespace':OUTPUT_NAMESPACE,'source_capture_authorization_sha256':V5_AUTH_SHA,'selector_ids':[x['selector_id'] for x in SELECTORS],
        'frame_index':0,'godot_processes':0,'qimage_compositions':6,'historical_mp4_decode':False,'color_transform':False,'ffmpeg':False,'ffprobe':False,'audio':False,'mux':False,'dispatch':False,'batch_id':False,'smoke18':False,'e6_acceptance':False,'release_authority':'NONE'},
      'approvals':{'successor_policy':{'status':'APPROVED','path':POLICY_REL,'sha256':POLICY_SHA},'exact_execution_manifest':{'status':'APPROVED','path':MANIFEST_REL,'sha256':MANIFEST_SHA}},
      'source_frame_sha256s':{x['selector_id']:x['source_rgb24_sha256'] for x in source_audit['source_frames']},
      'predecessor_v5_authorization_sha256':V5_AUTH_SHA,'purpose':'QIMAGE_ONLY_REUSE_OF_ALREADY_COMPLETED_SIX_SUBVIEWPORT_FRAME_ZERO_CAPTURES_NO_GODOT_RELAUNCH'}
    p.parent.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(record,indent=2)+'\n').encode()
    with p.open('xb') as f: f.write(raw)
    return sha_bytes(raw)

def compose_all(root:Path,operator:str,approval_policy:str,approval_manifest:str):
    pre=verify_preflight(root)
    source_audit=pre['previous_v5_attempt']
    auth_sha=create_authorization(root,operator,approval_policy,approval_manifest,source_audit)
    runid='QIMGRECOVV6_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8].upper()
    out=root/OUTPUT_NAMESPACE/runid
    out.mkdir(parents=True,exist_ok=False)
    report={'schema':'C11E-E6-L4-ATTEMPT5-QIMAGE-RECOVERY-REPORT-V1','run_id':runid,'status':'RUNNING','source_capture_run_root':V5_RUN_REL,
      'source_capture_authorization_sha256':V5_AUTH_SHA,'qimage_authorization_sha256':auth_sha,'godot_processes':0,'qimage_compositions':0,'completed_selectors':[],'selector_receipts':[],'source_capture_audit':source_audit}
    try:
        qpath=root/QIMAGE_REL; qmod=import_pinned_module(qpath,'c11e_attempt5_qimage_recovery_v6_runtime_qimage')
        ep=root/EXEC_REL; executor=import_pinned_module(ep,'c11e_attempt5_qimage_recovery_v6_runtime_executor')
        for spec in SELECTORS:
            sid=spec['selector_id']; srcdir=root/V5_RUN_REL/'captures'/sid; dest=out/'captures'/sid; dest.mkdir(parents=True,exist_ok=False)
            source_rgb_path=srcdir/'source_frame.rgb24'; source_png=srcdir/'source_frame.png'; meta_path=srcdir/'capture_metadata.json'
            raw=source_rgb_path.read_bytes(); meta=read_json(meta_path); source_hash=sha_bytes(raw)
            if source_hash!=meta.get('rgb_sha256'): raise RecoveryError('SOURCE_RGB24_CHANGED_AFTER_PREFLIGHT:'+sid)
            # Preserve immutable source artifacts in the new QImage evidence bundle.
            for src,dn in ((source_rgb_path,'source_frame.rgb24'),(source_png,'source_frame.png'),(meta_path,'capture_metadata.json')):
                (dest/dn).write_bytes(src.read_bytes())
                if sha_file(dest/dn)!=sha_file(src): raise RecoveryError('SOURCE_EVIDENCE_COPY_MISMATCH:'+sid+':'+dn)
            result=compose_qimage_contract(qmod,raw,executor.qimage_result_to_rgb24)
            executor.verify_black_geometry(result)
            from PySide6.QtGui import QImage
            canvas=QImage(result,720,1280,2160,QImage.Format.Format_RGB888).copy()
            if canvas.isNull() or not canvas.save(str(dest/'composited_frame.png'),'PNG'):
                raise RecoveryError('COMPOSITED_PNG_WRITE_FAILED:'+sid)
            (dest/'composited_frame.rgb24').write_bytes(result)
            if executor.qimage_png_to_rgb24(dest/'composited_frame.png')!=result:
                raise RecoveryError('COMPOSITED_PNG_RGB24_PIXEL_IDENTITY_MISMATCH:'+sid)
            if source_hash!=sha_file(source_rgb_path): raise RecoveryError('SOURCE_FRAME_MUTATED:'+sid)
            selector_receipt={'schema':'C11E-E6-L4-QIMAGE-RECOVERY-SELECTOR-RECEIPT-V1','status':'PASS_QIMAGE_COMPOSITION_PENDING_OPERATOR_VISUAL_REVIEW','selector':spec,
              'source_capture_run_root':V5_RUN_REL,'source':{'rgb24_sha256':source_hash,'png_sha256':sha_file(source_png),'metadata_sha256':sha_file(meta_path),'bytes':len(raw)},
              'composite':{'rgb24_sha256':sha_bytes(result),'png_sha256':sha_file(dest/'composited_frame.png'),'bytes':len(result),'width':720,'height':1280,'stride':2160},
              'geometry':{'content_rect':[108,192,504,896],'reserved_bands_black':True,'side_gutters_black':True},'resampler':'QImage_SmoothTransformation','color_transform':False,'colorimetry':'UNDECLARED','source_immutable':True,'godot_processes':0,'qimage_compositions_total':len(report['completed_selectors'])+1}
            (dest/'selector_receipt.json').write_text(json.dumps(selector_receipt,indent=2)+'\n',encoding='utf-8')
            report['selector_receipts'].append({'selector_id':sid,'path':str((dest/'selector_receipt.json').relative_to(out)).replace('\\','/'),'sha256':sha_file(dest/'selector_receipt.json')})
            report['completed_selectors'].append(sid); report['qimage_compositions']+=1
            print('QIMAGE_RECOVERY_SELECTOR=PASS/'+sid)
        report['status']='PASS_QIMAGE_SIX_REUSED_CAPTURE_FRAMES_PENDING_OPERATOR_VISUAL_REVIEW'
    except Exception as exc:
        report['status']='BLOCKED_PARTIAL_EVIDENCE_PRESERVED'; report['failure']={'type':type(exc).__name__,'message':str(exc)}
        raise
    finally:
        report['finished_at_utc']=datetime.now(timezone.utc).isoformat()
        rp=out/'report.json'; rp.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        receipt={'schema':'C11E-E6-L4-QIMAGE-RECOVERY-RECEIPT-V1','run_id':runid,'status':report['status'],'source_capture_run_root':V5_RUN_REL,
          'source_capture_authorization_sha256':V5_AUTH_SHA,'qimage_authorization_sha256':auth_sha,'report_sha256':sha_file(rp),'completed_selector_ids':report['completed_selectors'],
          'qimage_compositions':report['qimage_compositions'],'godot_processes':0,'historical_mp4_decode':False,'ffmpeg':0,'ffprobe':0,'audio':0,'mux':0,'dispatch':0,'batch_id':0,
          'smoke18':False,'e6_accepted':0,'release_authority':'NONE'}
        rec=out/'receipt.json'; rec.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8'); (out/'receipt.json.sha256').write_text(sha_file(rec)+'  receipt.json\n',encoding='ascii')
    print('QIMAGE_RECOVERY_V6_OUTPUT_ROOT='+str(out))
    print('GODOT=0; QIMAGE='+str(report['qimage_compositions'])+'/6; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE')
    return 0 if report['status']=='PASS_QIMAGE_SIX_REUSED_CAPTURE_FRAMES_PENDING_OPERATOR_VISUAL_REVIEW' else 3

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--mode',choices=['audit-capture','execute'],required=True); ap.add_argument('--project-root',required=True)
    ap.add_argument('--operator'); ap.add_argument('--policy-approval'); ap.add_argument('--manifest-approval'); ap.add_argument('--consent')
    a=ap.parse_args(); root=Path(a.project_root).resolve()
    try:
        if a.mode=='audit-capture':
            pre=verify_preflight(root)
            print('V5_PREDECESSOR=PASS/REPORT_RECEIPT_AUTHORIZATION')
            print('GODOT_SUBVIEWPORT_CAPTURE=PASS/6_OF_6')
            print('SUBVIEWPORT_RGB24_CONTENT_AUDIT=PASS/6_OF_6; HOST_WINDOW_GREY_IS_NOT_SOURCE_CAPTURE')
            print('QIMAGE_MODULE_SIGNATURE=PASS/source_rgb24_source_width_source_height')
            print('GODOT=0; QIMAGE_COMPOSITIONS=0; AUTHORIZATION=0')
            return 0
        if not all([a.operator,a.policy_approval,a.manifest_approval,a.consent]): raise RecoveryError('EXECUTE_ARGUMENTS_MISSING')
        if a.consent.strip()!=CONSENT_TOKEN: raise RecoveryError('ATTEMPT5_QIMAGE_RECOVERY_V6_CONSENT_MISMATCH')
        # Verify all source artifacts before creating this new, narrowed authorization.
        verify_preflight(root)
        return compose_all(root,a.operator,a.policy_approval,a.manifest_approval)
    except Exception as exc:
        print('QIMAGE_RECOVERY_V6_BLOCKED='+type(exc).__name__+':'+str(exc),file=sys.stderr)
        print('GODOT=0; NO_AUTOMATIC_RETRY; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE',file=sys.stderr)
        return 3
if __name__=='__main__': raise SystemExit(main())
