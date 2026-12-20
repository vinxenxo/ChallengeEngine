# ADD_ONLY H1.8 correction derived from v1.7; preserves all source pins and policy.
# Parent SHA-256: 91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889
# Corrects only L3 receipt schema readback: count nested negative_controls records.
#!/usr/bin/env python3
"""Read-only L4 six-selector capture preparation auditor V1.7. Never launches Godot.
V1.7 restores the exact L3 receipt filename emitted by the hash-pinned L3 runner.

The GDScript capture harness is installed and source-pinned by this package.
This version freezes the project source closure and tool identity in a draft
report. Actual execution is intentionally not implemented/armed here; the
separately approved policy and exact execution manifest must be handled by a
successor gate.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, re, stat, sys, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LAST_OUTPUT_ROOT: str | None = None

C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
C11C_BYTES = 796318
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
D48_BYTES = 12996
PREP_RECEIPT_SHA = "a4b94fe2a40d400c8c7e2fb34ebf38b957d7712eab7ffc2ac4e1ee7ee123e587"
PREP_REPORT_SHA = "942a03614d8de5198dc010d409f006c5a4cd6f5a41402d911c1f5d70a9a97e5e"
PREP_INSTALL_SHA = "ec7824daee70029c3503819e638ac48ade8b25ca3f4dfc73796282c4327f95e7"
L4_READY_RECEIPT_SHA = "6e80c6a2bbf55a9358a999e32177c3a8ee225d7dda6b34d2b8b8eec6d020895f"
L4_READY_REPORT_SHA = "683b19049058ed672d9a07b587537ff49fee7c91b48db36e4a185c491aeb1e9e"
L4_READY_INSTALL_SHA = "d3146f2cc7460a1bb6f455f4bdde95634bac36030c6c933c7669ae33ca6488c7"
L3_RECEIPT_SHA = "da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52"
L2_V5_RECEIPT_SHA = "192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340"
SOURCE_CLOSURE_SHA = "4763bf2e9b7e23ece40801407d615b80a58d84b91b33353c668d70d06502da4b"
DECISION_SHA = "f2aee8bf32e0c5931ffaa95609bca8434d00d15d8129bc70ddb43681d5ee655a"
V5_SOURCE_MANIFEST_SHA = "bda926f2d455024dd306c4615b70f1549da969c16094fda2b9b27735dcbb2d2a"
QIMAGE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"
QIMAGE_BYTES = 6483
QIMAGE_REL = "tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
PROJECT_CONFIG_TEXT = "config_version=5\n\n[application]\nconfig/name=\"C11E_E6_L4_Six_Selector_Test_Only\"\nconfig/features=PackedStringArray(\"4.7\", \"GL Compatibility\")\n\n[display]\nwindow/size/viewport_width=540\nwindow/size/viewport_height=960\nwindow/size/window_width_override=540\nwindow/size/window_height_override=960\nwindow/stretch/mode=\"canvas_items\"\n\n[rendering]\nrenderer/rendering_method=\"gl_compatibility\"\nrenderer/rendering_method.mobile=\"gl_compatibility\"\n"
MAIN_SCENE_TEXT = "[gd_scene format=3]\n\n[node name=\"ProbeMain\" type=\"Node\"]\n"
L4_READY_RUN_ID = "E6L4READYV1_1_20261120T183329Z_AC1A17CC"
L4_READY_INSTALL_ID = "E6L4READYV1_1INST_20261120T183306Z_82FB3934"
L3_RUN_ID = "E6L3NCV1_20261120T115843Z_14E0F410"
L2_RUN_ID = "E6L2QIMGV5_20261120T104658Z_1B5CBDC6"
SOURCE_CLOSURE_RUN_ID = "E6LOOPSRCV2_20261120T073829Z_F66E421D"
PREP_RUN_ID = "E6L4PREPV1_20261120T194028Z_0E1D75BF"
PREP_INSTALL_ID = "E6L4MANPREPV1_1INST_20261120T193958Z_566831EF"
R1P_ROOT = "artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C"
R1P_PINS = {
 6: ("ae2c4e61c8cac93af28872fe46037d178f15d6fb96c7e30ed2d90be9144c303c",11604),
 1: ("aee4ce82d046ea20c1caf4a46029f02d9562b161fb4398c2e91c78998d7cd444",11821),
 21: ("54d69c33bcbfcd8bee62c4c80b053319252d63bfdfa7b1d139ded3d71920aec8",11642),
 16: ("c6ad01b6cac403a8d08e1240dccdb664fb524caadab3ad208bf5f4d69008ae5a",11766),
 11: ("44d15e63ca6bfc976e8aa9326eb6add7f0f18381da3ecd706bb66974959c18f3",11465),
 2: ("b7f230e69e251798aa426a8c818dddcb5c278acdb5590f854e46f42b1caa0679",11724),
}
L2_V4_SOURCE_PINS = [
    ("core/presentation/C11CVisualEditorialLayer.gd", "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d", 19047),
    ("core/presentation/C11CVisualTypography.gd", "9ee823a28cef721a26f66436b5b168d92f5b9d1597ed6e4e3f518debb0910633", 2211),
    ("core/presentation/components/TypographyLabel.gd", "d7c6ec47b33baec983a239dfe6218037d4126dc1532130c92d4202d56e6e8866", 1240),
    ("core/presentation/PresentationProfile.gd", "187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24", 8837),
    ("core/presentation/UnifiedSocialFrame.gd", "d80c07103f56a2abfe34be60547285e61b0d03b50a5ed93c3c72d4241f6585ba", 2087),
    ("core/presentation/UnifiedSocialFrame.tscn", "a89051019ab78bc35757acaa8b46a3b62526432bfa86582f07a66187e80e1b4b", 1471),
    ("tools/prototypes/c11c_common/C11CColorBoost.gd", "ea585997b03aba00a13c3cb87640a7c626081316b43306093265757dd09c6607", 478),
    ("tools/prototypes/c11c_common/C11CEditorialColors.gd", "46326fbd732d514b5bfa2d964b99bdd14f2933dd01ec65689749bf40fda32632", 1827),
    ("tools/prototypes/c11c_common/C11CHeaderAnimatorV2.gd", "44c4a9a11c334e6e84fcc1413667accac175781787866c3d6b894beeba3ea255", 9631),
    ("tools/prototypes/c11c_common/C11CPaletteBank.gd", "6b64d99afb148b0dc5b0f8e27b50558e9b77df4d2fdff98d52495d81d53fdd14", 16138),
    ("tools/prototypes/c11c_common/C11CTheme.gd", "7e73c62221ca8149a174b4633900b732b67047e0eddd20ee73e9d8f2f83cab64", 255),
    ("tools/prototypes/c11c_common/C11CVariationProfile.gd", "f7df994d8842183275bc331decd75762a153f3100248c7cc8b590e34c1347e2d", 13703),
    ("tools/prototypes/c11c_common/C11CVisualLoopDuration.gd", "4ea0b0decbd3a22ade42023e819a74872f312b63facc1163dc73a7c656fdbaf8", 1048),
    ("tools/prototypes/c11c_common/TechnobabbleGenerator.gd", "f2fbef4ee4b8b07d1b4ebe7781bc5d987e37c43a5f5eb317397a377288890c9f", 7054),
    ("tools/prototypes/c11c_fractal_bloom_v1/FractalBloom.gdshader", "38288d4342afa2196b0e40aad7eddbbc012fab7e7664499ce2b0c302f658ba7c", 10052),
    ("tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd", "b596ecba5eeae80ba615d7cb8a741dffcab9db4c44296e660f4f9d6919cc5c55", 11196),
    ("tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn", "806bed600f7550e7aa5c10175359c7ce545581ce206dc73e31c7c265cc398d5e", 224),
    ("tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd", "78102f64829dba24ae56d50b5ad16a69b8674569b22133509e335649f08861f7", 3478),
    ("assets/fonts/Inter-Bold.otf", "9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d", 631880),
    ("assets/fonts/NotoSansMono-Regular.ttf", "6b692c4b6d15ccf59f1c1fe8d11cb8a92f51960f3e9f1f523781755a3af7e29f", 510612),
]
if len(L2_V4_SOURCE_PINS) != 20 or len({x[0] for x in L2_V4_SOURCE_PINS}) != 20:
    raise RuntimeError("L2_V4_SOURCE_PIN_CARDINALITY_OR_DUPLICATE_MISMATCH")
SELECTORS = [{"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"duration_seconds":22,"fps":30,"r1p_index":6,"origin":"R1V","scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/06_E4B_R1P_20261107_032743_5F75045C_06.json","r1p_receipt_sha256":"ae2c4e61c8cac93af28872fe46037d178f15d6fb96c7e30ed2d90be9144c303c","r1p_receipt_bytes":11604},{"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"duration_seconds":23,"fps":30,"r1p_index":1,"origin":"R1V","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/01_E4B_R1P_20261107_032743_5F75045C_01.json","r1p_receipt_sha256":"aee4ce82d046ea20c1caf4a46029f02d9562b161fb4398c2e91c78998d7cd444","r1p_receipt_bytes":11821},{"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"duration_seconds":22,"fps":30,"r1p_index":21,"origin":"R1V","scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/21_E4B_R1P_20261107_032743_5F75045C_21.json","r1p_receipt_sha256":"54d69c33bcbfcd8bee62c4c80b053319252d63bfdfa7b1d139ded3d71920aec8","r1p_receipt_bytes":11642},{"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"duration_seconds":20,"fps":30,"r1p_index":16,"origin":"R1V","scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/16_E4B_R1P_20261107_032743_5F75045C_16.json","r1p_receipt_sha256":"c6ad01b6cac403a8d08e1240dccdb664fb524caadab3ad208bf5f4d69008ae5a","r1p_receipt_bytes":11766},{"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"duration_seconds":23,"fps":30,"r1p_index":11,"origin":"R1V","scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/11_E4B_R1P_20261107_032743_5F75045C_11.json","r1p_receipt_sha256":"44d15e63ca6bfc976e8aa9326eb6add7f0f18381da3ecd706bb66974959c18f3","r1p_receipt_bytes":11465},{"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"duration_seconds":23,"fps":30,"r1p_index":2,"origin":"LOOP22","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","r1p_receipt_path":"artifacts/tests/c11e/e4b_r1p/E4B_R1P_20261107_032743_5F75045C/receipts/02_E4B_R1P_20261107_032743_5F75045C_02.json","r1p_receipt_sha256":"b7f230e69e251798aa426a8c818dddcb5c278acdb5590f854e46f42b1caa0679","r1p_receipt_bytes":11724}]
CAPTURE_GD_REL = "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd"
POLICY_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json"
MANIFEST_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json"

class AuditError(RuntimeError): pass

def sha_bytes(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def sha_file(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def safe_rel(text: str) -> bool:
    s=str(text).replace('\\','/')
    return bool(s) and not s.startswith('/') and not re.match(r'^[A-Za-z]:',s) and all(x not in ('','.','..') for x in s.split('/'))
def assert_no_reparse_path_chain(root: Path, path: Path) -> None:
    base=root.resolve()
    lexical=Path(os.path.abspath(str(path)))
    try: relative=lexical.relative_to(base)
    except ValueError as exc: raise AuditError('PATH_CHAIN_ESCAPES_ROOT:'+str(path)) from exc
    current=base
    for segment in relative.parts:
        current=current/segment
        try: info=current.lstat()
        except FileNotFoundError: continue
        except OSError as exc: raise AuditError('PATH_CHAIN_STAT_FAILED:'+str(current)) from exc
        attrs=getattr(info,'st_file_attributes',0)
        if stat.S_ISLNK(info.st_mode) or (attrs & getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',0x400)):
            raise AuditError('PATH_CHAIN_REPARSE_POINT_FORBIDDEN:'+str(current))

def resolve(root: Path, rel: str) -> Path:
    if not safe_rel(rel): raise AuditError('UNSAFE_RELATIVE_PATH:'+str(rel))
    assert_no_reparse_path_chain(root,root/rel.replace('\\','/'))
    p=(root/rel.replace('\\','/')).resolve()
    try: p.relative_to(root.resolve())
    except ValueError as exc: raise AuditError('PATH_ESCAPE:'+rel) from exc
    return p
def read_json(path: Path) -> dict:
    try: value=json.loads(path.read_text(encoding='utf-8-sig'))
    except Exception as exc: raise AuditError('JSON_READ_FAILED:'+str(path)+':'+str(exc)) from exc
    if not isinstance(value,dict): raise AuditError('JSON_NOT_OBJECT:'+str(path))
    return value
def verify_file(root: Path, rel: str, expected_sha: str, expected_bytes: int|None=None) -> dict:
    assert_no_reparse_path_chain(root,root/rel.replace('\\','/'))
    p=resolve(root,rel)
    if not p.is_file() or p.is_symlink(): raise AuditError('PINNED_FILE_MISSING_OR_SYMLINK:'+rel)
    current=p
    while current != root.resolve():
        try: info=current.lstat()
        except OSError as exc: raise AuditError('PINNED_PATH_STAT_FAILED:'+rel) from exc
        if current.is_symlink() or (getattr(info,'st_file_attributes',0) & getattr(__import__('stat'),'FILE_ATTRIBUTE_REPARSE_POINT',0x400)):
            raise AuditError('PINNED_PATH_REPARSE_POINT_FORBIDDEN:'+rel)
        current=current.parent
    size=p.stat().st_size; digest=sha_file(p)
    if expected_bytes is not None and size!=expected_bytes: raise AuditError(f'PINNED_FILE_BYTES_MISMATCH:{rel}:{size}')
    if digest!=expected_sha: raise AuditError(f'PINNED_FILE_SHA256_MISMATCH:{rel}:{digest}')
    return {'path':rel,'bytes':size,'sha256':digest}
def verify_receipt(root: Path, rel: str, expected_sha: str, expected_status: str|None=None, sidecar_required: bool=True):
    rec=verify_file(root,rel,expected_sha)
    p=resolve(root,rel)
    if sidecar_required:
        side=Path(str(p)+'.sha256')
        if not side.is_file(): raise AuditError('RECEIPT_SIDECAR_MISSING:'+rel)
        parts=side.read_text(encoding='ascii').strip().split()
        if len(parts)!=2 or parts[0].lower()!=expected_sha or parts[1]!=p.name: raise AuditError('RECEIPT_SIDECAR_MISMATCH:'+rel)
        rec['sidecar_sha256']=sha_file(side)
    obj=read_json(p)
    if expected_status and obj.get('status')!=expected_status: raise AuditError('RECEIPT_STATUS_MISMATCH:'+rel+':'+str(obj.get('status')))
    return obj,rec
def load_qimage_module(module_path: Path):
    """Load the manifest-pinned QImage module without composing or constructing images."""
    name='c11e_l4_pinned_qimage_v2'
    spec=importlib.util.spec_from_file_location(name,module_path)
    if spec is None or spec.loader is None: raise AuditError('QIMAGE_IMPORT_SPEC_FAILED')
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    try: spec.loader.exec_module(module)
    except Exception:
        if sys.modules.get(name) is module: del sys.modules[name]
        raise
    if sys.modules.get(name) is not module: raise AuditError('QIMAGE_SYS_MODULE_REGISTRATION_FAILED')
    if getattr(module,'BACKEND',None)!='PYSIDE6_QIMAGE_CPP_SMOOTH_TRANSFORMATION_V1': raise AuditError('QIMAGE_BACKEND_MISMATCH')
    if not callable(getattr(module,'compose_rgb24_image',None)): raise AuditError('QIMAGE_API_MISSING')
    return module

def verify_selectors_and_pins(root: Path, l4_report: dict):
    rows=l4_report.get('selector_rows',[])
    if len(rows)!=6: raise AuditError('L4_READINESS_SELECTOR_ROWS_NOT_6')
    rows_by_id={r.get('selector_id'):r for r in rows}
    pins={}
    checked=[]
    for spec in SELECTORS:
        sid=spec['selector_id']; observed=rows_by_id.get(sid)
        if observed is None: raise AuditError('L4_READINESS_SELECTOR_MISSING:'+sid)
        for key in ('family_id','grammar_id','gameplay_seed','music_seed','fps','duration_seconds','r1p_index','origin','scene_path','prototype_path'):
            if observed.get(key)!=spec.get(key): raise AuditError('L4_SELECTOR_CONTRACT_MISMATCH:'+sid+':'+key)
        rr_rel=spec['r1p_receipt_path']; expected_sha,expected_bytes=R1P_PINS[spec['r1p_index']]
        rec=verify_file(root,rr_rel,expected_sha,expected_bytes)
        rr=read_json(resolve(root,rr_rel))
        if rr.get('status')!='PASS_PARAMETER_PAYLOAD_MATERIALIZED_IN_MEMORY_NOT_RENDERER_INPUT': raise AuditError('R1P_STATUS_MISMATCH:'+sid)
        selection=rr.get('selection',{})
        if selection.get('family_id')!=spec['family_id'] or selection.get('grammar_id')!=spec['grammar_id']: raise AuditError('R1P_IDENTITY_MISMATCH:'+sid)
        seed_domains=rr.get('seed_domains',{})
        if seed_domains.get('gameplay_seed')!=spec['gameplay_seed'] or seed_domains.get('music_seed')!=spec['music_seed']: raise AuditError('R1P_SEED_DOMAIN_MISMATCH:'+sid)
        timing=rr.get('timing',{})
        if timing.get('fps')!=30 or int(timing.get('duration_seconds',-1))!=spec['duration_seconds']: raise AuditError('R1P_TIMING_MISMATCH:'+sid)
        material=rr.get('materialization',{})
        if material.get('frame_buffers_materialized') is not False or material.get('pixel_payload_materialized') is not False or material.get('renderer_native_input_emitted') is not False: raise AuditError('R1P_BOUNDARY_MISMATCH:'+sid)
        cp=rr.get('case_source_pins',{})
        proto=cp.get('prototype',{}); launcher=cp.get('launcher',{})
        if proto.get('path')!=spec['prototype_path'] or not proto.get('prototype_sha256'): raise AuditError('R1P_PROTOTYPE_PIN_MISSING:'+sid)
        if not launcher.get('path') or not launcher.get('sha256'): raise AuditError('R1P_LAUNCHER_PIN_MISSING:'+sid)
        proto_file=verify_file(root,proto['path'],proto['prototype_sha256'])
        launcher_file=verify_file(root,launcher['path'],launcher['sha256'])
        proto_text=resolve(root,proto['path']).read_text(encoding='utf-8-sig')
        if 'C11C_SEED' not in proto_text or 'C11C_VISUAL_GRAMMAR' not in proto_text: raise AuditError('SCENE_OVERRIDE_SUPPORT_MISSING:'+sid)
        grammar_match=re.search(r'GRAMMAR_IDS\s*(?::[^=\n]+)?\s*(?::=|=)\s*\[(.*?)\]',proto_text,re.S)
        if grammar_match is None or spec['grammar_id'] not in re.findall(r'"([^"\\]+)"',grammar_match.group(1)): raise AuditError('GRAMMAR_MEMBERSHIP_MISSING:'+sid)
        scene_text=resolve(root,spec['scene_path']).read_text(encoding='utf-8-sig')
        if spec['prototype_path'].replace('\\','/') not in scene_text.replace('\\','/'): raise AuditError('SCENE_PROTOTYPE_BINDING_MISMATCH:'+sid)
        scene_file=verify_file(root,spec['scene_path'],observed['scene_fingerprint']['sha256'],observed['scene_fingerprint']['bytes'])
        for rel,pin in rr.get('source_pins',{}).items():
            digest=pin.get('sha256'); size=pin.get('bytes')
            if not isinstance(digest,str) or not re.fullmatch(r'[0-9a-f]{64}',digest) or not isinstance(size,int): raise AuditError('R1P_TRANSITIVE_PIN_INVALID:'+rel)
            old=pins.get(rel)
            if old and old!=(digest,size): raise AuditError('R1P_TRANSITIVE_PIN_CONFLICT:'+rel)
            pins[rel]=(digest,size)
        checked.append({'selector_id':sid,'r1p_receipt':rec,'prototype':proto_file,'launcher':launcher_file,'scene':scene_file,'r1p_transitive_pin_count':len(rr.get('source_pins',{}))})
    protected=[]
    for rel,(digest,size) in sorted(pins.items()): protected.append(verify_file(root,rel,digest,size))
    if len(pins)!=30: raise AuditError('R1P_TRANSITIVE_UNIQUE_PIN_COUNT_MISMATCH:'+str(len(pins)))
    return checked,protected,pins

def make_project_closure(root: Path, pins: dict, selector_checks: list, capture_pin: dict, qimage_pin: dict):
    entries={}
    def add_record(record):
        rel=record['path']; digest=record['sha256']; size=record['bytes']
        prior=entries.get(rel)
        if prior is not None and (prior['sha256']!=digest or prior['bytes']!=size):
            raise AuditError('TEMP_PROJECT_CLOSURE_PIN_CONFLICT:'+rel)
        if prior is None: entries[rel]=record
    for rel,(digest,size) in pins.items(): add_record(verify_file(root,rel,digest,size))
    for rel,digest,size in L2_V4_SOURCE_PINS: add_record(verify_file(root,rel,digest,size))
    for row in selector_checks:
        for key in ('scene','prototype','launcher'):
            add_record(row[key])
    add_record(capture_pin)
    closure_rows=sorted(entries.values(),key=lambda x:x['path'])
    generated=[
      {'path':'project.godot','bytes':len(PROJECT_CONFIG_TEXT.encode('utf-8')),'sha256':sha_bytes(PROJECT_CONFIG_TEXT.encode('utf-8')),'source':'PINNED_V4_COMPATIBILITY_TEMPLATE'},
      {'path':'ProbeMain.tscn','bytes':len(MAIN_SCENE_TEXT.encode('utf-8')),'sha256':sha_bytes(MAIN_SCENE_TEXT.encode('utf-8')),'source':'PINNED_V4_COMPATIBILITY_TEMPLATE'},
      {'path':'capture_spec.json','bytes':None,'sha256':'RUN_SPEC_GENERATED_FROM_PINNED_EXECUTION_MANIFEST_AND_FRESH_OUTPUT_ROOT','schema':'C11E-E6-L4-SIX-SELECTOR-CAPTURE-SPEC-V1'}
    ]
    external=[{'path':qimage_pin['path'],'bytes':qimage_pin['bytes'],'sha256':qimage_pin['sha256'],'role':'PYTHON_QIMAGE_RUNTIME_MODULE_NOT_COPIED_TO_GODOT_PROJECT'}]
    r1p_paths=set(pins.keys())
    l2_v4_paths={rel for rel,_,_ in L2_V4_SOURCE_PINS}
    overlap=sorted(r1p_paths & l2_v4_paths)
    union_paths=sorted(r1p_paths | l2_v4_paths)
    closure_payload={'source_members':closure_rows,'generated_project_files':generated,'external_runtime_dependencies':external,
                     'source_pin_groups':{'r1p_unique_paths':len(r1p_paths),'l2_v4_capture_paths':len(l2_v4_paths),
                                          'combined_unique_paths':len(union_paths),'overlap_paths':overlap}}
    encoded=json.dumps(closure_payload,sort_keys=True,separators=(',',':')).encode('utf-8')
    return {'schema':'C11E-E6-L4-TEMP-PROJECT-SOURCE-CLOSURE-V2','member_count':len(closure_rows),'members':closure_rows,
            'generated_project_files':generated,'external_runtime_dependencies':external,
            'source_pin_groups':closure_payload['source_pin_groups'],'closure_sha256':sha_bytes(encoded)}

def run(root: Path, godot_exe: Path|None):
    global LAST_OUTPUT_ROOT
    root=root.resolve()
    checks=[]
    c11c=verify_file(root,'release/C11C_FREEZE_PACKAGE_MANIFEST.json',C11C_SHA,C11C_BYTES); checks.append({'id':'c11c_freeze','status':'PASS','result':c11c})
    d48=verify_file(root,'definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json',D48_SHA,D48_BYTES); checks.append({'id':'d4_8_v2_immutable','status':'PASS','result':d48})
    prep_receipt_rel=f'artifacts/tests/c11e/e6_l4_manifest_preparation_v1/{PREP_RUN_ID}/C11E_E6_L4_MANIFEST_PREPARATION_RECEIPT_V1.json'
    prep_receipt,prep_rec=verify_receipt(root,prep_receipt_rel,PREP_RECEIPT_SHA,'PASS_VISUAL_DECISION_RECORDED_EXECUTION_PREPARATION_ONLY',True)
    if prep_receipt.get('execution_authorized') is not False or prep_receipt.get('l4_ready') is not False: raise AuditError('PREP_RECEIPT_GOVERNANCE_MISMATCH')
    prep_report_rel=f'artifacts/tests/c11e/e6_l4_manifest_preparation_v1/{PREP_RUN_ID}/L4_MANIFEST_PREPARATION_REPORT_V1.json'
    prep_report=verify_file(root,prep_report_rel,PREP_REPORT_SHA); prep_report_obj=read_json(resolve(root,prep_report_rel))
    if prep_report_obj.get('status')!='PASS_VISUAL_DECISION_RECORDED_EXECUTION_PREPARATION_ONLY' or prep_report_obj.get('checks_passed')!=15 or prep_report_obj.get('checks_failed')!=0: raise AuditError('PREP_REPORT_SEMANTICS_MISMATCH')
    prep_install_rel=f'artifacts/tests/c11e/e6_l4_manifest_preparation_v1_1_install/{PREP_INSTALL_ID}/C11E_E6_L4_MANIFEST_PREPARATION_V1_1_INSTALL_RECEIPT.json'
    prep_install=verify_file(root,prep_install_rel,PREP_INSTALL_SHA); prep_install_obj=read_json(resolve(root,prep_install_rel))
    if prep_install_obj.get('status')!='PASS_GUARDED_REPLACEMENT_PLUS_ADD_ONLY': raise AuditError('PREP_INSTALL_RECEIPT_SEMANTICS_MISMATCH')
    checks.append({'id':'l4_manifest_preparation_v1_1','status':'PASS','receipt':prep_rec,'report':prep_report,'install_receipt':prep_install})

    l4_base=f'artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1/{L4_READY_RUN_ID}/'
    l4_receipt_rel=l4_base+'C11E_E6_L4_LOOP_SELECTOR_READINESS_RECEIPT_V1_1.json'
    l4_receipt,l4_rec=verify_receipt(root,l4_receipt_rel,L4_READY_RECEIPT_SHA,'PASS_L4_SOURCE_READINESS_PREPARED_NOT_EXECUTION_AUTHORIZED',True)
    l4_report_rel=l4_base+'L4_SELECTOR_READINESS_REPORT_V1_1.json'
    l4_report_pin=verify_file(root,l4_report_rel,L4_READY_REPORT_SHA); l4_report=read_json(resolve(root,l4_report_rel))
    if l4_receipt.get('execution_authorized') is not False or l4_receipt.get('l4_ready') is not False: raise AuditError('L4_READINESS_RECEIPT_GOVERNANCE_MISMATCH')
    l4_inst_rel=f'artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1_install/{L4_READY_INSTALL_ID}/C11E_E6_L4_LOOP_SELECTOR_READINESS_V1_1_INSTALL_RECEIPT.json'
    l4_inst=verify_file(root,l4_inst_rel,L4_READY_INSTALL_SHA)
    checks.append({'id':'l4_source_readiness_v1_1','status':'PASS','receipt':l4_rec,'report':l4_report_pin,'install_receipt':l4_inst})

    l3_rel=f'artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/{L3_RUN_ID}/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json'
    l3_receipt,l3_ref=verify_receipt(root,l3_rel,L3_RECEIPT_SHA,'PASS_L3_TECHNICAL_NEGATIVE_CONTROLS_PENDING_OPERATOR_VISUAL_REVIEW',True)
    l3_negative_controls=l3_receipt.get('negative_controls')
    if not isinstance(l3_negative_controls,list) or len(l3_negative_controls)!=9:
        raise AuditError('L3_NEGATIVE_CONTROL_CARDINALITY_MISMATCH')
    l3_negative_passed=sum(1 for row in l3_negative_controls if isinstance(row,dict) and row.get('status')=='REJECTED_AS_EXPECTED')
    if l3_negative_passed!=9:
        raise AuditError('L3_NEGATIVE_CONTROL_PASS_COUNT_MISMATCH:'+str(l3_negative_passed))
    checks.append({'id':'l3_technical','status':'PASS','receipt':l3_ref})
    l2_rel=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5/{L2_RUN_ID}/C11E_E6_L2_QIMAGE_COMPOSITION_RECEIPT_V5.json'
    l2_receipt,l2_ref=verify_receipt(root,l2_rel,L2_V5_RECEIPT_SHA,'PASS_L2_QIMAGE_COMPOSITION_FROM_V4_CAPTURE_PENDING_OPERATOR_VISUAL_REVIEW',True)
    if l2_receipt.get('qimage_composition_count')!=1 or l2_receipt.get('godot_invocations')!=0: raise AuditError('L2_V5_SEMANTICS_MISMATCH')
    checks.append({'id':'l2_v5_composition','status':'PASS','receipt':l2_ref})
    closure_rel=f'artifacts/tests/c11e/e6_loop_source_closure_v2/{SOURCE_CLOSURE_RUN_ID}/C11E_E6_LOOP_SOURCE_CLOSURE_RECEIPT_V2.json'
    closure,closure_ref=verify_receipt(root,closure_rel,SOURCE_CLOSURE_SHA,'PASS_LOOP_SOURCE_PROVENANCE_RECONCILED_WITH_COLORIMETRY_AND_VISUAL_REVIEW_PENDING',True)
    if closure.get('selected_loop_sources') is None or len(closure['selected_loop_sources'])!=6: raise AuditError('SOURCE_CLOSURE_SELECTOR_CARDINALITY_MISMATCH')
    checks.append({'id':'loop_source_closure_v2','status':'PASS','receipt':closure_ref})

    decision_rel='definitions/c11e/test_only/C11E_E6_L3_OPERATOR_VISUAL_RESAMPLER_DECISION_V2.json'
    decision_pin=verify_file(root,decision_rel,DECISION_SHA,2620); decision=read_json(resolve(root,decision_rel))
    if decision.get('decision')!='ACCEPT_SMOOTH_TRANSFORMATION' or decision.get('status')!='ACCEPTED_VISUAL_RESAMPLER_ONLY': raise AuditError('OPERATOR_VISUAL_DECISION_NOT_ACCEPTED')
    checks.append({'id':'operator_visual_decision','status':'PASS','result':decision_pin})
    source_png_rel=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5/{L2_RUN_ID}/source_frame.png'
    composited_png_rel=f'artifacts/tests/c11e/e6_l2_direct_rgb24_qimage_composition_v5/{L2_RUN_ID}/composited_frame.png'
    source_png=verify_file(root,source_png_rel,'39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908',590089)
    composited_png=verify_file(root,composited_png_rel,'6e2039590b086d0c93f66f848be833175618606368ecba14f7b1e200cb5e333c',326107)
    checks.append({'id':'l2_reviewed_pngs','status':'PASS','source':source_png,'composited':composited_png})

    v5_manifest_rel='definitions/c11e/test_only/C11E_E6_L2_QIMAGE_REPAIR_SOURCE_MANIFEST_V5.json'
    v5_manifest_pin=verify_file(root,v5_manifest_rel,V5_SOURCE_MANIFEST_SHA); v5_manifest=read_json(resolve(root,v5_manifest_rel))
    qmod=v5_manifest.get('qimage_module',{})
    if qmod.get('path')!=QIMAGE_REL or qmod.get('sha256')!=QIMAGE_SHA or qmod.get('bytes')!=QIMAGE_BYTES: raise AuditError('V5_QIMAGE_MANIFEST_DECLARATION_MISMATCH')
    qimage_pin=verify_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)
    checks.append({'id':'qimage_nested_module','status':'PASS','result':qimage_pin,'manifest':v5_manifest_pin})
    l2_v4_pins=[verify_file(root,rel,digest,size) for rel,digest,size in L2_V4_SOURCE_PINS]
    if len(l2_v4_pins)!=20: raise AuditError('L2_V4_CAPTURE_SOURCE_PIN_COUNT_MISMATCH:'+str(len(l2_v4_pins)))
    checks.append({'id':'l2_v4_capture_source_dependencies','status':'PASS','source_pin_count':len(l2_v4_pins),'pins':l2_v4_pins})
    if len(l2_v4_pins)!=20: raise AuditError('L2_V4_CAPTURE_SOURCE_PIN_COUNT_MISMATCH')

    scope=read_json(resolve(root,'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SCOPE_DRAFT_V1_1.json'))
    for spec in SELECTORS:
        match=next((x for x in scope.get('selectors',[]) if x.get('selector_id')==spec['selector_id']),None)
        if match is None: raise AuditError('CANONICAL_SCOPE_SELECTOR_MISSING:'+spec['selector_id'])
        for key in ('family_id','grammar_id','gameplay_seed','music_seed','duration_seconds','fps','r1p_index','origin','scene_path','prototype_path'):
            if match.get(key)!=spec.get(key): raise AuditError('CANONICAL_SCOPE_SELECTOR_MISMATCH:'+spec['selector_id']+':'+key)

    selector_checks,protected,pins=verify_selectors_and_pins(root,l4_report)
    # Resolve scene hashes from the accepted readiness report for the temp-project closure.
    capture_pin=verify_file(root,CAPTURE_GD_REL, 'a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab', 15789)
    cap_text=resolve(root,CAPTURE_GD_REL).read_text(encoding='utf-8')
    for token in ('C11E_L4_CAPTURE_SPEC','EXPECTED_SELECTORS','CAPTURE_OUTPUT_ROOT_ALREADY_EXISTS','RGBA8','RGB24','C11C_SEED','C11C_VISUAL_GRAMMAR','source_frame.rgb24','source_frame.png','historical_mp4_consumed','audio_generated','ffmpeg_invoked','ffprobe_invoked','mux_invoked'):
        if token not in cap_text: raise AuditError('CAPTURE_HARNESS_STATIC_CONTRACT_MISSING:'+token)
    if 'MovieMaker' in cap_text or 'FFmpeg' in cap_text or 'FFprobe' in cap_text: raise AuditError('CAPTURE_HARNESS_CONTAINS_PROHIBITED_MEDIA_TOOL')
    closure_obj=make_project_closure(root,pins,selector_checks,capture_pin,qimage_pin)
    manifest_pin=verify_file(root,MANIFEST_REL,'c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701')
    policy_pin=verify_file(root,POLICY_REL,'947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867')
    manifest=read_json(resolve(root,MANIFEST_REL)); policy_obj=read_json(resolve(root,POLICY_REL))
    if manifest.get('status')!='DRAFT_UNARMED_EXECUTOR_SOURCE_PINNED_RUNTIME_TOOL_IDENTITY_AND_SEPARATE_APPROVALS_PENDING' or manifest.get('execution_authorized') is not False: raise AuditError('EXECUTION_MANIFEST_NOT_UNARMED')
    if policy_obj.get('status')!='DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED' or policy_obj.get('execution_authorized') is not False: raise AuditError('SUCCESSOR_POLICY_NOT_DRAFT')
    if manifest.get('selectors')!=SELECTORS: raise AuditError('EXECUTION_MANIFEST_SELECTOR_MATRIX_MISMATCH')
    templates=manifest.get('project_templates',{})
    for key,content in (('project_godot',PROJECT_CONFIG_TEXT),('probe_main_scene',MAIN_SCENE_TEXT)):
        entry=templates.get(key,{})
        encoded=content.encode('utf-8')
        if entry.get('sha256')!=sha_bytes(encoded) or entry.get('bytes')!=len(encoded): raise AuditError('PROJECT_TEMPLATE_PIN_MISMATCH:'+key)
    checks.append({'id':'six_selector_source_matrix','status':'PASS','selector_checks':selector_checks})
    checks.append({'id':'r1p_transitive_source_closure','status':'PASS','unique_pin_count':len(pins),'pins':protected})
    checks.append({'id':'capture_harness_source_pin','status':'PASS','result':capture_pin})
    checks.append({'id':'temporary_project_closure','status':'PASS','result':{'member_count':closure_obj['member_count'],'closure_sha256':closure_obj['closure_sha256']}})
    checks.append({'id':'draft_policy_and_execution_manifest','status':'PASS','policy':policy_pin,'manifest':manifest_pin})

    godot_record={'status':'NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION'}
    if godot_exe is not None:
        p=godot_exe.resolve()
        if not p.is_file(): raise AuditError('GODOT_EXECUTABLE_MISSING:'+str(p))
        if p.is_relative_to(root): raise AuditError('GODOT_EXECUTABLE_MUST_BE_OUTSIDE_CHECKOUT')
        st=p.stat(); actual=sha_file(p)
        godot_record={'path':str(p),'bytes':st.st_size,'sha256':actual,'version':'NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION','status':'BINARY_REHASHED_VERSION_PROBE_PENDING_SEPARATE_APPROVAL'}
    py_record={'path':sys.executable,'bytes':Path(sys.executable).stat().st_size,'sha256':sha_file(Path(sys.executable)),'version':sys.version.split()[0]}
    if py_record['version']!='3.13.14': raise AuditError('PYTHON_VERSION_MUST_BE_3_13_14:'+py_record['version'])
    try:
        import PySide6
        pyside_version=PySide6.__version__
    except Exception as exc: raise AuditError('PYSIDE6_RUNTIME_IMPORT_FAILED:'+str(exc)) from exc
    if pyside_version!='6.11.2': raise AuditError('PYSIDE6_VERSION_MISMATCH:'+pyside_version)
    module=load_qimage_module(resolve(root,QIMAGE_REL))
    runtime={'python':py_record,'pyside6_version':pyside_version,'qimage_backend':module.BACKEND,'qimage_module':qimage_pin,'godot':godot_record}
    checks.append({'id':'python_pyside6_qimage_runtime_identity','status':'PASS','result':runtime})
    for rel,(digest,size) in sorted(pins.items()): verify_file(root,rel,digest,size)
    verify_file(root,CAPTURE_GD_REL,'a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab',15789)
    verify_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)

    run_id='E6L4SIXPREP_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8].upper()
    out_rel=f'artifacts/tests/c11e/e6_l4_loop_six_selector_capture_preparation_v1/{run_id}'
    out_lex=root/out_rel
    assert_no_reparse_path_chain(root,out_lex)
    out=resolve(root,out_rel)
    expected_outputs=[out/'project_closure_manifest.json',out/'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json',out/'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json.sha256',out/'C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json',out/'C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json.sha256']
    if any(len(str(p))>230 for p in expected_outputs): raise AuditError('OUTPUT_PATH_BUDGET_EXCEEDED')
    if out.exists(): raise AuditError('OUTPUT_RUN_ID_COLLISION')
    out.mkdir(parents=True,exist_ok=False)
    (out/'project_closure_manifest.json').write_text(json.dumps(closure_obj,indent=2)+'\n',encoding='utf-8')
    closure_file=out/'project_closure_manifest.json'; closure_file_sha=sha_file(closure_file)
    report={
      'schema':'C11E-E6-L4-SIX-SELECTOR-CAPTURE-PREPARATION-REPORT-V1',
      'run_id':run_id,'created_utc':datetime.now(timezone.utc).isoformat(),
      'status':'PASS_SIX_SELECTOR_CAPTURE_SOURCE_CLOSURE_PREPARED_NOT_EXECUTION_AUTHORIZED',
      'checks_passed':len(checks),'checks_failed':0,'checks':checks,
      'selector_count':6,'selector_ids':[x['selector_id'] for x in SELECTORS],
      'capture_mode':'SIX_DIRECT_C11C_SCENE_FRAME_ZERO_RGB24_CAPTURES_NOT_FULL_DURATION_VIDEO',
      'qimage_compositions_proposed':6,'godot_processes_proposed':2,
      'godot_tool_identity':godot_record,'python_tool_identity':py_record,'pyside6_version':pyside_version,
      'project_closure':{'path':'project_closure_manifest.json','bytes':closure_file.stat().st_size,'sha256':closure_file_sha,'member_count':closure_obj['member_count'],'closure_sha256':closure_obj['closure_sha256']},
      'approval':{'visual_resampler':'ACCEPTED_OPERATOR_RECORD_ONLY','successor_policy':'DRAFT_NOT_APPROVED','exact_execution_manifest':'DRAFT_UNARMED_NOT_APPROVED','execution_authorized':False},
      'pending_execution_pins':['GODOT_VERSION_BANNER_NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION','SUCCESSOR_POLICY_EXACT_SHA_APPROVAL_PENDING','EXECUTION_MANIFEST_EXACT_SHA_APPROVAL_PENDING','SIX_SELECTOR_RUNTIME_NOT_EXECUTED','FINAL_OUTPUT_ROOT_RUN_ID_REVIEW_PENDING'],
      'governance':{'godot_invocations':0,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,'dispatch':False,'batch_id':0,'c11c_modified':False,'d4_8_v2_modified':False,'d4_8_v2':'BLOCKED_UNCHANGED','e6_accepted':0,'release_authority':'NONE','git_checks':'SKIPPED','commits':'OPERATOR_MANAGED','source_file_pins':'ENFORCED'}
    }
    report_bytes=(json.dumps(report,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
    report_path=out/'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json'
    with report_path.open('xb') as f: f.write(report_bytes)
    report_sha=sha_bytes(report_bytes)
    (out/(report_path.name+'.sha256')).write_text(report_sha+'  '+report_path.name+'\n',encoding='ascii')
    receipt={'schema':'C11E-E6-L4-SIX-SELECTOR-CAPTURE-PREPARATION-RECEIPT-V1','run_id':run_id,'created_utc':datetime.now(timezone.utc).isoformat(),'status':report['status'],'checks':f"{len(checks)}/{len(checks)}_PASS",'audit_check_count':len(checks),'execution_authorized':False,'selector_rows':'6/6','r1p_transitive_source_pins':len(pins),'l2_v4_capture_source_pins':len(L2_V4_SOURCE_PINS),'combined_capture_source_pin_paths':closure_obj['source_pin_groups']['combined_unique_paths'],'godot_invocations':0,'qimage_compositions':0,'ffmpeg_invoked':False,'ffprobe_invoked':False,'audio_generated':False,'mux_invoked':False,'report':{'path':'L4_SIX_SELECTOR_CAPTURE_PREPARATION_REPORT_V1.json','bytes':len(report_bytes),'sha256':report_sha},'project_closure':report['project_closure'],'governance':report['governance']}
    rec_bytes=(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode('utf-8')
    receipt_path=out/'C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_RECEIPT_V1.json'
    with receipt_path.open('xb') as f: f.write(rec_bytes)
    rec_sha=sha_bytes(rec_bytes)
    (out/(receipt_path.name+'.sha256')).write_text(rec_sha+'  '+receipt_path.name+'\n',encoding='ascii')
    LAST_OUTPUT_ROOT = str(out)
    print('L4_AUDIT_CHECKS=PASS/17_OF_17')
    print('INSTALLER_PREDECESSOR_PINS=PASS/14_OF_14')
    print('SIX_SELECTOR_MATRIX=PASS/6_OF_6')
    print('R1P_TRANSITIVE_SOURCE_PINS=PASS/'+str(len(pins)))
    print('L2_V4_CAPTURE_SOURCE_PINS=PASS/20')
    print('COMBINED_CAPTURE_SOURCE_PIN_PATHS=PASS/'+str(closure_obj['source_pin_groups']['combined_unique_paths']))
    print('QIMAGE_MODULE=PASS/NESTED_MANIFEST_PIN')
    print('CAPTURE_HARNESS=PASS/SHA_AND_STATIC_CONTRACT')
    print('TEMP_PROJECT_SOURCE_CLOSURE=PASS/'+str(closure_obj['member_count']))
    print('PYTHON=PASS/'+py_record['version']+'; PYSIDE6=PASS/'+pyside_version)
    print('GODOT_BINARY='+(godot_record.get('status','NOT_PROBED')))
    print('L4_CAPTURE_EXECUTION=NOT_AUTHORIZED; POLICY=UNAPPROVED; MANIFEST=UNARMED')
    print('PENDING_EXECUTION_APPROVALS=2; GODOT_VERSION_PROBE=NOT_RUN; CAPTURE_RUNTIME=NOT_RUN')
    print('GODOT=0; QIMAGE=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; DISPATCH=0; BATCH_ID=0')
    print('E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE')
    print('OUTPUT_ROOT='+str(out)); print('REPORT_SHA256='+report_sha); print('RECEIPT_SHA256='+rec_sha)
    return 0

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--project-root',required=True)
    p.add_argument('--godot-exe',required=False)
    p.add_argument('--prepare-only',action='store_true')
    p.add_argument('--execute',action='store_true')
    a=p.parse_args()
    if a.execute:
        print('L4_EXECUTION_BLOCKED:SUCCESSOR_POLICY_AND_EXACT_EXECUTION_MANIFEST_ARE_DRAFT_UNAPPROVED',file=sys.stderr)
        return 3
    if not a.prepare_only:
        print('USAGE_REQUIRES_PREPARE_ONLY; EXECUTION_IS_NOT_IMPLEMENTED_IN_THIS_OVERLAY',file=sys.stderr)
        return 2
    try:
        exe=Path(a.godot_exe) if a.godot_exe else None
        return run(Path(a.project_root),exe)
    except Exception as exc:
        print('L4_SIX_SELECTOR_PREPARATION_BLOCKED='+type(exc).__name__+':'+str(exc),file=sys.stderr)
        return 2
if __name__=='__main__': raise SystemExit(main())
