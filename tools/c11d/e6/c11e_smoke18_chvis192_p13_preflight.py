#!/usr/bin/env python3
"""Read-only CHVIS192 P13 source preflight. Never launches Godot or mutates project files."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path, PurePosixPath, PureWindowsPath

RUN_ID = "CH192_F1A69E6DDED9204903F32E07DCB8DE43"
RUN_REL = "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/" + RUN_ID
RUNTIME_REL = "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_runtime_v2/" + RUN_ID
CONTROLLER_REL = "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS192.gd"
SCENE_REL = "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS192.tscn"
OLD_RUN_ID = "CHVIS191PREP_20261215T164800Z_8D3F2B1A"
OLD_RUN_ROOT = "artifacts/tests/c11e/e6_g4_smoke18_visual_v6"
OLD_AUTH_REL = "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v2/" + OLD_RUN_ID + "/AUTHORIZATION_REQUEST_001.json"
OLD_LOG_REL = OLD_RUN_ROOT + "/PROCESS_LOGS/CHALLENGE/001_INVOCATION_001.log"
EXPECTED_PLAN_SHA = "4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970"
EXPECTED_PLAN_BINDING_SHA = "48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3"
EXPECTED_CONTROLLER_SHA = "6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d"
EXPECTED_SCENE_SHA = "be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516"
EXPECTED_REGISTER_SHA = "15fd64a6bd41683c80e5b12b787d0a4a6baaf547ce0305897dda030bb4980541"
EXPECTED_GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
EXPECTED_GODOT_STRING = "4.7.1.stable.mono.official"
EXPECTED_GODOT_BANNER = "4.7.1.stable.mono.official.a13da4feb"
EXPECTED_GODOT_HASH_PREFIX = "a13da4feb"
PROJECT_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"

def sha_file(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def safe(root: Path, rel: str) -> Path:
    if not rel or '\\' in rel or ':' in rel or rel.startswith('/'):
        raise RuntimeError('UNSAFE_RELATIVE_PATH:'+rel)
    parts=PurePosixPath(rel).parts
    if any(x in ('','.','..') for x in parts) or PureWindowsPath(rel).is_absolute():
        raise RuntimeError('UNSAFE_RELATIVE_PATH:'+rel)
    p=root.joinpath(*parts)
    p.resolve(strict=False).relative_to(root.resolve())
    return p

def verify_file(root: Path, rel: str, expected: str) -> None:
    p=safe(root,rel)
    if not p.is_file(): raise RuntimeError('SOURCE_FILE_MISSING:'+rel)
    actual=sha_file(p)
    if actual != expected: raise RuntimeError('SOURCE_SHA256_MISMATCH:'+rel+':'+actual)

def verify_sidecar(p: Path, expected: str) -> None:
    raw=p.read_bytes()
    if sha_file(p)!=expected: raise RuntimeError('ARTIFACT_SHA256_MISMATCH:'+p.name)
    side=Path(str(p)+'.sha256')
    if not side.is_file(): raise RuntimeError('SIDECAR_MISSING:'+p.name)
    line=side.read_text(encoding='ascii').strip()
    if line != expected+'  '+p.name: raise RuntimeError('SIDECAR_CONTENT_MISMATCH:'+p.name)

def validate_version_identity(info: dict, expected_string: str, hash_prefix: str) -> bool:
    actual_string=str(info.get('string',''))
    actual_hash=str(info.get('hash','')).lower()
    prefix=hash_prefix.lower()
    return bool(actual_string == expected_string and len(prefix)>=9 and len(actual_hash)>=len(prefix) and actual_hash.startswith(prefix))

def main() -> int:
    ap=argparse.ArgumentParser(description='CHVIS192 read-only P13 preflight')
    ap.add_argument('--project-root',required=True)
    ns=ap.parse_args()
    root=Path(ns.project_root).resolve()
    if str(root).lower()!=PROJECT_ROOT.lower(): raise RuntimeError('ACTIVE_PROJECT_ROOT_MISMATCH')
    run=safe(root,RUN_REL)
    plan_path=run/'PLAN_V1.json'
    verify_sidecar(plan_path,EXPECTED_PLAN_SHA)
    plan=json.loads(plan_path.read_text(encoding='utf-8'))
    if plan.get('run_id')!=RUN_ID or plan.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('PLAN_IDENTITY_INVALID')
    if plan.get('runtime_authority',{}).get('runtime_authorized') is not False: raise RuntimeError('PLAN_RUNTIME_AUTHORITY_NOT_HELD')
    if plan.get('governance',{}).get('e6_accepted')!='0/18': raise RuntimeError('E6_STATUS_INVALID')
    if plan.get('integration',{}).get('controller')!='res://'+CONTROLLER_REL or plan.get('integration',{}).get('scene')!='res://'+SCENE_REL: raise RuntimeError('CHVIS192_INTEGRATION_BINDING_INVALID')
    verify_file(root,CONTROLLER_REL,EXPECTED_CONTROLLER_SHA)
    verify_file(root,SCENE_REL,EXPECTED_SCENE_SHA)
    candidates=[]
    for ordinal in range(1,19):
        desc_name=f'INVOCATION_{ordinal:03d}.json'
        cand_name=f'P13_CANDIDATE_{ordinal:03d}.json'
        dp=run/desc_name; cp=run/cand_name
        if not dp.is_file() or not cp.is_file(): raise RuntimeError('P13_ARTIFACT_MISSING:'+str(ordinal))
        dsha=sha_file(dp); csha=sha_file(cp)
        verify_sidecar(dp,dsha); verify_sidecar(cp,csha)
        d=json.loads(dp.read_text(encoding='utf-8')); c=json.loads(cp.read_text(encoding='utf-8'))
        if d.get('ordinal')!=ordinal or d.get('run_id')!=RUN_ID or d.get('status')!='PREPARED_NOT_EXECUTED': raise RuntimeError('DESCRIPTOR_BINDING_INVALID:'+str(ordinal))
        if d.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('DESCRIPTOR_PLAN_BINDING_INVALID:'+str(ordinal))
        if c.get('invocation_ordinal')!=ordinal or c.get('run_id')!=RUN_ID or c.get('runtime_authorized') is not False or c.get('status')!='PENDING_OPERATOR_AUTHORIZATION': raise RuntimeError('CANDIDATE_PENDING_STATE_INVALID:'+str(ordinal))
        if c.get('invocation_sha256')!=dsha or c.get('plan_sha256')!=EXPECTED_PLAN_SHA or c.get('plan_binding_sha256')!=EXPECTED_PLAN_BINDING_SHA: raise RuntimeError('CANDIDATE_HASH_BINDING_INVALID:'+str(ordinal))
        if c.get('godot_version')!=EXPECTED_GODOT_STRING or c.get('godot_version_banner')!=EXPECTED_GODOT_BANNER or c.get('godot_git_hash_prefix')!=EXPECTED_GODOT_HASH_PREFIX: raise RuntimeError('CANDIDATE_GODOT_VERSION_IDENTITY_INVALID:'+str(ordinal))
        args=c.get('process_argv_candidate',[])
        expected_prefix=[r'C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe','--path',PROJECT_ROOT,'--scene','res://'+SCENE_REL,'--']
        if len(args)!=12 or args[:6]!=expected_prefix or args[6:]!=c.get('exact_argv'): raise RuntimeError('P13_EXACT_ARGV_INVALID:'+str(ordinal))
        if c.get('godot_executable_sha256')!=EXPECTED_GODOT_SHA or c.get('godot_executable_path')!=expected_prefix[0]: raise RuntimeError('P13_GODOT_BINARY_PIN_INVALID:'+str(ordinal))
        if len(c.get('exact_argv',[]))!=6 or c.get('max_concurrency')!=1 or c.get('process_count')!=18 or c.get('timeout_seconds')!=180 or c.get('failure_policy')!='STOP_FIRST_FAILURE': raise RuntimeError('P13_EXECUTION_SCOPE_INVALID:'+str(ordinal))
        if any(c.get(k)!=0 for k in ('audio','d3','media','dispatch','encode','ffmpeg','ffprobe','mux')) or c.get('release_authority')!='NONE': raise RuntimeError('P13_PROHIBITED_SCOPE_INVALID:'+str(ordinal))
        auth=run/f'AUTHORIZATION_REQUEST_{ordinal:03d}.json'
        if auth.exists() or Path(str(auth)+'.sha256').exists(): raise RuntimeError('NEW_RUNTIME_AUTHORIZATION_ALREADY_EXISTS:'+str(ordinal))
        output=safe(root,d['output_relative_path'])
        if output.exists(): raise RuntimeError('NEW_CHALLENGE_OUTPUT_ALREADY_EXISTS:'+str(ordinal))
        candidates.append((ordinal,csha,dsha))
    if len(plan.get('invocation_descriptors',[]))!=18: raise RuntimeError('PLAN_DESCRIPTOR_COUNT_INVALID')
    reg=run/'P13_CANDIDATE_REGISTER_V1.json'
    verify_sidecar(reg,EXPECTED_REGISTER_SHA)
    rd=json.loads(reg.read_text(encoding='utf-8'))
    if rd.get('candidate_count')!=18 or rd.get('status')!='PENDING_OPERATOR_APPROVAL_18_OF_18_RUNTIME_HELD' or rd.get('approval_boundary',{}).get('p13_approval_records_created') is not False or rd.get('runtime_boundary',{}).get('runtime_authorized') is not False: raise RuntimeError('P13_REGISTER_STATUS_INVALID')
    rec_by={int(x['ordinal']):x for x in rd.get('records',[])}
    if len(rec_by)!=18: raise RuntimeError('P13_REGISTER_RECORD_COUNT_INVALID')
    for ordinal,csha,dsha in candidates:
        rec=rec_by.get(ordinal,{})
        if rec.get('candidate_sha256')!=csha or rec.get('descriptor_sha256')!=dsha: raise RuntimeError('P13_REGISTER_HASH_BINDING_INVALID:'+str(ordinal))
    # Verify all 18 candidate inputs (config + envelope + envelope sidecar) directly against the descriptor pins.
    for ordinal in range(1,19):
        d=json.loads((run/f'INVOCATION_{ordinal:03d}.json').read_text(encoding='utf-8'))
        verify_file(root,d['canonical_config_path'],d['canonical_config_sha256'])
        verify_file(root,d['envelope_path'],d['envelope_sha256'])
        if d.get('envelope_sidecar_path'):
            verify_file(root,d['envelope_sidecar_path'],d['envelope_sidecar_sha256'])
    # Confirm the previous one-shot is preserved and failed, not reset or reused.
    old_state=safe(root,OLD_RUN_ROOT+'/G4_RUN_STATE_V1.json')
    old_auth=safe(root,OLD_AUTH_REL)
    old_auth_sidecar=safe(root,OLD_AUTH_REL+'.sha256')
    old_marker=safe(root,OLD_RUN_ROOT+'/G4_ONE_SHOT_STARTED.json')
    old_log=safe(root,OLD_LOG_REL)
    for p,label in ((old_state,'OLD_G4_RUN_STATE'),(old_auth,'OLD_CONSUMED_AUTHORIZATION'),(old_auth_sidecar,'OLD_CONSUMED_AUTHORIZATION_SIDECAR'),(old_marker,'OLD_ONE_SHOT_MARKER'),(old_log,'OLD_GODOT_FAILURE_LOG')):
        if not p.is_file(): raise RuntimeError(label+'_MISSING_PRESERVE_INCIDENT_EVIDENCE')
    state=json.loads(old_state.read_text(encoding='utf-8'))
    if state.get('status')!='FAILED_STOP_FIRST_FAILURE_NO_RETRY' or state.get('manifest_sha256')!='d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b' or state.get('same_run_retry')!='PROHIBITED' or state.get('first_failure',{}).get('error')!='GODOT_EXIT_NONZERO:1:2': raise RuntimeError('OLD_G4_FAILURE_STATE_CHANGED')
    marker=json.loads(old_marker.read_text(encoding='utf-8'))
    if marker.get('manifest_sha256')!='d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b' or marker.get('same_run_retry')!='PROHIBITED': raise RuntimeError('OLD_G4_ONE_SHOT_MARKER_CHANGED')
    auth_sha=sha_file(old_auth); side_line=old_auth_sidecar.read_text(encoding='ascii').strip()
    if side_line!=auth_sha+'  AUTHORIZATION_REQUEST_001.json': raise RuntimeError('OLD_G4_AUTHORIZATION_SIDECAR_MISMATCH')
    if 'GODOT_VERSION_AUTHORIZATION_MISMATCH' not in old_log.read_text(encoding='utf-8',errors='replace'): raise RuntimeError('OLD_GODOT_FAILURE_LOG_MISMATCH')
    # 32 unique live source pins; omit AGENTS.md and .continue/rules/CONTINUE.md as non-required continuity files.
    for row in [{"bytes":796318,"path":"release/C11C_FREEZE_PACKAGE_MANIFEST.json","sha256":"e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"},{"bytes":12996,"path":"definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json","sha256":"0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"},{"bytes":26627,"path":"tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd","sha256":"c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"},{"bytes":5256,"path":"tools/c11d/d3/c11d_music_engine_v5.py","sha256":"03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1"},{"bytes":2818,"path":"definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json","sha256":"0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de"},{"bytes":8128,"path":"definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json","sha256":"a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa"},{"bytes":151984,"path":"definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json","sha256":"6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7"},{"bytes":1943,"path":"definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json","sha256":"12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8"},{"bytes":3313,"path":"definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json","sha256":"8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2"},{"bytes":14167,"path":"tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd","sha256":"d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"},{"bytes":19047,"path":"core/presentation/C11CVisualEditorialLayer.gd","sha256":"f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d"},{"bytes":2211,"path":"core/presentation/C11CVisualTypography.gd","sha256":"9ee823a28cef721a26f66436b5b168d92f5b9d1597ed6e4e3f518debb0910633"},{"bytes":9631,"path":"tools/prototypes/c11c_common/C11CHeaderAnimatorV2.gd","sha256":"44c4a9a11c334e6e84fcc1413667accac175781787866c3d6b894beeba3ea255"},{"bytes":2087,"path":"core/presentation/UnifiedSocialFrame.gd","sha256":"d80c07103f56a2abfe34be60547285e61b0d03b50a5ed93c3c72d4241f6585ba"},{"bytes":1471,"path":"core/presentation/UnifiedSocialFrame.tscn","sha256":"a89051019ab78bc35757acaa8b46a3b62526432bfa86582f07a66187e80e1b4b"},{"bytes":384,"path":"core/timeline/VideoTimeline.gd","sha256":"0887364e8ca682e729908cef337c5d7877343d9b85e27954312ca1d104450114"},{"bytes":39767,"path":"GeneradorMaestro.gd","sha256":"d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82"},{"bytes":1086,"path":"Main.tscn","sha256":"5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"},{"bytes":868,"path":"project.godot","sha256":"d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"},{"bytes":4200,"path":"definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json","sha256":"764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5"},{"bytes":2907,"path":"docs/current/d/D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md","sha256":"3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461"},{"bytes":55517,"path":"tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v2.py","sha256":"9e14bf0deb065ae94537ce1814c992d28ad61277790d7422e1318bed63108128"},{"bytes":2260,"path":"docs/current/d/D1.1_CHALLENGE_VISUAL_EDITORIAL_MAPPING_V1.0.md","sha256":"7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84"},{"bytes":1797,"path":"docs/current/d/D1.7_CHALLENGE_VISUAL_EDITORIAL_DECLARATIVE_MAPPING.md","sha256":"283a659af9c9d8c482355ef77fedd0ccc7bfc7461b60b867ecc1a9ac3a60950a"},{"bytes":44857,"path":"artifacts/tests/c11d_d1/d1_1_visual_editorial_mapping.json","sha256":"667ea84a5e26dd2d218ec18c75d217e3dedaac0370ea47120673c494d81723c6"},{"bytes":48247,"path":"artifacts/tests/c11d_d1/d1_7_challenge_mapping/d1_7_challenge_visual_editorial_mapping.json","sha256":"c78fe0d5f06387a6297a1dc8cf6f464b0df945968e2c81b328701f4e9a0e0b66"},{"bytes":2193,"path":"artifacts/tests/c11d_d1/d1_5_layout_profile_instagram_reels_v1.json","sha256":"8d63102432cdac3c85ef2f04c4e3b87fae7c185a92434b329a996b5d748ab7fa"},{"bytes":5560,"path":"docs/current/d/D_RENDERER_EDITORIAL_FIELD_CONSUMPTION_AUDIT_CHECKPOINT_V1.md","sha256":"a4b540dce0797cf47bb3b6bc9405a9aedf792bfbb60ea8149322eecaac60a489"},{"bytes":4606,"path":"docs/current/d/D_RENDERER_EDITORIAL_FIELD_ROUTING_VISIBILITY_RECONCILIATION_CHECKPOINT_V1.md","sha256":"db2ed4a6565315e1446bec153b34bbe2fc6fc28e8083ecbee22e0dc5856312c3"},{"bytes":3766,"path":"docs/current/d/D_RENDERER_EDITORIAL_FIELD_WINDOW_PROPOSAL_CHECKPOINT_V1.md","sha256":"0eff10de60f321dfb4d831da660016c457261379db1f52b7da3fc0df909260fd"},{"bytes":8837,"path":"core/presentation/PresentationProfile.gd","sha256":"187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24"},{"bytes":21702,"path":"tools/c11d/d9/c11e_e4a_challenge_pixel_review.py","sha256":"939a12f369df9eaa0dbaf5b06b0635a0d4dc906e14fd7d5bdf9c12b3ec2b97a0"}]:
        verify_file(root,row['path'],row['sha256'])
    print('CHVIS192_P13_READONLY_PREFLIGHT=PASS')
    print('PLAN=PASS; DESCRIPTORS=18/18; CANDIDATES=18/18; SIDECARS=PASS')
    print('GODOT_VERSION_IDENTITY=STRING_AND_GIT_HASH_PREFIX_SPLIT')
    print('CHVIS191_FAILED_ONE_SHOT=PRESERVED; OLD_AUTHORIZATION=UNCHANGED')
    print('GODOT_LAUNCHED=0; QIMAGE_INVOKED=0; FFMPEG_INVOKED=0; AUDIO_PROCESSED=0')
    print('P13_APPROVAL=0/18_PENDING; P14=NOT_CREATED; G4=NOT_AUTHORIZED')
    return 0

if __name__=='__main__':
    try: raise SystemExit(main())
    except Exception as exc:
        print('CHVIS192_P13_PREFLIGHT=FAIL:'+str(exc),file=sys.stderr)
        raise SystemExit(2)
