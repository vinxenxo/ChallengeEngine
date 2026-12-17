#!/usr/bin/env python3
"""Read-only CHVIS193 P13 preflight. It never launches Godot or mutates project files."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

PROJECT_ROOT = 'C:\\Users\\vinxe\\Projects\\ChallengeEngineV01_STATELESS'
RUN_ID = 'CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5'
RUN_REL = 'artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5'
CONTROLLER_REL = 'tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS193.gd'
SCENE_REL = 'tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS193.tscn'
EXPECTED_PLAN_SHA = '0d9e3780287cb775f4716da4f83ea258aa7e21509a2222e514b430923bdd683c'
EXPECTED_PLAN_BINDING_SHA = '13c588a0da1223b63c2fab0bab7964a467cae427f446e6f75da129dd748a9650'
EXPECTED_CONTROLLER_SHA = 'a8331d00ce7bcc50acd57e04e9c8ace9f22bb79917aab49b402ce90d4c1ffb34'
EXPECTED_SCENE_SHA = '717f44acb0810a9237a7f8cafbe948d022558d96bfbf84e62835c9a5352d62c3'
GODOT_SHA = '8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d'
GODOT_HASH_PREFIX = 'a13da4feb'
GODOT_VERSION_FIELDS = {'major': 4, 'minor': 7, 'patch': 1, 'status': 'stable', 'build': 'official'}
P14_PENDING_REL = 'artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_OPERATOR_SCOPE_PENDING_V1.json'
G4_DRAFT_REL = 'artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_PREPARE_ONLY_V1.json'
FINAL_G4_REL = 'artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_FINAL_V1.json'
FINAL_BINDING_REL = 'artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_FINAL_MANIFEST_BINDING_V2.json'
GLOBAL_ROOT = 'artifacts/tests/c11e/e6_g4_smoke18_visual_v8'
CHALLENGE_RUNTIME_ROOT = 'artifacts/tests/c11e/chvis193_runtime'

def sha_file(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest()

def readj(p: Path): return json.loads(p.read_text(encoding='utf-8-sig'))

def safe(root: Path, rel: str) -> Path:
    p=Path(rel)
    if p.is_absolute() or '..' in p.parts: raise RuntimeError('UNSAFE_PATH:'+rel)
    out=(root/p).resolve()
    if root.resolve() not in out.parents: raise RuntimeError('PATH_ESCAPE:'+rel)
    return out

def verify(p: Path, expected: str):
    if not p.is_file() or sha_file(p)!=expected: raise RuntimeError('FILE_SHA_MISMATCH:'+str(p))
    side=Path(str(p)+'.sha256')
    if not side.is_file() or side.read_text(encoding='ascii').strip()!=expected+'  '+p.name: raise RuntimeError('SIDECAR_MISMATCH:'+str(p))

def main():
    ap=argparse.ArgumentParser(description='CHVIS193 read-only P13 preflight')
    ap.add_argument('--project-root',default=PROJECT_ROOT)
    a=ap.parse_args(); root=Path(a.project_root).resolve()
    if str(root).lower()!=PROJECT_ROOT.lower(): raise RuntimeError('ACTIVE_CHECKOUT_ROOT_MISMATCH')
    run=safe(root,RUN_REL)
    controller=safe(root,CONTROLLER_REL); scene=safe(root,SCENE_REL)
    verify(controller,EXPECTED_CONTROLLER_SHA); verify(scene,EXPECTED_SCENE_SHA)
    plan_path=run/'PLAN_V1.json'; verify(plan_path,EXPECTED_PLAN_SHA); plan=readj(plan_path)
    if plan.get('run_id')!=RUN_ID or plan.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('PLAN_IDENTITY_INVALID')
    if plan.get('runtime_authority',{}).get('runtime_authorized') is not False or plan.get('execution',{}).get('runtime_authorized') is not False: raise RuntimeError('PLAN_RUNTIME_AUTHORITY_NOT_HELD')
    if plan.get('integration',{}).get('controller')!='res://'+CONTROLLER_REL or plan.get('integration',{}).get('scene')!='res://'+SCENE_REL: raise RuntimeError('CHVIS193_INTEGRATION_BINDING_INVALID')
    if len(plan.get('invocation_descriptors',[]))!=18: raise RuntimeError('PLAN_DESCRIPTOR_COUNT_INVALID')
    register_path=run/'P13_APPROVAL_REGISTER_V1.json'; register_sha=sha_file(register_path); verify(register_path,register_sha); register=readj(register_path)
    if register.get('record_count')!=18 or register.get('approved_count')!=18 or register.get('runtime_authorized') is not False or register.get('runtime_run_id')!=RUN_ID: raise RuntimeError('P13_APPROVAL_REGISTER_INVALID')
    rec_by={int(x['ordinal']):x for x in register.get('records',[])}
    if set(rec_by)!=set(range(1,19)): raise RuntimeError('P13_REGISTER_ORDINALS_INVALID')
    for ordinal in range(1,19):
        name=f'{ordinal:03d}'
        dp=run/f'INVOCATION_{name}.json'; cp=run/f'P13_CANDIDATE_{name}.json'; apath=run/f'P13_BINDING_APPROVAL_{name}.json'
        if not dp.is_file() or not cp.is_file() or not apath.is_file(): raise RuntimeError('P13_ARTIFACT_MISSING:'+name)
        d=readj(dp); c=readj(cp); approval=readj(apath)
        dsha=sha_file(dp); csha=sha_file(cp); asha=sha_file(apath)
        verify(dp,dsha); verify(cp,csha); verify(apath,asha)
        row=rec_by[ordinal]
        if row.get('descriptor_sha256')!=dsha or row.get('candidate_sha256')!=csha or row.get('approval_sha256')!=asha: raise RuntimeError('P13_REGISTER_HASH_BINDING_INVALID:'+name)
        if d.get('run_id')!=RUN_ID or d.get('ordinal')!=ordinal or d.get('status')!='PREPARED_NOT_EXECUTED' or d.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('P13_DESCRIPTOR_BINDING_INVALID:'+name)
        if c.get('schema')!='C11E-CHVIS193-P13-BINDING-CANDIDATE-V1' or c.get('run_id')!=RUN_ID or c.get('invocation_ordinal')!=ordinal or c.get('runtime_authorized') is not False: raise RuntimeError('P13_CANDIDATE_BINDING_INVALID:'+name)
        if c.get('invocation_sha256')!=dsha or c.get('plan_sha256')!=EXPECTED_PLAN_SHA or c.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('P13_CANDIDATE_HASH_LINK_INVALID:'+name)
        if c.get('godot_version_fields')!=GODOT_VERSION_FIELDS or c.get('godot_executable_sha256')!=GODOT_SHA or c.get('godot_git_hash_prefix')!=GODOT_HASH_PREFIX: raise RuntimeError('P13_GODOT_TYPED_IDENTITY_INVALID:'+name)
        args=c.get('process_argv_candidate',[])
        expected_prefix=[str(c.get('godot_executable_path','')), '--path', PROJECT_ROOT, '--scene', 'res://'+SCENE_REL, '--']
        if len(args)!=12 or args[:6]!=expected_prefix or args[6:]!=c.get('exact_argv'): raise RuntimeError('P13_EXACT_ARGV_INVALID:'+name)
        if approval.get('approval_id')!='P13-CHVIS193-'+name or approval.get('status')!='APPROVED_FOR_EXACT_CHVIS193_P13_BINDING_RUNTIME_HELD' or approval.get('runtime_authorized') is not False: raise RuntimeError('P13_APPROVAL_IDENTITY_INVALID:'+name)
        b=approval.get('binding',{})
        if b.get('candidate_sha256')!=csha or b.get('descriptor_sha256')!=dsha or b.get('controller_sha256')!=EXPECTED_CONTROLLER_SHA or b.get('scene_sha256')!=EXPECTED_SCENE_SHA or b.get('runtime_run_id')!=RUN_ID: raise RuntimeError('P13_APPROVAL_CROSS_BINDING_INVALID:'+name)
        if b.get('exact_argv')!=c.get('exact_argv') or b.get('plan_sha256')!=EXPECTED_PLAN_SHA or b.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('P13_APPROVAL_ARGUMENT_BINDING_INVALID:'+name)
    draft=safe(root,G4_DRAFT_REL); draft_sha=sha_file(draft); verify(draft,draft_sha); draft_obj=readj(draft)
    if draft_obj.get('status')!='PREPARE_ONLY_P13_APPROVED_P14_PENDING' or draft_obj.get('authority',{}).get('execution_authorized') is not False: raise RuntimeError('G4_DRAFT_AUTHORITY_INVALID')
    if draft_obj.get('challenge',{}).get('run_id')!=RUN_ID or draft_obj.get('challenge',{}).get('p13_register_sha256')!=sha_file(run/'P13_APPROVAL_REGISTER_V1.json'): raise RuntimeError('G4_DRAFT_P13_BINDING_INVALID')
    p14=safe(root,P14_PENDING_REL); p14_sha=sha_file(p14); verify(p14,p14_sha); p14_obj=readj(p14)
    if p14_obj.get('status')!='PENDING_EXPLICIT_CHVIS193_G4_ONE_SHOT_OPERATOR_APPROVAL' or p14_obj.get('operator_approval',{}).get('one_shot_g4_approval_received') is not False: raise RuntimeError('P14_NOT_PENDING')
    for rel in (FINAL_G4_REL, FINAL_BINDING_REL):
        if safe(root,rel).exists(): raise RuntimeError('FINAL_P14_ARTIFACT_EXISTS_TOO_EARLY:'+rel)
    if safe(root,GLOBAL_ROOT).exists() or safe(root,CHALLENGE_RUNTIME_ROOT).exists(): raise RuntimeError('CHVIS193_RUNTIME_OUTPUT_ALREADY_EXISTS')
    auths=list(run.glob('AUTHORIZATION_REQUEST_*.json'))
    if auths: raise RuntimeError('CHVIS193_RUNTIME_AUTH_FILES_EXIST')
    print('CHVIS193_P13_READONLY_PREFLIGHT=PASS')
    print('PLAN=PASS; DESCRIPTORS=18/18; CANDIDATES=18/18; P13_APPROVALS=18/18')
    print('GODOT_IDENTITY=MAJOR_MINOR_PATCH_STATUS_BUILD_PLUS_GIT_HASH_PREFIX_PLUS_FULL_EXE_SHA256')
    print('CHVIS192_FAILED_ONE_SHOT=PRESERVED; SAME_RUN_RETRY=PROHIBITED')
    print('P14=NOT_BOUND; G4=RUNTIME_HELD; AUTHORIZATION_FILES=0; OUTPUTS=0')
    return 0

if __name__=='__main__':
    try: raise SystemExit(main())
    except Exception as exc:
        print('CHVIS193_P13_PREFLIGHT=FAIL:'+str(exc),file=sys.stderr); raise
