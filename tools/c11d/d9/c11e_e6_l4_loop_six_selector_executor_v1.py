#!/usr/bin/env python3
"""One-shot, TEST_ONLY L4 six-selector capture and QImage executor.

The runner is fail-closed. It validates the exact V1.7 source audit, exact V2
policy/manifest pins, a separate operator authorization record, the live Godot
binary identity and Python/PySide6/QImage runtime before launching anything.
It performs at most two Godot processes and exactly six QImage compositions.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import inspect
import json
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve()
PREP_REL = "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py"
PREP_SHA = "91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889"
C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
C11C_BYTES = 796318
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
D48_BYTES = 12996
POLICY_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json"
POLICY_SHA = "947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867"
MANIFEST_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json"
MANIFEST_SHA = "c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701"
AUTH_REL = "definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json"
QIMAGE_REL = "tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
QIMAGE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"
QIMAGE_BYTES = 6483
CAPTURE_REL = "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd"
CAPTURE_SHA = "a1e33d63da3a7e258bde90cf8184eb5dc4860b1126652e8c6c2392afb87fbaab"
CAPTURE_BYTES = 15789
EXPECTED_GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
EXPECTED_GODOT_BYTES = 179589128
GODOT_VERSION_TOKEN = "4.7.1.stable.mono.official.a13da4feb"
SELECTOR_IDS = ["E6-L-01", "E6-L-02", "E6-L-03", "E6-L-04", "E6-L-05", "E6-L-06"]
EXPECTED_SELECTOR_ROWS = [
    {"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"duration_seconds":22,"fps":30,"r1p_index":6,"origin":"R1V"},
    {"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"duration_seconds":23,"fps":30,"r1p_index":1,"origin":"R1V"},
    {"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"duration_seconds":22,"fps":30,"r1p_index":21,"origin":"R1V"},
    {"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"duration_seconds":20,"fps":30,"r1p_index":16,"origin":"R1V"},
    {"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"duration_seconds":23,"fps":30,"r1p_index":11,"origin":"R1V"},
    {"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"duration_seconds":23,"fps":30,"r1p_index":2,"origin":"LOOP22"},
]
PROJECT_CONFIG = None  # bound from the hash-pinned V1.7 preparation module
MAIN_SCENE = None

class ExecutorError(RuntimeError):
    pass

def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def sha_file(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()

def safe_file(root: Path, rel: str, digest: str, size: int|None=None) -> Path:
    if not isinstance(rel,str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise ExecutorError("UNSAFE_RELATIVE_PATH:"+str(rel))
    root=root.resolve(); p=root.joinpath(*Path(rel.replace("\\","/")).parts)
    try: p.resolve().relative_to(root)
    except ValueError as exc: raise ExecutorError("PATH_ESCAPE:"+rel) from exc
    current=p
    while current != root:
        if current.exists() and (current.is_symlink() or getattr(current.stat(),"st_file_attributes",0)&0x400):
            raise ExecutorError("REPARSE_PATH_FORBIDDEN:"+rel)
        current=current.parent
    if not p.is_file(): raise ExecutorError("PINNED_FILE_MISSING:"+rel)
    if size is not None and p.stat().st_size!=size: raise ExecutorError("PINNED_BYTES_MISMATCH:"+rel)
    actual=sha_file(p)
    if actual!=digest: raise ExecutorError("PINNED_SHA256_MISMATCH:"+rel+":"+actual)
    return p

def read_json(path: Path) -> dict:
    value=json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value,dict): raise ExecutorError("JSON_NOT_OBJECT:"+str(path))
    return value

def load_prep_module(root: Path):
    path=safe_file(root,PREP_REL,PREP_SHA)
    name="c11e_l4_preparation_v1_7_pinned"
    spec=importlib.util.spec_from_file_location(name,path)
    if spec is None or spec.loader is None: raise ExecutorError("PREPARATION_MODULE_IMPORT_SPEC_FAILED")
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    try: spec.loader.exec_module(module)
    except Exception:
        if sys.modules.get(name) is module: del sys.modules[name]
        raise
    return module

def verify_authorization(root: Path, policy: dict, manifest: dict) -> dict:
    path=root/AUTH_REL
    if not path.is_file() or path.is_symlink():
        raise ExecutorError("OPERATOR_AUTHORIZATION_RECORD_MISSING; expected="+AUTH_REL)
    current=path
    while current != root.resolve():
        if current.is_symlink() or (getattr(current.stat(),"st_file_attributes",0)&0x400):
            raise ExecutorError("AUTHORIZATION_RECORD_REPARSE_CHAIN_FORBIDDEN")
        current=current.parent
    record=read_json(path)
    if record.get("schema")!="C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1": raise ExecutorError("AUTHORIZATION_SCHEMA_MISMATCH")
    if record.get("execution_authorized") is not True: raise ExecutorError("EXECUTION_AUTHORIZATION_NOT_TRUE")
    if record.get("scope_id")!="E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX": raise ExecutorError("AUTHORIZATION_SCOPE_ID_MISMATCH")
    ap=record.get("approvals",{})
    pa=ap.get("successor_policy",{}); ma=ap.get("exact_execution_manifest",{})
    if pa.get("status")!="APPROVED" or pa.get("sha256")!=POLICY_SHA or not pa.get("approved_at_utc"):
        raise ExecutorError("SUCCESSOR_POLICY_EXACT_HASH_APPROVAL_MISSING_OR_MISMATCH")
    if ma.get("status")!="APPROVED" or ma.get("sha256")!=MANIFEST_SHA or not ma.get("approved_at_utc"):
        raise ExecutorError("EXECUTION_MANIFEST_EXACT_HASH_APPROVAL_MISSING_OR_MISMATCH")
    if not isinstance(record.get("operator_identity"),str) or not record["operator_identity"].strip():
        raise ExecutorError("OPERATOR_IDENTITY_FIELD_REQUIRED")
    for approval_name, approval_obj in (("successor_policy",pa),("exact_execution_manifest",ma)):
        try:
            stamp=str(approval_obj.get("approved_at_utc", "")).replace("Z", "+00:00")
            parsed=datetime.fromisoformat(stamp)
            if parsed.tzinfo is None or parsed.utcoffset().total_seconds()!=0: raise ValueError("UTC_timezone_required")
        except Exception as exc:
            raise ExecutorError("APPROVAL_TIMESTAMP_NOT_ISO8601_UTC:"+approval_name) from exc
    if record.get("scope")!={
        "selector_ids":SELECTOR_IDS,"frame_index":0,"godot_processes_max":2,
        "qimage_compositions":6,"historical_mp4_decode":False,"color_transform":False,
        "ffmpeg":False,"ffprobe":False,"audio":False,"mux":False,"dispatch":False,"batch_id":False,
        "production_renderer":False,"smoke18":False,"e6_acceptance":False,"release_authority":"NONE"
    }:
        raise ExecutorError("AUTHORIZATION_SCOPE_FIELDS_MISMATCH")
    if policy.get("execution_authorized") is not False or manifest.get("execution_authorized") is not False:
        raise ExecutorError("SOURCE_POLICY_OR_MANIFEST_MUST_REMAIN_UNARMED; separate exact-hash record is required")
    return {"path":AUTH_REL,"sha256":sha_file(path),"bytes":path.stat().st_size,"operator_identity":record["operator_identity"],"approvals":ap}

def verify_live_tools(root: Path, godot_exe: Path):
    if sys.version.split()[0]!="3.13.14": raise ExecutorError("PYTHON_VERSION_MISMATCH:"+sys.version.split()[0])
    import PySide6
    if PySide6.__version__!="6.11.2": raise ExecutorError("PYSIDE6_VERSION_MISMATCH:"+PySide6.__version__)
    godot=godot_exe.resolve()
    if not godot.is_file(): raise ExecutorError("GODOT_EXECUTABLE_MISSING")
    try: godot.relative_to(root.resolve()); raise ExecutorError("GODOT_MUST_BE_OUTSIDE_ACTIVE_CHECKOUT")
    except ValueError: pass
    if godot.stat().st_size!=EXPECTED_GODOT_BYTES: raise ExecutorError("GODOT_BYTES_MISMATCH")
    if sha_file(godot)!=EXPECTED_GODOT_SHA: raise ExecutorError("GODOT_SHA256_MISMATCH")
    safe_file(root,QIMAGE_REL,QIMAGE_SHA,QIMAGE_BYTES)
    return {"python":{"path":sys.executable,"version":sys.version.split()[0],"sha256":sha_file(Path(sys.executable))},
            "pyside6":{"version":PySide6.__version__},
            "godot":{"path":str(godot),"bytes":godot.stat().st_size,"sha256":EXPECTED_GODOT_SHA,"version_required":GODOT_VERSION_TOKEN}}

def _decode_process_output(value: Any) -> str:
    if value is None: return ""
    if isinstance(value,bytes): return value.decode("utf-8","replace")
    return str(value)

def run_process(argv: list[str], label: str, env: dict[str,str]|None=None, timeout: int=180):
    """Run one bounded process and return captured output even on failure/timeout."""
    try:
        result=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,timeout=timeout,check=False)
        return {"exit_code":result.returncode,"stdout":_decode_process_output(result.stdout),"stderr":_decode_process_output(result.stderr),"argv":argv,"timed_out":False}
    except subprocess.TimeoutExpired as exc:
        return {"exit_code":None,"stdout":_decode_process_output(exc.stdout),"stderr":_decode_process_output(exc.stderr),"argv":argv,"timed_out":True,"timeout_seconds":timeout}

def copy_project_closure(root: Path, closure: dict, project: Path, capture_spec: dict, prep_module):
    project.mkdir(parents=True,exist_ok=False)
    members=closure.get("members")
    if not isinstance(members,list) or not members: raise ExecutorError("PROJECT_CLOSURE_MEMBERS_MISSING")
    for entry in members:
        rel=entry.get("path"); digest=entry.get("sha256"); size=entry.get("bytes")
        src=safe_file(root,rel,digest,size)
        dst=project.joinpath(*Path(rel).parts)
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src,dst)
        if dst.stat().st_size!=size or sha_file(dst)!=digest: raise ExecutorError("TEMP_PROJECT_COPY_MISMATCH:"+rel)
    (project/"project.godot").write_text(prep_module.PROJECT_CONFIG_TEXT,encoding="utf-8",newline="\n")
    (project/"ProbeMain.tscn").write_text(prep_module.MAIN_SCENE_TEXT,encoding="utf-8",newline="\n")
    (project/"capture_spec.json").write_text(json.dumps(capture_spec,indent=2)+"\n",encoding="utf-8",newline="\n")

def qimage_result_to_rgb24(module, result: Any) -> bytes:
    """Accept only the exact V5 compositor contract: a 720x1280 RGB888 QImage."""
    from PySide6.QtGui import QImage
    if not isinstance(result, QImage):
        raise ExecutorError("QIMAGE_API_RETURN_MUST_BE_QIMAGE:"+type(result).__name__)
    if result.isNull() or (result.width(),result.height())!=(720,1280):
        raise ExecutorError("QIMAGE_RETURNED_DIMENSIONS_INVALID")
    if result.format()!=QImage.Format.Format_RGB888:
        raise ExecutorError("QIMAGE_RETURNED_FORMAT_MUST_BE_RGB888")
    if result.bytesPerLine()!=2160 or result.sizeInBytes()!=2764800:
        raise ExecutorError("QIMAGE_RETURNED_STRIDE_OR_SIZE_INVALID")
    raw=bytes(result.constBits())
    if len(raw)!=2764800:
        raise ExecutorError("QIMAGE_RGB24_OUTPUT_LENGTH_MISMATCH:"+str(len(raw)))
    return raw

def compose_one(module, source_rgb24: bytes) -> bytes:
    """Call the exact API independently exercised by L2 V5; never guess arguments."""
    fn=getattr(module,"compose_rgb24_image",None)
    if not callable(fn): raise ExecutorError("PINNED_QIMAGE_FUNCTION_MISSING")
    sig=inspect.signature(fn)
    params=list(sig.parameters.values())
    expected=["source_bytes","width","height"]
    if [p.name for p in params]!=expected or any(p.kind not in (inspect.Parameter.POSITIONAL_ONLY,inspect.Parameter.POSITIONAL_OR_KEYWORD) for p in params):
        raise ExecutorError("QIMAGE_API_SIGNATURE_MISMATCH_EXPECTED_source_bytes_width_height:"+str(sig))
    if any(p.default is not inspect.Parameter.empty for p in params):
        raise ExecutorError("QIMAGE_API_SIGNATURE_DEFAULTS_NOT_ALLOWED:"+str(sig))
    try:
        result=fn(source_rgb24,720,1280)
    except Exception as exc:
        raise ExecutorError("QIMAGE_COMPOSITION_CALL_FAILED:"+type(exc).__name__+":"+str(exc)) from exc
    return qimage_result_to_rgb24(module,result)

def qimage_png_to_rgb24(path: Path) -> bytes:
    from PySide6.QtGui import QImage
    image=QImage(str(path))
    if image.isNull() or (image.width(),image.height())!=(720,1280):
        raise ExecutorError("PNG_QIMAGE_DECODE_OR_DIMENSIONS_FAILED:"+path.name)
    image=image.convertToFormat(QImage.Format.Format_RGB888)
    if image.isNull() or image.bytesPerLine()!=2160 or image.sizeInBytes()!=2764800:
        raise ExecutorError("PNG_QIMAGE_RGB24_LAYOUT_INVALID:"+path.name)
    ptr=image.constBits(); size=image.sizeInBytes()
    try: ptr.setsize(size)
    except Exception: pass
    return bytes(ptr)

def verify_black_geometry(data: bytes):
    stride=2160
    if any(data[y*stride:(y+1)*stride] != bytes(stride) for y in list(range(192))+list(range(1088,1280))):
        raise ExecutorError("QIMAGE_TOP_OR_BOTTOM_RESERVED_BAND_NOT_EXACT_BLACK")
    side=108*3
    for y in range(192,1088):
        row=data[y*stride:(y+1)*stride]
        if any(row[:side]) or any(row[-side:]):
            raise ExecutorError("QIMAGE_SIDE_GUTTER_NOT_EXACT_BLACK")

def png_dimensions(path: Path):
    data=path.read_bytes()
    if len(data)<24 or data[:8]!=b"\x89PNG\r\n\x1a\n": raise ExecutorError("PNG_SIGNATURE_INVALID:"+path.name)
    import struct
    return struct.unpack(">II",data[16:24])

def run(root: Path, python_exe: Path, godot_exe: Path):
    root=root.resolve()
    prep=load_prep_module(root)
    if prep.run(root,None)!=0: raise ExecutorError("V1_7_READ_ONLY_PREPARATION_AUDIT_FAILED")
    prep_dir=Path(prep.LAST_OUTPUT_ROOT) if getattr(prep,"LAST_OUTPUT_ROOT",None) else None
    if prep_dir is None or not (prep_dir/"project_closure_manifest.json").is_file():
        # V1.7 emits the new output path as a module-level receipt for deterministic handoff.
        raise ExecutorError("V1_7_PROJECT_CLOSURE_HANDOFF_MISSING")
    closure=read_json(prep_dir/"project_closure_manifest.json")
    safe_file(root,MANIFEST_REL,MANIFEST_SHA); safe_file(root,POLICY_REL,POLICY_SHA)
    policy=read_json(root/POLICY_REL); manifest=read_json(root/MANIFEST_REL)
    if policy.get("status")!="DRAFT_PREPARED_NOT_APPROVED_NOT_EXECUTION_AUTHORIZED" or manifest.get("status")!="DRAFT_UNARMED_EXECUTOR_SOURCE_PINNED_RUNTIME_TOOL_IDENTITY_AND_SEPARATE_APPROVALS_PENDING":
        raise ExecutorError("SOURCE_POLICY_MANIFEST_STATUS_CHANGED")
    authorization=verify_authorization(root,policy,manifest)
    tool_identity=verify_live_tools(root,godot_exe)
    run_id="E6L4EXECV1_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"_"+uuid.uuid4().hex[:8].upper()
    relative=f"artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/{run_id}"
    run_root=root/relative
    if run_root.exists(): raise ExecutorError("OUTPUT_RUN_ID_COLLISION")
    run_root.mkdir(parents=True,exist_ok=False)
    capture_root=run_root/"captures"
    temp_root=Path(tempfile.gettempdir())/("C11E_L4_EXEC_"+uuid.uuid4().hex.upper())
    if temp_root.exists(): raise ExecutorError("TEMP_PROJECT_COLLISION")
    temp_root.mkdir(parents=True,exist_ok=False)
    project=temp_root/"project"
    capture_spec={"schema":"C11E-E6-L4-SIX-SELECTOR-CAPTURE-SPEC-V1","output_root":str(capture_root),"selectors":manifest["selectors"]}
    report={"schema":"C11E-E6-L4-SIX-SELECTOR-EXECUTOR-REPORT-V1","run_id":run_id,"status":"RUNNING","created_utc":datetime.now(timezone.utc).isoformat(),"prep_audit_root":str(prep_dir),"authorization":authorization,"tool_identity":tool_identity,"selector_ids":SELECTOR_IDS,"godot_processes":0,"qimage_composition_attempts":0,"qimage_compositions":0,"completed_selectors":[],"selector_receipts":[],"failure":None}
    try:
        copy_project_closure(root,closure,project,capture_spec,prep)
        (run_root/"project_closure_manifest.json").write_text(json.dumps(closure,indent=2)+"\n",encoding="utf-8")
        import_argv=[str(godot_exe.resolve()),"--headless","--editor","--path",str(project),"--import","--quit"]
        report["godot_processes"]+=1
        imp=run_process(import_argv,"GODOT_IMPORT",timeout=180)
        (run_root/"godot_import.stdout.log").write_text(imp["stdout"],encoding="utf-8")
        (run_root/"godot_import.stderr.log").write_text(imp["stderr"],encoding="utf-8")
        if imp["timed_out"]: raise ExecutorError("GODOT_IMPORT_TIMEOUT_AFTER_180S")
        if imp["exit_code"]!=0: raise ExecutorError("GODOT_IMPORT_EXIT_"+str(imp["exit_code"])+"; STDERR="+imp["stderr"][-4000:])
        version_text=imp["stdout"]+"\n"+imp["stderr"]
        if GODOT_VERSION_TOKEN not in version_text: raise ExecutorError("GODOT_VERSION_BANNER_MISMATCH_OR_MISSING")
        capture_env=os.environ.copy(); capture_env["C11E_L4_CAPTURE_SPEC"]=str(project/"capture_spec.json")
        cap_argv=[str(godot_exe.resolve()),"--headless","--path",str(project),"--script","res://tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd"]
        report["godot_processes"]+=1
        cap=run_process(cap_argv,"GODOT_CAPTURE",env=capture_env,timeout=180)
        (run_root/"godot_capture.stdout.log").write_text(cap["stdout"],encoding="utf-8")
        (run_root/"godot_capture.stderr.log").write_text(cap["stderr"],encoding="utf-8")
        if cap["timed_out"]: raise ExecutorError("GODOT_CAPTURE_TIMEOUT_AFTER_180S")
        if cap["exit_code"]!=0: raise ExecutorError("GODOT_CAPTURE_EXIT_"+str(cap["exit_code"])+"; STDERR="+cap["stderr"][-4000:])
        if "C11E_L4_CAPTURE=PASS/6_OF_6_DIRECT_RGB24_FRAMES" not in cap["stdout"]: raise ExecutorError("GODOT_CAPTURE_SUCCESS_MARKER_MISSING")
        summary=read_json(capture_root/"godot_capture_summary.json")
        if summary.get("status")!="PASS_CAPTURED_SIX_DIRECT_RGB24_FRAMES" or summary.get("selector_ids")!=SELECTOR_IDS or summary.get("captured_count")!=6:
            raise ExecutorError("GODOT_CAPTURE_SUMMARY_CONTRACT_MISMATCH")
        report["godot_capture_status"]="PASS/6_OF_6"
        manifest_rows=manifest.get("selectors",[])
        if not isinstance(manifest_rows,list) or len(manifest_rows)!=6: raise ExecutorError("EXECUTION_MANIFEST_SELECTOR_ROWS_INVALID")
        manifest_by_id={row.get("selector_id"):row for row in manifest_rows if isinstance(row,dict)}
        if list(manifest_by_id.keys())!=SELECTOR_IDS: raise ExecutorError("EXECUTION_MANIFEST_SELECTOR_ORDER_MISMATCH")
        from PySide6.QtGui import QImage
        qmod=prep.load_qimage_module(root/prep.QIMAGE_REL)
        for spec in EXPECTED_SELECTOR_ROWS:
            sid=spec["selector_id"]; selector_dir=capture_root/sid
            manifest_row=manifest_by_id[sid]
            meta=read_json(selector_dir/"capture_metadata.json")
            expected_meta={"schema":"C11E-E6-L4-DIRECT-RGB24-LOOP-SELECTOR-CAPTURE-V2","status":"PASS_CAPTURED_ONE_DIRECT_RGB24_FRAME","selector_id":sid,"family_id":spec["family_id"],"grammar_id":spec["grammar_id"],"gameplay_seed":spec["gameplay_seed"],"music_seed":spec["music_seed"],"duration_seconds":spec["duration_seconds"],"fps":30,"expected_video_frames":spec["duration_seconds"]*30,"origin":manifest_row["origin"],"r1p_index":manifest_row["r1p_index"],"r1p_receipt_sha256":manifest_row["r1p_receipt_sha256"],"source_scene":manifest_row["scene_path"],"prototype_script":manifest_row["prototype_path"],"source_origin":"C11C_SCENE_DIRECT_VIEWPORT_RECAPTURE_NOT_HISTORICAL_MP4_FRAME","frame_index":0,"viewport_source":"FIXED_SUBVIEWPORT_NO_WINDOW_DPI_DEPENDENCY","viewport_width":720,"viewport_height":1280,"source_image_format":"RGBA8","source_rgba_bytes":720*1280*4,"alpha_all_opaque":True,"rgb_pixel_format":"RGB24","rgb_stride_bytes":2160,"rgb_bytes":2764800,"color_space":"UNDECLARED","color_primaries":"UNDECLARED","color_transfer":"UNDECLARED","color_transform_applied":False,"channel_operation":"BYTE_EXACT_RGBA8_TO_RGB24_CHANNEL_EXTRACTION_ALPHA_VERIFIED_OPAQUE","historical_mp4_consumed":False,"audio_generated":False,"ffmpeg_invoked":False,"ffprobe_invoked":False,"mux_invoked":False}
            for meta_key, expected_value in expected_meta.items():
                if meta.get(meta_key) != expected_value:
                    raise ExecutorError("CAPTURE_METADATA_CONTRACT_MISMATCH:"+sid+":"+meta_key)
            source_path=selector_dir/"source_frame.rgb24"
            source_png=selector_dir/"source_frame.png"
            if not source_path.is_file() or not source_png.is_file(): raise ExecutorError("CAPTURE_OUTPUT_MISSING:"+sid)
            src=source_path.read_bytes()
            if len(src)!=2764800 or sha_bytes(src)!=meta.get("rgb_sha256"): raise ExecutorError("SOURCE_RGB24_PIN_MISMATCH:"+sid)
            if png_dimensions(source_png)!=(720,1280): raise ExecutorError("SOURCE_PNG_DIMENSIONS_MISMATCH:"+sid)
            if qimage_png_to_rgb24(source_png)!=src: raise ExecutorError("SOURCE_PNG_RGB24_PIXEL_IDENTITY_MISMATCH:"+sid)
            source_before=sha_bytes(src)
            report["qimage_composition_attempts"]+=1
            composed=compose_one(qmod,src)
            if sha_bytes(source_path.read_bytes())!=source_before: raise ExecutorError("SOURCE_FRAME_MUTATED:"+sid)
            verify_black_geometry(composed)
            image=QImage(composed,720,1280,2160,QImage.Format.Format_RGB888).copy()
            if image.isNull() or not image.save(str(selector_dir/"composited_frame.png"),"PNG"):
                raise ExecutorError("COMPOSITED_PNG_WRITE_FAILED:"+sid)
            (selector_dir/"composited_frame.rgb24").write_bytes(composed)
            if png_dimensions(selector_dir/"composited_frame.png")!=(720,1280): raise ExecutorError("COMPOSITED_PNG_DIMENSIONS_MISMATCH:"+sid)
            if qimage_png_to_rgb24(selector_dir/"composited_frame.png")!=composed: raise ExecutorError("COMPOSITED_PNG_RGB24_PIXEL_IDENTITY_MISMATCH:"+sid)
            selector_receipt={"schema":"C11E-E6-L4-SELECTOR-QIMAGE-RECEIPT-V1","status":"PASS_FRAME_ZERO_CAPTURE_AND_QIMAGE_COMPOSITION_PENDING_OPERATOR_VISUAL_REVIEW","selector":spec,"source":{"path":"source_frame.rgb24","bytes":len(src),"sha256":source_before,"png_sha256":sha_file(source_png)},"composite":{"path":"composited_frame.rgb24","bytes":len(composed),"sha256":sha_bytes(composed),"png_path":"composited_frame.png","png_sha256":sha_file(selector_dir/"composited_frame.png")},"geometry":{"canvas":[720,1280],"content_rect":[108,192,504,896],"top_bottom_bands_black":True,"side_gutters_black":True},"resampler":"QImage_SmoothTransformation","color_transform":False,"colorimetry":"UNDECLARED","source_immutable":True,"godot_processes_total":2,"qimage_compositions_total":len(report["completed_selectors"])+1}
            selector_receipt_path=selector_dir/"selector_receipt.json"
            selector_receipt_path.write_text(json.dumps(selector_receipt,indent=2)+"\n",encoding="utf-8")
            report["selector_receipts"].append({"selector_id":sid,"path":str(selector_receipt_path.relative_to(run_root)),"sha256":sha_file(selector_receipt_path)})
            report["completed_selectors"].append(sid); report["qimage_compositions"]+=1
        report["status"]="PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW"
    except Exception as exc:
        report["status"]="BLOCKED_PARTIAL_EVIDENCE_PRESERVED"
        report["failure"]={"type":type(exc).__name__,"message":str(exc)}
        raise
    finally:
        try:
            if temp_root.exists() and not temp_root.is_symlink(): shutil.rmtree(temp_root)
            report["temporary_project_cleanup"]="PASS_REMOVED_INVOCATION_OWNED_TEMP_PROJECT"
        except Exception:
            report["temporary_project_cleanup"]="FAILED_PRESERVED_AT:"+str(temp_root)
        report_path=run_root/"report.json"
        report_path.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
        receipt={"schema":"C11E-E6-L4-SIX-SELECTOR-EXECUTOR-RECEIPT-V1","run_id":run_id,"status":report["status"],"selector_count":6,"completed_selector_ids":report["completed_selectors"],"selector_receipts":report["selector_receipts"],"selectors_composited":report["qimage_compositions"],"godot_processes":report["godot_processes"],"qimage_compositions":report["qimage_compositions"],"qimage_composition_attempts":report["qimage_composition_attempts"],"source_frame_zero_only":True,"full_duration_video_render":False,"historical_mp4_decode":False,"ffmpeg":0,"ffprobe":0,"audio":0,"mux":0,"dispatch":0,"batch_id":0,"smoke18":False,"e6_accepted":0,"release_authority":"NONE","report_sha256":sha_file(report_path),"authorization_sha256":authorization["sha256"],"temporary_project_cleanup":report["temporary_project_cleanup"]}
        rec_path=run_root/"receipt.json"; rec_path.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
        (run_root/"receipt.json.sha256").write_text(sha_file(rec_path)+"  receipt.json\n",encoding="ascii")
    print("L4_EXECUTOR_STATUS="+report["status"])
    print("GODOT_PROCESSES="+str(report["godot_processes"])+"; QIMAGE_ATTEMPTS="+str(report["qimage_composition_attempts"])+"; QIMAGE_PASS="+str(report["qimage_compositions"]))
    print("OUTPUT_ROOT="+str(run_root))
    return 0

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--project-root",required=True)
    parser.add_argument("--godot-exe",required=True)
    parser.add_argument("--execute",action="store_true")
    args=parser.parse_args()
    if not args.execute:
        print("L4_EXECUTOR_REQUIRES_EXPLICIT_--execute",file=sys.stderr); return 2
    try:
        run(Path(args.project_root),Path(sys.executable),Path(args.godot_exe)); return 0
    except Exception as exc:
        print("L4_EXECUTOR_BLOCKED="+type(exc).__name__+":"+str(exc),file=sys.stderr); return 3

if __name__=="__main__": raise SystemExit(main())
