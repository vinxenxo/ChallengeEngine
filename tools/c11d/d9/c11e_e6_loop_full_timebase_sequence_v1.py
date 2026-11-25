#!/usr/bin/env python3
"""C11-E E6 Loop full-timebase direct-scene + QImage sequence consumer V1.

This one-shot TEST_ONLY runner consumes the already-pinned 59-member L4 source
closure, performs resource import and a headless GDScript parse check before consuming
authorization, then launches the bounded capture and composes 3,990 frames with the
existing pinned QImage compositor. It creates lossless PNG image sequences only:
no MP4 decode/encode, audio, FFmpeg, FFprobe, mux, dispatch, BatchId or release.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

TOOL_REL = "tools/c11d/d9/c11e_e6_loop_full_timebase_sequence_v1.py"
CAPTURE_GD_REL = "tools/c11d/d9/c11e_e6_loop_full_timebase_sequence_v1/CaptureLoopFullSequence.gd"
TEST_REL = "tests/c11e/e6_loop_full_timebase_sequence_v1/test_c11e_e6_loop_full_timebase_sequence_v1.py"
POLICY_REL = "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_SUCCESSOR_POLICY_DRAFT_V1.json"
MANIFEST_REL = "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_MANIFEST_DRAFT_V1.json"
AUTH_TEMPLATE_REL = "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_AUTHORIZATION_TEMPLATE_V1.json"
AUTH_REL = "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/authorization_record.json"

C11C_REL = "release/C11C_FREEZE_PACKAGE_MANIFEST.json"
C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
C11C_BYTES = 796318
D48_REL = "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json"
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
D48_BYTES = 12996
QIMAGE_REL = "tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py"
QIMAGE_SHA = "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1"
QIMAGE_BYTES = 6483
ACCEPTANCE_REL = "artifacts/tests/c11e/e6_l4_visual_review_closeout/L4_VISUAL_ACCEPTANCE_V1.json"
ACCEPTANCE_SHA = "140ff35c3aaa90c4995751700b93490a5f51bbd6cd5f2ae7bc5ebbea932c18e3"
ACCEPTANCE_BYTES = 12873
CLOSURE_REL = "artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/E6L4EXECV1_20261124T160455Z_2A2F7CE3/project_closure_manifest.json"
CLOSURE_SHA = "2173bfa58e1cc9981ecebe49c46786e40c02533df53b384ca9c9ca16e8717188"
CLOSURE_BYTES = 15380
SOURCE_CLOSURE_RECEIPT_REL = "artifacts/tests/c11e/e6_loop_source_closure_v2/E6LOOPSRCV2_20261120T073829Z_F66E421D/C11E_E6_LOOP_SOURCE_CLOSURE_RECEIPT_V2.json"
SOURCE_CLOSURE_RECEIPT_SHA = "4763bf2e9b7e23ece40801407d615b80a58d84b91b33353c668d70d06502da4b"
SOURCE_CLOSURE_RECEIPT_BYTES = 61412
GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
GODOT_BYTES = 179589128
GODOT_VERSION = "4.7.1.stable.mono.official.a13da4feb"
PYTHON_VERSION = "3.13.14"
PYSIDE6_VERSION = "6.11.2"

PROJECT_CONFIG_TEXT = (
    'config_version=5\n\n[application]\nconfig/name="C11E_E6_L4_Six_Selector_Test_Only"\n'
    'config/features=PackedStringArray("4.7", "GL Compatibility")\n\n[display]\n'
    'window/size/viewport_width=540\nwindow/size/viewport_height=960\n'
    'window/size/window_width_override=540\nwindow/size/window_height_override=960\n'
    'window/stretch/mode="canvas_items"\n\n[rendering]\n'
    'renderer/rendering_method="gl_compatibility"\nrenderer/rendering_method.mobile="gl_compatibility"\n'
)
MAIN_SCENE_TEXT = '[gd_scene format=3]\n\n[node name="ProbeMain" type="Node"]\n'
PROJECT_CONFIG_SHA = "96344476b110ffd522b499a82265cf795c6de79ab4e44fc93200fb3c7299e1c3"
MAIN_SCENE_SHA = "400e67f6e050a132e574c57360436721ed4a6142b1d61df3294c430369a97507"

RUN_OUTPUT_REL = "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1"
AUTH_CONSUMED_REL = RUN_OUTPUT_REL + "/authorizations"
SCOPE_ID = "E6_LOOP_SIX_SELECTORS_FULL_TIMEBASE_3990_DIRECT_SCENE_QIMAGE_PNG_TEST_ONLY"
FINAL_CONSENT = "AUTHORIZE_SIX_LOOP_FULL_TIMEBASE_IMPORT_PARSE_CHECK_DIRECT_SCENE_SEQUENCE_AND_QIMAGE_PNG_OUTPUTS_TEST_ONLY"
EXPECTED_SELECTORS: list[dict[str, Any]] = [
    {"selector_id":"E6-L-01","family_id":"c11c_fractal_bloom_v1","grammar_id":"radial_bloom","gameplay_seed":100006,"music_seed":500006,"duration_seconds":22,"fps":30,"frame_count":660,"pts_step":512,"time_base":"1/15360","r1p_index":6,"origin":"R1V","scene_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.tscn","prototype_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomPrototype.gd","renderer_path":"tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd"},
    {"selector_id":"E6-L-02","family_id":"c11c_geometric_waves_v1","grammar_id":"harmonic_membrane","gameplay_seed":100001,"music_seed":500001,"duration_seconds":23,"fps":30,"frame_count":690,"pts_step":512,"time_base":"1/15360","r1p_index":1,"origin":"R1V","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","renderer_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesRenderer.gd"},
    {"selector_id":"E6-L-03","family_id":"c11c_invisible_forces_v1","grammar_id":"dipole_field","gameplay_seed":100021,"music_seed":500021,"duration_seconds":22,"fps":30,"frame_count":660,"pts_step":512,"time_base":"1/15360","r1p_index":21,"origin":"R1V","scene_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.tscn","prototype_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesPrototype.gd","renderer_path":"tools/prototypes/c11c_invisible_forces_v1/InvisibleForcesRenderer.gd"},
    {"selector_id":"E6-L-04","family_id":"c11c_living_particles_v1","grammar_id":"swarm","gameplay_seed":100016,"music_seed":500016,"duration_seconds":20,"fps":30,"frame_count":600,"pts_step":512,"time_base":"1/15360","r1p_index":16,"origin":"R1V","scene_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.tscn","prototype_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesPrototype.gd","renderer_path":"tools/prototypes/c11c_living_particles_v1/LivingParticlesRenderer.gd"},
    {"selector_id":"E6-L-05","family_id":"c11c_sacred_symmetry_v1","grammar_id":"astrolabe","gameplay_seed":100011,"music_seed":500011,"duration_seconds":23,"fps":30,"frame_count":690,"pts_step":512,"time_base":"1/15360","r1p_index":11,"origin":"R1V","scene_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.tscn","prototype_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryPrototype.gd","renderer_path":"tools/prototypes/c11c_sacred_symmetry_v1/SacredSymmetryRenderer.gd"},
    {"selector_id":"E6-L-06","family_id":"c11c_geometric_waves_v1","grammar_id":"interference_plane","gameplay_seed":100002,"music_seed":500002,"duration_seconds":23,"fps":30,"frame_count":690,"pts_step":512,"time_base":"1/15360","r1p_index":2,"origin":"LOOP22","scene_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.tscn","prototype_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesPrototype.gd","renderer_path":"tools/prototypes/c11c_geometric_waves_v1/GeometricWavesRenderer.gd"}
]
FRAME_TOTAL = sum(int(x["frame_count"]) for x in EXPECTED_SELECTORS)

FRAME_ZERO_ACCEPTED = {
    "E6-L-01": {"source_rgb24_sha256":"a0803353be7dca53a75903a1c863bd814a4367b534e698018d8ab434f5506d03","composite_rgb24_sha256":"d029c31de5d81335b3026ac7d85c902ddfd00d3b1b44a02d0991c5eab28a7b66"},
    "E6-L-02": {"source_rgb24_sha256":"9f9464f78259426f726cecc59871428e8c2cebde621032cfa34f673f2e474700","composite_rgb24_sha256":"86022df7144fcb520ca156ff2b2f8fe06bf4571d9b57e80e80ee2ae46c8f2358"},
    "E6-L-03": {"source_rgb24_sha256":"677f5c87206da9afed4583ffa776a806ef53ec0ecd8bf3edb3218d1b839ae991","composite_rgb24_sha256":"cea0afcf0d4c9dfcaaa2c96c5d27f5bfd9ddb271c2408e2de60ab09905e716ff"},
    "E6-L-04": {"source_rgb24_sha256":"bb329db6ca38373996da6a8ea6f256fc1d5bebdf96b5115d2c509d8207994099","composite_rgb24_sha256":"aa7f3cbb4542bb0d3b5d86d79e9edcacbaa0509b57bf3df64f776efaa09089e3"},
    "E6-L-05": {"source_rgb24_sha256":"8aa66ead04b1e279766b69331193729452d342992bab9a96f0b8ece1f7aac710","composite_rgb24_sha256":"58b0d9b6bf0c91b079e3eb66797569c0ede05944359ed43bed3be58840355daa"},
    "E6-L-06": {"source_rgb24_sha256":"1750c82df141400468cacb3a5be7dadc9202d10393eba5993995387d0da6d16c","composite_rgb24_sha256":"04a315d5ef344da544a6d233bb1767c333ef2c8b504f4201584116fb5da419e2"},
}

class SequenceError(RuntimeError):
    pass


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def safe_relative(rel: str) -> bool:
    if not isinstance(rel, str) or not rel.strip():
        return False
    normalized = rel.replace("\\", "/")
    if normalized.startswith("/") or (len(normalized) > 1 and normalized[1] == ":"):
        return False
    return all(part not in ("", ".", "..") for part in normalized.split("/"))


def assert_no_reparse_chain(root: Path, path: Path) -> None:
    base = root.resolve()
    lexical = Path(os.path.abspath(str(path)))
    try:
        rel = lexical.relative_to(base)
    except ValueError as exc:
        raise SequenceError("PATH_ESCAPES_PROJECT_ROOT:" + str(path)) from exc
    current = base
    for part in rel.parts:
        current = current / part
        try:
            info = current.lstat()
        except FileNotFoundError:
            continue
        attrs = getattr(info, "st_file_attributes", 0)
        if stat.S_ISLNK(info.st_mode) or (attrs & 0x400):
            raise SequenceError("REPARSE_POINT_FORBIDDEN:" + str(current))


def pinned_file(root: Path, rel: str, expected_sha: str, expected_bytes: int | None = None) -> Path:
    if not safe_relative(rel):
        raise SequenceError("UNSAFE_RELATIVE_PATH:" + rel)
    path = root / Path(rel.replace("\\", "/"))
    assert_no_reparse_chain(root, path)
    if not path.is_file():
        raise SequenceError("PINNED_FILE_MISSING:" + rel)
    size = path.stat().st_size
    if expected_bytes is not None and size != expected_bytes:
        raise SequenceError("PINNED_BYTES_MISMATCH:%s:%s" % (rel, size))
    digest = sha_file(path)
    if digest != expected_sha:
        raise SequenceError("PINNED_SHA256_MISMATCH:%s:%s" % (rel, digest))
    return path


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SequenceError("JSON_READ_FAILED:%s:%s" % (path, exc)) from exc
    if not isinstance(value, dict):
        raise SequenceError("JSON_ROOT_NOT_OBJECT:" + str(path))
    return value


def resolve_capture_script(root: Path, manifest: dict[str, Any]) -> Path:
    """Resolve the GDScript pin from the manifest's canonical nested object."""
    spec = manifest.get("capture_script")
    if not isinstance(spec, dict):
        raise SequenceError("MANIFEST_CAPTURE_SCRIPT_CONTRACT_MISSING")
    if spec.get("path") != CAPTURE_GD_REL:
        raise SequenceError("MANIFEST_CAPTURE_SCRIPT_PATH_MISMATCH")
    expected_sha = spec.get("sha256")
    expected_bytes = spec.get("bytes")
    if not isinstance(expected_sha, str) or type(expected_bytes) is not int:
        raise SequenceError("MANIFEST_CAPTURE_SCRIPT_PIN_MISSING")
    return pinned_file(root, CAPTURE_GD_REL, expected_sha, expected_bytes)


def verify_source_authorities(root: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    pinned_file(root, C11C_REL, C11C_SHA, C11C_BYTES)
    pinned_file(root, D48_REL, D48_SHA, D48_BYTES)
    acceptance_path = pinned_file(root, ACCEPTANCE_REL, ACCEPTANCE_SHA, ACCEPTANCE_BYTES)
    closure_path = pinned_file(root, CLOSURE_REL, CLOSURE_SHA, CLOSURE_BYTES)
    source_receipt_path = pinned_file(root, SOURCE_CLOSURE_RECEIPT_REL, SOURCE_CLOSURE_RECEIPT_SHA, SOURCE_CLOSURE_RECEIPT_BYTES)
    qimage_path = pinned_file(root, QIMAGE_REL, QIMAGE_SHA, QIMAGE_BYTES)

    acceptance = read_json(acceptance_path)
    if acceptance.get("schema") != "C11E-E6-L4-VISUAL-ACCEPTANCE-RECORD-V1" or acceptance.get("status") != "PASS_FRAME_ZERO_QIMAGE_6_OF_6_VISUALLY_ACCEPTED":
        raise SequenceError("L4_VISUAL_ACCEPTANCE_RECORD_STATUS_MISMATCH")
    if acceptance.get("operator_decision") != "ACCEPT" or acceptance.get("operator_statement") != "composiciones aceptadas estan correctas, puedes continuar":
        raise SequenceError("L4_OPERATOR_VISUAL_DECISION_MISSING")
    if acceptance.get("decision_scope") != "THE SIX FRAME-ZERO QIMAGE COMPOSITIONS LISTED BELOW ONLY":
        raise SequenceError("L4_VISUAL_ACCEPTANCE_SCOPE_MISMATCH")
    rows = acceptance.get("selectors", [])
    if not isinstance(rows, list) or len(rows) != 6 or [x.get("selector_id") for x in rows] != [x["selector_id"] for x in EXPECTED_SELECTORS]:
        raise SequenceError("L4_VISUAL_ACCEPTANCE_SELECTOR_MATRIX_MISMATCH")
    for expected, row in zip(EXPECTED_SELECTORS, rows):
        for key in ("family_id", "grammar_id", "gameplay_seed", "music_seed", "duration_seconds", "fps"):
            if row.get(key) != expected[key]:
                raise SequenceError("L4_ACCEPTANCE_SELECTOR_IDENTITY_MISMATCH:%s:%s" % (expected["selector_id"], key))
        for name in ("source", "composite"):
            payload = row.get(name, {})
            rgb = payload.get("rgb24", {})
            expected_hash = FRAME_ZERO_ACCEPTED[expected["selector_id"]][name + "_rgb24_sha256"]
            if rgb.get("sha256") != expected_hash or rgb.get("bytes") != 2764800:
                raise SequenceError("L4_FRAME_ZERO_ACCEPTED_PIXEL_PIN_MISMATCH:%s:%s" % (expected["selector_id"], name))
        if row.get("composite", {}).get("resampler") != "QImage_SmoothTransformation":
            raise SequenceError("L4_RESAMPLER_ACCEPTANCE_MISMATCH:" + expected["selector_id"])

    closure = read_json(closure_path)
    if closure.get("schema") != "C11E-E6-L4-TEMP-PROJECT-SOURCE-CLOSURE-V2" or closure.get("member_count") != 59:
        raise SequenceError("L4_59_MEMBER_SOURCE_CLOSURE_SCHEMA_MISMATCH")
    members = closure.get("members")
    if not isinstance(members, list) or len(members) != 59:
        raise SequenceError("L4_59_MEMBER_SOURCE_CLOSURE_CARDINALITY_MISMATCH")
    if len({x.get("path") for x in members if isinstance(x, dict)}) != 59:
        raise SequenceError("L4_SOURCE_CLOSURE_DUPLICATE_PATH")
    external = closure.get("external_runtime_dependencies", [])
    if not any(x.get("path") == QIMAGE_REL and x.get("sha256") == QIMAGE_SHA and x.get("bytes") == QIMAGE_BYTES for x in external if isinstance(x, dict)):
        raise SequenceError("QIMAGE_EXTERNAL_DEPENDENCY_NOT_IN_CLOSURE")
    generated = {x.get("path"): x for x in closure.get("generated_project_files", []) if isinstance(x, dict)}
    for rel, content, digest in (("project.godot", PROJECT_CONFIG_TEXT, PROJECT_CONFIG_SHA), ("ProbeMain.tscn", MAIN_SCENE_TEXT, MAIN_SCENE_SHA)):
        row = generated.get(rel)
        if not row or row.get("sha256") != digest or row.get("bytes") != len(content.encode("utf-8")) or sha_bytes(content.encode("utf-8")) != digest:
            raise SequenceError("GENERATED_TEMP_PROJECT_TEMPLATE_PIN_MISMATCH:" + rel)

    source_receipt = read_json(source_receipt_path)
    if source_receipt.get("schema") != "C11E-E6-LOOP-SOURCE-CLOSURE-RECEIPT-V2" or source_receipt.get("run_id") != "E6LOOPSRCV2_20261120T073829Z_F66E421D":
        raise SequenceError("LOOP_SOURCE_CLOSURE_RECEIPT_IDENTITY_MISMATCH")
    if source_receipt.get("status") != "PASS_LOOP_SOURCE_PROVENANCE_RECONCILED_WITH_COLORIMETRY_AND_VISUAL_REVIEW_PENDING":
        raise SequenceError("LOOP_SOURCE_CLOSURE_RECEIPT_STATUS_MISMATCH")
    if (source_receipt.get("check_count"), source_receipt.get("passed_checks"), source_receipt.get("pending_checks"), source_receipt.get("failed_checks")) != (118, 116, 2, 0):
        raise SequenceError("LOOP_SOURCE_CLOSURE_CHECK_TOTALS_MISMATCH")
    if source_receipt.get("L2_ready") is not False or source_receipt.get("colorimetry_complete") is not False:
        raise SequenceError("LOOP_SOURCE_CLOSURE_PENDING_SEMANTICS_CHANGED")
    selected = source_receipt.get("selected_loop_sources", [])
    if len(selected) != 6:
        raise SequenceError("LOOP_SOURCE_CLOSURE_SELECTOR_CARDINALITY_MISMATCH")
    source_by_id = {x.get("scenario_id"): x for x in selected}
    checks_by_id = {x.get("id"): x for x in source_receipt.get("checks", []) if isinstance(x, dict)}
    for spec in EXPECTED_SELECTORS:
        row = source_by_id.get(spec["selector_id"])
        frame_check = checks_by_id.get(spec["selector_id"] + ":frame_contract", {})
        detail = frame_check.get("detail", {}) if isinstance(frame_check, dict) else {}
        expected_selector_label = spec["family_id"].removeprefix("c11c_").removesuffix("_v1") + "/" + spec["grammar_id"]
        if (row is None or row.get("selector") != expected_selector_label
                or row.get("frame_count") != spec["frame_count"]
                or row.get("pts_step") != 512 or row.get("time_base") != "1/15360"):
            raise SequenceError("LOOP_SOURCE_CLOSURE_TIMEBASE_OR_SELECTOR_IDENTITY_MISMATCH:" + spec["selector_id"])
        if (frame_check.get("status") != "PASS" or detail.get("fps") != 30
                or detail.get("frames") != spec["frame_count"] or detail.get("pts_step") != 512
                or detail.get("time_base") != "1/15360"):
            raise SequenceError("LOOP_SOURCE_CLOSURE_FRAME_CONTRACT_NOT_PASS:" + spec["selector_id"])
        source_sha = row.get("source_mp4_sha256")
        if (row.get("source_mp4_rehashed") is not True or not isinstance(source_sha, str)
                or len(source_sha) != 64 or any(ch not in "0123456789abcdef" for ch in source_sha)
                or detail.get("source_video_sha256") != source_sha
                or row.get("source_mp4_bytes") != detail.get("source_video_bytes")
                or row.get("color_conversion_qualified") is not False
                or row.get("L2_ready") is not False):
            raise SequenceError("LOOP_SOURCE_CLOSURE_HISTORICAL_LINEAGE_OR_COLORIMETRY_SEMANTICS_MISMATCH:" + spec["selector_id"])
        qimage_contract = row.get("qimage_input_contract", {})
        if qimage_contract != {"pixel_format":"RGB24", "stride":2160, "bytes_per_frame":2764800}:
            raise SequenceError("LOOP_SOURCE_CLOSURE_QIMAGE_INPUT_CONTRACT_MISMATCH:" + spec["selector_id"])

    return acceptance, closure, source_receipt


def verify_unarmed_documents(root: Path) -> tuple[dict[str, Any], dict[str, Any], str, str]:
    policy_path = root / POLICY_REL
    manifest_path = root / MANIFEST_REL
    if not policy_path.is_file() or not manifest_path.is_file():
        raise SequenceError("POLICY_OR_EXECUTION_MANIFEST_MISSING")
    policy = read_json(policy_path)
    manifest = read_json(manifest_path)
    policy_sha = sha_file(policy_path)
    manifest_sha = sha_file(manifest_path)
    if policy.get("schema") != "C11E-E6-LOOP-FULL-TIMEBASE-SUCCESSOR-POLICY-V1" or policy.get("execution_authorized") is not False or policy.get("status") != "DRAFT_UNAPPROVED_NOT_AUTHORIZED":
        raise SequenceError("POLICY_MUST_REMAIN_DRAFT_UNARMED")
    if manifest.get("schema") != "C11E-E6-LOOP-FULL-TIMEBASE-EXECUTION-MANIFEST-V1" or manifest.get("execution_authorized") is not False or manifest.get("status") != "DRAFT_UNARMED_EXACT_HASH_APPROVALS_PENDING":
        raise SequenceError("MANIFEST_MUST_REMAIN_DRAFT_UNARMED")
    if policy.get("scope_id") != SCOPE_ID or manifest.get("scope_id") != SCOPE_ID:
        raise SequenceError("POLICY_MANIFEST_SCOPE_ID_MISMATCH")
    if manifest.get("selectors") != EXPECTED_SELECTORS or policy.get("selectors") != EXPECTED_SELECTORS:
        raise SequenceError("POLICY_MANIFEST_SELECTOR_MATRIX_MISMATCH")
    if policy.get("execution_manifest_path") != MANIFEST_REL or policy.get("execution_manifest_sha256") != manifest_sha:
        raise SequenceError("POLICY_EXECUTION_MANIFEST_PIN_MISMATCH")
    template_path = root / AUTH_TEMPLATE_REL
    if not template_path.is_file():
        raise SequenceError("AUTHORIZATION_TEMPLATE_MISSING")
    template = read_json(template_path)
    if template.get("schema") != "C11E-E6-LOOP-FULL-TIMEBASE-AUTHORIZATION-TEMPLATE-V1" or template.get("execution_authorized") is not False or template.get("status") != "PENDING_OPERATOR_EXACT_HASH_APPROVAL_AND_FINAL_CONSENT":
        raise SequenceError("AUTHORIZATION_TEMPLATE_NOT_UNARMED")
    if manifest.get("authorization_template", {}).get("path") != AUTH_TEMPLATE_REL or manifest.get("authorization_template", {}).get("sha256") != sha_file(template_path) or manifest.get("authorization_template", {}).get("bytes") != template_path.stat().st_size:
        raise SequenceError("MANIFEST_AUTHORIZATION_TEMPLATE_PIN_MISMATCH")
    runner_path = root / TOOL_REL
    runner_spec = manifest.get("python_runner", {})
    if runner_spec.get("path") != TOOL_REL or not runner_path.is_file() or runner_spec.get("sha256") != sha_file(runner_path) or runner_spec.get("bytes") != runner_path.stat().st_size:
        raise SequenceError("MANIFEST_PYTHON_RUNNER_PIN_MISMATCH")
    sequence_contract = manifest.get("sequence_contract", {})
    if sequence_contract != {
        "selector_count": 6, "total_frames": FRAME_TOTAL, "fps": 30, "pts_start": 0,
        "pts_step": 512, "time_base": "1/15360",
        "pts_end_by_selector": {x["selector_id"]: (x["frame_count"] - 1) * 512 for x in EXPECTED_SELECTORS},
        "frame_duration_ticks": 512,
        "source_capture": "C11C scene direct SubViewport; manual per-frame driver",
        "frame_order": "0..frame_count-1; strict ascending; no dropping or duplication"
    }:
        raise SequenceError("MANIFEST_SEQUENCE_CONTRACT_MISMATCH")
    if manifest.get("execution_processes", {}).get("godot_invocation_limit") != 3:
        raise SequenceError("MANIFEST_GODOT_PROCESS_LIMIT_MISMATCH")
    expected_invocations = [
        {"id":"godot_import","argv":["<GODOT_EXE>","--headless","--editor","--path","<TEMP_PROJECT>","--import","--quit"],"timeout_seconds":300},
        {"id":"godot_script_check","argv":["<GODOT_EXE>","--headless","--path","<TEMP_PROJECT>","--script","res://" + CAPTURE_GD_REL.replace("\\", "/"),"--check-only","--verbose"],"timeout_seconds":300},
        {"id":"godot_capture","argv":["<GODOT_EXE>","--path","<TEMP_PROJECT>","--script","res://" + CAPTURE_GD_REL.replace("\\", "/"),"--display-driver","windows","--rendering-method","gl_compatibility","--audio-driver","Dummy","--windowed","--resolution","320x240","--verbose","--log-file","<CAPTURE_LOG>"],"timeout_seconds":14400}
    ]
    if manifest.get("execution_processes", {}).get("invocations") != expected_invocations:
        raise SequenceError("MANIFEST_EXACT_GODOT_ARGV_MISMATCH")
    expected_render_context = {
        "headless_capture": False, "display_driver": "windows", "rendering_method": "gl_compatibility",
        "audio_driver": "Dummy", "windowed": True, "resolution": "320x240",
        "provenance": {
            "evidence_archive": "e6_l4_attempt5_capture_namespace_alignment_v1.zip",
            "evidence_archive_sha256": "fe3d1faa789cd4af6bfc41f5d5f67376cb7973a32502933355f19e667829b231",
            "launch_record_member": "e6_l4_attempt5_capture_namespace_alignment_v1/E6L4EXECV1_20261124T160455Z_2A2F7CE3/godot_capture_launch.json",
            "launch_record_sha256": "80970fd0f1c98681db0a622f1d0fabf39d723251768af797c7e47020daa41a4e"
        }
    }
    if manifest.get("capture_render_context") != expected_render_context:
        raise SequenceError("MANIFEST_CAPTURE_RENDER_CONTEXT_PROVENANCE_MISMATCH")
    if manifest.get("qimage_contract", {}).get("api_call_count") != FRAME_TOTAL or manifest.get("output", {}).get("source_png_frames") != FRAME_TOTAL or manifest.get("output", {}).get("composited_png_frames") != FRAME_TOTAL:
        raise SequenceError("MANIFEST_QIMAGE_OR_OUTPUT_CARDINALITY_MISMATCH")
    expected_auth = {
        "record_path": AUTH_REL, "template_path": AUTH_TEMPLATE_REL, "scope_id": SCOPE_ID, "final_consent": FINAL_CONSENT,
        "consumed_marker": AUTH_CONSUMED_REL + "/<AUTHORIZATION_SHA256>.consumed.json",
        "consumption_point": "AFTER_GODOT_IMPORT_AND_GDSCRIPT_PARSE_CHECK_BEFORE_CAPTURE",
        "preconsumption_preflight_retry_allowed": True,
        "rerun_same_authorization": False
    }
    if manifest.get("one_shot_authorization") != expected_auth:
        raise SequenceError("MANIFEST_ONE_SHOT_AUTHORIZATION_CONTRACT_MISMATCH")
    return policy, manifest, policy_sha, manifest_sha


def verify_authorization(root: Path, policy_sha: str, manifest_sha: str) -> dict[str, Any]:
    auth_path = root / AUTH_REL
    if not auth_path.is_file():
        raise SequenceError("OPERATOR_AUTHORIZATION_RECORD_MISSING:" + AUTH_REL)
    assert_no_reparse_chain(root, auth_path)
    sidecar_path = Path(str(auth_path) + ".sha256")
    if not sidecar_path.is_file():
        raise SequenceError("AUTHORIZATION_RECORD_SHA256_SIDECAR_MISSING")
    expected_sidecar = sha_file(auth_path) + "  authorization_record.json"
    sidecar_text = sidecar_path.read_text(encoding="ascii").strip()
    if sidecar_text != expected_sidecar:
        raise SequenceError("AUTHORIZATION_RECORD_SHA256_SIDECAR_MISMATCH")
    record = read_json(auth_path)
    if record.get("schema") != "C11E-E6-LOOP-FULL-TIMEBASE-EXECUTION-AUTHORIZATION-RECORD-V1":
        raise SequenceError("AUTHORIZATION_RECORD_SCHEMA_MISMATCH")
    if record.get("execution_authorized") is not True or record.get("status") != "APPROVED_ONE_SHOT_TEST_ONLY":
        raise SequenceError("AUTHORIZATION_RECORD_NOT_APPROVED")
    if record.get("scope_id") != SCOPE_ID or record.get("final_consent") != FINAL_CONSENT:
        raise SequenceError("AUTHORIZATION_SCOPE_OR_FINAL_CONSENT_MISMATCH")
    if not isinstance(record.get("operator_identity"), str) or not record["operator_identity"].strip() or record["operator_identity"].strip().upper() in ("REQUIRED", "TBD", "TODO"):
        raise SequenceError("OPERATOR_IDENTITY_REQUIRED")
    approvals = record.get("approvals", {})
    for key, digest in (("successor_policy", policy_sha), ("exact_execution_manifest", manifest_sha)):
        item = approvals.get(key, {})
        if item.get("status") != "APPROVED" or item.get("sha256") != digest:
            raise SequenceError("EXACT_HASH_APPROVAL_MISSING_OR_MISMATCH:" + key)
        try:
            stamp = datetime.fromisoformat(str(item.get("approved_at_utc", "")).replace("Z", "+00:00"))
            if stamp.tzinfo is None or stamp.utcoffset().total_seconds() != 0:
                raise ValueError("UTC_REQUIRED")
        except Exception as exc:
            raise SequenceError("APPROVAL_TIMESTAMP_NOT_ISO8601_UTC:" + key) from exc
    expected_scope = {
        "selector_ids": [x["selector_id"] for x in EXPECTED_SELECTORS],
        "frame_counts": [x["frame_count"] for x in EXPECTED_SELECTORS],
        "total_frames": FRAME_TOTAL,
        "fps": 30,
        "pts_step": 512,
        "time_base": "1/15360",
        "godot_processes_max": 3,
        "qimage_compositions": FRAME_TOTAL,
        "source_png_frames": FRAME_TOTAL,
        "composited_png_frames": FRAME_TOTAL,
        "historical_mp4_decode": False,
        "ffmpeg": False,
        "ffprobe": False,
        "audio": False,
        "mux": False,
        "dispatch": False,
        "batch_id": False,
        "production_renderer": False,
        "smoke18": False,
        "e6_acceptance": False,
        "release_authority": "NONE",
    }
    if record.get("scope") != expected_scope:
        raise SequenceError("AUTHORIZATION_EXACT_SCOPE_OBJECT_MISMATCH")
    return {"path": AUTH_REL, "sha256": sha_file(auth_path), "bytes": auth_path.stat().st_size,
            "operator_identity": record["operator_identity"], "approvals": approvals,
            "authorization_id": record.get("authorization_id")}


def verify_runtime(root: Path, godot_exe: Path) -> tuple[dict[str, Any], Any]:
    if sys.version.split()[0] != PYTHON_VERSION:
        raise SequenceError("PYTHON_VERSION_MISMATCH:" + sys.version.split()[0])
    try:
        import PySide6
        from PySide6.QtGui import QImage
    except Exception as exc:
        raise SequenceError("PYSIDE6_IMPORT_FAILED:" + str(exc)) from exc
    if PySide6.__version__ != PYSIDE6_VERSION:
        raise SequenceError("PYSIDE6_VERSION_MISMATCH:" + PySide6.__version__)
    godot_exe = godot_exe.resolve()
    if not godot_exe.is_file() or godot_exe.is_symlink():
        raise SequenceError("GODOT_EXECUTABLE_MISSING_OR_SYMLINK")
    try:
        godot_exe.relative_to(root.resolve())
        raise SequenceError("GODOT_EXECUTABLE_MUST_BE_OUTSIDE_CHECKOUT")
    except ValueError:
        pass
    if godot_exe.stat().st_size != GODOT_BYTES or sha_file(godot_exe) != GODOT_SHA:
        raise SequenceError("GODOT_EXECUTABLE_PIN_MISMATCH")
    qimage_path = pinned_file(root, QIMAGE_REL, QIMAGE_SHA, QIMAGE_BYTES)
    module_name = "c11e_e6_qimage_frame_compositor_v1_pinned"
    spec = importlib.util.spec_from_file_location(module_name, qimage_path)
    if spec is None or spec.loader is None:
        raise SequenceError("QIMAGE_MODULE_IMPORT_SPEC_FAILED")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:
        if sys.modules.get(module_name) is module:
            del sys.modules[module_name]
        raise
    import inspect
    signature = inspect.signature(module.compose_rgb24_image)
    params = list(signature.parameters.values())
    if [x.name for x in params] != ["source_rgb24", "source_width", "source_height"] or any(x.default is not inspect.Parameter.empty for x in params):
        raise SequenceError("QIMAGE_API_SIGNATURE_MISMATCH:" + str(signature))
    return ({"python_version": sys.version.split()[0], "python_executable": str(Path(sys.executable).resolve()),
             "pyside6_version": PySide6.__version__, "qimage_module": {"path": QIMAGE_REL, "sha256": QIMAGE_SHA, "bytes": QIMAGE_BYTES},
             "godot": {"path": str(godot_exe), "sha256": GODOT_SHA, "bytes": GODOT_BYTES, "version_token": GODOT_VERSION}}, module)


def copy_source_closure(root: Path, closure: dict[str, Any], project: Path, capture_script: Path, capture_spec: dict[str, Any]) -> dict[str, Any]:
    project.mkdir(parents=True, exist_ok=False)
    copied: list[dict[str, Any]] = []
    for member in closure["members"]:
        rel = member.get("path")
        digest = member.get("sha256")
        size = member.get("bytes")
        if not safe_relative(rel) or not isinstance(digest, str) or len(digest) != 64 or not isinstance(size, int):
            raise SequenceError("CLOSURE_MEMBER_SCHEMA_INVALID:" + str(rel))
        src = pinned_file(root, rel, digest, size)
        dst = project / Path(rel.replace("\\", "/"))
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        if dst.stat().st_size != size or sha_file(dst) != digest:
            raise SequenceError("TEMP_PROJECT_COPY_POSTIMAGE_MISMATCH:" + rel)
        copied.append({"path": rel, "bytes": size, "sha256": digest})
    for rel, content, digest in (("project.godot", PROJECT_CONFIG_TEXT, PROJECT_CONFIG_SHA), ("ProbeMain.tscn", MAIN_SCENE_TEXT, MAIN_SCENE_SHA)):
        target = project / rel
        target.write_text(content, encoding="utf-8", newline="")
        if target.stat().st_size != len(content.encode("utf-8")) or sha_file(target) != digest:
            raise SequenceError("TEMP_PROJECT_GENERATED_FILE_POSTIMAGE_MISMATCH:" + rel)
    capture_target = project / CAPTURE_GD_REL
    capture_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(capture_script, capture_target)
    spec_path = project / "capture_spec.json"
    spec_path.write_text(json.dumps(capture_spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"member_count": len(copied), "members": copied,
            "generated_project_files": {"project.godot": PROJECT_CONFIG_SHA, "ProbeMain.tscn": MAIN_SCENE_SHA},
            "capture_gd_sha256": sha_file(capture_target), "capture_spec_sha256": sha_file(spec_path),
            "project_root": str(project)}


def run_streamed(argv: list[str], cwd: Path, env: dict[str, str], log_path: Path, label: str, timeout_seconds: int) -> dict[str, Any]:
    started = time.monotonic()
    timed_out = False
    exit_code: int | None = None
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("wb") as output:
        process = subprocess.Popen(argv, cwd=str(cwd), env=env, stdout=output, stderr=subprocess.STDOUT)
        last_position = 0
        last_status = started
        while process.poll() is None:
            elapsed = time.monotonic() - started
            try:
                with log_path.open("rb") as reader:
                    reader.seek(last_position)
                    chunk = reader.read()
                    last_position = reader.tell()
                if chunk:
                    decoded = chunk.decode("utf-8", "replace")
                    for line in decoded.splitlines():
                        if line.strip():
                            print(label + "> " + line, flush=True)
            except OSError:
                pass
            if elapsed > timeout_seconds:
                timed_out = True
                process.terminate()
                try:
                    process.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=15)
                break
            if time.monotonic() - last_status >= 30:
                print("PROCESS_RUNNING=%s; ELAPSED_SECONDS=%d" % (label, int(elapsed)), flush=True)
                last_status = time.monotonic()
            time.sleep(0.5)
        exit_code = process.wait()
        try:
            with log_path.open("rb") as reader:
                reader.seek(last_position)
                remaining = reader.read()
            if remaining:
                for line in remaining.decode("utf-8", "replace").splitlines():
                    if line.strip():
                        print(label + "> " + line, flush=True)
        except OSError:
            pass
    return {"exit_code": exit_code, "timed_out": timed_out, "elapsed_seconds": round(time.monotonic() - started, 3),
            "log_path": str(log_path), "argv": argv}


def qimage_buffer_bytes(image: Any, expected_size: int, context: str) -> bytes:
    pointer = image.constBits()
    try:
        pointer.setsize(expected_size)
    except Exception:
        pass
    data = bytes(pointer)
    if len(data) != expected_size:
        raise SequenceError("QIMAGE_BUFFER_BYTE_COUNT_MISMATCH:%s:%d/%d" % (context, len(data), expected_size))
    return data


def qimage_to_rgb24(image: Any, QImage: Any, context: str) -> bytes:
    if image.isNull() or (image.width(), image.height()) != (720, 1280):
        raise SequenceError("QIMAGE_DECODE_DIMENSIONS_FAILED:" + context)
    converted = image.convertToFormat(QImage.Format.Format_RGB888)
    if converted.isNull() or converted.bytesPerLine() != 2160 or converted.sizeInBytes() != 2764800:
        raise SequenceError("QIMAGE_RGB24_LAYOUT_FAILED:" + context)
    return qimage_buffer_bytes(converted, 2764800, context)


def verify_opaque_rgba(image: Any, QImage: Any, context: str) -> None:
    rgba = image.convertToFormat(QImage.Format.Format_RGBA8888)
    if rgba.isNull() or rgba.bytesPerLine() != 720 * 4 or rgba.sizeInBytes() != 720 * 1280 * 4:
        raise SequenceError("QIMAGE_RGBA_LAYOUT_FAILED:" + context)
    raw = qimage_buffer_bytes(rgba, 720 * 1280 * 4, context + ":alpha")
    if any(raw[index] != 255 for index in range(3, len(raw), 4)):
        raise SequenceError("QIMAGE_ALPHA_NOT_OPAQUE:" + context)


def verify_black_geometry(rgb24: bytes, context: str) -> None:
    stride = 2160
    black_row = bytes(stride)
    for y in list(range(192)) + list(range(1088, 1280)):
        if rgb24[y * stride:(y + 1) * stride] != black_row:
            raise SequenceError("QIMAGE_RESERVED_BAND_NOT_BLACK:%s:%s" % (context, y))
    side = 108 * 3
    for y in range(192, 1088):
        row = rgb24[y * stride:(y + 1) * stride]
        if any(row[:side]) or any(row[-side:]):
            raise SequenceError("QIMAGE_SIDE_GUTTER_NOT_BLACK:%s:%s" % (context, y))


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def consume_authorization_once(root: Path, auth: dict[str, Any], run_id: str) -> Path:
    directory = root / AUTH_CONSUMED_REL
    assert_no_reparse_chain(root, directory)
    directory.mkdir(parents=True, exist_ok=True)
    marker = directory / (str(auth.get("sha256")) + ".consumed.json")
    data = {"schema":"C11E-E6-LOOP-FULL-TIMEBASE-AUTHORIZATION-CONSUMED-V1","authorization_sha256":auth["sha256"],"authorization_id":auth.get("authorization_id"),"run_id":run_id,"consumed_utc":utc_now(),"one_shot":True}
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(marker, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    return marker


def process_all_frames(root: Path, run_root: Path, source_root: Path, acceptance: dict[str, Any], qimage_module: Any, QImage: Any,
                       progress: Callable[[str], None], live_report: dict[str, Any]) -> dict[str, Any]:
    composed_root = run_root / "composited"
    completed_selectors: list[dict[str, Any]] = []
    composition_count = 0
    source_frame_count = 0
    accepted_rows = {x["selector_id"]: x for x in acceptance["selectors"]}
    for spec in EXPECTED_SELECTORS:
        sid = spec["selector_id"]
        source_dir = source_root / sid
        source_frames_dir = source_dir / "source_frames"
        source_manifest = source_dir / "source_frames.jsonl"
        snapshot_path = source_dir / "isolated_authoring_snapshot.json"
        metadata_path = source_dir / "source_sequence_metadata.json"
        if not source_manifest.is_file() or not metadata_path.is_file() or not snapshot_path.is_file():
            raise SequenceError("GODOT_SOURCE_OUTPUT_MISSING:" + sid)
        metadata = read_json(metadata_path)
        if metadata.get("selector_id") != sid or metadata.get("frame_count") != spec["frame_count"] or metadata.get("time_base") != "1/15360" or metadata.get("pts_step") != 512:
            raise SequenceError("GODOT_SOURCE_SEQUENCE_METADATA_MISMATCH:" + sid)
        snapshot = read_json(snapshot_path)
        expected_grammar = spec["grammar_id"]
        if (snapshot.get("seed") != spec["gameplay_seed"] or snapshot.get("grammar_id") != expected_grammar
                or int(snapshot.get("frame_count", -1)) != spec["frame_count"]
                or float(snapshot.get("duration_seconds", -1)) != float(spec["duration_seconds"])
                or snapshot.get("fps") != 30 or snapshot.get("sound_enabled") is not False
                or snapshot.get("footer_enabled") is not True or snapshot.get("loop_closed") is not True):
            raise SequenceError("C11C_AUTHORING_SNAPSHOT_IDENTITY_MISMATCH:" + sid)
        selector_out = composed_root / sid
        composited_frames_dir = selector_out / "composited_frames"
        composited_frames_dir.mkdir(parents=True, exist_ok=False)
        composite_manifest_path = selector_out / "composited_frames.jsonl"
        source_manifest_hash = sha_file(source_manifest)
        source_rows_seen = 0
        first_source_hash = ""
        first_composite_hash = ""
        last_source_hash = ""
        last_composite_hash = ""
        first_pts = None
        last_pts = None
        with source_manifest.open("r", encoding="utf-8") as src_lines, composite_manifest_path.open("w", encoding="utf-8", newline="\n") as comp_lines:
            for raw_line in src_lines:
                if not raw_line.strip():
                    continue
                try:
                    frame = json.loads(raw_line)
                except json.JSONDecodeError as exc:
                    raise SequenceError("SOURCE_FRAME_MANIFEST_JSON_INVALID:%s:%d" % (sid, source_rows_seen)) from exc
                index = source_rows_seen
                if index >= spec["frame_count"]:
                    raise SequenceError("SOURCE_SEQUENCE_CONTAINS_EXTRA_FRAMES:%s:%d" % (sid, index))
                expected_pts = index * 512
                if frame.get("frame_index") != index or frame.get("pts") != expected_pts or frame.get("duration_ticks") != 512 or frame.get("time_base") != "1/15360":
                    raise SequenceError("SOURCE_FRAME_ORDER_OR_PTS_MISMATCH:%s:%d" % (sid, index))
                if frame.get("source_width") != 720 or frame.get("source_height") != 1280 or frame.get("source_pixel_format") != "RGB24" or frame.get("source_rgb24_bytes") != 2764800 or frame.get("source_alpha") != "OPAQUE":
                    raise SequenceError("SOURCE_FRAME_PIXEL_CONTRACT_MISMATCH:%s:%d" % (sid, index))
                relative_png = frame.get("source_png_path")
                expected_relative_png = "source_frames/frame_%08d.png" % index
                if not safe_relative(relative_png) or relative_png != expected_relative_png:
                    raise SequenceError("SOURCE_FRAME_PATH_INVALID_OR_NONCANONICAL:%s:%d" % (sid, index))
                source_png = source_dir / Path(relative_png.replace("/", os.sep))
                assert_no_reparse_chain(source_dir, source_png)
                if not source_png.is_file():
                    raise SequenceError("SOURCE_FRAME_PNG_MISSING:%s:%d" % (sid, index))
                decoded = QImage(str(source_png))
                verify_opaque_rgba(decoded, QImage, sid + ":" + str(index))
                source_rgb24 = qimage_to_rgb24(decoded, QImage, sid + ":" + str(index))
                source_hash = sha_bytes(source_rgb24)
                if source_hash != frame.get("source_rgb24_sha256"):
                    raise SequenceError("GODOT_TO_QIMAGE_SOURCE_RGB24_PIXEL_IDENTITY_MISMATCH:%s:%d" % (sid, index))
                comp_image = qimage_module.compose_rgb24_image(source_rgb24, 720, 1280)
                composition_count += 1
                if comp_image.isNull() or (comp_image.width(), comp_image.height()) != (720, 1280) or comp_image.format() != QImage.Format.Format_RGB888 or comp_image.bytesPerLine() != 2160 or comp_image.sizeInBytes() != 2764800:
                    raise SequenceError("QIMAGE_COMPOSITOR_OUTPUT_CONTRACT_MISMATCH:%s:%d" % (sid, index))
                composite_rgb24 = qimage_buffer_bytes(comp_image, 2764800, sid + ":composite:" + str(index))
                composite_hash = sha_bytes(composite_rgb24)
                verify_black_geometry(composite_rgb24, sid + ":" + str(index))
                frame_name = "frame_%08d.png" % index
                composite_png = composited_frames_dir / frame_name
                if not comp_image.save(str(composite_png), "PNG"):
                    raise SequenceError("QIMAGE_COMPOSITE_PNG_WRITE_FAILED:%s:%d" % (sid, index))
                reloaded_composite = QImage(str(composite_png))
                reloaded_rgb24 = qimage_to_rgb24(reloaded_composite, QImage, sid + ":composite:" + str(index))
                if sha_bytes(reloaded_rgb24) != composite_hash:
                    raise SequenceError("COMPOSITE_PNG_PIXEL_ROUNDTRIP_MISMATCH:%s:%d" % (sid, index))
                source_png_sha = sha_file(source_png)
                composite_png_sha = sha_file(composite_png)
                record = {
                    "frame_index": index,
                    "pts": expected_pts,
                    "duration_ticks": 512,
                    "time_base": "1/15360",
                    "source": {"png_path": str(source_png.relative_to(run_root)).replace("\\", "/"), "png_sha256": source_png_sha, "rgb24_sha256": source_hash, "rgb24_bytes": 2764800},
                    "composite": {"png_path": str(composite_png.relative_to(run_root)).replace("\\", "/"), "png_sha256": composite_png_sha, "rgb24_sha256": composite_hash, "rgb24_bytes": 2764800},
                    "geometry": {"canvas": [720, 1280], "content_rect": [108, 192, 504, 896], "black_bands_and_gutters_verified": True},
                    "resampler": "QImage_SmoothTransformation",
                    "color_transform_applied": False,
                    "colorimetry": "UNDECLARED",
                }
                comp_lines.write(json.dumps(record, separators=(",", ":")) + "\n")
                if index == 0:
                    first_source_hash = source_hash
                    first_composite_hash = composite_hash
                    first_pts = expected_pts
                last_source_hash = source_hash
                last_composite_hash = composite_hash
                last_pts = expected_pts
                source_rows_seen += 1
                source_frame_count += 1
                live_report["source_png_frames"] = source_frame_count
                live_report["qimage_compositions"] = composition_count
                if source_rows_seen % 60 == 0 or source_rows_seen == spec["frame_count"]:
                    progress("QIMAGE_SEQUENCE_PROGRESS=%s/%d/%d" % (sid, source_rows_seen, spec["frame_count"]))
        if source_rows_seen != spec["frame_count"]:
            raise SequenceError("SOURCE_SEQUENCE_FRAME_COUNT_MISMATCH:%s:%d/%d" % (sid, source_rows_seen, spec["frame_count"]))
        if first_pts != 0 or last_pts != (spec["frame_count"] - 1) * 512:
            raise SequenceError("SELECTOR_PTS_BOUNDARY_MISMATCH:" + sid)
        expected_zero = FRAME_ZERO_ACCEPTED[sid]
        if first_source_hash != expected_zero["source_rgb24_sha256"] or first_composite_hash != expected_zero["composite_rgb24_sha256"]:
            raise SequenceError("ACCEPTED_FRAME_ZERO_PIXEL_IDENTITY_NOT_REPRODUCED:" + sid)
        selector_receipt = {
            "schema": "C11E-E6-LOOP-FULL-TIMEBASE-SELECTOR-RECEIPT-V1",
            "status": "PASS_FULL_SOURCE_AND_QIMAGE_PNG_SEQUENCE_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW",
            "selector": spec,
            "source": {"origin": "C11C_DIRECT_SCENE_SUBVIEWPORT_CAPTURE", "source_manifest_path": str(source_manifest.relative_to(run_root)).replace("\\", "/"), "source_manifest_sha256": source_manifest_hash, "source_png_frames": source_rows_seen, "first_rgb24_sha256": first_source_hash, "last_rgb24_sha256": last_source_hash},
            "composite": {"frames": spec["frame_count"], "frames_this_selector": spec["frame_count"], "manifest_path": str(composite_manifest_path.relative_to(run_root)).replace("\\", "/"), "manifest_sha256": sha_file(composite_manifest_path), "first_rgb24_sha256": first_composite_hash, "last_rgb24_sha256": last_composite_hash},
            "timebase": {"fps": 30, "time_base": "1/15360", "pts_step": 512, "pts_start": 0, "pts_end": last_pts, "frame_count": spec["frame_count"], "duration_seconds": spec["duration_seconds"]},
            "frame_zero_reconciliation": {"status": "PASS_EXACT_RGB24_PIXEL_IDENTITY_TO_ACCEPTED_L4_FRAME_ZERO", "accepted_source_rgb24_sha256": expected_zero["source_rgb24_sha256"], "actual_source_rgb24_sha256": first_source_hash, "accepted_composite_rgb24_sha256": expected_zero["composite_rgb24_sha256"], "actual_composite_rgb24_sha256": first_composite_hash},
            "resampler": "QImage_SmoothTransformation",
            "color_transform_applied": False,
            "colorimetry": "UNDECLARED",
            "audio": False,
            "ffmpeg": False,
            "ffprobe": False,
            "mux": False,
        }
        receipt_path = selector_out / "selector_receipt.json"
        write_json(receipt_path, selector_receipt)
        completed_row = {"selector_id": sid, "frame_count": source_rows_seen, "receipt_path": str(receipt_path.relative_to(run_root)).replace("\\", "/"), "receipt_sha256": sha_file(receipt_path), "source_manifest_sha256": source_manifest_hash, "composite_manifest_sha256": sha_file(composite_manifest_path), "frame_zero_source_rgb24_sha256": first_source_hash, "frame_zero_composite_rgb24_sha256": first_composite_hash}
        completed_selectors.append(completed_row)
        live_report["completed_selectors"] = completed_selectors
        progress("LOOP_SEQUENCE_COMPOSITE_SELECTOR=PASS/%s/%d" % (sid, source_rows_seen))
    if source_frame_count != FRAME_TOTAL or composition_count != FRAME_TOTAL:
        raise SequenceError("GLOBAL_FRAME_CARDINALITY_MISMATCH:%d/%d:%d/%d" % (source_frame_count, FRAME_TOTAL, composition_count, FRAME_TOTAL))
    return {"source_frames": source_frame_count, "qimage_compositions": composition_count, "selectors": completed_selectors}


def run(root: Path, godot_exe: Path) -> int:
    root_argument = root
    if root_argument.is_symlink():
        raise SequenceError("PROJECT_ROOT_MUST_NOT_BE_SYMLINK")
    root = root.resolve()
    if not root.is_dir():
        raise SequenceError("PROJECT_ROOT_MISSING_OR_NOT_DIRECTORY")
    acceptance, closure, source_closure_receipt = verify_source_authorities(root)
    policy, manifest, policy_sha, manifest_sha = verify_unarmed_documents(root)
    capture_script = resolve_capture_script(root, manifest)
    auth = verify_authorization(root, policy_sha, manifest_sha)
    tool_identity, qimage_module = verify_runtime(root, godot_exe)

    # Space check is deliberately done before consuming the one-shot authorization.
    run_base = root / RUN_OUTPUT_REL
    assert_no_reparse_chain(root, run_base)
    if run_base.exists():
        if run_base.is_symlink() or not run_base.is_dir():
            raise SequenceError("OUTPUT_BASE_NOT_A_REGULAR_DIRECTORY")
    else:
        run_base.mkdir(parents=True, exist_ok=False)
    free_bytes = shutil.disk_usage(run_base).free
    required_free = int(manifest["storage_preflight"]["minimum_free_bytes"])
    if free_bytes < required_free:
        raise SequenceError("OUTPUT_VOLUME_FREE_SPACE_BELOW_POLICY:%d<%d" % (free_bytes, required_free))
    run_id = "LSEQFULLTIMEBASEV1_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    run_root = run_base / run_id
    if run_root.exists():
        raise SequenceError("OUTPUT_RUN_ID_COLLISION")
    temp_parent = Path(tempfile.gettempdir())
    temp_project_root = temp_parent / ("C11E_LSEQ_" + uuid.uuid4().hex[:12].upper())
    if temp_project_root.exists():
        raise SequenceError("TEMP_PROJECT_ROOT_COLLISION")
    if len(str(temp_project_root / "project" / CAPTURE_GD_REL)) > 220:
        raise SequenceError("TEMP_PROJECT_PATH_BUDGET_EXCEEDED")
    # Revalidate all 59 sources before any new capture process or output write.
    closure_members = closure["members"]
    for member in closure_members:
        pinned_file(root, member["path"], member["sha256"], member["bytes"])
    marker: Path | None = None
    run_root.mkdir(parents=True, exist_ok=False)
    source_root = run_root / "source"
    source_root.mkdir(parents=True, exist_ok=False)
    composite_root = run_root / "composited"
    composite_root.mkdir(parents=True, exist_ok=False)
    (run_root / "input_authorities").mkdir()
    shutil.copyfile(root / CLOSURE_REL, run_root / "input_authorities/project_closure_manifest.json")
    shutil.copyfile(root / ACCEPTANCE_REL, run_root / "input_authorities/L4_VISUAL_ACCEPTANCE_V1.json")
    shutil.copyfile(root / SOURCE_CLOSURE_RECEIPT_REL, run_root / "input_authorities/LOOP_SOURCE_CLOSURE_RECEIPT_V2.json")
    shutil.copyfile(root / POLICY_REL, run_root / "input_authorities/successor_policy.json")
    shutil.copyfile(root / MANIFEST_REL, run_root / "input_authorities/execution_manifest.json")
    shutil.copyfile(root / AUTH_REL, run_root / "input_authorities/authorization_record.json")
    shutil.copyfile(root / TOOL_REL, run_root / "input_authorities/python_runner.py")
    shutil.copyfile(capture_script, run_root / "input_authorities/CaptureLoopFullSequence.gd")

    report: dict[str, Any] = {
        "schema": "C11E-E6-LOOP-FULL-TIMEBASE-SEQUENCE-REPORT-V1",
        "run_id": run_id,
        "created_utc": utc_now(),
        "status": "RUNNING",
        "scope_id": SCOPE_ID,
        "source_closure_manifest": {"path": CLOSURE_REL, "sha256": CLOSURE_SHA, "bytes": CLOSURE_BYTES, "member_count": 59},
        "source_closure_receipt": {"path": SOURCE_CLOSURE_RECEIPT_REL, "sha256": SOURCE_CLOSURE_RECEIPT_SHA, "bytes": SOURCE_CLOSURE_RECEIPT_BYTES, "checks": "116_PASS_2_PENDING_0_FAIL", "L2_ready": False, "colorimetry_complete": False},
        "visual_acceptance": {"path": ACCEPTANCE_REL, "sha256": ACCEPTANCE_SHA, "scope": "SIX_FRAME_ZERO_COMPOSITIONS_ONLY"},
        "authorization": auth,
        "tool_identity": tool_identity,
        "project_copy": None,
        "godot_processes": 0,
        "source_png_frames": 0,
        "qimage_compositions": 0,
        "completed_selectors": [],
        "failure": None,
    }
    try:
        capture_spec = {
            "schema": "C11E-E6-LOOP-FULL-TIMEBASE-CAPTURE-SPEC-V1",
            "source_output_root": str(source_root.resolve()),
            "selectors": EXPECTED_SELECTORS,
        }
        temp_project = temp_project_root / "project"
        report["project_copy"] = copy_source_closure(root, closure, temp_project, capture_script, capture_spec)
        copy_summary = report["project_copy"]
        if copy_summary["member_count"] != 59:
            raise SequenceError("TEMP_PROJECT_COPY_NOT_59_MEMBERS")

        # Read-only preflight happens before one-shot consumption. A syntax failure
        # preserves the approval record; the capture is the first authorized action.
        godot = Path(tool_identity["godot"]["path"])
        env = os.environ.copy()
        import_argv = [str(godot), "--headless", "--editor", "--path", str(temp_project), "--import", "--quit"]
        report["godot_processes"] += 1
        imp = run_streamed(import_argv, temp_project, env, run_root / "godot_import.log", "GODOT_IMPORT", int(manifest["timeouts"]["import_seconds"]))
        report["godot_import"] = imp
        if imp["timed_out"]:
            raise SequenceError("GODOT_IMPORT_TIMEOUT")
        if imp["exit_code"] != 0:
            raise SequenceError("GODOT_IMPORT_EXIT_CODE:" + str(imp["exit_code"]))
        import_text = (run_root / "godot_import.log").read_text(encoding="utf-8", errors="replace")
        if GODOT_VERSION not in import_text:
            raise SequenceError("GODOT_IMPORT_VERSION_BANNER_MISSING_OR_MISMATCH")
        print("GODOT_IMPORT=PASS; VERSION=" + GODOT_VERSION, flush=True)

        script_check_argv = [str(godot), "--headless", "--path", str(temp_project), "--script",
                             "res://" + CAPTURE_GD_REL.replace("\\", "/"), "--check-only", "--verbose"]
        report["godot_processes"] += 1
        script_check = run_streamed(script_check_argv, temp_project, env, run_root / "godot_script_check.log",
                                    "GODOT_GDSCRIPT_PARSE_CHECK", int(manifest["timeouts"]["script_check_seconds"]))
        report["godot_script_check"] = script_check
        if script_check["timed_out"]:
            raise SequenceError("GODOT_GDSCRIPT_PARSE_CHECK_TIMEOUT")
        if script_check["exit_code"] != 0:
            raise SequenceError("GODOT_GDSCRIPT_PARSE_CHECK_EXIT_CODE:" + str(script_check["exit_code"]))
        script_check_text = (run_root / "godot_script_check.log").read_text(encoding="utf-8", errors="replace")
        if GODOT_VERSION not in script_check_text:
            raise SequenceError("GODOT_GDSCRIPT_PARSE_CHECK_VERSION_BANNER_MISSING_OR_MISMATCH")
        if any(token in script_check_text for token in ("SCRIPT ERROR:", "Parse Error:", "Failed to load script")):
            raise SequenceError("GODOT_GDSCRIPT_PARSE_CHECK_ERROR_MARKER_PRESENT")
        print("GODOT_GDSCRIPT_PARSE_CHECK=PASS; SCRIPT_SHA256=" + sha_file(capture_script), flush=True)

        marker = consume_authorization_once(root, auth, run_id)
        print("ONE_SHOT_AUTHORIZATION_CONSUMED=" + str(marker.relative_to(root)).replace("\\", "/"), flush=True)

        capture_env = os.environ.copy()
        capture_env["C11E_LOOP_SEQUENCE_CAPTURE_SPEC"] = str(temp_project / "capture_spec.json")
        capture_live_log = run_root / "godot_capture.live.log"
        capture_argv = [str(godot), "--path", str(temp_project), "--script", "res://" + CAPTURE_GD_REL.replace("\\", "/"),
                        "--display-driver", "windows", "--rendering-method", "gl_compatibility", "--audio-driver", "Dummy",
                        "--windowed", "--resolution", "320x240", "--verbose", "--log-file", str(capture_live_log)]
        report["godot_processes"] += 1
        cap = run_streamed(capture_argv, temp_project, capture_env, run_root / "godot_capture.log", "GODOT_CAPTURE", int(manifest["timeouts"]["capture_seconds"]))
        report["godot_capture"] = cap
        if cap["timed_out"]:
            raise SequenceError("GODOT_CAPTURE_TIMEOUT")
        if cap["exit_code"] != 0:
            raise SequenceError("GODOT_CAPTURE_EXIT_CODE:" + str(cap["exit_code"]))
        capture_text = (run_root / "godot_capture.log").read_text(encoding="utf-8", errors="replace")
        if "C11E_LOOP_FULL_SEQUENCE_CAPTURE=PASS/6_OF_6" not in capture_text or "SOURCE_FRAMES=3990; FPS=30; PTS_STEP=512; TIME_BASE=1/15360" not in capture_text:
            raise SequenceError("GODOT_CAPTURE_SUCCESS_MARKER_OR_TOTAL_MISSING")
        capture_summary_path = source_root / "godot_capture_summary.json"
        capture_summary = read_json(capture_summary_path)
        if (capture_summary.get("status") != "PASS_SIX_DIRECT_SCENE_SOURCE_PNG_SEQUENCES_TEST_ONLY"
                or capture_summary.get("captured_frame_count") != FRAME_TOTAL
                or capture_summary.get("selector_ids") != [x["selector_id"] for x in EXPECTED_SELECTORS]
                or capture_summary.get("manual_frame_driver") is not True
                or capture_summary.get("source_root_process_disabled") is not True
                or capture_summary.get("editorial_frame_index_driven") is not True
                or capture_summary.get("colorimetry") != "UNDECLARED"
                or capture_summary.get("color_transform_applied") is not False
                or capture_summary.get("ffmpeg_invocations") != 0
                or capture_summary.get("ffprobe_invocations") != 0
                or capture_summary.get("audio_generated") is not False
                or capture_summary.get("mux_invocations") != 0
                or capture_summary.get("dispatch_invocations") != 0
                or capture_summary.get("batch_id_created") is not False):
            raise SequenceError("GODOT_CAPTURE_SUMMARY_CONTRACT_MISMATCH")
        report["godot_capture_summary_sha256"] = sha_file(capture_summary_path)
        result = process_all_frames(root, run_root, source_root, acceptance, qimage_module, __import__("PySide6.QtGui", fromlist=["QImage"]).QImage,
                                    lambda message: print(message, flush=True), report)
        report["source_png_frames"] = result["source_frames"]
        report["qimage_compositions"] = result["qimage_compositions"]
        report["completed_selectors"] = result["selectors"]
        report["status"] = "PASS_SIX_LOOP_FULL_TIMEBASE_SOURCE_AND_QIMAGE_PNG_SEQUENCES_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW"
        report["governance"] = {
            "C11C_modified": False, "D4_8_modified": False, "source_files_modified": False,
            "source_copy_only": True, "source_scene_direct_capture": True, "historical_mp4_decode": False,
            "color_transform_applied": False, "colorimetry": "UNDECLARED",
            "godot_processes": 3, "qimage_compositions": FRAME_TOTAL,
            "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "dispatch": 0, "batch_id": 0,
            "production_renderer": False, "smoke18": False, "e6_accepted": 0, "release_authority": "NONE",
            "git_checks": "SKIPPED", "commits": "OPERATOR_MANAGED", "source_file_pins": "ENFORCED"
        }
    except Exception as exc:
        report["status"] = "BLOCKED_PARTIAL_EVIDENCE_PRESERVED"
        report["failure"] = {"type": type(exc).__name__, "message": str(exc)}
        raise
    finally:
        report["finished_utc"] = utc_now()
        try:
            if temp_project_root.exists() and not temp_project_root.is_symlink():
                shutil.rmtree(temp_project_root)
            report["temporary_project_cleanup"] = "PASS_REMOVED_INVOCATION_OWNED_TEMP_PROJECT"
        except Exception as exc:
            report["temporary_project_cleanup"] = "FAILED_PRESERVED:" + str(exc)
        write_json(run_root / "report.json", report)
        receipt = {
            "schema":"C11E-E6-LOOP-FULL-TIMEBASE-SEQUENCE-RECEIPT-V1",
            "run_id":run_id,
            "status":report["status"],
            "selector_count":6,
            "selector_ids":[x["selector_id"] for x in EXPECTED_SELECTORS],
            "source_png_frames":report["source_png_frames"],
            "qimage_compositions":report["qimage_compositions"],
            "godot_processes":report["godot_processes"],
            "full_duration_mp4_created":False,
            "audio_generated":False,
            "ffmpeg":0,"ffprobe":0,"mux":0,"dispatch":0,"batch_id":0,
            "smoke18":False,"e6_accepted":0,"release_authority":"NONE",
            "authorization_sha256":auth["sha256"],
            "authorization_consumed_marker":str(marker.relative_to(root)).replace("\\","/") if marker is not None else None,
            "report_sha256":sha_file(run_root/"report.json"),
            "report_bytes":(run_root/"report.json").stat().st_size,
            "temporary_project_cleanup":report["temporary_project_cleanup"],
        }
        write_json(run_root / "receipt.json", receipt)
        (run_root / "receipt.json.sha256").write_text(sha_file(run_root/"receipt.json") + "  receipt.json\n", encoding="ascii")
    print("LOOP_FULL_TIMEBASE_STATUS=" + report["status"], flush=True)
    print("SOURCE_PNG_FRAMES=%d; QIMAGE_COMPOSITIONS=%d; GODOT_PROCESSES=%d" % (report["source_png_frames"], report["qimage_compositions"], report["godot_processes"]), flush=True)
    print("OUTPUT_ROOT=" + str(run_root), flush=True)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--godot-exe", required=True)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    if not args.execute:
        print("SEPARATE_ONE_SHOT_OPERATOR_AUTHORIZATION_REQUIRED; use --execute only after filling the exact-hash authorization record", file=sys.stderr)
        return 2
    try:
        return run(Path(args.project_root), Path(args.godot_exe))
    except Exception as exc:
        print("LOOP_FULL_TIMEBASE_BLOCKED=" + type(exc).__name__ + ":" + str(exc), file=sys.stderr, flush=True)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
