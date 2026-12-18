#!/usr/bin/env python3
"""CHVIS204 continuation: reuses CHVIS200 Challenge and Loop receipts read-only; executes only the six Drill rows. D-only V3 stays byte-pinned; in-memory AST compatibility handles PySide memoryview and crop-region comparison. No Challenge/Loop rerun, no Godot relaunch, no G5/audio/mux/encode/dispatch."""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import math
import json
import os
import re
import struct
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

RUN_ID = 'CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40'
MANIFEST_ID = 'SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH'
MANIFEST_REL = Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v19_control/G4_EXECUTION_MANIFEST_FINAL_V1.json')
ACTIVATION_REL = Path('artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_FINAL_MANIFEST_BINDING_V1.json')
CHVIS_REL = Path('artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40')
P13_SOURCE_REL = Path('artifacts/tests/c11e/chvis197_p13/CH197_3E3B3CBA69FB4334BF0CE03C342DD756')
SOURCE_GLOBAL_ROOT_REL = Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v12')
SOURCE_MANIFEST_REL = Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v12_control/G4_EXECUTION_MANIFEST_FINAL_V1.json')
SOURCE_MANIFEST_SHA256 = '1b16496eae4ab375243a822ca5a5b37f916eb85e911300fbc7a0e378dff0cf48'
SOURCE_RUN_ID = 'CH197_3E3B3CBA69FB4334BF0CE03C342DD756'
SOURCE_MANIFEST_ID = 'SMOKE18G4_20261217_CHVIS197_DONLYV3'
SOURCE_P14_APPROVAL_ID = 'P14-SMOKE18-G4-ONE-SHOT-20261217-CHVIS197'
GLOBAL_ROOT_REL = Path('artifacts/tests/c11e/e6_g4_smoke18_visual_v19')
CHALLENGE_RUNTIME_ROOT_REL = Path('artifacts/tests/c11e/chvis197_runtime')
DONLY_RUN_REL = Path("artifacts/tests/c11e/e6_smoke18_donly_input_v3/SMOKE18DONLYV3_20261215T204500Z_4A92C0F1")
GODOT_REL = Path(r"C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe")
FFMPEG_REL = Path(r"C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffmpeg.exe")
GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
FFMPEG_SHA = "05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740"
GODOT_BYTES = 179589128
FFMPEG_BYTES = 222248960
GODOT_VERSION = '4.7.1.stable.mono.official'  # Informational candidate label only; runtime guard uses GODOT_VERSION_FIELDS.
GODOT_VERSION_FIELDS = {'major': 4, 'minor': 7, 'patch': 1, 'status': 'stable', 'build': 'official'}
FFMPEG_VERSION = "ffmpeg version 9.0-full_build-www.gyan.dev Copyright (c) 2000-2026 the FFmpeg developers"
P13_APPROVAL_ID_PREFIX = 'P13-CHVIS197-'
P14_APPROVAL_ID = 'P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS204'
P14_RECEIPT_REL = 'P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json'
P13_APPROVAL_STATEMENT = 'tienes approved para continuar con el nuevo sucesor'
CHALLENGE_POLICY_SHA = "d68a4aecf36eb1f4c353d4c825287d0ca23578d24833e35bc966a59faaaeceae"
EXPECTED_ORDER = ["CHALLENGE", "LOOP", "DRILL"]
PREDECESSOR_GLOBAL_ROOT_REL = Path("artifacts/tests/c11e/e6_g4_smoke18_visual_v15")
PREDECESSOR_MANIFEST_SHA256 = "9f101df8d9127cc09c94f1fcd68d22522a8dccccfefb25ab7f7119df922938c2"
PREDECESSOR_RUN_ID = "CH200_6F3C1A9D82B74E20A6D4F58C1B90E7A3"
PREDECESSOR_P14_ID = "P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS200"
PREDECESSOR_FAILURE = 'source frame must normalize to 720x1280 RGB888'
DONLY_COMPOSITOR_SOURCE_SHA256 = '89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae'
DONLY_COMPOSITOR_SOURCE_REL = Path('tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py')



def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    obj = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict):
        raise RuntimeError(f"EXPECTED_JSON_OBJECT:{path}")
    return obj


def canonical_json_bytes(obj: Any) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def _write_bytes_atomic(path: Path, data: bytes) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    if path.exists() or tmp.exists():
        raise RuntimeError(f"NO_OVERWRITE:{path}")
    with tmp.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    digest = sha_bytes(data)
    if sha_file(tmp) != digest:
        raise RuntimeError(f"ATOMIC_TEMP_POSTIMAGE_MISMATCH:{path}")
    if path.exists():
        raise RuntimeError(f"ATOMIC_DESTINATION_RACE:{path}")
    os.replace(tmp, path)
    if sha_file(path) != digest:
        raise RuntimeError(f"ATOMIC_FINAL_POSTIMAGE_MISMATCH:{path}")
    return digest


def write_json_atomic(path: Path, obj: Any) -> str:
    data = (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
    return _write_bytes_atomic(path, data)


def write_text_atomic(path: Path, text: str) -> str:
    return _write_bytes_atomic(path, text.encode("utf-8"))


def replace_json_durable(path: Path, obj: Any) -> str:
    data = (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
    if not path.is_file():
        raise RuntimeError(f"RUN_STATE_REPLACEMENT_SOURCE_MISSING:{path}")
    tmp = path.with_name(path.name + ".replace.tmp")
    if tmp.exists():
        raise RuntimeError(f"RUN_STATE_REPLACEMENT_TEMP_EXISTS:{tmp}")
    with tmp.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    expected = sha_bytes(data)
    if sha_file(tmp) != expected:
        raise RuntimeError(f"RUN_STATE_REPLACEMENT_TEMP_HASH_MISMATCH:{path}")
    os.replace(tmp, path)
    if sha_file(path) != expected:
        raise RuntimeError(f"RUN_STATE_REPLACEMENT_FINAL_HASH_MISMATCH:{path}")
    return expected

def write_sidecar(path: Path, digest: str) -> str:
    side = Path(str(path) + ".sha256")
    write_text_atomic(side, f"{digest}  {path.name}\n")
    return sha_file(side)


def verify_sidecar(path: Path, expected_digest: str | None = None) -> str:
    actual = sha_file(path)
    if expected_digest is not None and actual != expected_digest:
        raise RuntimeError(f"FILE_HASH_MISMATCH:{path}")
    side = Path(str(path) + ".sha256")
    if not side.is_file():
        raise RuntimeError(f"SIDECAR_MISSING:{side}")
    line = side.read_text(encoding="ascii").strip()
    if line != actual + "  " + path.name:
        raise RuntimeError(f"SIDECAR_CONTENT_MISMATCH:{side}")
    return actual


def require_absent(path: Path, label: str) -> None:
    if path.exists():
        raise RuntimeError(f"ONE_SHOT_OUTPUT_ALREADY_EXISTS_NO_RETRY:{label}:{path}")


def safe_rel(root: Path, rel: str | Path) -> Path:
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts:
        raise RuntimeError(f"UNSAFE_RELATIVE_PATH:{rel}")
    out = (root / p).resolve()
    if root.resolve() not in out.parents and out != root.resolve():
        raise RuntimeError(f"PATH_ESCAPES_PROJECT_ROOT:{rel}")
    return out


def validate_manifest_identity(manifest: dict[str, Any]) -> None:
    if manifest.get("manifest_id") != MANIFEST_ID or manifest.get("scope", {}).get("scope_id") != "SMOKE18_G4_VISUAL_ONLY":
        raise RuntimeError("G4_MANIFEST_ID_OR_SCOPE_INVALID")


def load_manifest_and_activation(root: Path) -> tuple[dict[str, Any], dict[str, Any], str]:
    manifest_path = safe_rel(root, MANIFEST_REL)
    activation_path = safe_rel(root, ACTIVATION_REL)
    manifest_sha = verify_sidecar(manifest_path)
    activation_sha = verify_sidecar(activation_path)
    manifest = read_json(manifest_path)
    activation = read_json(activation_path)
    if activation.get("schema") != "C11E-SMOKE18-G4-FINAL-MANIFEST-BINDING-V1":
        raise RuntimeError("P14_FINAL_BINDING_SCHEMA_INVALID")
    if activation.get("status") != "APPROVED_ONE_SHOT_MANIFEST_BOUND":
        raise RuntimeError("P14_FINAL_BINDING_NOT_ACTIVE")
    if activation.get("approval_id") != P14_APPROVAL_ID or activation.get("final_g4_manifest_sha256") != manifest_sha:
        raise RuntimeError("P14_FINAL_MANIFEST_HASH_BINDING_MISMATCH")
    if activation.get("one_shot") is not True or activation.get("scope_id") != "SMOKE18_G4_VISUAL_ONLY":
        raise RuntimeError("P14_SCOPE_OR_ONE_SHOT_INVALID")
    if manifest.get("schema") != "C11E-SMOKE18-G4-EXECUTION-MANIFEST-V1" or manifest.get("status") != "FINAL_EXECUTION_READY_OPERATOR_APPROVED":
        raise RuntimeError("G4_FINAL_MANIFEST_SCHEMA_OR_STATUS_INVALID")
    validate_manifest_identity(manifest)
    if manifest.get("p14_approval_id") != P14_APPROVAL_ID or activation.get("p14_source_receipt_sha256") != manifest.get("pins", {}).get("p14_receipt_sha256"):
        raise RuntimeError("G4_MANIFEST_P14_SOURCE_RECEIPT_BINDING_MISMATCH")
    runner_path = Path(__file__).resolve()
    runner_rel = str(runner_path.relative_to(root.resolve())).replace("\\", "/")
    if runner_rel != manifest.get("runner", {}).get("path"):
        raise RuntimeError("G4_RUNNER_SOURCE_PATH_MISMATCH")
    runner_sha = sha_file(runner_path)
    if runner_sha != manifest.get("runner", {}).get("sha256"):
        raise RuntimeError("G4_RUNNER_SOURCE_SHA256_MISMATCH")
    return manifest, activation, manifest_sha


class _QImageSetSizeGuard(ast.NodeTransformer):
    """Guard five legacy sip.voidptr.setsize calls; PySide6 6.11 constBits may be memoryview."""
    def __init__(self) -> None:
        self.guarded_calls = 0

    def visit_Call(self, node: ast.Call):
        node = self.generic_visit(node)
        if isinstance(node.func, ast.Attribute) and node.func.attr == "setsize":
            self.guarded_calls += 1
            pointer_expr = copy.deepcopy(node.func.value)
            guard = ast.Call(func=ast.Name(id="hasattr", ctx=ast.Load()), args=[pointer_expr, ast.Constant(value="setsize")], keywords=[])
            return ast.copy_location(ast.BoolOp(op=ast.And(), values=[guard, node]), node)
        return node


class _DrillRegionCompareAdapter(ast.NodeTransformer):
    """Redirect exactly PRE_ROLL's four and GAME's two cropped-QImage comparisons."""
    EXPECTED_NAMES = {"body_before", "body_after", "footer_before", "footer_after"}
    EXPECTED_TOTAL = {"body_before": 2, "body_after": 2, "footer_before": 1, "footer_after": 1}
    EXPECTED_GROUPS = (
        {"body_before": 1, "body_after": 1, "footer_before": 1, "footer_after": 1},
        {"body_before": 1, "body_after": 1},
    )

    def __init__(self) -> None:
        self.region_names: list[str] = []
        self.region_groups: list[dict[str, int]] = []
        self.target_functions = 0
        self.candidate_calls = 0

    @staticmethod
    def _candidate_calls(root: ast.AST) -> list[ast.Call]:
        found: list[ast.Call] = []
        for item in ast.walk(root):
            if not (isinstance(item, ast.Call) and isinstance(item.func, ast.Name)
                    and item.func.id == "_qimage_rgb_bytes"):
                continue
            if not item.args or not isinstance(item.args[0], ast.Name):
                continue
            if item.args[0].id in _DrillRegionCompareAdapter.EXPECTED_NAMES:
                found.append(item)
        return found

    @staticmethod
    def _counts(names: list[str]) -> dict[str, int]:
        return {name: names.count(name) for name in sorted(set(names))}

    def visit_FunctionDef(self, node: ast.FunctionDef):
        if node.name != "compose_drill_frame":
            return self.generic_visit(node)
        self.target_functions += 1
        all_candidates = self._candidate_calls(node)
        self.candidate_calls += len(all_candidates)
        for call in all_candidates:
            name = call.args[0].id
            if len(call.args) != 2 or not isinstance(call.args[1], ast.Name) or call.args[1].id != "QImage":
                raise RuntimeError("CHVIS204_REGION_COMPARE_QIMAGE_ARGUMENT_MISMATCH:" + name)

        patched_ids: set[int] = set()
        for item in ast.walk(node):
            if not isinstance(item, ast.If):
                continue
            group_calls = self._candidate_calls(item.test)
            if not group_calls:
                continue
            names = [call.args[0].id for call in group_calls]
            self.region_groups.append(self._counts(names))
            for call in group_calls:
                call.func = ast.copy_location(ast.Name(id="_qimage_rgb_region_bytes", ctx=ast.Load()), call.func)
                patched_ids.add(id(call))
                self.region_names.append(call.args[0].id)

        expected_groups = sorted((tuple(sorted(x.items())) for x in self.EXPECTED_GROUPS))
        actual_groups = sorted((tuple(sorted(x.items())) for x in self.region_groups))
        if (len(all_candidates) != 6 or len(patched_ids) != 6
                or self._counts([c.args[0].id for c in all_candidates]) != self.EXPECTED_TOTAL
                or actual_groups != expected_groups):
            raise RuntimeError(
                "CHVIS204_DRILL_REGION_COMPARE_AST_MISMATCH:"
                f"functions={self.target_functions}:candidates={len(all_candidates)}:"
                f"patched={len(patched_ids)}:names={[c.args[0].id for c in all_candidates]}:"
                f"groups={self.region_groups}"
            )
        return self.generic_visit(node)


def _qimage_rgb_region_bytes(image: Any, QImage: Any, compositor: Any) -> tuple[int, int, bytes]:
    """Read an arbitrary crop as packed RGB888, stripping per-scanline padding."""
    error_type = getattr(compositor, "Smoke18QImageCompositorError", RuntimeError)
    if image is None or image.isNull():
        raise error_type("CHVIS204_DRILL_REGION_IMAGE_NULL")
    normalized = image if image.format() == QImage.Format.Format_RGB888 else image.convertToFormat(QImage.Format.Format_RGB888)
    if normalized.isNull():
        raise error_type("CHVIS204_DRILL_REGION_RGB888_CONVERSION_FAILED")
    width, height = int(normalized.width()), int(normalized.height())
    stride, total = int(normalized.bytesPerLine()), int(normalized.sizeInBytes())
    row_bytes = width * 3
    if width <= 0 or height <= 0 or stride < row_bytes or total != stride * height:
        raise error_type("CHVIS204_DRILL_REGION_LAYOUT_INVALID")
    ptr = normalized.constBits()
    if hasattr(ptr, "setsize"):
        ptr.setsize(total)
    raw = bytes(ptr)
    if len(raw) < total:
        raise error_type("CHVIS204_DRILL_REGION_BUFFER_TRUNCATED")
    raw = raw[:total]
    packed = b"".join(raw[y * stride:y * stride + row_bytes] for y in range(height))
    if len(packed) != width * height * 3:
        raise error_type("CHVIS204_DRILL_REGION_PACKED_LENGTH_INVALID")
    return width, height, packed


def validate_drill_source_frame_contract(image: Any, QImage: Any) -> None:
    """Keep the external FFmpeg source frame pinned to exact full-frame RGB888."""
    if image is None or image.isNull():
        raise RuntimeError("CHVIS204_DRILL_SOURCE_FRAME_NULL")
    expected_format = QImage.Format.Format_RGB888
    actual = (int(image.width()), int(image.height()), int(image.bytesPerLine()), int(image.sizeInBytes()))
    expected = (720, 1280, 2160, 2764800)
    if image.format() != expected_format or actual != expected:
        raise RuntimeError(f"CHVIS204_DRILL_SOURCE_FRAME_CONTRACT_MISMATCH:{actual}:EXPECTED:{expected}:FORMAT_RGB888={image.format() == expected_format}")


def patch_compositor_qimage_memoryview_compat(compositor: Any, expected_source_sha256: str | None = None) -> int:
    """Compile D-only V3 in memory: 5 setsize guards + exact 4 crop comparisons; source bytes remain unchanged."""
    source_path = Path(str(compositor.__file__)).resolve()
    before_sha = sha_file(source_path)
    if expected_source_sha256 is not None and before_sha != expected_source_sha256:
        raise RuntimeError(f"CHVIS204_DONLY_V3_SOURCE_SHA256_MISMATCH:{before_sha}:EXPECTED:{expected_source_sha256}")
    source = source_path.read_text(encoding="utf-8-sig")
    tree = ast.parse(source, filename=str(source_path))
    size_guard = _QImageSetSizeGuard()
    patched_tree = size_guard.visit(tree)
    region_adapter = _DrillRegionCompareAdapter()
    patched_tree = region_adapter.visit(patched_tree)
    ast.fix_missing_locations(patched_tree)
    if size_guard.guarded_calls != 5:
        raise RuntimeError(f"CHVIS204_QIMAGE_SETSIZE_CALL_COUNT_UNEXPECTED:{size_guard.guarded_calls}:EXPECTED_5")
    if region_adapter.target_functions != 1 or len(region_adapter.region_names) != 6 or len(region_adapter.region_groups) != 2:
        raise RuntimeError(f"CHVIS204_DRILL_REGION_COMPARE_AST_MISMATCH:functions={region_adapter.target_functions}:names={region_adapter.region_names}")
    code = compile(patched_tree, str(source_path), "exec", dont_inherit=True)
    exec(code, compositor.__dict__)
    compositor._qimage_rgb_region_bytes = lambda image, qimage_type: _qimage_rgb_region_bytes(image, qimage_type, compositor)
    after_sha = sha_file(source_path)
    if after_sha != before_sha:
        raise RuntimeError("CHVIS204_COMPOSITOR_SOURCE_WAS_MUTATED")
    compositor.__chvis204_qimage_compat__ = {
        "guarded_setsize_calls": size_guard.guarded_calls,
        "region_compare_calls": len(region_adapter.region_names),
        "region_compare_names": sorted(region_adapter.region_names),
        "region_compare_groups": region_adapter.region_groups,
        "source_sha256": before_sha,
        "source_file_mutated": False,
        "full_frame_helper_unchanged": True,
    }
    print(f"CHVIS204_QIMAGE_MEMORYVIEW_COMPAT=PASS; GUARDED_SETSIZE_CALLS={size_guard.guarded_calls}; SOURCE_PRESERVED=TRUE", flush=True)
    print("CHVIS204_QIMAGE_REGION_COMPARE_COMPAT=PASS; PATCHED_CALLS=6; PRE_ROLL=4; GAME=2; SOURCE_PRESERVED=TRUE", flush=True)
    return size_guard.guarded_calls


def import_compositor(root: Path):
    sys.path.insert(0, str(root / "tools" / "c11d" / "d9"))
    import c11e_smoke18_donly_qimage_pixel_compositor_v3 as compositor
    source_path = safe_rel(root, DONLY_COMPOSITOR_SOURCE_REL)
    if sha_file(source_path) != DONLY_COMPOSITOR_SOURCE_SHA256:
        raise RuntimeError("CHVIS204_DONLY_V3_SOURCE_PIN_MISMATCH")
    patch_compositor_qimage_memoryview_compat(compositor, expected_source_sha256=DONLY_COMPOSITOR_SOURCE_SHA256)
    return compositor

def validate_json_sample_frame_contract(inv: dict[str, Any], ordinal: int) -> list[int]:
    """Validate frame numbers as JSON numbers; Godot parses all JSON numbers as float."""
    frames = inv.get("sample_frames")
    assertions = inv.get("sample_assertions")
    if not isinstance(frames, list) or not frames or not isinstance(assertions, list) or len(assertions) != len(frames):
        raise RuntimeError(f"CHVIS197_SAMPLE_SET_INVALID:{ordinal}")
    normalized: list[int] = []
    seen: set[int] = set()
    for index, value in enumerate(frames):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise RuntimeError(f"CHVIS197_SAMPLE_FRAME_NOT_NUMERIC:{ordinal}:{index}")
        number = float(value)
        if not math.isfinite(number) or number < 0 or number > 2147483647 or not number.is_integer():
            raise RuntimeError(f"CHVIS197_SAMPLE_FRAME_NOT_NONNEGATIVE_INTEGER:{ordinal}:{index}")
        frame = int(number)
        if frame in seen:
            raise RuntimeError(f"CHVIS197_SAMPLE_FRAME_DUPLICATE:{ordinal}:{index}")
        seen.add(frame)
        assertion = assertions[index]
        if not isinstance(assertion, dict):
            raise RuntimeError(f"CHVIS197_SAMPLE_ASSERTION_NOT_OBJECT:{ordinal}:{index}")
        assertion_value = assertion.get("source_frame", -1)
        if isinstance(assertion_value, bool) or not isinstance(assertion_value, (int, float)):
            raise RuntimeError(f"CHVIS197_SAMPLE_ASSERTION_FRAME_NOT_NUMERIC:{ordinal}:{index}")
        assertion_number = float(assertion_value)
        if (not math.isfinite(assertion_number) or assertion_number < 0 or assertion_number > 2147483647
                or not assertion_number.is_integer() or int(assertion_number) != frame):
            raise RuntimeError(f"CHVIS197_SAMPLE_ASSERTION_FRAME_LINK_INVALID:{ordinal}:{index}")
        normalized.append(frame)
    if len(normalized) != inv.get("sample_count"):
        raise RuntimeError(f"CHVIS197_SAMPLE_COUNT_INVALID:{ordinal}")
    return normalized


def verify_controller_json_sample_guard(root: Path, manifest: dict[str, Any]) -> None:
    """Require JSON frame numeric handling and canonical project-relative envelope path comparison."""
    controller_rel = manifest.get("challenge", {}).get("controller_path", "")
    source = safe_rel(root, controller_rel).read_text(encoding="utf-8-sig")
    required = (
        "frame_type != TYPE_INT and frame_type != TYPE_FLOAT",
        "frame_number != floor(frame_number)",
        "assertion_frame_number != floor(assertion_frame_number)",
        "var frame_index := int(frame_number)",
        'ProjectSettings.globalize_path("res://" + descriptor_envelope_path).simplify_path()',
    )
    if any(token not in source for token in required):
        raise RuntimeError("CHVIS197_CONTROLLER_RUNTIME_CONTRACT_GUARD_MISSING")


def verify_challenge_package(root: Path, manifest: dict[str, Any]) -> tuple[dict[str, Any], dict[int, dict[str, Any]]]:
    chvis = safe_rel(root, P13_SOURCE_REL)
    verify_controller_json_sample_guard(root, manifest)
    plan_path = chvis / "PLAN_V1.json"
    plan_sha = verify_sidecar(plan_path, manifest["challenge"]["plan_sha256"])
    plan = read_json(plan_path)
    if plan.get("run_id") != manifest["challenge"]["run_id"] or plan.get("plan_binding_sha256") != manifest["challenge"]["plan_binding_sha256"]:
        raise RuntimeError("CHVIS197_PLAN_IDENTITY_MISMATCH")
    if plan.get("schema") != "C11E-CHVIS190-PREPARE-ONLY-PLAN-V1" or plan.get("status") != "PASS_D_OWNED_PIXEL_CAPTURE_ROUTE_PREPARE_ONLY_RUNTIME_HELD":
        raise RuntimeError("CHVIS197_PLAN_SCHEMA_OR_STATUS_INVALID")
    register_path = chvis / "P13_APPROVAL_REGISTER_V1.json"
    register_sha = verify_sidecar(register_path, manifest["challenge"]["p13_register_sha256"])
    register = read_json(register_path)
    records = register.get("records", [])
    if len(records) != 18 or register.get("record_count") != 18 or register.get("runtime_run_id") != manifest["challenge"]["run_id"]:
        raise RuntimeError("P13_REGISTER_COUNT_OR_RUN_ID_INVALID")
    register_by_ordinal = {int(r.get("ordinal", 0)): r for r in records}
    if set(register_by_ordinal) != set(range(1, 19)):
        raise RuntimeError("P13_REGISTER_ORDINAL_SET_INVALID")
    approvals_by_ordinal: dict[int, dict[str, Any]] = {}
    for ordinal in range(1, 19):
        cand_path = chvis / f"P13_CANDIDATE_{ordinal:03d}.json"
        appr_path = chvis / f"P13_BINDING_APPROVAL_{ordinal:03d}.json"
        cand_pin = manifest["challenge"]["candidates"][ordinal - 1]
        appr_pin = manifest["challenge"]["approvals"][ordinal - 1]
        cand_sha = verify_sidecar(cand_path, cand_pin["sha256"])
        appr_sha = verify_sidecar(appr_path, appr_pin["sha256"])
        if sha_file(Path(str(cand_path) + ".sha256")) != cand_pin["sidecar_sha256"]:
            raise RuntimeError(f"P13_CANDIDATE_SIDECAR_HASH_MISMATCH:{ordinal}")
        if sha_file(Path(str(appr_path) + ".sha256")) != appr_pin["sidecar_sha256"]:
            raise RuntimeError(f"P13_APPROVAL_SIDECAR_HASH_MISMATCH:{ordinal}")
        cand = read_json(cand_path)
        appr = read_json(appr_path)
        if cand.get("schema") != "C11E-CHVIS197-P13-BINDING-CANDIDATE-V1":
            raise RuntimeError(f"CHVIS197_CANDIDATE_SCHEMA_INVALID:{ordinal}")
        if cand.get("invocation_ordinal") != ordinal or cand.get("run_id") != plan.get("run_id") or cand.get("runtime_authorized") is not False:
            raise RuntimeError(f"P13_CANDIDATE_BINDING_INVALID:{ordinal}")
        if cand.get("status") != "PENDING_OPERATOR_AUTHORIZATION" or cand.get("authorization_text_disposition", "").find("NOT_AN_AUTHORIZATION") < 0:
            raise RuntimeError(f"P13_CANDIDATE_NOT_PENDING_SOURCE:{ordinal}")
        if appr.get("status") != "APPROVED_FOR_EXACT_CHVIS197_P13_BINDING_RUNTIME_HELD" or appr.get("approval_id") != P13_APPROVAL_ID_PREFIX + f"{ordinal:03d}":
            raise RuntimeError(f"P13_INDIVIDUAL_APPROVAL_INVALID:{ordinal}")
        op = appr.get("operator_approval", {})
        if op.get("authority") != "EXPLICIT_OPERATOR_APPROVAL_IN_CONVERSATION" or op.get("statement") != P13_APPROVAL_STATEMENT:
            raise RuntimeError(f"P13_OPERATOR_APPROVAL_SOURCE_INVALID:{ordinal}")
        if appr.get("runtime_authorized") is not False:
            raise RuntimeError(f"P13_BINDING_APPROVAL_MUST_NOT_PREAUTHORIZE_CONTROLLER:{ordinal}")
        binding = appr.get("binding", {})
        if (binding.get("candidate_sha256") != cand_sha
                or binding.get("descriptor_sha256") != cand.get("invocation_sha256")
                or binding.get("exact_argv") != cand.get("exact_argv")
                or binding.get("plan_sha256") != cand.get("plan_sha256")
                or binding.get("plan_binding_sha256") != cand.get("plan_binding_sha256")
                or binding.get("runtime_run_id") != cand.get("run_id")
                or binding.get("ordinal") != ordinal):
            raise RuntimeError(f"P13_APPROVAL_BINDING_FIELDS_MISMATCH:{ordinal}")
        reg_row = register_by_ordinal[ordinal]
        if (reg_row.get("candidate_sha256") != cand_sha
                or reg_row.get("approval_sha256") != appr_sha
                or reg_row.get("descriptor_sha256") != cand.get("invocation_sha256")
                or reg_row.get("scenario_id") != binding.get("scenario_id")
                or reg_row.get("selector") != binding.get("selector")
                or reg_row.get("variant") != binding.get("variant")):
            raise RuntimeError(f"P13_REGISTER_MEMBER_BINDING_MISMATCH:{ordinal}")
        inv_path = chvis / f"INVOCATION_{ordinal:03d}.json"
        inv_pin = manifest["challenge"]["invocations"][ordinal - 1]
        inv_sha = verify_sidecar(inv_path, inv_pin["sha256"])
        if sha_file(Path(str(inv_path) + ".sha256")) != inv_pin["sidecar_sha256"]:
            raise RuntimeError(f"CHVIS197_INVOCATION_SIDECAR_HASH_MISMATCH:{ordinal}")
        inv = read_json(inv_path)
        validate_json_sample_frame_contract(inv, ordinal)
        expected_envelope_arg = "--c11e-editorial-envelope=res://" + str(inv.get("envelope_path", "")).lstrip("/")
        envelope_args = [arg for arg in cand.get("exact_argv", []) if arg.startswith("--c11e-editorial-envelope=")]
        if not inv.get("envelope_path") or envelope_args != [expected_envelope_arg]:
            raise RuntimeError(f"CHVIS197_D_ENVELOPE_ARG_DESCRIPTOR_MISMATCH:{ordinal}")
        if (inv.get("ordinal") != ordinal or inv.get("run_id") != plan.get("run_id")
                or inv.get("status") != "PREPARED_NOT_EXECUTED"
                or inv.get("selector") != binding.get("selector")
                or inv.get("variant") != binding.get("variant")
                or inv.get("row_id") != binding.get("scenario_id")):
            raise RuntimeError(f"CHVIS197_INVOCATION_INVALID:{ordinal}")
        # P13 binding schema calls this field descriptor_sha256 (not
        # invocation_sha256); the candidate carries invocation_sha256.
        if inv_sha != cand.get("invocation_sha256") or inv_sha != binding.get("descriptor_sha256"):
            raise RuntimeError(f"CHVIS197_INVOCATION_SHA_BINDING_INVALID:{ordinal}")
        if cand.get("plan_sha256") != plan_sha or cand.get("plan_binding_sha256") != plan.get("plan_binding_sha256"):
            raise RuntimeError(f"P13_PLAN_SHA_BINDING_INVALID:{ordinal}")
        process_candidate = cand.get("process_argv_candidate", [])
        expected_original_prefix = [str(GODOT_REL), "--path", cand.get("project_root"), "--scene", "res://tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS197.tscn", "--"]
        if cand.get("exact_argv") != process_candidate[6:] or process_candidate[:6] != expected_original_prefix:
            raise RuntimeError(f"P13_EXACT_ARGV_PROCESS_PREFIX_MISMATCH:{ordinal}")
        if len(cand.get("exact_argv", [])) != 6 or "--headless" in process_candidate:
            raise RuntimeError(f"P13_GODOT_ARGV_INVALID:{ordinal}")
        if cand.get("timeout_seconds") != 180 or cand.get("timeout_operator_approved") is not True:
            raise RuntimeError(f"P13_TIMEOUT_NOT_APPROVED:{ordinal}")
        if cand.get("process_count") != 18 or cand.get("max_concurrency") != 1 or cand.get("failure_policy") != "STOP_FIRST_FAILURE":
            raise RuntimeError(f"P13_SEQUENTIAL_SCOPE_INVALID:{ordinal}")
        if cand.get("godot_executable_path") != str(GODOT_REL) or cand.get("godot_executable_sha256") != GODOT_SHA or cand.get("godot_version") != GODOT_VERSION or cand.get("godot_version_fields") != GODOT_VERSION_FIELDS:
            raise RuntimeError(f"P13_GODOT_PIN_INVALID:{ordinal}")
        if cand.get("authorization_text") != manifest["challenge"]["authorization_texts"][ordinal - 1]:
            raise RuntimeError(f"P13_AUTH_TEXT_CANDIDATE_CHANGED:{ordinal}")
        expected_auth_path = chvis / f"AUTHORIZATION_REQUEST_{ordinal:03d}.json"
        source_auth_sha = verify_sidecar(expected_auth_path)
        source_auth = read_json(expected_auth_path)
        if (source_auth.get("schema") != "C11E-CHVIS190-RUNTIME-AUTHORIZATION-REQUEST-V1"
                or source_auth.get("status") != "APPROVED_ONE_SHOT_TEST_ONLY"
                or source_auth.get("runtime_authorized") is not True
                or source_auth.get("run_id") != cand.get("run_id")
                or source_auth.get("invocation_ordinal") != ordinal
                or source_auth.get("authorization_text") != cand.get("authorization_text")
                or source_auth.get("plan_sha256") != cand.get("plan_sha256")
                or source_auth.get("invocation_sha256") != cand.get("invocation_sha256")
                or source_auth.get("p13_approval_id") != appr.get("approval_id")
                or source_auth.get("p13_approval_sha256") != appr_sha
                or source_auth.get("p14_approval_id") != SOURCE_P14_APPROVAL_ID
                or source_auth.get("g4_manifest_sha256") != SOURCE_MANIFEST_SHA256):
            raise RuntimeError(f"CHVIS204_SOURCE_RUNTIME_AUTHORIZATION_INVALID:{ordinal}")
        output_path = safe_rel(root, cand["output_relative_path"])
        if not output_path.is_dir():
            raise RuntimeError(f"CHVIS204_SOURCE_CAPTURE_DIRECTORY_MISSING:{ordinal}")
        approvals_by_ordinal[ordinal] = {"candidate": cand, "candidate_sha256": cand_sha, "approval": appr, "approval_sha256": appr_sha, "invocation": inv, "invocation_sha256": inv_sha, "source_authorization_sha256": source_auth_sha}
    # Verify all 18 descriptor rows are bound exactly once by the plan.
    plan_rows = plan.get("invocation_descriptors", [])
    if len(plan_rows) != 18:
        raise RuntimeError("CHVIS197_PLAN_INVOCATION_COUNT_INVALID")
    for ordinal, data in approvals_by_ordinal.items():
        matches = [r for r in plan_rows if r.get("ordinal") == ordinal]
        if len(matches) != 1:
            raise RuntimeError(f"CHVIS197_PLAN_ROW_NOT_UNIQUE:{ordinal}")
        row = matches[0]
        inv = data["invocation"]
        if row.get("path") != f"INVOCATION_{ordinal:03d}.json" or row.get("selector") != inv.get("selector") or row.get("variant") != inv.get("variant") or row.get("status", "PREPARED_NOT_EXECUTED") != "PREPARED_NOT_EXECUTED" or row.get("runtime_run_id", plan.get("run_id")) != plan.get("run_id"):
            raise RuntimeError(f"CHVIS197_PLAN_ROW_BINDING_MISMATCH:{ordinal}")
    if len(approvals_by_ordinal) != 18:
        raise RuntimeError("CHVIS197_SAMPLE_FRAME_GUARD_CARDINALITY_INVALID")
    print("CHVIS197_JSON_SAMPLE_NUMERIC_CONTRACT=PASS; 18/18", flush=True)
    return plan, approvals_by_ordinal




def verify_runtime_output_root_contract(root: Path, manifest: dict[str, Any], approvals: dict[int, dict[str, Any]]) -> None:
    """Fail before Godot unless controller, final manifest and all 18 P13 routes agree."""
    expected_root = manifest.get("challenge", {}).get("output_root")
    if not isinstance(expected_root, str) or expected_root != str(CHALLENGE_RUNTIME_ROOT_REL).replace("\\", "/"):
        raise RuntimeError("CHVIS197_MANIFEST_OUTPUT_ROOT_INVALID")
    controller_rel = manifest["challenge"].get("controller_path")
    controller_path = safe_rel(root, controller_rel)
    source = controller_path.read_text(encoding="utf-8-sig")
    found = re.search(r'(?m)^const RuntimeOutputRootRel := "([^"]+)"\s*$', source)
    if not found or found.group(1) != expected_root:
        actual = found.group(1) if found else "<MISSING_OR_UNPARSEABLE>"
        raise RuntimeError(f"CHVIS197_CONTROLLER_OUTPUT_ROOT_MISMATCH:{actual}:{expected_root}")
    if len(approvals) != 18 or set(approvals) != set(range(1, 19)):
        raise RuntimeError("CHVIS197_OUTPUT_ROOT_BINDING_CARDINALITY_INVALID")
    for ordinal in range(1, 19):
        data = approvals[ordinal]
        cand, inv, appr = data["candidate"], data["invocation"], data["approval"]
        rel = cand.get("output_relative_path", "")
        expected_prefix = expected_root + "/"
        if (cand.get("output_root") != expected_root
                or not isinstance(rel, str) or not rel.startswith(expected_prefix)
                or rel != inv.get("output_relative_path")
                or not rel.startswith(expected_prefix + str(cand.get("run_id", "")) + "/")):
            raise RuntimeError(f"CHVIS197_P13_OUTPUT_ROOT_OR_DESCRIPTOR_MISMATCH:{ordinal}")
        output_args = [x for x in cand.get("exact_argv", []) if x.startswith("--c11e-pixel-seam-output=")]
        if output_args != ["--c11e-pixel-seam-output=res://" + rel]:
            raise RuntimeError(f"CHVIS197_P13_OUTPUT_ARGV_ROOT_MISMATCH:{ordinal}")
        if appr.get("binding", {}).get("exact_argv") != cand.get("exact_argv"):
            raise RuntimeError(f"CHVIS197_P13_APPROVAL_OUTPUT_ARGV_MISMATCH:{ordinal}")
        if cand.get("process_argv_candidate", [None] * 6)[6:] != cand.get("exact_argv"):
            raise RuntimeError(f"CHVIS197_P13_PROCESS_OUTPUT_ARGV_MISMATCH:{ordinal}")
    print("CHVIS197_OUTPUT_ROOT_CONTRACT=PASS; CONTROLLER=1/1; P13_DESCRIPTOR_CANDIDATE_APPROVAL_ARGV=18/18", flush=True)

def verify_live_toolchain(root: Path, manifest: dict[str, Any]) -> tuple[Path, Path]:
    godot = Path(str(GODOT_REL))
    ffmpeg = Path(str(FFMPEG_REL))
    if not godot.is_file() or godot.stat().st_size != GODOT_BYTES or sha_file(godot) != GODOT_SHA:
        raise RuntimeError("GODOT_EXECUTABLE_LIVE_PIN_MISMATCH")
    if not ffmpeg.is_file() or ffmpeg.stat().st_size != FFMPEG_BYTES or sha_file(ffmpeg) != FFMPEG_SHA:
        raise RuntimeError("FFMPEG_EXECUTABLE_LIVE_PIN_MISMATCH")
    if manifest.get("toolchain", {}).get("godot", {}).get("sha256") != GODOT_SHA or manifest.get("toolchain", {}).get("ffmpeg", {}).get("sha256") != FFMPEG_SHA:
        raise RuntimeError("G4_MANIFEST_TOOLCHAIN_PIN_MISMATCH")
    if sys.version_info[:3] != (3, 13, 14):
        raise RuntimeError(f"PYTHON_VERSION_MISMATCH:{sys.version}")
    try:
        import PySide6
        if str(PySide6.__version__) != "6.11.2":
            raise RuntimeError(f"PYSIDE6_VERSION_MISMATCH:{PySide6.__version__}")
    except ImportError as exc:
        raise RuntimeError("PYSIDE6_NOT_AVAILABLE") from exc
    return godot, ffmpeg


def make_g4_compositor_authorization(manifest_sha: str, manifest: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema": "C11E-SMOKE18-G4-ONE-SHOT-AUTHORIZATION-V1",
        "status": "APPROVED_ONE_SHOT_BY_OPERATOR",
        "scope": "SMOKE18_G4_VISUAL_ONLY",
        "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
        "matrix_internal_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
        "policy_v6_sha256": manifest["pins"]["policy_v6_sha256"],
        "output_contract_v2_sha256": manifest["pins"]["output_contract_v2_sha256"],
        "one_shot": True,
        "stop_first_failure": True,
        "automatic_retries": False,
        "g4_manifest_sha256": manifest_sha,
        "operator_approval_id": P14_APPROVAL_ID,
        "run_id": RUN_ID,
        # The QImage D-only compositor is scoped to the exact 12 Loop/Drill
        # rows; Challenge is authorized separately by its 18 individual P13
        # invocation bindings.
        "authorized_scenarios": [row["scenario_id"] for row in (manifest["loop"]["rows"] + manifest["drill"]["rows"])],
    }


def build_runtime_authorization(data: dict[str, Any], final_manifest_sha: str) -> dict[str, Any]:
    c = data["candidate"]
    return {
        "schema": "C11E-CHVIS190-RUNTIME-AUTHORIZATION-REQUEST-V1",
        "status": "APPROVED_ONE_SHOT_TEST_ONLY",
        "runtime_authorized": True,
        "run_id": c["run_id"],
        "invocation_ordinal": c["invocation_ordinal"],
        "audio": 0,
        "d3": 0,
        "media": 0,
        "dispatch": 0,
        "release_authority": "NONE",
        "max_concurrency": 1,
        "process_count": 18,
        "timeout_seconds": 180,
        "timeout_operator_approved": True,
        "plan_path": c["plan_path"],
        "invocation_descriptor_path": c["invocation_descriptor_path"],
        "plan_sha256": c["plan_sha256"],
        "invocation_sha256": c["invocation_sha256"],
        "plan_binding_sha256": c["plan_binding_sha256"],
        "godot_executable_path": c["godot_executable_path"],
        "godot_executable_sha256": c["godot_executable_sha256"],
        "godot_version": c["godot_version"],  # Informational legacy label; controller does not compare Engine.string.
        "godot_version_fields": c["godot_version_fields"],
        "godot_git_hash_prefix": c["godot_git_hash_prefix"],
        "project_root": c["project_root"],
        "exact_argv": c["exact_argv"],
        "authorization_text": c["authorization_text"],
        "output_relative_path": c["output_relative_path"],
        "output_root": c["output_root"],
        "policy_sha256": c["policy_sha256"],
        "p13_approval_id": data["approval"]["approval_id"],
        "p13_approval_sha256": data["approval_sha256"],
        "p14_approval_id": P14_APPROVAL_ID,
        "g4_manifest_sha256": final_manifest_sha,
    }


def qimage_const_buffer_bytes(image: Any) -> bytes:
    """Return the complete QImage const buffer across PySide6 pointer API variants.

    PySide6 6.11 returns memoryview from constBits(); older bindings may return
    a sip.voidptr exposing setsize(). Never assume setsize exists.
    """
    ptr = image.constBits()
    view = memoryview(ptr)
    if view.format != "B" or view.itemsize != 1:
        view = view.cast("B")
    raw = view.tobytes()
    expected = int(image.sizeInBytes())
    if expected < 0 or len(raw) < expected:
        raise RuntimeError(f"QIMAGE_CONST_BUFFER_TOO_SMALL:{len(raw)}:{expected}")
    return raw[:expected]


def image_rgba_hash(image: Any, QImage: Any) -> str:
    normalized = image.convertToFormat(QImage.Format.Format_RGBA8888)
    if normalized.isNull() or normalized.width() <= 0 or normalized.height() <= 0:
        raise RuntimeError("QIMAGE_RGBA_NORMALIZATION_FAILED")
    stride = int(normalized.bytesPerLine())
    row_bytes = normalized.width() * 4
    raw = qimage_const_buffer_bytes(normalized)
    expected = stride * normalized.height()
    if len(raw) < expected:
        raise RuntimeError(f"QIMAGE_RGBA_BUFFER_LENGTH_INVALID:{len(raw)}:{expected}")
    return sha_bytes(b"".join(raw[y * stride:y * stride + row_bytes] for y in range(normalized.height())))


def verify_challenge_result(root: Path, ordinal: int, data: dict[str, Any], auth_sha: str, stdout_path: Path) -> dict[str, Any]:
    c = data["candidate"]
    inv = data["invocation"]
    out_dir = safe_rel(root, c["output_relative_path"])
    result_path = out_dir / "INVOCATION_RESULT_V1.json"
    if not result_path.is_file():
        raise RuntimeError(f"CHALLENGE_RESULT_MISSING:{ordinal}")
    result = read_json(result_path)
    if result.get("schema") != "C11E-CHVIS190-INVOCATION-RESULT-V1" or result.get("status") != "PASS_TEST_ONLY_PIXEL_CAPTURE":
        raise RuntimeError(f"CHALLENGE_RESULT_STATUS_INVALID:{ordinal}")
    result_invocation = result.get("invocation", {})
    if (result_invocation.get("ordinal") != ordinal
            or result_invocation.get("selector") != inv.get("selector")
            or result_invocation.get("variant") != inv.get("variant")
            or result_invocation.get("run_id") != inv.get("run_id")
            or result_invocation.get("output_relative_path") != inv.get("output_relative_path")):
        raise RuntimeError(f"CHALLENGE_RESULT_IDENTITY_INVALID:{ordinal}")
    runtime = result.get("runtime", {})
    if runtime.get("authorization_sha256") != auth_sha or runtime.get("plan_sha256") != c.get("plan_sha256") or runtime.get("invocation_descriptor_sha256") != c.get("invocation_sha256"):
        raise RuntimeError(f"CHALLENGE_RESULT_AUTH_BINDING_INVALID:{ordinal}")
    if runtime.get("headless") is not False or runtime.get("audio_bypass") is not True or runtime.get("audio_created") is not False or runtime.get("d3_invoked") is not False or runtime.get("media_created") is not False or runtime.get("release_authority") != "NONE":
        raise RuntimeError(f"CHALLENGE_RESULT_GOVERNANCE_INVALID:{ordinal}")
    samples = result.get("sample_pairs", [])
    if len(samples) != inv.get("sample_count") or result.get("counts", {}).get("sample_frames") != inv.get("sample_count") or result.get("counts", {}).get("png_images") != inv.get("sample_count") * 2:
        raise RuntimeError(f"CHALLENGE_SAMPLE_CARDINALITY_INVALID:{ordinal}")
    if [x.get("source_frame") for x in samples] != inv.get("sample_frames"):
        raise RuntimeError(f"CHALLENGE_SAMPLE_FRAME_ORDER_INVALID:{ordinal}")
    if len(samples) != len(inv.get("sample_assertions", [])):
        raise RuntimeError(f"CHALLENGE_SAMPLE_ASSERTION_CARDINALITY_INVALID:{ordinal}")
    from PySide6.QtGui import QImage
    png_records = []
    for sample in samples:
        frame = int(sample["source_frame"])
        for kind, field in (("NATIVE_PRE_D", "native_png_sha256"), ("COMPOSED_POST_D", "composed_png_sha256")):
            name = f"{inv['selector']}_{inv['variant']}_F{frame:06d}_{kind}.png"
            path = out_dir / name
            if not path.is_file():
                raise RuntimeError(f"CHALLENGE_CAPTURE_PNG_MISSING:{ordinal}:{name}")
            file_sha = sha_file(path)
            if file_sha != sample.get(field):
                raise RuntimeError(f"CHALLENGE_CAPTURE_PNG_SHA_MISMATCH:{ordinal}:{name}")
            img = QImage(str(path))
            if img.isNull() or (img.width(), img.height()) != (540, 960):
                raise RuntimeError(f"CHALLENGE_CAPTURE_PNG_DIMENSION_INVALID:{ordinal}:{name}")
            png_records.append({"path": str(path.relative_to(root)).replace("\\", "/"), "sha256": file_sha, "bytes": path.stat().st_size, "width": 540, "height": 960, "source_frame": frame, "kind": kind})
        if sample.get("body_pre_sha256") != sample.get("body_post_sha256"):
            raise RuntimeError(f"CHALLENGE_NATIVE_BODY_PIXELS_CHANGED:{ordinal}:{frame}")
        if sample.get("viewport_width") != 540 or sample.get("viewport_height") != 960:
            raise RuntimeError(f"CHALLENGE_CAPTURE_VIEWPORT_INVALID:{ordinal}:{frame}")
        for hkey in ("native_pixel_sha256", "composed_pixel_sha256", "body_pre_sha256", "body_post_sha256"):
            value = sample.get(hkey)
            if not isinstance(value, str) or len(value) != 64:
                raise RuntimeError(f"CHALLENGE_PIXEL_HASH_MISSING:{ordinal}:{frame}:{hkey}")
    if len(png_records) != inv.get("sample_count") * 2:
        raise RuntimeError(f"CHALLENGE_PNG_CARDINALITY_INVALID:{ordinal}")
    out_files = {p.name for p in out_dir.iterdir() if p.is_file()}
    expected_files = {"INVOCATION_RESULT_V1.json"} | {r["path"].split("/")[-1] for r in png_records}
    if out_files != expected_files:
        raise RuntimeError(f"CHALLENGE_OUTPUT_MEMBER_SET_INVALID:{ordinal}")
    log_text = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    if "CHVIS190_INVOCATION_FINAL=PASS_TEST_ONLY_PIXEL_CAPTURE" not in log_text or "CHVIS190_AUDIO_EXPORT_HOOK=BYPASSED_D_OWNED; AUDIO=0; D3=0" not in log_text:
        raise RuntimeError(f"CHALLENGE_GODOT_LOG_TERMINAL_MARKERS_MISSING:{ordinal}")
    return {"ordinal": ordinal, "selector": inv["selector"], "variant": inv["variant"], "scenario_id": inv["row_id"], "output_directory": str(out_dir.relative_to(root)).replace("\\", "/"), "invocation_result_path": str(result_path.relative_to(root)).replace("\\", "/"), "invocation_result_sha256": sha_file(result_path), "authorization_sha256": auth_sha, "sample_pairs": len(samples), "png_images": len(png_records), "png_records": png_records, "godot_exit": 0, "status": "PASS_TEST_ONLY_PIXEL_CAPTURE"}


def run_challenge(root: Path, manifest: dict[str, Any], manifest_sha: str, plan: dict[str, Any], approvals: dict[int, dict[str, Any]], run_root: Path) -> list[dict[str, Any]]:
    logs = run_root / "PROCESS_LOGS" / "CHALLENGE"
    logs.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, Any]] = []
    for ordinal in range(1, 19):
        data = approvals[ordinal]
        c = data["candidate"]
        auth_path = safe_rel(root, P13_SOURCE_REL) / f"AUTHORIZATION_REQUEST_{ordinal:03d}.json"
        auth_sha = write_json_atomic(auth_path, build_runtime_authorization(data, manifest_sha))
        write_sidecar(auth_path, auth_sha)
        args = list(c["process_argv_candidate"])
        if args[0] != str(GODOT_REL) or args[6:] != c["exact_argv"]:
            raise RuntimeError(f"CHALLENGE_EXACT_ARGV_CHANGED:{ordinal}")
        # CHVIS197 scene is already present in the P13-approved outer argv.
        # No late rewrite is permitted: every process argument remains exact.
        if args[:6] != manifest["challenge"]["actual_process_argv_prefix"]:
            raise RuntimeError(f"CHALLENGE_PROCESS_ARGV_PREFIX_DIFFERS_FROM_FINAL_MANIFEST:{ordinal}")
        if args[6:] != c["exact_argv"]:
            raise RuntimeError(f"CHALLENGE_USER_ARGV_DIFFERS_FROM_P13_APPROVAL:{ordinal}")
        log_path = logs / f"{ordinal:03d}_{c['invocation_descriptor_path'].replace('.json','')}.log"
        started = time.monotonic()
        with log_path.open("wb") as out:
            try:
                completed = subprocess.run(args, cwd=str(root), stdout=out, stderr=subprocess.STDOUT, timeout=180, check=False, shell=False)
                code = completed.returncode
            except subprocess.TimeoutExpired:
                raise RuntimeError(f"GODOT_TIMEOUT_180_SECONDS_STOP_FIRST_FAILURE:{ordinal}")
        if code != 0:
            raise RuntimeError(f"GODOT_EXIT_NONZERO:{ordinal}:{code}")
        result = verify_challenge_result(root, ordinal, data, auth_sha, log_path)
        result["elapsed_seconds"] = round(time.monotonic() - started, 3)
        result["authorization_path"] = str(auth_path.relative_to(root)).replace("\\", "/")
        results.append(result)
        print(f"CHALLENGE_INVOCATION_PASS={ordinal}/18; {c['invocation_descriptor_path']}; PAIRS={result['sample_pairs']}; PNG={result['png_images']}", flush=True)
    return results


def png_dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        head = f.read(24)
    if len(head) != 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise RuntimeError(f"CHVIS204_SOURCE_PNG_HEADER_INVALID:{path}")
    return struct.unpack(">II", head[16:24])


def verify_chvis199_failed_resume(root: Path) -> dict[str, Any]:
    """Confirm CHVIS199 stopped at the known first active-compositor memoryview defect; never retries its consumed run."""
    prior_root = safe_rel(root, "artifacts/tests/c11e/e6_g4_smoke18_visual_v14")
    marker = read_json(prior_root / "G4_ONE_SHOT_STARTED.json")
    state = read_json(prior_root / "G4_RUN_STATE_V1.json")
    failure = read_json(prior_root / "G4_FAILURE_V1.json")
    expected = "'memoryview' object has no attribute 'setsize'"
    first = state.get("first_failure", {})
    trace = str(first.get("traceback", ""))
    required_stage = "CHALLENGE_18_INVOCATIONS_IMPORTED_FROM_CHVIS197"
    if marker.get("approval_id") != "P14-SMOKE18-G4-ONE-SHOT-20261217-CHVIS199" or marker.get("same_run_retry") != "PROHIBITED":
        raise RuntimeError("CHVIS204_CHVIS199_PREDECESSOR_MARKER_INVALID")
    if (state.get("status") != "FAILED_STOP_FIRST_FAILURE_NO_RETRY"
            or state.get("same_run_retry") != "PROHIBITED"
            or first.get("error") != expected or failure.get("error") != expected
            or required_stage not in state.get("completed_stages", [])
            or state.get("challenge_invocations_completed") != 18
            or state.get("challenge_invocations_relaunched") != 0
            or "c11e_smoke18_donly_qimage_pixel_compositor_v3.py" not in trace
            or "_alpha_is_opaque" not in trace
            or "compose_loop_frame" not in trace
            or "run_loop" not in trace):
        raise RuntimeError("CHVIS204_CHVIS199_PREDECESSOR_FAILURE_NOT_CONFIRMED")
    if "LOOP_6_ROWS_3990_FRAMES" in state.get("completed_stages", []):
        raise RuntimeError("CHVIS204_CHVIS199_LOOP_ALREADY_COMPLETED_UNEXPECTEDLY")
    return {"prior_run_id": "CH199_3A6B8DF1C9405E2A8D74B0C61F29A537", "status": state.get("status"), "failure": expected, "challenge_invocations_completed": 18, "challenge_invocations_relaunched": 0, "loop_started": True, "loop_completed": False}


def verify_completed_challenge_capture_source(root: Path, manifest: dict[str, Any], approvals: dict[int, dict[str, Any]]) -> dict[str, Any]:
    """Read-only validation that CHVIS197 completed all 18 Godot captures before its post-capture hash helper failed."""
    source_manifest_path = safe_rel(root, SOURCE_MANIFEST_REL)
    source_manifest_sha = verify_sidecar(source_manifest_path, SOURCE_MANIFEST_SHA256)
    source_manifest = read_json(source_manifest_path)
    if (source_manifest.get("manifest_id") != SOURCE_MANIFEST_ID
            or source_manifest.get("challenge", {}).get("run_id") != SOURCE_RUN_ID
            or source_manifest.get("p14_approval_id") != SOURCE_P14_APPROVAL_ID):
        raise RuntimeError("CHVIS204_SOURCE_MANIFEST_IDENTITY_INVALID")
    source_global = safe_rel(root, SOURCE_GLOBAL_ROOT_REL)
    marker = read_json(source_global / "G4_ONE_SHOT_STARTED.json")
    state = read_json(source_global / "G4_RUN_STATE_V1.json")
    failure = read_json(source_global / "G4_FAILURE_V1.json")
    if (marker.get("approval_id") != SOURCE_P14_APPROVAL_ID
            or marker.get("manifest_sha256") != source_manifest_sha
            or marker.get("same_run_retry") != "PROHIBITED"
            or marker.get("failure_policy") != "STOP_FIRST_FAILURE"):
        raise RuntimeError("CHVIS204_SOURCE_ONE_SHOT_MARKER_INVALID")
    expected_error = "'memoryview' object has no attribute 'setsize'"
    first = state.get("first_failure", {})
    trace = str(first.get("traceback", ""))
    if (state.get("status") != "FAILED_STOP_FIRST_FAILURE_NO_RETRY"
            or state.get("same_run_retry") != "PROHIBITED"
            or state.get("completed_stages") != []
            or first.get("error") != expected_error
            or failure.get("error") != expected_error
            or "write_challenge_row_receipts" not in trace
            or "image_rgba_hash" not in trace
            or "ptr.setsize" not in trace):
        raise RuntimeError("CHVIS204_SOURCE_FAILURE_NOT_THE_EXPECTED_POST_CAPTURE_HASH_FAILURE")
    source_logs = source_global / "PROCESS_LOGS" / "CHALLENGE"
    source_outputs = 0
    source_pairs = 0
    source_pngs = 0
    for ordinal in range(1, 19):
        data = approvals[ordinal]
        inv = data["invocation"]
        candidate = data["candidate"]
        log = source_logs / f"{ordinal:03d}_INVOCATION_{ordinal:03d}.log"
        if not log.is_file():
            raise RuntimeError(f"CHVIS204_SOURCE_PROCESS_LOG_MISSING:{ordinal}")
        log_text = log.read_text(encoding="utf-8-sig", errors="replace")
        for marker_text in ("CHVIS197_GODOT_VERSION_IDENTITY=PASS", "CHVIS190_RUNTIME_BINDING=PASS", "CHVIS197_D_ENVELOPE_PATH_BINDING=PASS", "CHVIS190_INVOCATION_FINAL=PASS_TEST_ONLY_PIXEL_CAPTURE", "CHVIS190_AUDIO_EXPORT_HOOK=BYPASSED_D_OWNED; AUDIO=0; D3=0"):
            if marker_text not in log_text:
                raise RuntimeError(f"CHVIS204_SOURCE_PROCESS_LOG_MARKER_MISSING:{ordinal}:{marker_text}")
        out_dir = safe_rel(root, candidate["output_relative_path"])
        result_path = out_dir / "INVOCATION_RESULT_V1.json"
        if not result_path.is_file():
            raise RuntimeError(f"CHVIS204_SOURCE_RESULT_MISSING:{ordinal}")
        result = read_json(result_path)
        result_inv = result.get("invocation", {})
        runtime = result.get("runtime", {})
        if (result.get("schema") != "C11E-CHVIS190-INVOCATION-RESULT-V1"
                or result.get("status") != "PASS_TEST_ONLY_PIXEL_CAPTURE"
                or result_inv.get("ordinal") != ordinal
                or result_inv.get("run_id") != SOURCE_RUN_ID
                or result_inv.get("selector") != inv.get("selector")
                or result_inv.get("variant") != inv.get("variant")
                or result_inv.get("output_relative_path") != candidate.get("output_relative_path")
                or runtime.get("authorization_sha256") != data.get("source_authorization_sha256")
                or runtime.get("plan_sha256") != candidate.get("plan_sha256")
                or runtime.get("invocation_descriptor_sha256") != candidate.get("invocation_sha256")
                or runtime.get("headless") is not False
                or runtime.get("audio_bypass") is not True
                or runtime.get("audio_created") is not False
                or runtime.get("d3_invoked") is not False
                or runtime.get("media_created") is not False
                or runtime.get("release_authority") != "NONE"):
            raise RuntimeError(f"CHVIS204_SOURCE_RESULT_BINDING_INVALID:{ordinal}")
        samples = result.get("sample_pairs", [])
        if len(samples) != inv.get("sample_count") or [int(x["source_frame"]) for x in samples] != [int(x) for x in inv.get("sample_frames", [])]:
            raise RuntimeError(f"CHVIS204_SOURCE_SAMPLE_FRAMES_INVALID:{ordinal}")
        expected_names = {"INVOCATION_RESULT_V1.json"}
        for sample in samples:
            frame = int(sample["source_frame"])
            for kind, field in (("NATIVE_PRE_D", "native_png_sha256"), ("COMPOSED_POST_D", "composed_png_sha256")):
                name = f"{inv['selector']}_{inv['variant']}_F{frame:06d}_{kind}.png"
                path = out_dir / name
                if not path.is_file() or sha_file(path) != sample.get(field) or png_dimensions(path) != (540, 960):
                    raise RuntimeError(f"CHVIS204_SOURCE_CAPTURE_PNG_INVALID:{ordinal}:{name}")
                expected_names.add(name)
                source_pngs += 1
            if sample.get("body_pre_sha256") != sample.get("body_post_sha256"):
                raise RuntimeError(f"CHVIS204_SOURCE_NATIVE_BODY_CHANGED:{ordinal}:{sample['source_frame']}")
        actual_names = {p.name for p in out_dir.iterdir() if p.is_file()}
        if actual_names != expected_names:
            raise RuntimeError(f"CHVIS204_SOURCE_OUTPUT_MEMBER_SET_INVALID:{ordinal}")
        source_outputs += 1
        source_pairs += len(samples)
    if (source_outputs, source_pairs, source_pngs) != (18, 117, 234):
        raise RuntimeError(f"CHVIS204_SOURCE_CAPTURE_TOTALS_INVALID:{source_outputs}:{source_pairs}:{source_pngs}")
    return {"source_run_id": SOURCE_RUN_ID, "source_manifest_sha256": source_manifest_sha,
            "source_global_root": str(SOURCE_GLOBAL_ROOT_REL).replace("\\", "/"),
            "source_challenge_root": str(CHALLENGE_RUNTIME_ROOT_REL).replace("\\", "/"),
            "invocations": source_outputs, "sample_pairs": source_pairs, "png_images": source_pngs,
            "source_one_shot_status": state.get("status"), "source_failure": expected_error}


def challenge_import_progress_label(data: dict[str, Any], ordinal: int) -> str:
    """Use the P13 candidate's descriptor path; the descriptor JSON has no `path` key."""
    candidate = data.get("candidate", {})
    label = candidate.get("invocation_descriptor_path")
    if not isinstance(label, str) or not label:
        raise RuntimeError(f"CHVIS204_IMPORT_DESCRIPTOR_LABEL_MISSING:{ordinal}")
    return label


def import_completed_challenge_results(root: Path, approvals: dict[int, dict[str, Any]], source_summary: dict[str, Any]) -> list[dict[str, Any]]:
    """Import verified CHVIS197 capture results; never launches Godot or rewrites source PNGs."""
    source_global = safe_rel(root, SOURCE_GLOBAL_ROOT_REL)
    source_logs = source_global / "PROCESS_LOGS" / "CHALLENGE"
    results = []
    for ordinal in range(1, 19):
        data = approvals[ordinal]
        log = source_logs / f"{ordinal:03d}_INVOCATION_{ordinal:03d}.log"
        item = verify_challenge_result(root, ordinal, data, data["source_authorization_sha256"], log)
        item["capture_source_run_id"] = SOURCE_RUN_ID
        item["capture_source_manifest_sha256"] = source_summary["source_manifest_sha256"]
        item["capture_imported"] = True
        results.append(item)
        descriptor_label = challenge_import_progress_label(data, ordinal)
        print(f"CHALLENGE_CAPTURE_REUSED={ordinal}/18; {descriptor_label}; PNG={item['png_images']}; GODOT_LAUNCHED=0", flush=True)
    if sum(x["png_images"] for x in results) != 234 or sum(x["sample_pairs"] for x in results) != 117:
        raise RuntimeError("CHVIS204_IMPORTED_CHALLENGE_TOTALS_INVALID")
    return results


def make_qt_app():
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication(["Smoke18-G4-OneShot"])
    return app


def save_review_png(image: Any, path: Path) -> dict[str, Any]:
    if path.exists():
        raise RuntimeError(f"REVIEW_SAMPLE_EXISTS_NO_OVERWRITE:{path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    if not image.save(str(path), "PNG"):
        raise RuntimeError(f"REVIEW_SAMPLE_SAVE_FAILED:{path}")
    from PySide6.QtGui import QImage
    check = QImage(str(path))
    if check.isNull() or (check.width(), check.height()) != (720, 1280):
        raise RuntimeError(f"REVIEW_SAMPLE_DIMENSION_INVALID:{path}")
    return {"path": str(path).replace("\\", "/"), "sha256": sha_file(path), "bytes": path.stat().st_size, "width": 720, "height": 1280}


def qimage_format_raw(image: Any, fmt: Any, width: int, height: int, bpp: int) -> bytes:
    normalized = image.convertToFormat(fmt)
    if normalized.isNull() or normalized.width() != width or normalized.height() != height:
        raise RuntimeError("QIMAGE_NORMALIZATION_DIMENSIONS_INVALID")
    stride = int(normalized.bytesPerLine())
    row_bytes = width * bpp
    raw = qimage_const_buffer_bytes(normalized)
    expected = stride * height
    if len(raw) < expected:
        raise RuntimeError(f"QIMAGE_FORMAT_BUFFER_LENGTH_INVALID:{len(raw)}:{expected}")
    return b"".join(raw[y * stride:y * stride + row_bytes] for y in range(height))


def row_receipt_write(root: Path, row_dir: Path, payload: dict[str, Any]) -> dict[str, Any]:
    row_dir.mkdir(parents=True, exist_ok=True)
    path = row_dir / "ROW_RECEIPT_V1.json"
    digest = write_json_atomic(path, payload)
    write_sidecar(path, digest)
    return {"path": str(path.relative_to(root)).replace("\\", "/"), "sha256": digest, "scenario_id": payload["scenario_id"], "status": payload["row_disposition"]}


def run_loop(root: Path, manifest: dict[str, Any], manifest_sha: str, compositor: Any, requests: dict[str, dict[str, Any]], g4_auth: dict[str, Any], run_root: Path) -> list[dict[str, Any]]:
    from PySide6.QtGui import QImage
    make_qt_app()
    records: list[dict[str, Any]] = []
    for row in manifest["loop"]["rows"]:
        sid = row["scenario_id"]
        req = requests[sid]
        result_dir = run_root / "LOOP" / sid
        review_dir = result_dir / "REVIEW_SAMPLES"
        if result_dir.exists():
            raise RuntimeError(f"LOOP_ROW_OUTPUT_EXISTS_NO_RETRY:{sid}")
        result_dir.mkdir(parents=True, exist_ok=False)
        source_manifest = safe_rel(root, row["source_manifest_path"])
        if sha_file(source_manifest) != row["source_manifest_sha256"]:
            raise RuntimeError(f"LOOP_SOURCE_MANIFEST_SHA_MISMATCH:{sid}")
        lines = source_manifest.read_text(encoding="utf-8").splitlines()
        if len(lines) != row["frame_count"]:
            raise RuntimeError(f"LOOP_SOURCE_FRAME_CARDINALITY_INVALID:{sid}")
        frame_entries = [json.loads(line) for line in lines]
        if [x.get("frame_index") for x in frame_entries] != list(range(row["frame_count"])):
            raise RuntimeError(f"LOOP_SOURCE_FRAME_ORDER_INVALID:{sid}")
        sample_indices = sorted({0, (row["frame_count"] - 1) // 2, row["frame_count"] - 1})
        frame_hashes_path = result_dir / "FRAME_HASHES_V1.jsonl"
        tmp_hashes = frame_hashes_path.with_name(frame_hashes_path.name + ".tmp")
        sample_records = []
        source_root = source_manifest.parent
        source_manifest_sha = row["source_manifest_sha256"]
        from PySide6.QtCore import Qt
        for index, entry in enumerate(frame_entries):
            if entry.get("source_width") != 720 or entry.get("source_height") != 1280 or entry.get("source_pixel_format") != "RGB24" or entry.get("source_rgb24_bytes") != 2764800:
                raise RuntimeError(f"LOOP_SOURCE_FRAME_METADATA_INVALID:{sid}:{index}")
            source_png = (source_root / entry["source_png_path"]).resolve()
            if source_root.resolve() not in source_png.parents:
                raise RuntimeError(f"LOOP_SOURCE_PNG_ESCAPES_ROW:{sid}:{index}")
            if not source_png.is_file():
                raise RuntimeError(f"LOOP_SOURCE_PNG_MISSING:{sid}:{index}")
            source_file_sha = sha_file(source_png)
            source_image = QImage(str(source_png))
            if source_image.isNull() or (source_image.width(), source_image.height()) != (720, 1280):
                raise RuntimeError(f"LOOP_SOURCE_PNG_DIMENSION_INVALID:{sid}:{index}")
            source_rgb = qimage_format_raw(source_image, QImage.Format.Format_RGB888, 720, 1280, 3)
            source_rgba = qimage_format_raw(source_image, QImage.Format.Format_RGBA8888, 720, 1280, 4)
            source_rgb_sha = sha_bytes(source_rgb)
            if source_rgb_sha != entry.get("source_rgb24_sha256"):
                raise RuntimeError(f"LOOP_SOURCE_RGB24_HASH_MISMATCH:{sid}:{index}")
            composed = compositor.compose_loop_frame(source_image, req, sid, root, g4_auth)
            out_image = composed["image"]
            rgba = qimage_format_raw(out_image, QImage.Format.Format_RGBA8888, 720, 1280, 4)
            composed_sha = sha_bytes(rgba)
            if composed_sha != composed.get("composed_rgba8888_sha256") or len(rgba) != 720 * 1280 * 4:
                raise RuntimeError(f"LOOP_COMPOSED_RGBA_HASH_INVALID:{sid}:{index}")
            sample_rel = None
            if index in sample_indices:
                sample_path = review_dir / f"FRAME_{index:06d}.png"
                sample = save_review_png(out_image, sample_path)
                sample_records.append({"frame_index": index, **sample})
                sample_rel = str(sample_path.relative_to(root)).replace("\\", "/")
            hash_record = {
                "schema": "C11E-SMOKE18-G4-FRAME-HASH-V1",
                "scenario_id": sid,
                "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
                "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
                "row_identity_sha256": row["row_identity_sha256"],
                "frame_index_zero_based": index,
                "presentation_timestamp_100ns_or_null": None,
                "phase_or_null": None,
                "source_reference": str(source_png.relative_to(root)).replace("\\", "/"),
                "source_file_sha256_or_manifest_entry_sha256": source_file_sha,
                "source_rgba8888_sha256": sha_bytes(source_rgba),
                "composed_rgba8888_sha256": composed_sha,
                "review_sample_png_path_or_null": sample_rel,
            }
            with tmp_hashes.open("ab") as f:
                f.write(canonical_json_bytes(hash_record))
        os.replace(tmp_hashes, frame_hashes_path)
        frame_hashes_sha = sha_file(frame_hashes_path)
        if len(frame_hashes_path.read_text(encoding="utf-8").splitlines()) != row["frame_count"]:
            raise RuntimeError(f"LOOP_FRAME_HASH_JSONL_CARDINALITY_INVALID:{sid}")
        row_payload = {
            "schema": "C11E-SMOKE18-G4-ROW-RECEIPT-V1",
            "scenario_id": sid,
            "family": "visual_loop",
            "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
            "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
            "row_identity_sha256": row["row_identity_sha256"],
            "d_only_request_sha256": req["request_sha256"],
            "source_identity": {"branch": "LSEQ_DIRECT_CAPTURE/source_frames", "source_manifest_path": row["source_manifest_path"], "source_manifest_sha256": source_manifest_sha, "frame_count": row["frame_count"], "fps": 30},
            "timebase": {"fps": 30, "total_frames": row["frame_count"], "frame_interval": "ZERO_BASED_CONTIGUOUS"},
            "expected_frame_count": row["frame_count"],
            "processed_frame_count": row["frame_count"],
            "frame_hashes_path": str(frame_hashes_path.relative_to(root)).replace("\\", "/"),
            "frame_hashes_sha256": frame_hashes_sha,
            "review_samples": sample_records,
            "sample_count": len(sample_records),
            "compositor_source_pins": manifest["pins"],
            "preservation_checks": {"source_pngs_unchanged": True, "historical_mp4_excluded": True, "composited_frames_excluded": True, "crop": False, "stretch": False, "temporal_resampling": False, "resampler": "QImage_SmoothTransformation", "colorimetry": "UNDECLARED_NO_TRANSFORM", "music_processing": False},
            "error_count": 0,
            "visual_review_clearance": "PENDING_OPERATOR_VISUAL_REVIEW",
            "row_disposition": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW",
        }
        records.append(row_receipt_write(root, result_dir, row_payload))
        print(f"LOOP_ROW_PASS={sid}; FRAMES={row['frame_count']}; SAMPLES={len(sample_records)}", flush=True)
    return records


def read_exact(stream, size: int) -> bytes:
    chunks = []
    remaining = size
    while remaining:
        chunk = stream.read(remaining)
        if not chunk:
            raise RuntimeError(f"FFMPEG_RAWVIDEO_TRUNCATED:{size - remaining}/{size}")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def phase_sample_indices(phases: dict[str, int]) -> dict[int, str]:
    out: dict[int, str] = {}
    cursor = 0
    for phase in ("PRE_ROLL", "GAME", "END_CTA"):
        length = phases[phase]
        for local in sorted({0, (length - 1) // 2, length - 1}):
            out[cursor + local] = phase
        cursor += length
    return out


def run_drill(root: Path, manifest: dict[str, Any], manifest_sha: str, compositor: Any, requests: dict[str, dict[str, Any]], g4_auth: dict[str, Any], run_root: Path, ffmpeg: Path) -> list[dict[str, Any]]:
    from PySide6.QtGui import QImage
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication(["Smoke18-G4-Drill-CHVIS204"])
    recs: list[dict[str, Any]] = []
    for row in manifest["drill"]["rows"]:
        sid = row["scenario_id"]
        req = requests[sid]
        row_dir = run_root / "DRILL" / sid
        if row_dir.exists():
            raise RuntimeError(f"DRILL_ROW_OUTPUT_EXISTS_NO_RETRY:{sid}")
        review_dir = row_dir / "REVIEW_SAMPLES"
        row_dir.mkdir(parents=True, exist_ok=False)
        source_mp4 = safe_rel(root, row["native_mp4_path"])
        if source_mp4.stat().st_size != row["native_mp4_bytes"] or sha_file(source_mp4) != row["native_mp4_sha256"]:
            raise RuntimeError(f"DRILL_NATIVE_MP4_PIN_MISMATCH:{sid}")
        e4c = safe_rel(root, row["e4c_receipt_path"])
        if sha_file(e4c) != row["e4c_receipt_sha256"]:
            raise RuntimeError(f"DRILL_E4C_RECEIPT_PIN_MISMATCH:{sid}")
        if req.get("request_sha256") != row["d_only_request_sha256"]:
            raise RuntimeError(f"DRILL_REQUEST_HASH_MANIFEST_MISMATCH:{sid}")
        phases = row["phase_frames"]
        sample_map = phase_sample_indices(phases)
        frame_hashes_path = row_dir / "FRAME_HASHES_V1.jsonl"
        tmp_hashes = frame_hashes_path.with_name(frame_hashes_path.name + ".tmp")
        err_path = run_root / "PROCESS_LOGS" / "DRILL" / f"{sid}_ffmpeg_stderr.log"
        err_path.parent.mkdir(parents=True, exist_ok=True)
        argv = [
            str(ffmpeg), "-hide_banner", "-loglevel", "error", "-nostdin", "-i", str(source_mp4),
            "-map", "0:v:0", "-an", "-sn", "-dn", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1",
        ]
        template = manifest["drill"]["exact_argv_template"]
        expected_argv = [str(ffmpeg) if token == str(FFMPEG_REL) else str(source_mp4) if token == "{native_mp4_path}" else token for token in template]
        if argv != expected_argv:
            raise RuntimeError(f"DRILL_FFMPEG_EXACT_ARGV_DIFFERS_FROM_MANIFEST:{sid}")
        started = time.monotonic()
        with err_path.open("wb") as err_file:
            process = subprocess.Popen(argv, cwd=str(root), stdout=subprocess.PIPE, stderr=err_file, stdin=subprocess.DEVNULL, shell=False, bufsize=0)
            if process.stdout is None:
                raise RuntimeError(f"FFMPEG_STDOUT_PIPE_MISSING:{sid}")
            try:
                for frame_index in range(row["frame_count"]):
                    raw = read_exact(process.stdout, 720 * 1280 * 3)
                    source_image = QImage(raw, 720, 1280, 720 * 3, QImage.Format.Format_RGB888).copy()
                    if source_image.isNull():
                        raise RuntimeError(f"DRILL_QIMAGE_FROM_RGB24_FAILED:{sid}:{frame_index}")
                    validate_drill_source_frame_contract(source_image, QImage)
                    composed = compositor.compose_drill_frame(source_image, req, sid, frame_index, root, g4_auth)
                    out_image = composed["image"]
                    source_rgb = qimage_format_raw(source_image, QImage.Format.Format_RGB888, 720, 1280, 3)
                    source_rgba = qimage_format_raw(source_image, QImage.Format.Format_RGBA8888, 720, 1280, 4)
                    composed_rgba = qimage_format_raw(out_image, QImage.Format.Format_RGBA8888, 720, 1280, 4)
                    if sha_bytes(composed_rgba) != composed.get("composed_rgba8888_sha256"):
                        raise RuntimeError(f"DRILL_COMPOSED_RGBA_HASH_INVALID:{sid}:{frame_index}")
                    phase = composed.get("phase")
                    if phase != compositor.phase_for_drill_frame(sid, frame_index)["phase"]:
                        raise RuntimeError(f"DRILL_PHASE_MAPPING_INVALID:{sid}:{frame_index}")
                    sample_rel = None
                    if frame_index in sample_map:
                        sample_path = review_dir / f"FRAME_{frame_index:06d}.png"
                        sample = save_review_png(out_image, sample_path)
                        sample_rel = str(sample_path.relative_to(root)).replace("\\", "/")
                    hash_record = {
                        "schema": "C11E-SMOKE18-G4-FRAME-HASH-V1",
                        "scenario_id": sid,
                        "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
                        "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
                        "row_identity_sha256": row["row_identity_sha256"],
                        "frame_index_zero_based": frame_index,
                        "presentation_timestamp_100ns_or_null": None,
                        "phase_or_null": phase,
                        "source_reference": row["native_mp4_path"],
                        "source_file_sha256_or_manifest_entry_sha256": row["native_mp4_sha256"],
                        "source_rgba8888_sha256": sha_bytes(source_rgba),
                        "composed_rgba8888_sha256": sha_bytes(composed_rgba),
                        "review_sample_png_path_or_null": sample_rel,
                    }
                    with tmp_hashes.open("ab") as f:
                        f.write(canonical_json_bytes(hash_record))
                extra = process.stdout.read(1)
                if extra:
                    raise RuntimeError(f"FFMPEG_RAWVIDEO_EXTRA_FRAME_BYTES:{sid}")
                process.stdout.close()
                return_code = process.wait(timeout=60)
                if return_code != 0:
                    raise RuntimeError(f"FFMPEG_EXIT_NONZERO:{sid}:{return_code}")
            except Exception:
                process.kill()
                process.wait()
                raise
        if sha_file(source_mp4) != row["native_mp4_sha256"]:
            raise RuntimeError(f"DRILL_NATIVE_MP4_CHANGED_DURING_DECODE:{sid}")
        os.replace(tmp_hashes, frame_hashes_path)
        line_count = len(frame_hashes_path.read_text(encoding="utf-8").splitlines())
        if line_count != row["frame_count"]:
            raise RuntimeError(f"DRILL_FRAME_HASH_CARDINALITY_INVALID:{sid}")
        pngs = sorted(review_dir.glob("*.png"))
        if len(pngs) != 9:
            raise RuntimeError(f"DRILL_REVIEW_SAMPLE_COUNT_INVALID:{sid}:{len(pngs)}")
        sample_records = [{"path": str(p.relative_to(root)).replace("\\", "/"), "sha256": sha_file(p), "bytes": p.stat().st_size, "width": 720, "height": 1280} for p in pngs]
        row_payload = {
            "schema": "C11E-SMOKE18-G4-ROW-RECEIPT-V1",
            "scenario_id": sid,
            "family": "visual_drill",
            "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
            "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
            "row_identity_sha256": row["row_identity_sha256"],
            "d_only_request_sha256": req["request_sha256"],
            "source_identity": {"native_mp4_path": row["native_mp4_path"], "native_mp4_sha256": row["native_mp4_sha256"], "native_mp4_bytes": row["native_mp4_bytes"], "e4c_receipt_sha256": row["e4c_receipt_sha256"], "decoder": "FFMPEG_VIDEO_ONLY_RGB24_STDOUT_PIPE"},
            "timebase": {"fps": 30, "total_frames": row["frame_count"], "phase_frames": phases, "frame_interval": "ZERO_BASED_CONTIGUOUS", "pts": None},
            "expected_frame_count": row["frame_count"],
            "processed_frame_count": line_count,
            "frame_hashes_path": str(frame_hashes_path.relative_to(root)).replace("\\", "/"),
            "frame_hashes_sha256": sha_file(frame_hashes_path),
            "review_samples": sample_records,
            "sample_count": len(sample_records),
            "compositor_source_pins": manifest["pins"],
            "preservation_checks": {"source_mp4_unchanged_pre_post": True, "audio_stream_mapped": False, "audio_decoded": False, "subtitle_data_mapped": False, "native_game_frame_preserved": True, "pre_roll_reserved_title_mask_only": True, "game_body_identical": True, "end_cta_full_frame_passthrough": True, "video_file_written": False, "mux": False},
            "error_count": 0,
            "visual_review_clearance": "PENDING_OPERATOR_VISUAL_REVIEW_OCCLUSION",
            "row_disposition": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW",
        }
        rec = row_receipt_write(root, row_dir, row_payload)
        rec["decoder_argv"] = argv
        rec["decoder_stderr_path"] = str(err_path.relative_to(root)).replace("\\", "/")
        rec["elapsed_seconds"] = round(time.monotonic() - started, 3)
        recs.append(rec)
        print(f"DRILL_ROW_PASS={sid}; FRAMES={line_count}; SAMPLES={len(sample_records)}", flush=True)
    return recs


def write_challenge_row_receipts(root: Path, run_root: Path, challenge_results: list[dict[str, Any]], manifest: dict[str, Any]) -> list[dict[str, Any]]:
    records = []
    selectors = manifest["challenge"]["selectors"]
    by_selector: dict[str, list[dict[str, Any]]] = {x: [] for x in selectors}
    for result in challenge_results:
        by_selector[result["selector"]].append(result)
    for row in manifest["challenge"]["rows"]:
        selector = row["selector"]
        variants = by_selector[selector]
        if len(variants) != 3 or {x["variant"] for x in variants} != {"A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"}:
            raise RuntimeError(f"CHALLENGE_VARIANT_CARDINALITY_INVALID:{selector}")
        music_seeds = row.get("music_seeds", {})
        if (set(music_seeds) != {"A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"}
                or music_seeds.get("A") != music_seeds.get("B_REPEAT")
                or music_seeds.get("C_CHANGED_MUSIC_SEED") == music_seeds.get("A")):
            raise RuntimeError(f"CHALLENGE_MUSIC_SEED_MATRIX_INVALID:{selector}")
        invocation_seed_by_ordinal = {int(x["ordinal"]): x.get("music_seed_metadata_only") for x in manifest["challenge"]["invocations"]}
        for item in variants:
            if invocation_seed_by_ordinal.get(int(item["ordinal"])) != music_seeds.get(item["variant"]):
                raise RuntimeError(f"CHALLENGE_MUSIC_SEED_INVOCATION_BINDING_INVALID:{selector}:{item['variant']}")
        # Seed sensitivity control: visual pixels must be identical across A/B/C for every same sample frame.
        from PySide6.QtGui import QImage
        per_variant = {}
        for item in variants:
            samples = {}
            for png in item["png_records"]:
                img = QImage(str(safe_rel(root, png["path"])))
                pixel_hash = image_rgba_hash(img, QImage)
                samples[(png["source_frame"], png["kind"])] = pixel_hash
            per_variant[item["variant"]] = samples
        common = set.intersection(*(set(x) for x in per_variant.values()))
        if len(common) == 0:
            raise RuntimeError(f"CHALLENGE_SEED_VISUAL_COMPARISON_EMPTY:{selector}")
        for frame_key in sorted(common):
            hashes = {v: per_variant[v][frame_key] for v in per_variant}
            if len(set(hashes.values())) != 1:
                raise RuntimeError(f"CHALLENGE_VISUAL_CHANGED_WITH_MUSIC_SEED:{selector}:{frame_key}")
        row_dir = run_root / "CHALLENGE" / row["scenario_id"]
        payload = {
            "schema": "C11E-SMOKE18-G4-ROW-RECEIPT-V1",
            "scenario_id": row["scenario_id"],
            "family": "challenge",
            "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
            "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
            "row_identity_sha256": row["row_identity_sha256"],
            "d_only_request_sha256": None,
            "source_identity": {"selector": selector, "canonical_definition_path": row["canonical_definition_path"], "canonical_definition_sha256": row["canonical_definition_sha256"], "gameplay_seed": row["gameplay_seed"]},
            "timebase": row["source_timebase"],
            "expected_frame_count": row["source_timebase"]["frames"],
            "processed_frame_count": row["source_timebase"]["frames"],
            "frame_hashes_path": None,
            "frame_hashes_sha256": None,
            "review_samples": [png for item in variants for png in item["png_records"]],
            "sample_count": sum(item["sample_pairs"] for item in variants),
            "challenge_invocations": [{k: v for k, v in item.items() if k != "png_records"} for item in variants],
            "preservation_checks": {"gameplay_seed_identical_A_B_C": True, "music_seed_A_B_identical_C_changed": True, "native_visual_pixel_identity_across_music_seed_variants": True, "audio_processed": False, "d3_invoked": False, "media_created": False},
            "error_count": 0,
            "visual_review_clearance": "PENDING_OPERATOR_VISUAL_REVIEW",
            "row_disposition": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW",
        }
        records.append(row_receipt_write(root, row_dir, payload))
    return records



def verify_chvis196_controller_scene_pins(root: Path, manifest: dict[str, Any]) -> tuple[str, str]:
    """Verify the versioned CHVIS197 files against their current manifest pins.

    The chvis193_* fields are historical predecessor pins and deliberately remain
    in the manifest; they must not be used to verify the CHVIS197 file paths.
    """
    controller_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS197.gd"
    scene_rel = "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS197.tscn"
    challenge = manifest.get("challenge", {})
    if challenge.get("controller_path") != controller_rel or challenge.get("scene_path") != scene_rel:
        raise RuntimeError("CHVIS197_VERSIONED_CONTROLLER_OR_SCENE_PATH_MISMATCH")
    controller = safe_rel(root, controller_rel)
    scene = safe_rel(root, scene_rel)
    expected_controller = challenge.get("controller_sha256")
    expected_scene = challenge.get("scene_sha256")
    if not isinstance(expected_controller, str) or not isinstance(expected_scene, str):
        raise RuntimeError("CHVIS197_CURRENT_CONTROLLER_OR_SCENE_PIN_MISSING")
    actual_controller = sha_file(controller)
    actual_scene = sha_file(scene)
    if actual_controller != expected_controller or actual_scene != expected_scene:
        raise RuntimeError("CHVIS197_CONTROLLER_OR_SCENE_PIN_MISMATCH")
    return actual_controller, actual_scene



def resolve_checkout_asset_path(root: Path, path_text: str) -> Path:
    raw = str(path_text)
    if not raw or raw.strip() != raw or "\x00" in raw:
        raise RuntimeError("CHVIS204_RECEIPT_ASSET_PATH_INVALID:" + raw)
    text = raw.replace("\\", "/")
    root_text = str(root.resolve()).replace("\\", "/").rstrip("/")
    is_windows_absolute = bool(re.match(r"^[A-Za-z]:/", text))
    is_posix_absolute = text.startswith("/")
    if is_windows_absolute or is_posix_absolute:
        prefix = root_text + "/"
        if not text.casefold().startswith(prefix.casefold()):
            raise RuntimeError("CHVIS204_RECEIPT_ASSET_ESCAPES_CHECKOUT:" + text)
        relative = text[len(prefix):]
    else:
        if re.match(r"^[A-Za-z]:", text) or text.startswith("//"):
            raise RuntimeError("CHVIS204_RECEIPT_ASSET_PATH_INVALID:" + text)
        relative = text
    return safe_rel(root, relative)


def verify_chvis200_completed_predecessor(root: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    """Deeply verify CHVIS200's 18 Challenge + six Loop rows; never rewrites or recomposes them."""
    prev = safe_rel(root, PREDECESSOR_GLOBAL_ROOT_REL)
    marker = read_json(prev / "G4_ONE_SHOT_STARTED.json")
    state = read_json(prev / "G4_RUN_STATE_V1.json")
    failure = read_json(prev / "G4_FAILURE_V1.json")
    first = state.get("first_failure", {})
    trace = str(first.get("traceback", ""))
    if (marker.get("approval_id") != PREDECESSOR_P14_ID
            or marker.get("manifest_sha256") != PREDECESSOR_MANIFEST_SHA256
            or marker.get("same_run_retry") != "PROHIBITED"):
        raise RuntimeError("CHVIS204_CHVIS200_PREDECESSOR_MARKER_INVALID")
    required_stages = ["CHALLENGE_18_INVOCATIONS_IMPORTED_FROM_CHVIS197", "LOOP_6_ROWS_3990_FRAMES"]
    if (state.get("status") != "FAILED_STOP_FIRST_FAILURE_NO_RETRY"
            or state.get("same_run_retry") != "PROHIBITED"
            or state.get("manifest_sha256") != PREDECESSOR_MANIFEST_SHA256
            or state.get("completed_stages") != required_stages
            or first.get("error") != PREDECESSOR_FAILURE
            or failure.get("error") != PREDECESSOR_FAILURE
            or state.get("challenge_invocations_completed") != 18
            or state.get("challenge_invocations_relaunched") != 0
            or "compose_drill_frame" not in trace
            or "_qimage_rgb_bytes(body_before, QImage)" not in trace
            or "run_drill" not in trace):
        raise RuntimeError("CHVIS204_CHVIS200_EXPECTED_DRILL_REGION_FAILURE_NOT_CONFIRMED")

    def verify_receipt_records(records: list[dict[str, Any]], family: str, expected_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if len(records) != len(expected_rows):
            raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_ROW_RECEIPT_COUNT_INVALID")
        expected_by_id = {x["scenario_id"]: x for x in expected_rows}
        observed = []
        for record in records:
            sid = record.get("scenario_id")
            if sid not in expected_by_id:
                raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_UNKNOWN_ROW:{sid}")
            path = safe_rel(root, record.get("path", ""))
            digest = verify_sidecar(path, record.get("sha256"))
            receipt = read_json(path)
            row = expected_by_id[sid]
            if receipt.get("scenario_id") != sid or receipt.get("family") != family or receipt.get("row_disposition") not in (
                "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW",
                "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW",
            ):
                raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_ROW_RECEIPT_INVALID:{sid}")
            if receipt.get("row_identity_sha256") != row.get("row_identity_sha256") or receipt.get("matrix_file_sha256") != manifest["pins"]["matrix_v5_sha256"]:
                raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_ROW_IDENTITY_MISMATCH:{sid}")
            if receipt.get("processed_frame_count") != row.get("source_timebase", {}).get("frames", row.get("frame_count")):
                raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_FRAME_COUNT_MISMATCH:{sid}")
            observed.append({"path": record["path"], "sha256": digest, "scenario_id": sid, "status": receipt["row_disposition"]})
        if set(x["scenario_id"] for x in observed) != set(expected_by_id):
            raise RuntimeError(f"CHVIS204_PREDECESSOR_{family.upper()}_ROW_SET_INVALID")
        return observed

    challenge_rows = verify_receipt_records(state.get("challenge_row_receipts", []), "challenge", manifest["challenge"]["rows"])
    loop_rows = verify_receipt_records(state.get("loop_row_receipts", []), "visual_loop", manifest["loop"]["rows"])

    def receipt_asset_path(path_text: str) -> Path:
        return resolve_checkout_asset_path(root, path_text)

    challenge_pngs = challenge_pairs = challenge_invocations = 0
    for item in challenge_rows:
        receipt = read_json(safe_rel(root, item["path"]))
        challenge_pngs += len(receipt.get("review_samples", []))
        challenge_pairs += int(receipt.get("sample_count", 0))
        challenge_invocations += len(receipt.get("challenge_invocations", []))
        if receipt.get("source_identity", {}).get("selector") is None:
            raise RuntimeError("CHVIS204_CHALLENGE_SOURCE_SELECTOR_MISSING")
        for sample in receipt.get("review_samples", []):
            sample_path = receipt_asset_path(sample.get("path", ""))
            if (not sample_path.is_file() or sample_path.stat().st_size != sample.get("bytes")
                    or sha_file(sample_path) != sample.get("sha256")
                    or png_dimensions(sample_path) != (sample.get("width"), sample.get("height"))):
                raise RuntimeError(f"CHVIS204_CHALLENGE_RECEIPT_SAMPLE_MISMATCH:{sample_path}")
    if (challenge_pngs, challenge_pairs, challenge_invocations) != (234, 117, 18):
        raise RuntimeError(f"CHVIS204_CHALLENGE_PREDECESSOR_TOTALS_INVALID:{challenge_pngs}:{challenge_pairs}:{challenge_invocations}")

    loop_frames = loop_pngs = 0
    expected_loop_by_id = {x["scenario_id"]: x for x in manifest["loop"]["rows"]}
    for item in loop_rows:
        receipt_path = safe_rel(root, item["path"])
        receipt = read_json(receipt_path)
        sid = item["scenario_id"]
        row = expected_loop_by_id[sid]
        if receipt.get("frame_hashes_path") != f"{PREDECESSOR_GLOBAL_ROOT_REL.as_posix()}/LOOP/{sid}/FRAME_HASHES_V1.jsonl":
            raise RuntimeError(f"CHVIS204_LOOP_FRAME_HASH_PATH_MISMATCH:{sid}")
        hashes_path = safe_rel(root, receipt["frame_hashes_path"])
        if not hashes_path.is_file() or sha_file(hashes_path) != receipt.get("frame_hashes_sha256"):
            raise RuntimeError(f"CHVIS204_LOOP_FRAME_HASH_FILE_INVALID:{sid}")
        lines = hashes_path.read_text(encoding="utf-8").splitlines()
        if len(lines) != row["frame_count"] or receipt.get("processed_frame_count") != row["frame_count"]:
            raise RuntimeError(f"CHVIS204_LOOP_FRAME_HASH_CARDINALITY_INVALID:{sid}")
        for index, line in enumerate(lines):
            record = json.loads(line)
            if (record.get("scenario_id") != sid or record.get("frame_index_zero_based") != index
                    or record.get("row_identity_sha256") != row["row_identity_sha256"]
                    or record.get("matrix_file_sha256") != manifest["pins"]["matrix_v5_sha256"]):
                raise RuntimeError(f"CHVIS204_LOOP_FRAME_HASH_IDENTITY_INVALID:{sid}:{index}")
        samples = receipt.get("review_samples", [])
        if len(samples) != 3:
            raise RuntimeError(f"CHVIS204_LOOP_REVIEW_SAMPLE_COUNT_INVALID:{sid}")
        for sample in samples:
            frame = sample.get("frame_index")
            if isinstance(frame, bool) or not isinstance(frame, int):
                raise RuntimeError(f"CHVIS204_LOOP_REVIEW_SAMPLE_INDEX_INVALID:{sid}")
            expected_path = safe_rel(root, f"{PREDECESSOR_GLOBAL_ROOT_REL.as_posix()}/LOOP/{sid}/REVIEW_SAMPLES/FRAME_{frame:06d}.png")
            record_path = str(sample.get("path", "")).replace("\\", "/")
            expected_path_text = str(expected_path).replace("\\", "/")
            if record_path.casefold() != expected_path_text.casefold():
                raise RuntimeError(f"CHVIS204_LOOP_REVIEW_SAMPLE_PATH_MISMATCH:{sid}:{frame}")
            if (not expected_path.is_file() or expected_path.stat().st_size != sample.get("bytes")
                    or sha_file(expected_path) != sample.get("sha256")
                    or png_dimensions(expected_path) != (720, 1280)
                    or sample.get("width") != 720 or sample.get("height") != 1280):
                raise RuntimeError(f"CHVIS204_LOOP_REVIEW_SAMPLE_INVALID:{sid}:{frame}")
            loop_pngs += 1
        loop_frames += len(lines)
    if (loop_frames, loop_pngs) != (3990, 18):
        raise RuntimeError(f"CHVIS204_LOOP_PREDECESSOR_TOTALS_INVALID:{loop_frames}:{loop_pngs}")
    return {
        "run_id": PREDECESSOR_RUN_ID,
        "manifest_sha256": PREDECESSOR_MANIFEST_SHA256,
        "status": state["status"],
        "expected_failure": PREDECESSOR_FAILURE,
        "challenge_row_receipts": challenge_rows,
        "loop_row_receipts": loop_rows,
        "challenge_invocations": challenge_invocations,
        "challenge_sample_pairs": challenge_pairs,
        "challenge_png_images": challenge_pngs,
        "loop_frames": loop_frames,
        "loop_review_pngs": loop_pngs,
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preflight-only", action="store_true", help="Read-only checks; no marker, QImage instance, FFmpeg or output")
    mode.add_argument("--execute", action="store_true", help="Consume the CHVIS204 one-shot; reuse CHVIS200 Challenge/Loop and execute Drill only")
    args = parser.parse_args()
    root = Path(args.project_root).resolve()
    if not root.is_dir() or root.name.lower() != "challengeenginev01_stateless":
        raise RuntimeError("ACTIVE_CHECKOUT_ROOT_INVALID")
    if Path.cwd().resolve() != root:
        raise RuntimeError("RUN_FROM_ACTIVE_CHECKOUT_ROOT")
    manifest, activation, manifest_sha = load_manifest_and_activation(root)
    p14_receipt_path = safe_rel(root, CHVIS_REL / P14_RECEIPT_REL)
    p14_receipt_sha = verify_sidecar(p14_receipt_path, manifest["pins"]["p14_receipt_sha256"])
    p14_receipt = read_json(p14_receipt_path)
    if p14_receipt.get("approval_id") != P14_APPROVAL_ID or p14_receipt.get("operator_approval", {}).get("one_shot_g4_approval_received") is not True:
        raise RuntimeError("P14_SOURCE_APPROVAL_RECEIPT_INVALID")
    if p14_receipt.get("operator_approval", {}).get("statement") != activation.get("operator_approval_statement") or not str(activation.get("operator_approval_statement", "")).strip():
        raise RuntimeError("P14_OPERATOR_APPROVAL_SOURCE_INVALID")
    if activation.get("p14_source_receipt_sha256") != p14_receipt_sha:
        raise RuntimeError("P14_SOURCE_RECEIPT_LINK_MISMATCH")
    if manifest.get("scope", {}).get("total_pixel_compositions") != 8370 or manifest.get("scope", {}).get("total_review_pngs") != 306 or manifest.get("scope", {}).get("row_receipts") != 18:
        raise RuntimeError("G4_FINAL_SCOPE_DERIVED_TOTALS_INVALID")
    prohibited = manifest.get("prohibited_operations", {})
    for key in ("audio_generation", "audio_decode", "audio_playback", "wav_mutation", "d3_audio", "ffprobe", "video_encode", "mux", "dispatch", "batch_id", "g5", "release"):
        if prohibited.get(key) is not True:
            raise RuntimeError(f"G4_PROHIBITED_OPERATION_NOT_LOCKED:{key}")
    p14_scope = p14_receipt.get("scope", {})
    manifest_scope = manifest.get("scope", {})
    required_scope_keys = (
        "scope_id", "top_level_rows", "families", "challenge_nested_invocations",
        "challenge_expected_processes", "challenge_expected_native_composed_sample_pairs",
        "challenge_expected_pngs", "loop_expected_frame_compositions",
        "loop_expected_review_pngs", "drill_expected_frame_compositions",
        "drill_expected_review_pngs", "execution_order", "max_concurrency",
        "failure_policy", "automatic_retries", "challenge_timeout_seconds_per_process",
        "challenge_timeout_operator_approved",
    )
    for key in required_scope_keys:
        if manifest_scope.get(key) != p14_scope.get(key):
            raise RuntimeError(f"P14_SCOPE_DIFFERS_FROM_FINAL_MANIFEST:{key}")
    if p14_receipt.get("operator_approval", {}).get("no_reapproval_required_for_identical_scope_after_final_manifest_binding") is not True:
        raise RuntimeError("P14_NO_REAPPROVAL_BOUNDARY_MISSING")
    run_root = safe_rel(root, GLOBAL_ROOT_REL)
    require_absent(run_root, "GLOBAL_G4_ROOT")
    if safe_rel(root, PREDECESSOR_GLOBAL_ROOT_REL).resolve() == run_root.resolve():
        raise RuntimeError("CHVIS204_OUTPUT_ROOT_COLLIDES_WITH_PREDECESSOR")
    for path in (root / "artifacts/tests/c11e/e6_smoke18_donly_input_v3", root / "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3"):
        if not path.is_dir():
            raise RuntimeError(f"REQUIRED_INSTALLED_SOURCE_DIRECTORY_MISSING:{path}")
    godot, ffmpeg = verify_live_toolchain(root, manifest)
    compositor = import_compositor(root)
    compat = getattr(compositor, "__chvis204_qimage_compat__", {})
    if (compat.get("guarded_setsize_calls") != 5 or compat.get("region_compare_calls") != 6
            or compat.get("source_file_mutated") is not False or compat.get("full_frame_helper_unchanged") is not True or compat.get("source_sha256") != DONLY_COMPOSITOR_SOURCE_SHA256):
        raise RuntimeError("CHVIS204_QIMAGE_COMPATIBILITY_NOT_ACTIVE")
    baseline = compositor.verify_baseline_sources(root)
    verify_chvis196_controller_scene_pins(root, manifest)
    requests = compositor.load_smoke18_binding_requests(root)
    if len(requests) != 12:
        raise RuntimeError("DONLY_REQUEST_COUNT_INVALID")
    for row in manifest["loop"]["rows"] + manifest["drill"]["rows"]:
        compositor.validate_binding_request(requests[row["scenario_id"]], row["scenario_id"])
        if requests[row["scenario_id"]]["request_sha256"] != row["d_only_request_sha256"]:
            raise RuntimeError(f"DONLY_REQUEST_HASH_DIFFERS_FROM_FINAL_MANIFEST:{row['scenario_id']}")
    plan, approvals = verify_challenge_package(root, manifest)
    verify_runtime_output_root_contract(root, manifest, approvals)
    predecessor = verify_chvis200_completed_predecessor(root, manifest)
    print("CHVIS204_CHVIS200_PREDECESSOR=PASS; CHALLENGE=6/6_ROWS; INVOCATIONS=18/18; PNG=234; LOOP=6/6_ROWS; FRAMES=3990; REVIEW_PNG=18; REUSE_READ_ONLY=TRUE", flush=True)
    source_capture_summary = verify_completed_challenge_capture_source(root, manifest, approvals)
    print("CHVIS204_CHALLENGE_CAPTURE_SOURCE=PASS; INVOCATIONS=18/18; PAIRS=117; PNG=234; GODOT_RELAUNCH=0", flush=True)
    for ordinal, data in approvals.items():
        inv = data["invocation"]
        env = safe_rel(root, inv["envelope_path"])
        cfg = safe_rel(root, inv["canonical_config_path"])
        if sha_file(env) != inv["envelope_sha256"] or sha_file(cfg) != inv["canonical_config_sha256"]:
            raise RuntimeError(f"CHALLENGE_CONFIG_OR_ENVELOPE_HASH_MISMATCH:{ordinal}")
        if sha_file(Path(str(env) + ".sha256")) != inv.get("envelope_sidecar_sha256"):
            raise RuntimeError(f"CHALLENGE_ENVELOPE_SIDECAR_HASH_MISMATCH:{ordinal}")
    # Loop is a completed predecessor result: validate its receipt, frame-hash JSONL and review PNGs above; do not rescan/recompose 3,990 source frames.
    for row in manifest["drill"]["rows"]:
        p = safe_rel(root, row["native_mp4_path"])
        e = safe_rel(root, row["e4c_receipt_path"])
        if p.stat().st_size != row["native_mp4_bytes"] or sha_file(p) != row["native_mp4_sha256"] or sha_file(e) != row["e4c_receipt_sha256"]:
            raise RuntimeError(f"DRILL_SOURCE_PREFLIGHT_FAIL:{row['scenario_id']}")
        if requests[row["scenario_id"]]["request_sha256"] != row["d_only_request_sha256"]:
            raise RuntimeError(f"DRILL_REQUEST_HASH_MANIFEST_MISMATCH:{row['scenario_id']}")
    print("CHVIS204_DRILL_SOURCE_PINS=PASS; MP4=6/6; E4C=6/6; DONLY_REQUESTS=6/6", flush=True)
    print("G4_PREFLIGHT=PASS; P13=18/18; P14=BOUND; DONLY=12/12; TOOLCHAIN=PINS_MATCH; CHALLENGE_AND_LOOP=REUSED", flush=True)
    if args.preflight_only:
        print("G4_PREFLIGHT_ONLY=PASS; MARKER_WRITES=0; GODOT=0; QIMAGE_OBJECTS=0; FFMPEG=0; AUDIO=0; LOOP_RECOMPOSITIONS=0; NEW_ONE_SHOT_CONSUMED=FALSE", flush=True)
        return 0

    run_root.mkdir(parents=True, exist_ok=False)
    started_marker = run_root / "G4_ONE_SHOT_STARTED.json"
    write_json_atomic(started_marker, {"schema": "C11E-SMOKE18-G4-ONE-SHOT-STARTED-V1", "manifest_sha256": manifest_sha, "approval_id": P14_APPROVAL_ID, "started_utc": utc_now(), "failure_policy": "STOP_FIRST_FAILURE", "same_run_retry": "PROHIBITED"})
    challenge_rows = predecessor["challenge_row_receipts"]
    loop_rows = predecessor["loop_row_receipts"]
    run_state = {
        "schema": "C11E-SMOKE18-G4-RUN-STATE-V1", "manifest_sha256": manifest_sha,
        "status": "RUNNING", "started_utc": utc_now(),
        "completed_stages": ["CHALLENGE_18_ROWS_234_PNG_REUSED_FROM_CHVIS200", "LOOP_6_ROWS_3990_FRAMES_REUSED_FROM_CHVIS200"],
        "challenge_invocations_completed": 18, "challenge_invocations_relaunched": 0,
        "challenge_capture_source": source_capture_summary,
        "challenge_row_receipts": challenge_rows, "loop_row_receipts": loop_rows,
        "predecessor_run_id": PREDECESSOR_RUN_ID,
        "predecessor_manifest_sha256": PREDECESSOR_MANIFEST_SHA256,
        "first_failure": None, "same_run_retry": "PROHIBITED",
    }
    state_path = run_root / "G4_RUN_STATE_V1.json"
    write_json_atomic(state_path, run_state)
    try:
        challenge_results = import_completed_challenge_results(root, approvals, source_capture_summary)
        g4_auth = make_g4_compositor_authorization(manifest_sha, manifest)
        # Only the six Drill rows execute under this fresh one-shot. Challenge and Loop outputs remain read-only predecessor evidence.
        drill_rows = run_drill(root, manifest, manifest_sha, compositor, requests, g4_auth, run_root, ffmpeg)
        run_state["completed_stages"].append("DRILL_6_ROWS_4380_FRAMES")
        run_state["drill_row_receipts"] = drill_rows
        run_state["status"] = "PASS_G4_VISUAL_EXECUTION_PENDING_HUMAN_REVIEW"
        run_state["last_updated_utc"] = utc_now()
        replace_json_durable(state_path, run_state)
        all_receipts = challenge_rows + loop_rows + drill_rows
        if len(all_receipts) != 18:
            raise RuntimeError(f"G4_ROW_RECEIPT_TOTAL_INVALID:{len(all_receipts)}")
        total_pairs = sum(x["sample_pairs"] for x in challenge_results)
        total_challenge_pngs = sum(x["png_images"] for x in challenge_results)
        total_loop_frames = sum(x["processed_frame_count"] for x in _receipt_payloads(root, loop_rows))
        total_drill_frames = sum(x["processed_frame_count"] for x in _receipt_payloads(root, drill_rows))
        if (total_loop_frames, total_drill_frames, total_pairs, total_challenge_pngs) != (3990, 4380, 117, 234):
            raise RuntimeError("CHVIS204_G4_TOTALS_INVALID")
        global_receipt = {
            "schema": "C11E-SMOKE18-G4-GLOBAL-RECEIPT-V1", "manifest_id": MANIFEST_ID,
            "manifest_sha256": manifest_sha, "policy_sha256": manifest["pins"]["policy_v6_sha256"],
            "output_contract_sha256": manifest["pins"]["output_contract_v2_sha256"],
            "matrix_file_sha256": manifest["pins"]["matrix_v5_sha256"],
            "matrix_root_identity_sha256": manifest["pins"]["matrix_v5_root_identity_sha256"],
            "top_level_rows": 18, "predecessor_run_id": PREDECESSOR_RUN_ID,
            "challenge_invocation_results": challenge_results,
            "challenge_capture_provenance": source_capture_summary,
            "challenge_invocations_relaunched_in_resume": 0,
            "challenge_row_receipts": challenge_rows, "loop_row_receipts": loop_rows,
            "drill_row_receipts": drill_rows,
            "counts": {"challenge_processes": 18, "challenge_sample_pairs": total_pairs,
                       "challenge_png_images": total_challenge_pngs, "loop_frames": total_loop_frames,
                       "loop_review_pngs": 18, "drill_frames": total_drill_frames,
                       "drill_review_pngs": 54, "total_pixel_compositions": 8370,
                       "total_review_pngs": 306, "row_receipts": 18},
            "failure_policy": "STOP_FIRST_FAILURE", "automatic_retries": False,
            "first_failure_or_null": None, "G4_authorized": True, "G5_authorized": False,
            "E6_ACCEPTED": "0/18_PENDING_HUMAN_VISUAL_REVIEW", "release_authority": "NONE",
            "audio_processed": False, "wav_mutated": False, "d3_invoked": False,
            "ffprobe_invoked": False, "mux_invoked": False, "video_encode_invoked": False,
            "dispatch_invoked": False, "challenge_and_loop_reused_read_only": True,
            "drill_only_execution": True, "completed_utc": utc_now(),
        }
        gr_path = run_root / "G4_RUN_RECEIPT_V1.json"
        gr_sha = write_json_atomic(gr_path, global_receipt)
        write_sidecar(gr_path, gr_sha)
        run_state["global_receipt_path"] = str(gr_path.relative_to(root)).replace("\\", "/")
        run_state["global_receipt_sha256"] = gr_sha
        run_state["status"] = "PASS_G4_VISUAL_EXECUTION_PENDING_HUMAN_REVIEW"
        run_state["last_updated_utc"] = utc_now()
        replace_json_durable(state_path, run_state)
        print("SMOKE18_G4_EXECUTION=PASS_G4_VISUAL_EXECUTION_PENDING_HUMAN_REVIEW", flush=True)
        print(f"CHALLENGE_INVOCATIONS={len(challenge_results)}/18; SAMPLE_PAIRS={total_pairs}; PNG={total_challenge_pngs}; REUSED=TRUE", flush=True)
        print(f"LOOP_FRAMES={total_loop_frames}/3990; REVIEW_PNG=18; REUSED=TRUE", flush=True)
        print(f"DRILL_FRAMES={total_drill_frames}/4380; REVIEW_PNG=54; NEW_COMPOSITIONS=TRUE", flush=True)
        print("TOTAL_COMPOSITIONS=8370; REVIEW_PNG=306; ROW_RECEIPTS=18", flush=True)
        print(f"G4_RUN_RECEIPT_SHA256={gr_sha}", flush=True)
        print("G5_AUTHORIZED=FALSE; RELEASE_AUTHORITY=NONE; AUDIO_PROCESSED=0; MUX=0; FFPROBE=0", flush=True)
        return 0
    except Exception as exc:
        run_state["status"] = "FAILED_STOP_FIRST_FAILURE_NO_RETRY"
        run_state["first_failure"] = {"error": str(exc), "traceback": traceback.format_exc(), "failed_utc": utc_now()}
        run_state["last_updated_utc"] = utc_now()
        replace_json_durable(state_path, run_state)
        failure_path = run_root / "G4_FAILURE_V1.json"
        write_json_atomic(failure_path, run_state["first_failure"])
        print(f"SMOKE18_G4_EXECUTION=FAILED_STOP_FIRST_FAILURE_NO_RETRY; {exc}", file=sys.stderr, flush=True)
        return 20


def _receipt_payloads(root: Path, receipts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for row in receipts:
        path = safe_rel(root, row["path"])
        result.append(read_json(path))
    return result


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"SMOKE18_G4_PREFLIGHT_OR_EXECUTION_ERROR={error}", file=sys.stderr)
        raise
