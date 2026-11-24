#!/usr/bin/env python3
"""One-shot Attempt 3 bridge: preserves the exact pinned L4 sources and launches only the capture phase with a live Windows renderer.

This module does not edit the pinned L4 executor, V1.7 preparation module,
L3/L2 evidence, C11-C source, D4.8 policy, or the unarmed L4 policy/manifest.
It compiles the exact SHA-pinned executor/preparation source bytes directly,
thereby avoiding stale .pyc cache reads, then applies exactly one in-memory
correction to the known FractalBloomRenderer.gd expected digest and adapts the
exact SHA-pinned L3 receipt's nine structured negative-control rows to the two
legacy scalar fields expected by V1.7.

Preparation mode performs the existing read-only 17-check source audit only.
Execution mode delegates once to the original pinned executor after replacing only its GODOT_CAPTURE argv in memory: the import remains headless, while capture uses the Windows display server, GL Compatibility and Dummy audio. The scope remains six Loop selector frame-zero captures, two Godot processes max, six QImage compositions, no FFmpeg/audio/mux/dispatch/Smoke18.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import types
from pathlib import Path
from typing import Any

EXEC_REL = "tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py"
EXEC_SHA = "4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249"
EXEC_BYTES = 26967
PREP_REL = "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py"
PREP_SHA = "91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889"
PREP_BYTES = 40034
L3_REL = "artifacts/tests/c11e/e6_l3_loop_negative_controls_v1/E6L3NCV1_20261120T115843Z_14E0F410/C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json"
L3_SHA = "da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52"
OLD_AUTH_REL = "definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_V1.json"
OLD_AUTH_SHA = "57430133e4e6a4bbee2937c4b3cc046435d451cac4338239e02dcc408bc8e9fe"
ATTEMPT2_AUTH_REL = "definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT2_V1.json"
ATTEMPT2_AUTH_SHA = "f8c1f2e0932f38072a0fe09be035125cd5db5203e11cfd93d91a6e906b1769e7"
NEW_AUTH_REL = "definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT3_RENDERER_V1.json"
POLICY_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json"
POLICY_SHA = "947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867"
MANIFEST_REL = "definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json"
MANIFEST_SHA = "c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701"

RENDERER_REL = "tools/prototypes/c11c_fractal_bloom_v1/FractalBloomRenderer.gd"
RENDERER_BYTES = 3478
RENDERER_BAD_EXPECTED_SHA = "78102f64829dba24ae56d50b5ad16a69b8674569b22133509e335649f08861f7"
RENDERER_ACTUAL_SHA = "78102f64829bda24ae56d50b5ad16a69b8674569b22133509e335649f08861f7"

EXPECTED_L3_CONTROL_IDS = frozenset({
    "wrong_dimensions",
    "wrong_byte_count",
    "wrong_stride",
    "altered_source_hash",
    "frame_order_mismatch",
    "historical_mp4_source",
    "write_into_protected_evidence",
    "write_outside_l3_output_root",
    "incorrect_geometry",
})
EXPECTED_CONSENT = "AUTHORIZE_ATTEMPT_3_L4_FRAME_ZERO_WINDOWED_RENDERER_ONLY"

class RepairAdapterError(RuntimeError):
    """Raised when any exact pin, schema, or one-shot contract differs."""


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def pinned_file(root: Path, rel: str, digest: str, size: int | None = None) -> Path:
    if not isinstance(rel, str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise RepairAdapterError("UNSAFE_RELATIVE_PATH:" + str(rel))
    root = root.resolve()
    path = root.joinpath(*Path(rel.replace("\\", "/")).parts)
    try:
        path.resolve().relative_to(root)
    except ValueError as exc:
        raise RepairAdapterError("PATH_ESCAPE:" + rel) from exc
    if not path.is_file() or path.is_symlink():
        raise RepairAdapterError("PINNED_FILE_MISSING_OR_SYMLINK:" + rel)
    current = path
    while current != root:
        try:
            info = current.lstat()
        except OSError as exc:
            raise RepairAdapterError("PINNED_PATH_STAT_FAILED:" + rel) from exc
        if current.is_symlink() or (getattr(info, "st_file_attributes", 0) & 0x400):
            raise RepairAdapterError("REPARSE_PATH_FORBIDDEN:" + rel)
        current = current.parent
    actual_size = path.stat().st_size
    actual_sha = sha_file(path)
    if size is not None and actual_size != size:
        raise RepairAdapterError(f"PINNED_BYTES_MISMATCH:{rel}:{actual_size}")
    if actual_sha != digest:
        raise RepairAdapterError(f"PINNED_SHA256_MISMATCH:{rel}:{actual_sha}")
    return path


def load_exact_source_module(root: Path, rel: str, digest: str, size: int, module_name: str) -> types.ModuleType:
    """Compile source bytes directly; deliberately do not use importlib .pyc loading."""
    path = pinned_file(root, rel, digest, size)
    source_bytes = path.read_bytes()
    try:
        source_text = source_bytes.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise RepairAdapterError("PINNED_SOURCE_ENCODING_INVALID:" + rel) from exc
    module = types.ModuleType(module_name)
    module.__file__ = str(path)
    module.__package__ = ""
    # Dataclasses resolve their defining module through sys.modules during exec.
    sys.modules[module_name] = module
    try:
        code = compile(source_text, str(path), "exec", dont_inherit=True)
        exec(code, module.__dict__)
    except Exception:
        if sys.modules.get(module_name) is module:
            del sys.modules[module_name]
        raise
    if sys.modules.get(module_name) is not module:
        raise RepairAdapterError("SOURCE_MODULE_REGISTRATION_FAILED:" + rel)
    return module


def repair_exact_renderer_pin(root: Path, preparation_module: types.ModuleType) -> dict[str, Any]:
    """Change exactly one expected digest in memory after checking source identity."""
    pins = getattr(preparation_module, "L2_V4_SOURCE_PINS", None)
    if not isinstance(pins, list) or len(pins) != 20:
        raise RepairAdapterError("L2_V4_SOURCE_PIN_CARDINALITY_MISMATCH")
    matches = [index for index, row in enumerate(pins) if isinstance(row, tuple) and len(row) == 3 and row[0] == RENDERER_REL]
    if len(matches) != 1:
        raise RepairAdapterError("RENDERER_PIN_MATCH_CARDINALITY_MISMATCH:" + str(len(matches)))
    index = matches[0]
    old_row = pins[index]
    if old_row != (RENDERER_REL, RENDERER_BAD_EXPECTED_SHA, RENDERER_BYTES):
        raise RepairAdapterError("RENDERER_PIN_PREIMAGE_MISMATCH:" + repr(old_row))
    renderer_path = pinned_file(root, RENDERER_REL, RENDERER_ACTUAL_SHA, RENDERER_BYTES)
    # Rebuild the collection; never mutate or write the source preparation module.
    corrected = list(pins)
    corrected[index] = (RENDERER_REL, RENDERER_ACTUAL_SHA, RENDERER_BYTES)
    if len(corrected) != 20 or sum(1 for row in corrected if row[0] == RENDERER_REL) != 1:
        raise RepairAdapterError("RENDERER_PIN_POSTIMAGE_CARDINALITY_MISMATCH")
    preparation_module.L2_V4_SOURCE_PINS = corrected
    return {
        "path": RENDERER_REL,
        "bytes": renderer_path.stat().st_size,
        "original_expected_sha256": RENDERER_BAD_EXPECTED_SHA,
        "verified_actual_sha256": RENDERER_ACTUAL_SHA,
        "pins_before": len(pins),
        "pins_after": len(corrected),
        "changed_entries": 1,
        "scope": "IN_MEMORY_ONLY_NO_SOURCE_FILE_MUTATION",
    }


def validate_l3_and_add_legacy_counts(receipt: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(receipt, dict):
        raise RepairAdapterError("L3_RECEIPT_NOT_OBJECT")
    if receipt.get("technical_negative_controls") != "PASS_9_OF_9_FAIL_CLOSED":
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_CONTRACT_MARKER_MISMATCH")
    rows = receipt.get("negative_controls")
    if not isinstance(rows, list) or len(rows) != 9:
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_ARRAY_CARDINALITY_MISMATCH")
    if any(not isinstance(row, dict) for row in rows):
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_ROW_SCHEMA_MISMATCH")
    ids = [row.get("id") for row in rows]
    if len(set(ids)) != 9 or set(ids) != EXPECTED_L3_CONTROL_IDS:
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_ID_SET_MISMATCH")
    if any(row.get("status") != "REJECTED_AS_EXPECTED" for row in rows):
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_STATUS_MISMATCH")
    result = dict(receipt)
    result["negative_control_count"] = len(rows)
    result["negative_controls_passed"] = sum(1 for row in rows if row["status"] == "REJECTED_AS_EXPECTED")
    if result["negative_control_count"] != 9 or result["negative_controls_passed"] != 9:
        raise RepairAdapterError("L3_NEGATIVE_CONTROL_DERIVED_COUNTS_MISMATCH")
    return result



def build_windowed_capture_argv(argv: list[str], env: dict[str, str] | None = None) -> tuple[list[str], Path, Path]:
    """Remove --headless for the actual frame capture; retain a live renderer and Dummy audio."""
    if not isinstance(argv, list) or not argv or "--headless" not in argv:
        raise RepairAdapterError("CAPTURE_ARGV_EXPECTED_ONE_HEADLESS_FLAG")
    if argv.count("--headless") != 1:
        raise RepairAdapterError("CAPTURE_ARGV_HEADLESS_CARDINALITY_MISMATCH")
    if "--editor" in argv or "--import" in argv:
        raise RepairAdapterError("CAPTURE_ARGV_MUST_BE_RUNTIME_SCRIPT_NOT_EDITOR_IMPORT")
    supplied_env = env if env is not None else {}
    spec_value = supplied_env.get("C11E_L4_CAPTURE_SPEC")
    if not spec_value:
        raise RepairAdapterError("CAPTURE_SPEC_ENVIRONMENT_PATH_MISSING")
    spec_path = Path(spec_value).resolve()
    if not spec_path.is_file():
        raise RepairAdapterError("CAPTURE_SPEC_FILE_MISSING")
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise RepairAdapterError("CAPTURE_SPEC_JSON_INVALID:" + str(exc)) from exc
    output_value = spec.get("output_root") if isinstance(spec, dict) else None
    if not isinstance(output_value, str) or not output_value.strip():
        raise RepairAdapterError("CAPTURE_SPEC_OUTPUT_ROOT_MISSING")
    capture_root = Path(output_value).resolve()
    if capture_root.name.lower() != "captures":
        raise RepairAdapterError("CAPTURE_OUTPUT_ROOT_LEAF_MISMATCH")
    run_root = capture_root.parent
    if not run_root.is_dir():
        raise RepairAdapterError("CAPTURE_RUN_ROOT_MISSING")
    live_log = run_root / "godot_capture.live.log"
    launch_trace = run_root / "godot_capture_launch.json"
    if live_log.exists() or launch_trace.exists():
        raise RepairAdapterError("CAPTURE_LIVE_LOG_OR_TRACE_COLLISION")
    adjusted = [value for value in argv if value != "--headless"]
    # Avoid silently overriding caller-supplied conflicting display/audio options.
    forbidden = ("--display-driver", "--rendering-method", "--rendering-driver", "--audio-driver", "--log-file", "--resolution")
    if any(flag in adjusted for flag in forbidden):
        raise RepairAdapterError("CAPTURE_ARGV_CONTAINS_UNEXPECTED_RENDER_OVERRIDE")
    adjusted.extend([
        "--display-driver", "windows",
        "--rendering-method", "gl_compatibility",
        "--audio-driver", "Dummy",
        "--windowed", "--resolution", "320x240",
        "--verbose", "--log-file", str(live_log),
    ])
    trace = {
        "schema": "C11E-E6-L4-ATTEMPT3-GODOT-CAPTURE-LAUNCH-V1",
        "mode": "WINDOWED_WINDOWS_DISPLAY_GL_COMPATIBILITY",
        "headless": False,
        "display_driver": "windows",
        "rendering_method": "gl_compatibility",
        "audio_driver": "Dummy",
        "window_resolution": "320x240",
        "capture_spec": str(spec_path),
        "capture_output_root": str(capture_root),
        "live_log": str(live_log),
        "argv": adjusted,
        "scope": "SIX_LOOP_SELECTOR_FRAME_ZERO_ONLY_NO_SMOKE18_NO_MEDIA_AUDIO_MUX_DISPATCH",
    }
    launch_trace.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
    return adjusted, live_log, launch_trace


def install_live_renderer_run_process_patch(executor: types.ModuleType) -> None:
    """Patch only GODOT_CAPTURE process args; GODOT_IMPORT stays exactly headless."""
    original = executor.run_process
    def run_process_with_live_renderer(argv: list[str], label: str, env: dict[str, str] | None = None, timeout: int = 180):
        if label != "GODOT_CAPTURE":
            return original(argv, label, env=env, timeout=timeout)
        adjusted, live_log, launch_trace = build_windowed_capture_argv(list(argv), env)
        print("GODOT_CAPTURE_RENDER_MODE=WINDOWS_DISPLAY_GL_COMPATIBILITY; HEADLESS=FALSE; AUDIO=DUMMY", flush=True)
        print("GODOT_CAPTURE_LIVE_LOG=" + str(live_log), flush=True)
        # Preserve the pinned executor's truthful 180-second capture timeout semantics.
        return original(adjusted, label, env=env, timeout=timeout)
    executor.run_process = run_process_with_live_renderer


def load_executor(root: Path) -> types.ModuleType:
    root = root.resolve()
    executor_path = pinned_file(root, EXEC_REL, EXEC_SHA, EXEC_BYTES)
    prep_path = pinned_file(root, PREP_REL, PREP_SHA, PREP_BYTES)
    l3_path = pinned_file(root, L3_REL, L3_SHA)
    pinned_file(root, OLD_AUTH_REL, OLD_AUTH_SHA)
    attempt2_auth_path = pinned_file(root, ATTEMPT2_AUTH_REL, ATTEMPT2_AUTH_SHA)
    attempt2_auth = json.loads(attempt2_auth_path.read_text(encoding="utf-8-sig"))
    if attempt2_auth.get("attempt") != 2 or attempt2_auth.get("execution_authorized") is not True or attempt2_auth.get("supersedes_authorization_record_sha256") != OLD_AUTH_SHA:
        raise RepairAdapterError("ATTEMPT2_AUTHORIZATION_LINEAGE_INVALID")
    pinned_file(root, POLICY_REL, POLICY_SHA)
    pinned_file(root, MANIFEST_REL, MANIFEST_SHA)

    executor = load_exact_source_module(root, EXEC_REL, EXEC_SHA, EXEC_BYTES, "c11e_l4_executor_attempt2_source_pin_repair")
    original_auth_rel = executor.AUTH_REL
    executor.AUTH_REL = NEW_AUTH_REL

    def compatible_prep_loader(project_root: Path):
        project_root = Path(project_root).resolve()
        prep = load_exact_source_module(project_root, PREP_REL, PREP_SHA, PREP_BYTES, "c11e_l4_prep_v1_7_attempt2_source_pin_repair")
        repair_record = repair_exact_renderer_pin(project_root, prep)
        original_read_json = prep.read_json
        expected_l3_path = (project_root / L3_REL).resolve()
        def read_json_compat(json_path: Path):
            value = original_read_json(json_path)
            try:
                resolved = Path(json_path).resolve()
            except Exception:
                return value
            if resolved == expected_l3_path:
                if sha_file(resolved) != L3_SHA:
                    raise RepairAdapterError("L3_RECEIPT_SOURCE_SHA_MISMATCH")
                value = validate_l3_and_add_legacy_counts(value)
                print("L3_RECEIPT_COMPATIBILITY=PASS; SOURCE_UNCHANGED=TRUE; CONTROLS=9/9")
            return value
        prep.read_json = read_json_compat

        # The QImage module is itself SHA/byte-pinned. Load its verified source bytes
        # directly as well, so a stale timestamp-based .pyc cannot shadow the source.
        expected_qimage_rel = str(getattr(prep, "QIMAGE_REL", ""))
        expected_qimage_sha = str(getattr(prep, "QIMAGE_SHA", ""))
        expected_qimage_bytes = int(getattr(prep, "QIMAGE_BYTES", 0))
        if not expected_qimage_rel or len(expected_qimage_sha) != 64 or expected_qimage_bytes <= 0:
            raise RepairAdapterError("QIMAGE_MODULE_PIN_DECLARATION_INVALID")

        def exact_qimage_loader(module_path: Path):
            supplied = Path(module_path).resolve()
            expected_path = project_root.joinpath(*Path(expected_qimage_rel).parts).resolve()
            if supplied != expected_path:
                raise RepairAdapterError("QIMAGE_MODULE_PATH_MISMATCH")
            module = load_exact_source_module(
                project_root, expected_qimage_rel, expected_qimage_sha, expected_qimage_bytes,
                "c11e_l4_qimage_v1_attempt2_source_pin_repair",
            )
            if (getattr(module, "BACKEND", None) != "PYSIDE6_QIMAGE_CPP_SMOOTH_TRANSFORMATION_V1" or
                    not callable(getattr(module, "compose_rgb24_image", None))):
                raise RepairAdapterError("QIMAGE_MODULE_API_OR_BACKEND_MISMATCH")
            return module

        prep.load_qimage_module = exact_qimage_loader
        prep.SOURCE_PIN_REPAIR = repair_record
        prep.QIMAGE_SOURCE_LOADER = "EXACT_SHA_PINNED_SOURCE_BYTES_NO_PYC"
        return prep

    executor.load_prep_module = compatible_prep_loader
    original_verify = executor.verify_authorization

    def verify_attempt3(project_root: Path, policy: dict, manifest: dict):
        record_path = project_root / NEW_AUTH_REL
        if not record_path.is_file():
            raise RepairAdapterError("ATTEMPT3_AUTHORIZATION_RECORD_MISSING")
        record = json.loads(record_path.read_text(encoding="utf-8-sig"))
        adapter_sha = sha_file(Path(__file__).resolve())
        if record.get("schema") != "C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1":
            raise RepairAdapterError("ATTEMPT3_AUTH_SCHEMA_MISMATCH")
        if record.get("attempt") != 3 or record.get("supersedes_authorization_record_sha256") != ATTEMPT2_AUTH_SHA:
            raise RepairAdapterError("ATTEMPT3_AUTH_LINEAGE_MISMATCH")
        if record.get("executor_source_sha256") != EXEC_SHA or record.get("preparation_source_sha256") != PREP_SHA:
            raise RepairAdapterError("ATTEMPT3_AUTH_SOURCE_PIN_MISMATCH")
        if record.get("compatibility_adapter_sha256") != adapter_sha:
            raise RepairAdapterError("ATTEMPT3_COMPATIBILITY_ADAPTER_PIN_MISMATCH")
        if (record.get("operator_review_acknowledged") is not True or
                record.get("operator_review_acknowledgement") != "ACKNOWLEDGE_ATTEMPT_2_GODOT_CAPTURE_TIMED_OUT_IN_HEADLESS_MODE_PARTIAL_EVIDENCE_PRESERVED" or
                record.get("operator_attempt3_consent") != EXPECTED_CONSENT):
            raise RepairAdapterError("ATTEMPT3_REVIEW_OR_CONSENT_MISSING")
        renderer = record.get("capture_renderer")
        if renderer != {"display_driver": "windows", "rendering_method": "gl_compatibility", "audio_driver": "Dummy", "headless": False, "host_window": "320x240", "capture_viewport": "720x1280"}:
            raise RepairAdapterError("ATTEMPT3_CAPTURE_RENDERER_CONTRACT_MISMATCH")
        if record.get("attempt2_authorization_sha256") != ATTEMPT2_AUTH_SHA or record.get("attempt2_failure") != "GODOT_CAPTURE_TIMEOUT_AFTER_180S":
            raise RepairAdapterError("ATTEMPT3_PREDECESSOR_FAILURE_LINEAGE_MISMATCH")
        stamp = str(record.get("operator_review_acknowledged_utc", "")).replace("Z", "+00:00")
        try:
            from datetime import datetime
            parsed = datetime.fromisoformat(stamp)
            if parsed.tzinfo is None or parsed.utcoffset().total_seconds() != 0:
                raise ValueError("UTC_timestamp_required")
        except Exception as exc:
            raise RepairAdapterError("ATTEMPT3_ACK_TIMESTAMP_INVALID") from exc
        return original_verify(project_root, policy, manifest)

    executor.verify_authorization = verify_attempt3
    install_live_renderer_run_process_patch(executor)
    executor.SOURCE_PIN_REPAIR_ORIGINAL_AUTH_REL = original_auth_rel
    return executor


def find_single_new_execution_root(capture_base: Path, before_names: set[str]) -> Path:
    if not capture_base.is_dir():
        raise RepairAdapterError("L4_EXECUTION_CAPTURE_BASE_MISSING")
    after = {p.name: p for p in capture_base.glob("E6L4EXECV1_*") if p.is_dir()}
    new_names = sorted(set(after) - before_names)
    if len(new_names) != 1:
        raise RepairAdapterError("L4_FRESH_OUTPUT_ROOT_CARDINALITY_MISMATCH:" + str(len(new_names)))
    return after[new_names[0]]


def verify_l4_execution_evidence(output_root: Path) -> dict[str, Any]:
    report_path = output_root / "report.json"
    receipt_path = output_root / "receipt.json"
    sidecar_path = output_root / "receipt.json.sha256"
    if not report_path.is_file() or not receipt_path.is_file() or not sidecar_path.is_file():
        raise RepairAdapterError("L4_EXECUTION_REPORT_RECEIPT_OR_SIDECAR_MISSING")
    report = json.loads(report_path.read_text(encoding="utf-8-sig"))
    receipt = json.loads(receipt_path.read_text(encoding="utf-8-sig"))
    sidecar = sidecar_path.read_text(encoding="ascii").strip().split()[0]
    report_sha = sha_file(report_path)
    if sidecar != sha_file(receipt_path):
        raise RepairAdapterError("L4_EXECUTION_RECEIPT_SIDECAR_MISMATCH")
    expected_status = "PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW"
    expected_ids = ["E6-L-01", "E6-L-02", "E6-L-03", "E6-L-04", "E6-L-05", "E6-L-06"]
    expected_paths = [f"captures/{sid}/selector_receipt.json" for sid in expected_ids]
    rows = report.get("selector_receipts")
    if (report.get("status") != expected_status or report.get("completed_selectors") != expected_ids or
            report.get("godot_processes") != 2 or report.get("qimage_composition_attempts") != 6 or
            report.get("qimage_compositions") != 6 or not isinstance(rows, list) or len(rows) != 6):
        raise RepairAdapterError("L4_EXECUTION_REPORT_ACCEPTANCE_CONTRACT_MISMATCH")
    if (receipt.get("status") != expected_status or receipt.get("completed_selector_ids") != expected_ids or
            receipt.get("selector_count") != 6 or receipt.get("selectors_composited") != 6 or
            receipt.get("godot_processes") != 2 or receipt.get("qimage_compositions") != 6 or
            receipt.get("qimage_composition_attempts") != 6 or receipt.get("report_sha256") != report_sha or
            receipt.get("selector_receipts") != rows or receipt.get("source_frame_zero_only") is not True or
            receipt.get("full_duration_video_render") is not False or receipt.get("historical_mp4_decode") is not False or
            receipt.get("ffmpeg") != 0 or receipt.get("ffprobe") != 0 or receipt.get("audio") != 0 or
            receipt.get("mux") != 0 or receipt.get("dispatch") != 0 or receipt.get("batch_id") != 0 or
            receipt.get("smoke18") is not False or receipt.get("e6_accepted") != 0 or
            receipt.get("release_authority") != "NONE" or
            receipt.get("temporary_project_cleanup") != "PASS_REMOVED_INVOCATION_OWNED_TEMP_PROJECT"):
        raise RepairAdapterError("L4_EXECUTION_RECEIPT_ACCEPTANCE_CONTRACT_MISMATCH")

    verified = []
    for index, selector_id in enumerate(expected_ids):
        row = rows[index]
        if row.get("selector_id") != selector_id or row.get("path") != expected_paths[index]:
            raise RepairAdapterError("L4_SELECTOR_RECEIPT_ORDER_OR_PATH_MISMATCH:" + selector_id)
        selector_dir = output_root / "captures" / selector_id
        selector_receipt_path = selector_dir / "selector_receipt.json"
        if not selector_receipt_path.is_file() or sha_file(selector_receipt_path) != row.get("sha256"):
            raise RepairAdapterError("L4_SELECTOR_RECEIPT_HASH_MISMATCH:" + selector_id)
        selector_receipt = json.loads(selector_receipt_path.read_text(encoding="utf-8-sig"))
        if (selector_receipt.get("schema") != "C11E-E6-L4-SELECTOR-QIMAGE-RECEIPT-V1" or
                selector_receipt.get("status") != "PASS_FRAME_ZERO_CAPTURE_AND_QIMAGE_COMPOSITION_PENDING_OPERATOR_VISUAL_REVIEW" or
                selector_receipt.get("selector", {}).get("selector_id") != selector_id):
            raise RepairAdapterError("L4_SELECTOR_RECEIPT_CONTRACT_MISMATCH:" + selector_id)
        file_contracts = (
            ("source", "source_frame.rgb24", "source_frame.png"),
            ("composite", "composited_frame.rgb24", "composited_frame.png"),
        )
        for section, raw_name, png_name in file_contracts:
            metadata = selector_receipt.get(section)
            if not isinstance(metadata, dict):
                raise RepairAdapterError("L4_SELECTOR_FILE_METADATA_MISSING:" + selector_id + ":" + section)
            raw_path = selector_dir / raw_name
            png_path = selector_dir / png_name
            if not raw_path.is_file() or not png_path.is_file():
                raise RepairAdapterError("L4_SELECTOR_PIXEL_OUTPUT_MISSING:" + selector_id + ":" + section)
            if (raw_path.stat().st_size != metadata.get("bytes") or sha_file(raw_path) != metadata.get("sha256") or
                    sha_file(png_path) != metadata.get("png_sha256")):
                raise RepairAdapterError("L4_SELECTOR_PIXEL_OUTPUT_HASH_MISMATCH:" + selector_id + ":" + section)
        geometry = selector_receipt.get("geometry", {})
        if (geometry.get("canvas") != [720, 1280] or geometry.get("content_rect") != [108, 192, 504, 896] or
                geometry.get("top_bottom_bands_black") is not True or geometry.get("side_gutters_black") is not True or
                selector_receipt.get("resampler") != "QImage_SmoothTransformation" or
                selector_receipt.get("color_transform") is not False or selector_receipt.get("source_immutable") is not True):
            raise RepairAdapterError("L4_SELECTOR_GEOMETRY_OR_SOURCE_CONTRACT_MISMATCH:" + selector_id)
        verified.append(selector_id)
    if verified != expected_ids:
        raise RepairAdapterError("L4_SELECTOR_VERIFIED_CARDINALITY_OR_ORDER_MISMATCH")
    launch_trace = output_root / "godot_capture_launch.json"
    if not launch_trace.is_file():
        raise RepairAdapterError("GODOT_CAPTURE_LAUNCH_TRACE_MISSING")
    trace_obj = json.loads(launch_trace.read_text(encoding="utf-8-sig"))
    if (trace_obj.get("headless") is not False or trace_obj.get("display_driver") != "windows" or
            trace_obj.get("rendering_method") != "gl_compatibility" or trace_obj.get("audio_driver") != "Dummy" or
            "--headless" in trace_obj.get("argv", [])):
        raise RepairAdapterError("GODOT_CAPTURE_LAUNCH_TRACE_RENDER_CONTRACT_MISMATCH")
    live_log = output_root / "godot_capture.live.log"
    if live_log.exists() and live_log.is_file():
        live_log_sha = sha_file(live_log)
    else:
        live_log_sha = None
    return {"output_root": str(output_root), "report_sha256": report_sha,
            "receipt_sha256": sha_file(receipt_path), "verified_selectors": verified,
            "launch_trace_sha256": sha_file(launch_trace), "live_log_sha256": live_log_sha}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--mode", choices=("prepare", "execute"), required=True)
    parser.add_argument("--godot-exe")
    args = parser.parse_args()
    root = Path(args.project_root).resolve()
    try:
        executor = load_executor(root)
        if args.mode == "prepare":
            prep = executor.load_prep_module(root)
            code = prep.run(root, None)
            if code != 0:
                raise RepairAdapterError("PREPARATION_AUDIT_NONZERO:" + str(code))
            output = Path(prep.LAST_OUTPUT_ROOT) if prep.LAST_OUTPUT_ROOT else None
            if output is None or not (output / "project_closure_manifest.json").is_file():
                raise RepairAdapterError("PREPARATION_CLOSURE_HANDOFF_MISSING")
            print("SOURCE_PIN_REPAIR=PASS; EXACT_CORRECTION=1; SOURCE_UNCHANGED=TRUE")
            print("L4_AUDIT_CHECKS=PASS/17_OF_17; SELECTORS=6/6; R1P_PINS=30; L2_CAPTURE_PINS=20")
            print("GODOT=0; QIMAGE=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; DISPATCH=0; BATCH_ID=0")
            print("E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE")
            print("OUTPUT_ROOT=" + str(output))
            return 0
        if not args.godot_exe:
            raise RepairAdapterError("GODOT_EXE_REQUIRED")
        capture_root = root / "artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2"
        before_names = {p.name for p in capture_root.glob("E6L4EXECV1_*") if p.is_dir()} if capture_root.is_dir() else set()
        executor.run(root, Path(sys.executable), Path(args.godot_exe))
        output_root = find_single_new_execution_root(capture_root, before_names)
        evidence = verify_l4_execution_evidence(output_root)
        print("L4_EXECUTION_RECEIPT=PASS; SELECTORS=6/6; GODOT=2; QIMAGE=6; SMOKE18=FALSE")
        print("REPORT_SHA256=" + evidence["report_sha256"])
        print("RECEIPT_SHA256=" + evidence["receipt_sha256"])
        print("OUTPUT_ROOT=" + evidence["output_root"])
        print("GODOT_CAPTURE_LAUNCH_TRACE_SHA256=" + evidence["launch_trace_sha256"])
        print("GODOT_CAPTURE_LIVE_LOG_SHA256=" + str(evidence["live_log_sha256"] or "NOT_WRITTEN"))
        return 0
    except Exception as exc:
        print("L4_SOURCE_PIN_REPAIR_BLOCKED=" + type(exc).__name__ + ":" + str(exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
