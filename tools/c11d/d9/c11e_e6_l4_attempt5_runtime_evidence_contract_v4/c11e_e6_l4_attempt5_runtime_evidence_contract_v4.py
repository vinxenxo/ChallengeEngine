#!/usr/bin/env python3
"""Attempt 5 one-shot L4 adapter with semantic historical runtime evidence: temporary transitive closure + namespace-aligned live GL capture.
The pinned V1 executor and V1.7 prep source are loaded unchanged; only in-memory
wrappers are applied. No C11-C source file is written to the active checkout.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, time, uuid
from datetime import datetime, timezone
from pathlib import Path

POLICY_REL = r"definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json"
MANIFEST_REL = r"definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json"
AUTH_REL = r"definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EVIDENCE_CONTRACT_V4.json"
EXEC_REL = r"tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py"
EXEC_SHA = "4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249"; EXEC_BYTES=26967
PREP_REL = r"tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py"
PREP_SHA = "91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889"; PREP_BYTES=40034
C11C_REL = r"release/C11C_FREEZE_PACKAGE_MANIFEST.json"
C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"; C11C_BYTES=796318
D48_REL = r"definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json"
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"; D48_BYTES=12996
QIMAGE_REL = r"tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
QIMAGE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"; QIMAGE_BYTES=6483
BASE_CAPTURE_REL = r"tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd"
BASE_CAPTURE_SHA = "a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab"; BASE_CAPTURE_BYTES=15789
ATT5_DIR = r"tools/c11d/d9/c11e_e6_l4_attempt5_capture_namespace_alignment_v1"
ATT5_CAPTURE_REL = ATT5_DIR+r"/CaptureLoopSelectorsAttempt5.gd"
POLICY_SHA = "1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535"
MANIFEST_SHA = "9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e"
CAPTURE_SHA = "80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e"; CAPTURE_BYTES=16278
GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"; GODOT_BYTES=179589128
GODOT_VERSION = "4.7.1.stable.mono.official.a13da4feb"
PREP_ROOT_REL = r"artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1/E6L4SIXPREP_20261123T204705Z_66BBD22E"
PREP_RECEIPT_SHA = "daeffb3c8f14a858844f416776ab6ffe384d9e9bbadba6bd0ed5f2a9c9ee85f4"
PREP_REPORT_SHA = "8c7663752459024c06f8557035c0d3ebe0f0c796ad3d37d0dde0e6153f7b7659"
PREP_CLOSURE_SHA = "5c960e07b453755809609ebedc67a9351ef9d233250cb09fe98907a2ae8ab429"
ATT3_AUTH_REL = r"definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT3_RENDERER_V1.json"
ATT3_AUTH_SHA = "8c44d30ae1ac8eb1a415f374b3de00cabfed3c3a82d0661742457a7c9f8766b8"
ATT3_RUN_REL = r"artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/E6L4EXECV1_20261123T204705Z_F7AF1F3D"
ATT4_AUTH_REL = r"definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT4_SOURCE_CLOSURE_V1.json"
ATT4_AUTH_SHA = "b33531a78c724064a5e04222a623c53f88a8774282d77876c434d819f4b2e0f7"
ATT4_RUN_REL = r"artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_v1/E6L4EXECV1_20261123T212245Z_44A510BA"
ATT4_INSTALL_REL = r"artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_install/ATT4INST_20261123T212123Z_DEAC87C6/C11E_E6_L4_ATTEMPT4_ADD_ONLY_INSTALL_RECEIPT_V1.json"
ATT4_INSTALL_SHA = "03e8a2c91c798b3df337772bd06129aff355779b41df219ce8294d7351d64425"
ATT4_DIAGNOSTIC_PINS = {
    "receipt.json": "7d87f3d79e6ae85b48bcdc9c0f9f300d96b8c6daf4339fa785594aef7fa91cd7",
    "report.json": "f2929d25d6492bfe75f6a9fe076e2f6964ccb7a78e5a8c7cd41e0a9ff175747c",
    "project_closure_manifest.json": "11f6f2e03ae5e2e8437c24de977a302b7e9b743b312227e9b206b1aecb84f17a",
}
ATT3_DIAGNOSTIC_PINS = {
    "receipt.json": "e63251c4251d699bec61fdda5cdbb5eb1f5b84bc785e862d4060a8739ff7911e",
    "captures/E6-L-01/source_frame.png": "39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908",
}
ATT3_RUNTIME_MARKERS = {
    "godot_capture.stdout.log": ["Native OpenGL API detected: 3.3:", "C11E_L4_SELECTOR_CAPTURE=PASS/E6-L-01"],
    "godot_capture.stderr.log": ["SCRIPT ERROR: Parse Error", "GeometricWavesRenderer.gd", "ERROR: Failed to load script", "Invalid call. Nonexistent 'int' constructor."],
    "godot_capture.live.log": ["Native OpenGL API detected: 3.3:", "C11E_L4_SELECTOR_CAPTURE=PASS/E6-L-01", "SCRIPT ERROR: Parse Error", "Invalid call. Nonexistent 'int' constructor."],
}
ATT4_RUNTIME_MARKERS = {
    "godot_capture.stdout.log": ["OpenGL API 3.3.0", "Completed load for: 'res://tools/c11d/d9/c11e_e6_l4_attempt4_transitive_renderer_closure_v1/CaptureLoopSelectorsAttempt4.gd'", "C11E_L4_CAPTURE=BLOCKED/CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE"],
    "godot_capture.stderr.log": [".NET: Failed to load project assembly"],
    "godot_capture.live.log": ["OpenGL API 3.3.0", "Completed load for: 'res://tools/c11d/d9/c11e_e6_l4_attempt4_transitive_renderer_closure_v1/CaptureLoopSelectorsAttempt4.gd'", "C11E_L4_CAPTURE=BLOCKED/CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE"],
}
CAPTURE_NAMESPACE = "artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1"
CAPTURE_NAMESPACE_CHECK = "/" + CAPTURE_NAMESPACE + "/"
C11C_EXT = [{"path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWaves.gdshader","bytes":10073,"sha256":"737149389a37d92f1f6947de93d89903aa5429eda23b1c8b261cc1ce3d6e7154"},{"path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesRenderer.gd","bytes":3918,"sha256":"4cf42e5e464e9aec86d7dd38caca226c1c451543c17ea87197d9acf8e8659783"},{"path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForces.gdshader","bytes":7919,"sha256":"7bd96b5dc504a7e64a4d1ba75505a71dd89e81accf175992a7299a8730d22f8d"},{"path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesRenderer.gd","bytes":3069,"sha256":"82c6a8d6913d462842258480010c44dceab439dc81a65d5517345bf948891c19"},{"path":"tools/prototypes/c11c_living_particles_v1/LivingParticles.gdshader","bytes":8871,"sha256":"b1ec5c82d8905617cb78d9a905d1d2194c1a5d54e6b3ee049ad6a6cd6c54305f"},{"path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesRenderer.gd","bytes":4259,"sha256":"99d6eada955e37b0273134117441dd4494e196d238277f18b4bbba7ad22b1b4c"},{"path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesTronRoad.gd","bytes":3849,"sha256":"6e530a529f902a10bc3b9dacc580fd3c416da085c785c4aea2b2f3ddded91f54"},{"path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetry.gdshader","bytes":11602,"sha256":"4874060302443196a1c8646a4790670ff61c1b6b04d66d275989ab1bf9551d5d"},{"path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryRenderer.gd","bytes":3205,"sha256":"4cb914ccdab0f7a4ec2f85670691ea90ac24e045ac1e5a8e696344a702397a26"}]
SELECTOR_IDS = ["E6-L-01","E6-L-02","E6-L-03","E6-L-04","E6-L-05","E6-L-06"]
CURRENT_RUN_ROOT: Path|None = None
CONTENT_AUDIT: list[dict] = []
FATAL_MARKERS = ["SCRIPT ERROR:","ERROR: Failed to load script","ERROR: Failed to load resource","ERROR: Invalid call."]

class Attempt5Error(RuntimeError): pass

def sha_bytes(b:bytes)->str: return hashlib.sha256(b).hexdigest()
def sha_file(p:Path)->str: return sha_bytes(p.read_bytes())
def read_json(p:Path):
    d=json.loads(p.read_text(encoding='utf-8-sig'))
    if not isinstance(d,dict): raise Attempt5Error('JSON_NOT_OBJECT:'+str(p))
    return d

def pin_file(root:Path, rel:str, digest:str, size:int|None=None)->Path:
    if not rel or Path(rel).is_absolute() or '..' in Path(rel.replace('\\','/')).parts: raise Attempt5Error('UNSAFE_PIN_PATH:'+rel)
    p=(root/rel.replace('\\','/')).resolve()
    try: p.relative_to(root.resolve())
    except ValueError as e: raise Attempt5Error('PIN_PATH_ESCAPE:'+rel) from e
    cur=p
    while cur!=root.resolve():
        if cur.is_symlink() or getattr(cur.stat(),'st_file_attributes',0)&0x400: raise Attempt5Error('REPARSE_PATH_FORBIDDEN:'+rel)
        cur=cur.parent
    if not p.is_file(): raise Attempt5Error('PINNED_FILE_MISSING:'+rel)
    if size is not None and p.stat().st_size!=size: raise Attempt5Error('PINNED_BYTES_MISMATCH:'+rel)
    got=sha_file(p)
    if got!=digest: raise Attempt5Error('PINNED_SHA256_MISMATCH:'+rel+':'+got)
    return p

def verify_frozen_extension(root:Path):
    pin_file(root,C11C_REL,C11C_SHA,C11C_BYTES)
    frozen=read_json(root/C11C_REL)
    m={x['path']:x for x in frozen.get('source_files',[])}
    for rec in C11C_EXT:
        item=m.get(rec['path'])
        if not item or item.get('sha256')!=rec['sha256'] or item.get('bytes')!=rec['bytes']:
            raise Attempt5Error('ATT5_SOURCE_NOT_PRESENT_IN_FROZEN_C11C_MANIFEST:'+rec['path'])
        pin_file(root,rec['path'],rec['sha256'],rec['bytes'])
    if len(C11C_EXT)!=9 or len({x['path'] for x in C11C_EXT})!=9: raise Attempt5Error('ATT5_EXTENSION_CARDINALITY_INVALID')

def semantic_runtime_log(root:Path, run_rel:str, name:str, markers:list[str])->dict:
    """Validate mutable Godot logs by bounded semantic content, never by raw SHA."""
    rel=run_rel+'/'+name
    p=(root/rel).resolve()
    try: p.relative_to(root.resolve())
    except ValueError as e: raise Attempt5Error('RUNTIME_LOG_PATH_ESCAPE:'+rel) from e
    if not p.is_file(): raise Attempt5Error('RUNTIME_LOG_MISSING:'+rel)
    size=p.stat().st_size
    if size<=0 or size>2*1024*1024: raise Attempt5Error('RUNTIME_LOG_SIZE_INVALID:'+rel+':'+str(size))
    data=p.read_text(encoding='utf-8-sig',errors='replace')
    missing=[m for m in markers if m not in data]
    if missing: raise Attempt5Error('RUNTIME_LOG_SEMANTIC_MARKER_MISSING:'+rel+':'+repr(missing))
    return {'path':rel,'bytes':size,'markers_required':len(markers),'markers_found':len(markers),'validation':'SEMANTIC'}

def validate_launch_record(root:Path, run_rel:str, expected_script:str, expected_prefix:str, schema_prefix:str)->dict:
    rel=run_rel+'/godot_capture_launch.json'
    d=read_json(root/rel)
    if not str(d.get('schema','')).startswith(schema_prefix): raise Attempt5Error('LAUNCH_RECORD_SCHEMA_MISMATCH:'+rel)
    if d.get('headless') is not False or d.get('display_driver')!='windows' or d.get('rendering_method')!='gl_compatibility' or d.get('audio_driver')!='Dummy':
        raise Attempt5Error('LAUNCH_RECORD_RENDER_MODE_MISMATCH:'+rel)
    argv=d.get('argv',[])
    try:
        script_index=argv.index('--script')
        script=argv[script_index+1]
    except (ValueError,IndexError): raise Attempt5Error('LAUNCH_RECORD_SCRIPT_ARG_MISSING:'+rel)
    if script!=expected_script: raise Attempt5Error('LAUNCH_RECORD_SCRIPT_MISMATCH:'+rel)
    if '--windowed' not in argv or '--rendering-method' not in argv or 'gl_compatibility' not in argv or '--audio-driver' not in argv or 'Dummy' not in argv:
        raise Attempt5Error('LAUNCH_RECORD_REQUIRED_FLAGS_MISSING:'+rel)
    paths=[str(d.get('live_log',''))]
    if d.get('capture_output_root'): paths.append(str(d['capture_output_root']))
    norm=[x.replace('\\','/').lower() for x in paths]
    prefix=expected_prefix.replace('\\','/').lower()
    if not any(prefix in x for x in norm): raise Attempt5Error('LAUNCH_RECORD_OUTPUT_NAMESPACE_MISMATCH:'+rel)
    scope=str(d.get('scope',''))
    if 'NO_SMOKE18' not in scope: raise Attempt5Error('LAUNCH_RECORD_SMOKE18_SCOPE_MISSING:'+rel)
    return {'path':rel,'validation':'SEMANTIC','headless':False,'display':'windows','renderer':'gl_compatibility','audio':'Dummy'}

def verify_attempt3_runtime_evidence(root:Path)->dict:
    logs=[semantic_runtime_log(root,ATT3_RUN_REL,n,m) for n,m in ATT3_RUNTIME_MARKERS.items()]
    launch=validate_launch_record(root,ATT3_RUN_REL,
        'res://tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd',
        'artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/',
        'C11E-E6-L4-ATTEMPT3-GODOT-CAPTURE-LAUNCH-V1')
    return {'runtime_logs_semantic':len(logs),'launch_record_semantic':launch}

def verify_attempt4_runtime_evidence(root:Path)->dict:
    logs=[semantic_runtime_log(root,ATT4_RUN_REL,n,m) for n,m in ATT4_RUNTIME_MARKERS.items()]
    launch=validate_launch_record(root,ATT4_RUN_REL,
        'res://tools/c11d/d9/c11e_e6_l4_attempt4_transitive_renderer_closure_v1/CaptureLoopSelectorsAttempt4.gd',
        'artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_v1/',
        'C11E-E6-L4-ATTEMPT4-GODOT-CAPTURE-LAUNCH-V1')
    return {'runtime_logs_semantic':len(logs),'launch_record_semantic':launch,'dotnet_assembly_warning':'RECORDED_NON_FATAL'}

def verify_attempt3_evidence(root:Path):
    pin_file(root,ATT3_AUTH_REL,ATT3_AUTH_SHA)
    p=root/PREP_ROOT_REL
    pin_file(root,PREP_ROOT_REL+'/C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json',PREP_RECEIPT_SHA)
    pin_file(root,PREP_ROOT_REL+'/L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json',PREP_REPORT_SHA)
    pin_file(root,PREP_ROOT_REL+'/project_closure_manifest.json',PREP_CLOSURE_SHA)
    rec=read_json(p/'C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json')
    rep=read_json(p/'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json')
    cl=read_json(p/'project_closure_manifest.json')
    if rec.get('execution_authorized') is not False or rec.get('status')!='PASS_SIX_SELECTOR_CAPTURE_SOURCE_CLOSURE_PREPARED_NOT_EXECUTION_AUTHORIZED': raise Attempt5Error('ATT3_PREP_RECEIPT_GOVERNANCE_MISMATCH')
    if rep.get('checks_passed')!=17 or rep.get('checks_failed')!=0 or rep.get('selector_count')!=6: raise Attempt5Error('ATT3_PREP_REPORT_SEMANTICS_MISMATCH')
    if cl.get('member_count')!=49 or len(cl.get('members',[]))!=49: raise Attempt5Error('ATT3_PREP_CLOSURE_COUNT_MISMATCH')
    run=root/ATT3_RUN_REL
    for rel,digest in ATT3_DIAGNOSTIC_PINS.items(): pin_file(root,ATT3_RUN_REL+'/'+rel,digest)
    runtime=verify_attempt3_runtime_evidence(root)
    return {'prep_root':PREP_ROOT_REL,'prep_receipt_sha256':PREP_RECEIPT_SHA,'prep_report_sha256':PREP_REPORT_SHA,'attempt3_capture_root':ATT3_RUN_REL,'immutable_diagnostic_files_pinned':len(ATT3_DIAGNOSTIC_PINS),'runtime_evidence':runtime}

def is_dynamic_res_reference(path:str)->bool:
    return '%' in path or '{' in path or '}' in path

def validate_static_res_dependencies(member_paths:set[str], references:list[str])->list[str]:
    missing=[]
    for ref in references:
        rel=ref[6:] if ref.startswith('res://') else ref
        if is_dynamic_res_reference(rel): continue
        if rel not in member_paths: missing.append(rel)
    if missing: raise Attempt5Error('TEMP_PROJECT_STATIC_RES_CLOSURE_MISSING:'+','.join(sorted(set(missing))))
    return sorted(set(references))

def pin_predecessor_closure(root:Path, entries:list[dict])->dict[str,Path]:
    if len(entries)!=49:
        raise Attempt5Error('ATT3_PREDECESSOR_CLOSURE_COUNT_MISMATCH:'+str(len(entries)))
    pinned={}
    for entry in entries:
        if not isinstance(entry,dict) or not all(k in entry for k in ('path','sha256','bytes')):
            raise Attempt5Error('ATT3_PREDECESSOR_CLOSURE_ENTRY_INVALID')
        rel=entry['path']
        if rel in pinned: raise Attempt5Error('ATT3_PREDECESSOR_CLOSURE_DUPLICATE_PATH:'+str(rel))
        pinned[rel]=pin_file(root,rel,entry['sha256'],entry['bytes'])
    return pinned

def verify_static_res_closure(root:Path)->dict:
    closure_path=root/PREP_ROOT_REL/'project_closure_manifest.json'
    closure=read_json(closure_path)
    predecessor=pin_predecessor_closure(root,closure.get('members',[]))
    member_map=dict(predecessor)
    for rec in C11C_EXT:
        if rec['path'] in member_map: raise Attempt5Error('ATT5_DEPENDENCY_DUPLICATE_IN_PREDECESSOR_CLOSURE:'+rec['path'])
        member_map[rec['path']]=pin_file(root,rec['path'],rec['sha256'],rec['bytes'])
    if ATT5_CAPTURE_REL in member_map: raise Attempt5Error('ATT5_CAPTURE_HARNESS_DUPLICATE_IN_PREDECESSOR_CLOSURE')
    member_map[ATT5_CAPTURE_REL]=pin_file(root,ATT5_CAPTURE_REL,CAPTURE_SHA,CAPTURE_BYTES)
    references=[]
    for rel,p in sorted(member_map.items()):
        if not rel.lower().endswith(('.gd','.tscn','.gdshader')): continue
        try: source=p.read_text(encoding='utf-8')
        except UnicodeDecodeError: continue
        references.extend(re.findall(r'res://[A-Za-z0-9_./%{}-]+',source))
    unique=validate_static_res_dependencies(set(member_map),references)
    return {'predecessor_members_pinned':len(predecessor),'additional_frozen_c11c_dependencies_pinned':len(C11C_EXT),'attempt5_capture_harness_pinned':True,'capture_harness_sha256':CAPTURE_SHA,'member_paths':len(member_map),'static_res_references':len(unique),'missing_static_res_references':0,'dynamic_authoring_refs_excluded':sum(1 for x in unique if is_dynamic_res_reference(x[6:]))}


def verify_attempt4_evidence(root:Path):
    pin_file(root,ATT4_AUTH_REL,ATT4_AUTH_SHA,2138)
    pin_file(root,ATT4_INSTALL_REL,ATT4_INSTALL_SHA,8342)
    for rel,digest in ATT4_DIAGNOSTIC_PINS.items():
        pin_file(root,ATT4_RUN_REL+'/'+rel,digest)
    runtime=verify_attempt4_runtime_evidence(root)
    receipt=read_json(root/ATT4_RUN_REL/'receipt.json')
    report=read_json(root/ATT4_RUN_REL/'report.json')
    if receipt.get('status')!='BLOCKED_PARTIAL_EVIDENCE_PRESERVED' or receipt.get('completed_selector_ids')!=[] or receipt.get('qimage_compositions')!=0:
        raise Attempt5Error('ATT4_RECEIPT_SEMANTICS_MISMATCH')
    if report.get('failure',{}).get('message','').find('GODOT_CAPTURE_EXIT_2')<0:
        raise Attempt5Error('ATT4_REPORT_FAILURE_MISMATCH')
    return {'authorization_sha256':ATT4_AUTH_SHA,'report_sha256':ATT4_DIAGNOSTIC_PINS['report.json'],'receipt_sha256':ATT4_DIAGNOSTIC_PINS['receipt.json'],'immutable_diagnostic_files_pinned':len(ATT4_DIAGNOSTIC_PINS),'runtime_evidence':runtime}

def patch_run_namespace(source:str)->str:
    old='artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/'
    new=CAPTURE_NAMESPACE+'/'
    if source.count(old)!=1:
        raise Attempt5Error('EXECUTOR_CAPTURE_NAMESPACE_SOURCE_COUNT_MISMATCH:'+str(source.count(old)))
    patched=source.replace(old,new)
    if patched.count(new)!=1:
        raise Attempt5Error('EXECUTOR_CAPTURE_NAMESPACE_PATCH_MISMATCH')
    return patched

def verify_namespace_contract(root:Path):
    harness=pin_file(root,ATT5_CAPTURE_REL,CAPTURE_SHA,CAPTURE_BYTES).read_text(encoding='utf-8')
    needle='.contains("'+CAPTURE_NAMESPACE_CHECK+'")'
    if harness.count(needle)!=1:
        raise Attempt5Error('CAPTURE_HARNESS_NAMESPACE_ALLOWLIST_MISMATCH')
    if 'artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/' in harness:
        raise Attempt5Error('CAPTURE_HARNESS_STALE_PREDECESSOR_NAMESPACE_PRESENT')
    return {'namespace':CAPTURE_NAMESPACE,'harness_allowlist':'PASS_EXACT_ONE','executor_patch':'PASS_EXACT_ONE'}

def verify_executor_namespace_patch(root:Path)->dict:
    import ast
    p=pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES)
    source=p.read_text(encoding='utf-8')
    tree=ast.parse(source,filename=str(p))
    nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=='run']
    if len(nodes)!=1: raise Attempt5Error('EXECUTOR_RUN_FUNCTION_CARDINALITY_MISMATCH:'+str(len(nodes)))
    run_source=ast.get_source_segment(source,nodes[0])
    if not run_source: raise Attempt5Error('EXECUTOR_RUN_FUNCTION_SOURCE_UNAVAILABLE')
    patched=patch_run_namespace(run_source)
    return {'executor_sha256':EXEC_SHA,'namespace_patch_occurrences_after':patched.count(CAPTURE_NAMESPACE+'/'),'validation':'PATCH_READY'}

def verify_preflight(root:Path, godot:Path):
    pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES); pin_file(root,PREP_REL,PREP_SHA,PREP_BYTES)
    pin_file(root,D48_REL,D48_SHA,D48_BYTES); pin_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)
    pin_file(root,BASE_CAPTURE_REL,BASE_CAPTURE_SHA,BASE_CAPTURE_BYTES)
    pin_file(root,'release/C11C_FREEZE_PACKAGE_MANIFEST.json',C11C_SHA,C11C_BYTES)
    pin_file(root,POLICY_REL,POLICY_SHA); pin_file(root,MANIFEST_REL,MANIFEST_SHA)
    pin_file(root,ATT5_CAPTURE_REL,CAPTURE_SHA,CAPTURE_BYTES)
    verify_frozen_extension(root)
    pred=verify_attempt3_evidence(root)
    attempt4=verify_attempt4_evidence(root)
    namespace=verify_namespace_contract(root)
    executor_namespace=verify_executor_namespace_patch(root)
    static_closure=verify_static_res_closure(root)
    pol=read_json(root/POLICY_REL); man=read_json(root/MANIFEST_REL)
    if pol.get('status')!='DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED' or pol.get('execution_authorized') is not False: raise Attempt5Error('POLICY_V4_MUST_REMAIN_UNARMED')
    if man.get('status')!='DRAFT_UNARMED_EXECUTOR_SOURCE_PINNED_RUNTIME_TOOL_IDENTITY_AND_SEPARATE_APPROVALS_PENDING' or man.get('execution_authorized') is not False: raise Attempt5Error('MANIFEST_V4_MUST_REMAIN_UNARMED')
    if len(man.get('selectors',[]))!=6 or [x.get('selector_id') for x in man['selectors']]!=SELECTOR_IDS: raise Attempt5Error('MANIFEST_V4_SELECTOR_MATRIX_MISMATCH')
    if man.get('output',{}).get('root') != CAPTURE_NAMESPACE+'/<RUN_ID>': raise Attempt5Error('MANIFEST_V4_OUTPUT_NAMESPACE_MISMATCH')
    if godot.resolve().is_relative_to(root.resolve()): raise Attempt5Error('GODOT_MUST_BE_OUTSIDE_CHECKOUT')
    if not godot.is_file() or godot.stat().st_size!=GODOT_BYTES or sha_file(godot)!=GODOT_SHA: raise Attempt5Error('GODOT_PIN_MISMATCH')
    import PySide6
    if sys.version.split()[0]!='3.13.14': raise Attempt5Error('PYTHON_VERSION_MISMATCH:'+sys.version.split()[0])
    if PySide6.__version__!='6.11.2': raise Attempt5Error('PYSIDE6_VERSION_MISMATCH:'+PySide6.__version__)
    return {'pins':'PASS','c11c_extension':'PASS/9_OF_9','preparation_evidence':'PASS/17_OF_17_REUSED_NOT_RERUN','attempt3_diagnostic_evidence':pred,'attempt4_diagnostic_evidence':attempt4,'namespace_contract':namespace,'executor_namespace_patch':executor_namespace,'static_res_closure':static_closure,'python':sys.version.split()[0],'pyside6':PySide6.__version__,'godot_sha256':GODOT_SHA,'godot_bytes':GODOT_BYTES}

def validate_rgb_content(raw:bytes, sample_step:int=37, min_unique:int=16, min_chromatic:int=50, spread_min:int=10):
    if len(raw)!=720*1280*3: raise Attempt5Error('RENDER_CONTENT_RGB24_SIZE_INVALID')
    samples=[]
    chromatic=0; nonblack=0
    pixel_count=720*1280
    for pix in range(0,pixel_count,sample_step):
        i=pix*3; r,g,b=raw[i],raw[i+1],raw[i+2]
        samples.append((r,g,b))
        if max(r,g,b)-min(r,g,b)>=spread_min: chromatic+=1
        if max(r,g,b)>=24: nonblack+=1
    unique=len(set(samples))
    result={'sample_step_pixels':sample_step,'sampled_pixels':len(samples),'unique_rgb_samples':unique,'chromatic_samples':chromatic,'nonblack_samples':nonblack,'channel_spread_minimum':spread_min}
    if unique<min_unique or chromatic<min_chromatic or nonblack<min_chromatic:
        raise Attempt5Error('RENDER_CONTENT_FLAT_GREY_OR_BLANK:'+json.dumps(result,sort_keys=True))
    return result

def contains_fatal_marker(text:str)->str|None:
    for marker in FATAL_MARKERS:
        if marker in text: return marker
    return None

def make_capture_argv(argv:list[str], live_log:Path)->list[str]:
    if '--path' not in argv: raise Attempt5Error('CAPTURE_ARGV_MISSING_PATH')
    project=argv[argv.index('--path')+1]
    return [argv[0],'--path',project,'--script','res://'+ATT5_CAPTURE_REL,
            '--display-driver','windows','--rendering-method','gl_compatibility','--audio-driver','Dummy',
            '--windowed','--resolution','320x240','--verbose','--log-file',str(live_log)]

def build_auth_record(root:Path, operator:str):
    if not operator.strip(): raise Attempt5Error('OPERATOR_IDENTITY_REQUIRED')
    auth_path=root/AUTH_REL
    if auth_path.exists(): raise Attempt5Error('ATTEMPT5_AUTH_RECORD_ALREADY_EXISTS_NO_OVERWRITE')
    now=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
    scope={'selector_ids':SELECTOR_IDS,'frame_index':0,'godot_processes_max':2,'qimage_compositions':6,
      'historical_mp4_decode':False,'color_transform':False,'ffmpeg':False,'ffprobe':False,'audio':False,'mux':False,
      'dispatch':False,'batch_id':False,'production_renderer':False,'smoke18':False,'e6_acceptance':False,'release_authority':'NONE'}
    record={'schema':'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1','record_id':'C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EVIDENCE_CONTRACT_V4',
      'created_at_utc':now,'operator_identity':operator.strip(),'execution_authorized':True,
      'scope_id':'E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX','scope':scope,
      'approvals':{
        'successor_policy':{'status':'APPROVED','path':POLICY_REL,'sha256':POLICY_SHA,'approved_at_utc':now},
        'exact_execution_manifest':{'status':'APPROVED','path':MANIFEST_REL,'sha256':MANIFEST_SHA,'approved_at_utc':now}
      },
      'attempt_predecessor':{'attempt3_authorization_sha256':ATT3_AUTH_SHA,'attempt3_status':'BLOCKED_PARTIAL_EVIDENCE_PRESERVED','attempt4_authorization_sha256':ATT4_AUTH_SHA,'attempt4_status':'BLOCKED_PARTIAL_EVIDENCE_PRESERVED','attempt5_reason':'PREDECESSOR_RUNTIME_LOGS_SEMANTICALLY_VALIDATED; GODOT_NOT_YET_LAUNCHED'},
      'source_authority':{'c11c_frozen_manifest_sha256':C11C_SHA,'c11c_mutation':'NONE','d4_8_v2':'IMMUTABLE_BLOCKED_UNCHANGED'},
      'execution_contract':'FRAME_ZERO_ONLY_SIX_LOOP_SELECTORS_SIX_QIMAGE_COMPOSITIONS_NO_SMOKE18_NO_MEDIA_RELEASE'}
    auth_path.parent.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(record,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
    with auth_path.open('xb') as f: f.write(data)
    return sha_bytes(data)

def load_pinned_module(path:Path,name:str):
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None: raise Attempt5Error('MODULE_IMPORT_SPEC_FAILED:'+str(path))
    mod=importlib.util.module_from_spec(spec); sys.modules[name]=mod; spec.loader.exec_module(mod); return mod

def patch_executor(root:Path, executor):
    global CURRENT_RUN_ROOT, CONTENT_AUDIT
    executor.POLICY_REL=POLICY_REL; executor.POLICY_SHA=POLICY_SHA
    executor.MANIFEST_REL=MANIFEST_REL; executor.MANIFEST_SHA=MANIFEST_SHA
    executor.AUTH_REL=AUTH_REL
    orig_load_prep=executor.load_prep_module
    def reuse_prep(r):
        prep=orig_load_prep(r)
        evidence=r/PREP_ROOT_REL
        pin_file(r,PREP_ROOT_REL+'/C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json',PREP_RECEIPT_SHA)
        pin_file(r,PREP_ROOT_REL+'/L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json',PREP_REPORT_SHA)
        pin_file(r,PREP_ROOT_REL+'/project_closure_manifest.json',PREP_CLOSURE_SHA)
        report=read_json(evidence/'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json')
        if report.get('checks_passed')!=17 or report.get('checks_failed')!=0: raise Attempt5Error('REUSED_PREP_EVIDENCE_NOT_17_OF_17')
        prep.LAST_OUTPUT_ROOT=str(evidence)
        def reuse_run(_root,_godot=None): return 0
        prep.run=reuse_run
        return prep
    executor.load_prep_module=reuse_prep
    orig_copy=executor.copy_project_closure
    def copy_extended(r, closure, project, capture_spec, prep):
        global CURRENT_RUN_ROOT
        CURRENT_RUN_ROOT=Path(capture_spec['output_root']).parent
        orig_copy(r,closure,project,capture_spec,prep)
        members=list(closure['members']); seen={x['path'] for x in members}
        for rec in C11C_EXT:
            if rec['path'] in seen: raise Attempt5Error('ATT5_DEPENDENCY_DUPLICATE_IN_PREDECESSOR_CLOSURE:'+rec['path'])
            src=pin_file(r,rec['path'],rec['sha256'],rec['bytes'])
            dst=project/rec['path']; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src,dst)
            if sha_file(dst)!=rec['sha256'] or dst.stat().st_size!=rec['bytes']: raise Attempt5Error('ATT5_TEMP_DEPENDENCY_COPY_MISMATCH:'+rec['path'])
            members.append({'path':rec['path'],'bytes':rec['bytes'],'sha256':rec['sha256'],'source':'C11C_FROZEN_MANIFEST_TRANSITIVE_PRELOAD_DEPENDENCY'})
        src=pin_file(r,ATT5_CAPTURE_REL,CAPTURE_SHA,CAPTURE_BYTES)
        dst=project/ATT5_CAPTURE_REL; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src,dst)
        if sha_file(dst)!=CAPTURE_SHA: raise Attempt5Error('ATT5_CAPTURE_HARNESS_TEMP_COPY_MISMATCH')
        members.append({'path':ATT5_CAPTURE_REL,'bytes':CAPTURE_BYTES,'sha256':CAPTURE_SHA,'source':'E6_ATTEMPT5_ADDITIONAL_FAIL_FAST_CAPTURE_HARNESS'})
        members=sorted(members,key=lambda x:x['path'])
        if len(members)!=59 or len({x['path'] for x in members})!=59: raise Attempt5Error('ATT5_EXPANDED_TEMP_CLOSURE_CARDINALITY_MISMATCH:'+str(len(members)))
        closure['members']=members; closure['member_count']=len(members)
        groups=dict(closure.get('source_pin_groups',{}))
        groups.update({'attempt5_transitive_c11c_paths':9,'attempt5_capture_harness_paths':1,'total_temp_project_source_members':59})
        closure['source_pin_groups']=groups
        payload={'source_members':members,'generated_project_files':closure['generated_project_files'],
          'external_runtime_dependencies':closure['external_runtime_dependencies'],'source_pin_groups':groups}
        encoded=json.dumps(payload,sort_keys=True,separators=(',',':')).encode('utf-8')
        closure['closure_sha256']=sha_bytes(encoded)
        closure['attempt5_source_closure']={'predecessor_members':49,'added_c11c_transitive_dependencies':9,'added_e6_capture_harness':1,'total_members':59,
           'dependency_paths':[x['path'] for x in C11C_EXT],'static_res_closure':'RECONCILED_AND_PINNED'}
    executor.copy_project_closure=copy_extended
    orig_run_process=executor.run_process
    def patched_run_process(argv,label,env=None,timeout=180):
        global CURRENT_RUN_ROOT
        if label!='GODOT_CAPTURE': return orig_run_process(argv,label,env=env,timeout=timeout)
        if CURRENT_RUN_ROOT is None: raise Attempt5Error('CAPTURE_RUN_ROOT_NOT_BOUND')
        live=CURRENT_RUN_ROOT/'godot_capture.live.log'
        cap_argv=make_capture_argv(argv,live)
        (CURRENT_RUN_ROOT/'godot_capture_launch.json').write_text(json.dumps({
          'schema':'C11E-E6-L4-ATTEMPT5-GODOT-CAPTURE-LAUNCH-V1','mode':'WINDOWED_WINDOWS_DISPLAY_GL_COMPATIBILITY_DUMMY_AUDIO',
          'headless':False,'display_driver':'windows','rendering_method':'gl_compatibility','audio_driver':'Dummy','window_resolution':'320x240',
          'argv':cap_argv,'live_log':str(live),'scope':'SIX_LOOP_SELECTOR_FRAME_ZERO_ONLY_NO_SMOKE18_NO_MEDIA_AUDIO_MUX_DISPATCH'
        },indent=2)+'\n',encoding='utf-8')
        stdout_path=CURRENT_RUN_ROOT/'godot_capture.stdout.log'; stderr_path=CURRENT_RUN_ROOT/'godot_capture.stderr.log'
        start=time.monotonic(); timed_out=False; fatal=None; rc=None
        capture_env=os.environ.copy(); capture_env.update(env or {})
        with stdout_path.open('wb') as so, stderr_path.open('wb') as se:
            try:
                proc=subprocess.Popen(cap_argv,stdout=so,stderr=se,env=capture_env)
            except Exception as exc:
                return {'exit_code':127,'stdout':'','stderr':repr(exc),'argv':cap_argv,'timed_out':False,'launch_failed':True}
            while proc.poll() is None:
                try:
                    log=live.read_text(encoding='utf-8',errors='replace')[-131072:] if live.exists() else ''
                except OSError: log=''
                fatal=contains_fatal_marker(log)
                if fatal:
                    proc.terminate()
                    try: proc.wait(timeout=8)
                    except subprocess.TimeoutExpired: proc.kill(); proc.wait(timeout=5)
                    break
                if time.monotonic()-start>timeout:
                    timed_out=True; proc.terminate()
                    try: proc.wait(timeout=8)
                    except subprocess.TimeoutExpired: proc.kill(); proc.wait(timeout=5)
                    break
                time.sleep(0.25)
            rc=proc.poll()
        so_text=stdout_path.read_text(encoding='utf-8',errors='replace') if stdout_path.exists() else ''
        se_text=stderr_path.read_text(encoding='utf-8',errors='replace') if stderr_path.exists() else ''
        blocked_marker='C11E_L4_CAPTURE=BLOCKED/' if 'C11E_L4_CAPTURE=BLOCKED/' in so_text else None
        if blocked_marker and fatal is None: fatal='CAPTURE_SCRIPT_BLOCKED_MARKER'
        return {'exit_code':rc,'stdout':so_text,'stderr':se_text,'argv':cap_argv,'timed_out':timed_out,
          'timeout_seconds':timeout if timed_out else None,'fatal_log_marker':fatal,'elapsed_seconds':round(time.monotonic()-start,3)}
    executor.run_process=patched_run_process
    orig_rgb=executor.qimage_png_to_rgb24
    def audited_rgb(path:Path):
        raw=orig_rgb(path)
        if path.name=='source_frame.png':
            audit=validate_rgb_content(raw)
            audit.update({'selector_id':path.parent.name,'png_sha256':sha_file(path),'status':'PASS_CHROMATIC_NONBLANK_SOURCE_FRAME'})
            CONTENT_AUDIT.append(audit)
            if CURRENT_RUN_ROOT:
                (CURRENT_RUN_ROOT/'render_content_audit.json').write_text(json.dumps({'schema':'C11E-E6-L4-RENDER-CONTENT-AUDIT-V1','frames':CONTENT_AUDIT},indent=2)+'\n',encoding='utf-8')
        return raw
    executor.qimage_png_to_rgb24=audited_rgb
    # Change only the in-memory evidence directory label; pinned executor source remains untouched.
    import inspect
    source=inspect.getsource(executor.run)
    source2=patch_run_namespace(source)
    ns=executor.__dict__
    exec(compile(source2,'<attempt5-in-memory-executor-run>','exec'),ns,ns)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--mode',choices=['audit-evidence','execute'],required=True)
    ap.add_argument('--project-root',required=True); ap.add_argument('--python-exe'); ap.add_argument('--godot-exe')
    ap.add_argument('--operator'); ap.add_argument('--policy-approval'); ap.add_argument('--manifest-approval'); ap.add_argument('--consent')
    args=ap.parse_args(); root=Path(args.project_root).resolve()
    try:
        if args.mode=='audit-evidence':
            verify_frozen_extension(root)
            a3=verify_attempt3_evidence(root); a4=verify_attempt4_evidence(root)
            namespace=verify_namespace_contract(root)
            executor_namespace=verify_executor_namespace_patch(root)
            closure=verify_static_res_closure(root)
            pol=read_json(root/POLICY_REL); man=read_json(root/MANIFEST_REL)
            if pol.get('status')!='DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED' or pol.get('execution_authorized') is not False:
                raise Attempt5Error('POLICY_OR_MANIFEST_MUST_REMAIN_UNARMED:POLICY')
            if man.get('status')!='DRAFT_UNARMED_EXECUTOR_SOURCE_PINNED_RUNTIME_TOOL_IDENTITY_AND_SEPARATE_APPROVALS_PENDING' or man.get('execution_authorized') is not False:
                raise Attempt5Error('POLICY_OR_MANIFEST_MUST_REMAIN_UNARMED:MANIFEST')
            if len(man.get('selectors',[]))!=6 or [x.get('selector_id') for x in man['selectors']]!=SELECTOR_IDS:
                raise Attempt5Error('MANIFEST_V4_SELECTOR_MATRIX_MISMATCH')
            if man.get('output',{}).get('root') != CAPTURE_NAMESPACE+'/<RUN_ID>':
                raise Attempt5Error('MANIFEST_V4_OUTPUT_NAMESPACE_MISMATCH')
            if closure.get('member_paths') != 59:
                raise Attempt5Error('STATIC_RES_CLOSURE_COUNT_MISMATCH')
            print('ATTEMPT3_RUNTIME_EVIDENCE=PASS/SEMANTIC_LOGS_AND_LAUNCH_RECORD')
            print('ATTEMPT4_RUNTIME_EVIDENCE=PASS/SEMANTIC_LOGS_AND_LAUNCH_RECORD')
            print('IMMUTABLE_REPORT_RECEIPT_CLOSURE_PINS=PASS; MUTABLE_GODOT_LOGS=SEMANTIC_ONLY')
            print('FROZEN_C11C_TRANSITIVE_DEPENDENCIES=PASS/9_OF_9; SOURCE_CLOSURE=PASS/59')
            print('NAMESPACE_AND_EXECUTOR_PATCH=PASS/ONE_EXACT_OCCURRENCE')
            print('NAMESPACE_AND_POLICY_MANIFEST=PASS/UNARMED; SELECTORS=6/6')
            return 0
        if not all([args.python_exe,args.godot_exe,args.operator,args.policy_approval,args.manifest_approval,args.consent]):
            raise Attempt5Error('EXECUTE_MODE_REQUIRED_ARGUMENT_MISSING')
        godot=Path(args.godot_exe).resolve()
        print('ATTEMPT5_ADAPTER=SOURCE_CLOSURE_AND_POLICY_PREFLIGHT')
        identity=verify_preflight(root,godot)
        print('ATTEMPT3_EVIDENCE=PASS; PREP_AUDIT=17/17_REUSED_NOT_RERUN')
        print('TRANSITIVE_C11C_PRELOAD_DEPENDENCIES=PASS/9_OF_9; STATIC_RES_CLOSURE=PASS; C11C_SOURCE_MUTATION=NONE')
        print('ATTEMPT4_DIAGNOSTICS=PASS/IMMUTABLE_PINS_PLUS_SEMANTIC_RUNTIME_LOGS; NAMESPACE_ALIGNMENT=PASS/EXECUTOR_AND_HARNESS')
        pol=sha_file(root/POLICY_REL); man=sha_file(root/MANIFEST_REL)
        expected_policy='APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:'+POLICY_SHA
        expected_manifest='APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:'+MANIFEST_SHA
        expected_consent='AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY'
        if pol!=POLICY_SHA or args.policy_approval!=expected_policy: raise Attempt5Error('POLICY_V4_EXACT_HASH_APPROVAL_MISMATCH')
        if man!=MANIFEST_SHA or args.manifest_approval!=expected_manifest: raise Attempt5Error('MANIFEST_V4_EXACT_HASH_APPROVAL_MISMATCH')
        if args.consent!=expected_consent: raise Attempt5Error('FRESH_ATTEMPT5_CONSENT_TOKEN_MISMATCH')
        # Complete every deterministic source/policy/module patch check before creating consent evidence.
        exec_path=pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES)
        executor=load_pinned_module(exec_path,'c11e_pinned_l4_executor_attempt5_evidence_contract_v4')
        patch_executor(root,executor)
        print('ATTEMPT5_STATIC_EXECUTOR_PATCH=PASS; AUTHORIZATION_NOT_YET_CREATED')
        auth_sha=build_auth_record(root,args.operator)
        print('ATTEMPT5_AUTHORIZATION_CREATED='+AUTH_REL)
        print('ATTEMPT5_AUTHORIZATION_SHA256='+auth_sha)
        print('GODOT_CAPTURE_RENDER_MODE=WINDOWS_DISPLAY_GL_COMPATIBILITY; HEADLESS=FALSE; AUDIO=DUMMY')
        rc=executor.run(root,Path(args.python_exe).resolve(),godot)
        runroot=CURRENT_RUN_ROOT
        if runroot:
            print('RENDER_CONTENT_AUDIT='+('PASS/'+str(len(CONTENT_AUDIT))+'_OF_6' if len(CONTENT_AUDIT)==6 else 'PENDING'))
            print('ATTEMPT5_OUTPUT_ROOT='+str(runroot))
        print('E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE; SMOKE18=FALSE')
        return rc
    except Exception as exc:
        print('ATTEMPT5_BLOCKED='+type(exc).__name__+':'+str(exc),file=sys.stderr)
        if CURRENT_RUN_ROOT:
            print('PRESERVE_PARTIAL_EVIDENCE='+str(CURRENT_RUN_ROOT))
            if CONTENT_AUDIT:
                (CURRENT_RUN_ROOT/'render_content_audit.json').write_text(json.dumps({'schema':'C11E-E6-L4-RENDER-CONTENT-AUDIT-V1','frames':CONTENT_AUDIT},indent=2)+'\n',encoding='utf-8')
        print('NO_RETRY=TRUE; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE',file=sys.stderr)
        return 3

if __name__=='__main__': raise SystemExit(main())
