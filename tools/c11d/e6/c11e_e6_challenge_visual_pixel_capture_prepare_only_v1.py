#!/usr/bin/env python3
"""Prepare D-owned CHVIS190 pixel-capture descriptors; never run Godot/media."""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import os
import re
import stat
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping, Sequence

ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
UPSTREAM_HELPER_REL = "tools/c11d/e6/c11e_e6_challenge_visual_editorial_pixel_seam_prepare_only_v1.py"
UPSTREAM_HELPER_SHA256 = "a258cf602d675af9d41bf8f73ceafbe73cfdb04a9bb6648c58466cad555e8920"
UPSTREAM_ROOT = Path("artifacts/tests/c11e/e6_challenge_visual_editorial_pixel_seam_prepare_only_v1")
UPSTREAM_MARKER = "PREPARE_ONLY_CONSUMPTION_MARKER_V1.json"
UPSTREAM_RUN_PREFIX = "CHVIS180PREP_"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v1")
MARKER_NAME = "PREPARE_ONLY_CONSUMPTION_MARKER_V1.json"
RUN_PREFIX = "CHVIS190PREP_"
RUNTIME_OUTPUT_REL = "artifacts/tests/c11e/e6_challenge_visual_pixel_capture_runtime_v1"
POLICY_REL = "definitions/c11e/test_only/c11e_visual_pixel_capture_route_v1/C11E_E6_CHALLENGE_VISUAL_PIXEL_CAPTURE_POLICY_PROPOSAL_V1.json"
POLICY_SHA256 = "d68a4aecf36eb1f4c353d4c825287d0ca23578d24833e35bc966a59faaaeceae"
CONSUMER_REL = "tools/c11d/e6/C11EChallengeVisualPixelSeamConsumer.gd"
CONTROLLER_REL = "tools/c11d/e6/C11EChallengeVisualPixelCaptureController.gd"
SCENE_REL = "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain.tscn"
SELECTORS = ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007")
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
MUSIC_SEEDS = {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002}
SHA_RE = re.compile(r"^[0-9a-f]{64}$")

class RouteError(RuntimeError):
    pass

def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")

def make_sidecar_bound_reference(name: str, raw: bytes, status: str | None = None) -> dict[str, Any]:
    if not name or Path(name).name != name or name in (".", ".."):
        raise RouteError("ARTIFACT_REFERENCE_NAME_INVALID")
    digest = sha256_bytes(raw)
    sidecar_name = name + ".sha256"
    sidecar_raw = f"{digest}  {name}\n".encode("ascii")
    result: dict[str, Any] = {
        "path": name,
        "bytes": len(raw),
        "sha256": digest,
        "sidecar_path": sidecar_name,
        "sidecar_sha256": sha256_bytes(sidecar_raw),
    }
    if status is not None:
        result["status"] = status
    return result

def safe_relative(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise RouteError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    p = PurePosixPath(value)
    if p.is_absolute() or PureWindowsPath(value).is_absolute() or any(x in ("", ".", "..") for x in value.split("/")):
        raise RouteError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return p

def resolve_inside(root: Path, rel: str, must_exist: bool = True) -> Path:
    parts = safe_relative(rel).parts
    p = root.joinpath(*parts)
    try:
        p.relative_to(root)
    except ValueError as exc:
        raise RouteError(f"PATH_ESCAPE:{rel}") from exc
    cur = root
    for part in parts:
        cur = cur / part
        if cur.exists() or cur.is_symlink():
            st = cur.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & 0x400):
                raise RouteError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{rel}")
    if must_exist and not p.is_file():
        raise RouteError(f"SOURCE_FILE_MISSING:{rel}")
    return p

def load_upstream_module(root: Path):
    path = resolve_inside(root, UPSTREAM_HELPER_REL)
    if sha256_file(path) != UPSTREAM_HELPER_SHA256:
        raise RouteError("V18_HELPER_PIN_MISMATCH")
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("chvis180_upstream_pinned", path)
    if spec is None or spec.loader is None:
        raise RouteError("V18_HELPER_IMPORT_SPEC_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def verify_sidecar(path: Path, expected_sha: str) -> dict[str, str]:
    side = Path(str(path) + ".sha256")
    if not side.is_file():
        raise RouteError(f"SIDECAR_MISSING:{path.name}")
    raw = side.read_text(encoding="ascii").strip()
    expected_line = f"{expected_sha}  {path.name}"
    if raw != expected_line:
        raise RouteError(f"SIDECAR_CONTENT_MISMATCH:{path.name}")
    return {"path": side.name, "sha256": sha256_file(side)}

def verify_json_artifact(path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    if not path.is_file():
        raise RouteError(f"ARTIFACT_MISSING:{path}")
    digest = sha256_file(path)
    side = verify_sidecar(path, digest)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RouteError(f"ARTIFACT_JSON_INVALID:{path.name}") from exc
    if not isinstance(data, dict):
        raise RouteError(f"ARTIFACT_JSON_ROOT_NOT_OBJECT:{path.name}")
    ref = {"path": path.as_posix(), "bytes": path.stat().st_size, "sha256": digest, "sidecar_sha256": side["sha256"]}
    return data, ref

def load_unique_upstream_run(root: Path) -> dict[str, Any]:
    marker_rel = (UPSTREAM_ROOT / UPSTREAM_MARKER).as_posix()
    marker_path = resolve_inside(root, marker_rel)
    try:
        marker = json.loads(marker_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RouteError("CHVIS180_MARKER_JSON_INVALID") from exc
    if marker.get("schema") != "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-MARKER-V1" or marker.get("status") != "CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION":
        raise RouteError("CHVIS180_MARKER_IDENTITY_INVALID")
    run_id = str(marker.get("run_id", ""))
    if not re.fullmatch(r"CHVIS180PREP_[0-9]{8}T[0-9]{6}Z_[A-F0-9]{8}", run_id):
        raise RouteError("CHVIS180_RUN_ID_INVALID")
    if any(marker.get(k) is not False for k in ("godot", "pixels", "audio", "media")):
        raise RouteError("CHVIS180_MARKER_EXECUTION_BOUNDARY_INVALID")
    run_dir_rel = (UPSTREAM_ROOT / run_id).as_posix()
    # The run directory is a directory, not a file. Resolve its parent chain
    # without following symlinks/reparse points, then resolve each evidence file.
    run_dir = root.joinpath(*safe_relative(run_dir_rel).parts)
    try:
        run_dir.relative_to(root)
    except ValueError as exc:
        raise RouteError("CHVIS180_RUN_DIRECTORY_PATH_ESCAPE") from exc
    cur = root
    for part in safe_relative(run_dir_rel).parts:
        cur = cur / part
        if cur.exists() or cur.is_symlink():
            st = cur.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & 0x400):
                raise RouteError("CHVIS180_RUN_DIRECTORY_REPARSE_OR_SYMLINK_FORBIDDEN")
    if not run_dir.is_dir():
        raise RouteError("CHVIS180_RUN_DIRECTORY_MISSING")
    plan_path = resolve_inside(root, (Path(run_dir_rel) / "PLAN_V1.json").as_posix())
    report_path = resolve_inside(root, (Path(run_dir_rel) / "REPORT_V1.json").as_posix())
    receipt_path = resolve_inside(root, (Path(run_dir_rel) / "RECEIPT_V1.json").as_posix())
    plan, plan_ref = verify_json_artifact(plan_path)
    report, report_ref = verify_json_artifact(report_path)
    receipt, receipt_ref = verify_json_artifact(receipt_path)
    expected_status = "PASS_STATIC_VISUAL_EDITORIAL_LAYOUT_MUSIC_PLAN_PREPARE_ONLY_RUNTIME_HELD"
    if plan.get("schema") != "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-PREPARE-ONLY-PLAN-V1" or plan.get("run_id") != run_id or plan.get("status") != expected_status:
        raise RouteError("CHVIS180_PLAN_IDENTITY_OR_STATUS_INVALID")
    if report.get("schema") != "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-REPORT-V1" or receipt.get("schema") != "C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-RECEIPT-V1":
        raise RouteError("CHVIS180_REPORT_OR_RECEIPT_SCHEMA_INVALID")
    if report.get("run_id") != run_id or receipt.get("run_id") != run_id or report.get("status") != expected_status or receipt.get("status") != expected_status:
        raise RouteError("CHVIS180_REPORT_RECEIPT_IDENTITY_INVALID")
    if report.get("plan", {}).get("path") != "PLAN_V1.json" or receipt.get("plan", {}).get("path") != "PLAN_V1.json" or receipt.get("report", {}).get("path") != "REPORT_V1.json":
        raise RouteError("CHVIS180_PLAN_REPORT_RECEIPT_PATH_LINK_INVALID")
    if report.get("plan", {}).get("sha256") != plan_ref["sha256"] or report.get("plan", {}).get("bytes") != plan_ref["bytes"] or report.get("plan", {}).get("sidecar_sha256") != plan_ref["sidecar_sha256"]:
        raise RouteError("CHVIS180_REPORT_PLAN_LINK_INVALID")
    if receipt.get("plan", {}).get("sha256") != plan_ref["sha256"] or receipt.get("plan", {}).get("bytes") != plan_ref["bytes"] or receipt.get("plan", {}).get("sidecar_sha256") != plan_ref["sidecar_sha256"]:
        raise RouteError("CHVIS180_RECEIPT_PLAN_LINK_INVALID")
    if receipt.get("report", {}).get("sha256") != report_ref["sha256"] or receipt.get("report", {}).get("bytes") != report_ref["bytes"] or receipt.get("report", {}).get("sidecar_sha256") != report_ref["sidecar_sha256"]:
        raise RouteError("CHVIS180_RECEIPT_REPORT_LINK_INVALID")
    marker_ref = receipt.get("marker", {})
    if marker_ref.get("path") != marker_rel or marker_ref.get("sha256") != sha256_file(marker_path):
        raise RouteError("CHVIS180_MARKER_RECEIPT_LINK_INVALID")
    scope = plan.get("scope", {})
    if scope.get("rows") != 6 or scope.get("nested_probes") != 18 or scope.get("sample_frame_descriptors") != 117 or scope.get("future_invocations") != 18 or scope.get("future_image_captures") != 234:
        raise RouteError("CHVIS180_SCOPE_COUNTS_INVALID")
    source_counts = plan.get("source_evidence", {}).get("counts", {})
    if source_counts.get("protected") != 24 or source_counts.get("route") != 16:
        raise RouteError("CHVIS180_SOURCE_EVIDENCE_COUNTS_INVALID")
    execution = plan.get("execution", {})
    for key in ("godot", "renderer", "pixel_capture", "image_files", "d3", "audio", "ffmpeg", "ffprobe", "mux", "encode", "media_files", "dispatch"):
        if execution.get(key) not in (0, False):
            raise RouteError(f"CHVIS180_EXECUTION_NOT_ZERO:{key}")
    governance = plan.get("governance", {})
    if execution.get("runtime_authorized") is not False or governance.get("release_authority") != "NONE" or governance.get("g4") != "BLOCKED" or governance.get("g5") != "NOT_AUTHORIZED":
        raise RouteError("CHVIS180_GOVERNANCE_INVALID")
    invocations = plan.get("future_invocations")
    editorial = plan.get("editorial_assertion_matrix", {})
    editorial_rows = editorial.get("rows") if isinstance(editorial, Mapping) else None
    if not isinstance(invocations, list) or len(invocations) != 18 or not isinstance(editorial_rows, list) or len(editorial_rows) != 18:
        raise RouteError("CHVIS180_INVOCATION_OR_EDITORIAL_MATRIX_CARDINALITY_INVALID")
    return {"run_id": run_id, "marker": {"path": marker_rel, "sha256": sha256_file(marker_path)},
            "plan": plan_ref, "report": report_ref, "receipt": receipt_ref, "plan_data": plan,
            "report_data": report, "receipt_data": receipt}

def _reference_path_and_sha(value: Any, label: str) -> tuple[str, str | None]:
    if isinstance(value, str):
        path = value
        digest = None
    elif isinstance(value, Mapping):
        path = None
        for key in ("path", "relative_path", "artifact_path", "envelope_path", "definition_path", "file_path", "project_relative_path", "relative_to_project_root", "json_path", "path_rel"):
            v = value.get(key)
            if isinstance(v, str) and v.strip():
                path = v
                break
        digest = (value.get("sha256") or value.get("file_sha256") or value.get("content_sha256")
                  or value.get("envelope_sha256") or value.get("definition_sha256") or value.get("artifact_sha256"))
        if path is None:
            nested = value.get("artifact") or value.get("artifact_ref") or value.get("file") or value.get("file_ref") or value.get("source") or value.get("ref")
            if nested is not None and nested is not value:
                return _reference_path_and_sha(nested, label)
    else:
        raise RouteError(f"{label}_REFERENCE_INVALID")
    if not isinstance(path, str) or not path.strip():
        raise RouteError(f"{label}_REFERENCE_PATH_MISSING")
    # Contract refs may use a res:// URI; normalize that to a project-relative path.
    if path.startswith("res://"):
        path = path[6:]
    path = path.replace("\\", "/")
    safe_relative(path)
    if digest is not None and (not isinstance(digest, str) or not SHA_RE.fullmatch(digest)):
        raise RouteError(f"{label}_REFERENCE_SHA_INVALID")
    return path, digest

def resolve_and_verify_reference(root: Path, value: Any, label: str, *, require_sidecar: bool = True, require_declared_sha: bool = True) -> dict[str, Any]:
    rel, declared_sha = _reference_path_and_sha(value, label)
    if require_declared_sha and declared_sha is None:
        raise RouteError(f"{label}_DECLARED_SHA256_REQUIRED:{rel}")
    path = resolve_inside(root, rel)
    actual = sha256_file(path)
    if declared_sha is not None and actual != declared_sha:
        raise RouteError(f"{label}_SHA_MISMATCH:{rel}")
    side = None
    if require_sidecar:
        side = verify_sidecar(path, actual)
    elif Path(str(path) + ".sha256").is_file():
        # If a sidecar happens to exist, it must agree; it is not mandatory for
        # canonical challenge definitions, which are pinned by the source contract.
        side = verify_sidecar(path, actual)
    return {"path": rel, "bytes": path.stat().st_size, "sha256": actual,
            "sidecar_path": (rel + ".sha256") if side else None,
            "sidecar_sha256": side["sha256"] if side else None}

def _sample_assertions_for_invocation(editorial_row: Mapping[str, Any], samples: list[int], phase_ranges: Any, ordinal: int) -> list[dict[str, Any]]:
    raw_samples = editorial_row.get("samples")
    if not isinstance(raw_samples, list) or len(raw_samples) != len(samples):
        raise RouteError(f"EDITORIAL_SAMPLE_ASSERTION_CARDINALITY_INVALID:{ordinal}")
    if not isinstance(phase_ranges, list) or len(phase_ranges) != 4:
        raise RouteError(f"ENVELOPE_PHASE_RANGES_MISSING_OR_INVALID:{ordinal}")
    expected_phase_order = ["HOOK", "GAME", "REVEAL", "CTA"]
    if [str(x.get("phase", "")) if isinstance(x, Mapping) else "" for x in phase_ranges] != expected_phase_order:
        raise RouteError(f"ENVELOPE_PHASE_ORDER_INVALID:{ordinal}")

    field_contract = editorial_row.get("field_contract")
    if not isinstance(field_contract, Mapping):
        raise RouteError(f"EDITORIAL_FIELD_CONTRACT_MISSING:{ordinal}")
    field_rows = field_contract.get("fields")
    if not isinstance(field_rows, list) or len(field_rows) != 6:
        raise RouteError(f"EDITORIAL_FIELD_CONTRACT_CARDINALITY_INVALID:{ordinal}")
    field_map = {str(f.get("field", "")): f for f in field_rows if isinstance(f, Mapping)}
    required_fields = {"title", "subtitle", "player_name", "challenge_label", "call_to_action", "language"}
    if set(field_map) != required_fields:
        raise RouteError(f"EDITORIAL_FIELD_CONTRACT_SET_INVALID:{ordinal}")
    expected_meta = {
        "title": ("HEADER", ["HOOK"]),
        "subtitle": ("HEADER", ["HOOK"]),
        "player_name": ("CHALLENGE_OVERLAY", ["HOOK", "GAME"]),
        "challenge_label": ("CHALLENGE_OVERLAY", ["HOOK", "GAME"]),
        "call_to_action": ("FOOTER", ["CTA"]),
        "language": ("METADATA", []),
    }
    for name, (region, windows) in expected_meta.items():
        row = field_map[name]
        if row.get("region") != region or row.get("source_phase_windows") != windows:
            raise RouteError(f"EDITORIAL_FIELD_REGION_OR_WINDOW_INVALID:{ordinal}:{name}")
        if name in ("player_name", "challenge_label") and row.get("disposition") not in ("BLOCKED_GEOMETRY_UNRESOLVED", "OMITTED_EMPTY"):
            raise RouteError(f"EDITORIAL_BLOCKED_FIELD_DISPOSITION_CHANGED:{ordinal}:{name}")
        if name == "language" and row.get("disposition") not in ("METADATA_ONLY", "OMITTED_EMPTY"):
            raise RouteError(f"EDITORIAL_LANGUAGE_DISPOSITION_CHANGED:{ordinal}")

    assertions: list[dict[str, Any]] = []
    for frame, raw in zip(samples, raw_samples):
        if not isinstance(raw, Mapping) or type(raw.get("source_frame")) is not int or raw.get("source_frame") != frame:
            raise RouteError(f"EDITORIAL_SAMPLE_ASSERTION_FRAME_INVALID:{ordinal}:{frame}")
        state = raw.get("expected_editorial_state")
        if not isinstance(state, Mapping):
            raise RouteError(f"EDITORIAL_SAMPLE_STATE_MISSING:{ordinal}:{frame}")
        active_phases = []
        for phase_row in phase_ranges:
            if not isinstance(phase_row, Mapping):
                raise RouteError(f"ENVELOPE_PHASE_RANGE_ROW_INVALID:{ordinal}")
            start = phase_row.get("start_frame")
            end = phase_row.get("end_frame")
            phase = str(phase_row.get("phase", ""))
            if type(start) is not int or type(end) is not int or end < start or phase not in expected_phase_order:
                raise RouteError(f"ENVELOPE_PHASE_RANGE_INVALID:{ordinal}")
            if start <= frame < end:
                active_phases.append(phase)
        if len(active_phases) != 1:
            raise RouteError(f"SAMPLE_FRAME_NOT_IN_EXACTLY_ONE_PHASE:{ordinal}:{frame}")
        phase = active_phases[0]
        header = state.get("header_active")
        footer = state.get("footer_active")
        if type(header) is not bool or type(footer) is not bool:
            raise RouteError(f"EDITORIAL_SAMPLE_REGION_STATE_INVALID:{ordinal}:{frame}")
        if state.get("reserved_header_background") != "OPAQUE_BLACK" or state.get("reserved_footer_background") != "OPAQUE_BLACK" or state.get("inactive_region_text_and_rule") != "HIDDEN":
            raise RouteError(f"EDITORIAL_SAMPLE_RESERVED_REGION_ASSERTION_INVALID:{ordinal}:{frame}")

        expected_visible: list[str] = []
        for name in ("title", "subtitle", "call_to_action"):
            field = field_map[name]
            if field.get("disposition") != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
                continue
            ranges = field.get("source_frame_ranges", [])
            if not isinstance(ranges, list):
                raise RouteError(f"EDITORIAL_FIELD_FRAME_RANGES_INVALID:{ordinal}:{name}")
            if any(isinstance(r, Mapping) and type(r.get("start_frame")) is int and type(r.get("end_frame")) is int
                   and r["start_frame"] <= frame < r["end_frame"] for r in ranges):
                expected_visible.append(name)
        visible = state.get("visible_fields")
        if not isinstance(visible, list) or visible != expected_visible:
            raise RouteError(f"EDITORIAL_SAMPLE_VISIBLE_FIELDS_DIFFER_FROM_FIELD_CONTRACT:{ordinal}:{frame}")
        if any(x in visible for x in ("player_name", "challenge_label", "language")):
            raise RouteError(f"EDITORIAL_SAMPLE_BLOCKED_FIELD_VISIBLE:{ordinal}:{frame}")

        expected_header = phase == "HOOK"
        expected_footer = phase == "CTA"
        expected_owner = "D_C11C_SHARED_FOOTER" if expected_footer else "C_CHALLENGE_PRESENTATION_UI"
        if header is not expected_header or footer is not expected_footer or state.get("native_cta_owner") != expected_owner:
            raise RouteError(f"EDITORIAL_SAMPLE_PHASE_OR_OWNER_MISMATCH:{ordinal}:{frame}")
        assertions.append({"source_frame": frame, "phase": phase, "header_active": header,
                           "footer_active": footer, "visible_fields": list(visible),
                           "native_cta_owner": expected_owner})
    return assertions

def build_invocations(root: Path, upstream_plan: Mapping[str, Any]) -> list[dict[str, Any]]:
    raw = upstream_plan.get("future_invocations")
    editorial = upstream_plan.get("editorial_assertion_matrix", {})
    editorial_rows_raw = editorial.get("rows") if isinstance(editorial, Mapping) else None
    if not isinstance(raw, list) or len(raw) != 18 or not isinstance(editorial_rows_raw, list) or len(editorial_rows_raw) != 18:
        raise RouteError("FUTURE_INVOCATIONS_OR_EDITORIAL_MATRIX_INVALID")
    editorial_by_key: dict[tuple[str, str], Mapping[str, Any]] = {}
    for row in editorial_rows_raw:
        if not isinstance(row, Mapping):
            raise RouteError("EDITORIAL_MATRIX_ROW_NOT_OBJECT")
        key = (str(row.get("selector", "")), str(row.get("variant", "")))
        if key in editorial_by_key or key[0] not in SELECTORS or key[1] not in VARIANTS:
            raise RouteError("EDITORIAL_MATRIX_DUPLICATE_OR_UNKNOWN_ROW")
        editorial_by_key[key] = row
    result: list[dict[str, Any]] = []
    expected_order = [(selector, variant) for selector in SELECTORS for variant in VARIANTS]
    total_samples = 0
    canonical_by_selector: dict[str, tuple[str, str]] = {}
    projections_by_selector: dict[str, set[str]] = {selector: set() for selector in SELECTORS}
    row_ids_by_selector: dict[str, set[str]] = {selector: set() for selector in SELECTORS}
    for ordinal, (item, expected) in enumerate(zip(raw, expected_order), start=1):
        if not isinstance(item, Mapping):
            raise RouteError(f"INVOCATION_{ordinal}_NOT_OBJECT")
        selector = str(item.get("selector", ""))
        variant = str(item.get("variant", ""))
        if (selector, variant) != expected:
            raise RouteError(f"INVOCATION_ORDER_OR_IDENTITY_INVALID:{ordinal}:{selector}:{variant}")
        row_id = str(item.get("row_id", ""))
        target_id = str(item.get("target_id", ""))
        projection_sha = str(item.get("visual_projection_sha256", ""))
        if not row_id or not target_id or not SHA_RE.fullmatch(projection_sha):
            raise RouteError(f"INVOCATION_ROW_TARGET_OR_PROJECTION_INVALID:{ordinal}")
        samples = item.get("sample_frames")
        if not isinstance(samples, list) or not samples or any(type(x) is not int or x < 0 for x in samples) or len(set(samples)) != len(samples):
            raise RouteError(f"INVOCATION_SAMPLE_SET_INVALID:{ordinal}")
        if len(samples) != int(item.get("sample_count", -1)) or int(item.get("capture_count", -1)) != len(samples) * 2:
            raise RouteError(f"INVOCATION_SAMPLE_CARDINALITY_INVALID:{ordinal}")
        if item.get("capture_pairs_per_sample") != ["NATIVE_PRE_D", "COMPOSED_POST_D"]:
            raise RouteError(f"INVOCATION_CAPTURE_ORDER_INVALID:{ordinal}")
        canonical = resolve_and_verify_reference(root, item.get("canonical_definition"), f"CANONICAL_CONFIG_{ordinal}", require_sidecar=False, require_declared_sha=True)
        envelope = resolve_and_verify_reference(root, item.get("envelope"), f"D_ENVELOPE_{ordinal}", require_sidecar=True, require_declared_sha=True)
        config_path = resolve_inside(root, canonical["path"])
        env_path = resolve_inside(root, envelope["path"])
        try:
            config_data = json.loads(config_path.read_text(encoding="utf-8"))
            envelope_data = json.loads(env_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise RouteError(f"INVOCATION_CONFIG_OR_ENVELOPE_JSON_INVALID:{ordinal}") from exc
        if not isinstance(config_data, Mapping) or not isinstance(envelope_data, Mapping):
            raise RouteError(f"INVOCATION_CONFIG_OR_ENVELOPE_ROOT_INVALID:{ordinal}")
        config_selector = str(config_data.get("challenge_id", config_data.get("id", "")))
        if config_selector != selector or envelope_data.get("challenge_id") != selector:
            raise RouteError(f"INVOCATION_CONFIG_ENVELOPE_SELECTOR_MISMATCH:{ordinal}")
        if (envelope_data.get("schema") != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1"
                or envelope_data.get("status") != "PREPARED_E1_NOT_DISPATCHED"
                or envelope_data.get("content_type") != "challenges"):
            raise RouteError(f"INVOCATION_ENVELOPE_IDENTITY_INVALID:{ordinal}")
        env_timebase = envelope_data.get("source_timebase", {})
        total_frames = int(env_timebase.get("total_frames", 0)) if isinstance(env_timebase, Mapping) else 0
        if total_frames <= 0 or env_timebase.get("fps") != 60 or any(frame >= total_frames for frame in samples):
            raise RouteError(f"INVOCATION_SAMPLE_OUTSIDE_ENVELOPE_TIMEBASE:{ordinal}")
        phase_ranges = envelope_data.get("source_phase_ranges")
        if not isinstance(phase_ranges, list) or not phase_ranges:
            raise RouteError(f"INVOCATION_ENVELOPE_PHASE_RANGES_MISSING:{ordinal}")
        phase_cursor = 0
        for phase_row in phase_ranges:
            if not isinstance(phase_row, Mapping):
                raise RouteError(f"INVOCATION_ENVELOPE_PHASE_RANGE_INVALID:{ordinal}")
            if (type(phase_row.get("start_frame")) is not int or type(phase_row.get("end_frame")) is not int
                    or phase_row.get("start_frame") != phase_cursor or phase_row.get("end_frame") < phase_cursor
                    or phase_row.get("end_frame") > total_frames or phase_row.get("timebase") != "SOURCE_FPS_HALF_OPEN"):
                raise RouteError(f"INVOCATION_ENVELOPE_PHASE_RANGE_INVALID:{ordinal}")
            phase_cursor = phase_row.get("end_frame")
        if phase_cursor != total_frames:
            raise RouteError(f"INVOCATION_ENVELOPE_PHASE_RANGE_COVERAGE_INVALID:{ordinal}")
        intent = envelope_data.get("e1_intent", {})
        if not isinstance(intent, Mapping) or intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
            raise RouteError(f"INVOCATION_NESTED_INTENT_STATUS_INVALID:{ordinal}")
        seed_domains = intent.get("seed_domains", {}) if isinstance(intent, Mapping) else {}
        music_seed_actual = seed_domains.get("music", {}).get("value") if isinstance(seed_domains, Mapping) and isinstance(seed_domains.get("music"), Mapping) else None
        music_contract = intent.get("music_contract", {}) if isinstance(intent, Mapping) else {}
        if (music_seed_actual != MUSIC_SEEDS[variant] or music_contract.get("music_seed") != MUSIC_SEEDS[variant]
                or item.get("music_seed_metadata_only") != MUSIC_SEEDS[variant]
                or music_contract.get("engine_invoked") is not False or music_contract.get("audio_created") is not False):
            raise RouteError(f"INVOCATION_MUSIC_SEED_METADATA_MISMATCH:{ordinal}")
        matrix_row = editorial_by_key.get((selector, variant))
        if matrix_row is None:
            raise RouteError(f"EDITORIAL_MATRIX_ROW_MISSING:{selector}:{variant}")
        assertions = _sample_assertions_for_invocation(matrix_row, samples, phase_ranges, ordinal)
        total_samples += len(samples)
        canonical_identity = (canonical["path"], canonical["sha256"])
        if selector in canonical_by_selector and canonical_by_selector[selector] != canonical_identity:
            raise RouteError(f"CANONICAL_CONFIG_CHANGED_WITHIN_VARIANT_TRIPLET:{selector}")
        canonical_by_selector[selector] = canonical_identity
        projections_by_selector[selector].add(projection_sha)
        row_ids_by_selector[selector].add(row_id)
        result.append({
            "schema": "C11E-CHVIS190-INVOCATION-V1",
            "status": "PREPARED_NOT_EXECUTED",
            "run_id": str(upstream_plan.get("run_id", "")),
            "ordinal": ordinal,
            "selector": selector,
            "row_id": row_id,
            "target_id": target_id,
            "variant": variant,
            "canonical_config_path": canonical["path"],
            "canonical_config_sha256": canonical["sha256"],
            "canonical_config_sidecar_path": canonical["sidecar_path"],
            "canonical_config_sidecar_sha256": canonical["sidecar_sha256"],
            "envelope_path": envelope["path"],
            "envelope_sha256": envelope["sha256"],
            "envelope_sidecar_path": envelope["sidecar_path"],
            "envelope_sidecar_sha256": envelope["sidecar_sha256"],
            "sample_frames": samples,
            "sample_assertions": assertions,
            "sample_count": len(samples),
            "capture_pair_order": ["NATIVE_PRE_D", "COMPOSED_POST_D"],
            "capture_count": len(samples) * 2,
            "visual_projection_sha256": projection_sha,
            "music_seed_metadata_only": MUSIC_SEEDS[variant],
            "audio": 0,
            "d3": 0,
            "media": 0,
            "release_authority": "NONE"
        })
    if total_samples != 117:
        raise RouteError(f"TOTAL_SAMPLE_DESCRIPTORS_NOT_117:{total_samples}")
    for selector in SELECTORS:
        if len(projections_by_selector[selector]) != 1 or len(row_ids_by_selector[selector]) != 1:
            raise RouteError(f"TRIPLET_PROJECTION_OR_ROW_IDENTITY_MISMATCH:{selector}")
    if len(editorial_by_key) != 18:
        raise RouteError("EDITORIAL_MATRIX_NOT_EXACTLY_18_ROWS")
    return result

def validate_policy(root: Path) -> dict[str, Any]:
    path = resolve_inside(root, POLICY_REL)
    digest = sha256_file(path)
    if digest != POLICY_SHA256:
        raise RouteError("CHVIS190_POLICY_SHA256_MISMATCH")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != "C11E-E6-CHALLENGE-VISUAL-PIXEL-CAPTURE-POLICY-PROPOSAL-V1" or data.get("status") != "TEST_ONLY_CANDIDATE_REQUIRES_SEPARATE_RUNTIME_AUTHORIZATION":
        raise RouteError("CHVIS190_POLICY_IDENTITY_INVALID")
    if data.get("execution_authority", {}).get("runtime_authorized") is not False or data.get("execution_authority", {}).get("separate_one_shot_operator_authorization_required") is not True:
        raise RouteError("CHVIS190_POLICY_RUNTIME_AUTHORITY_INVALID")
    for key in ("audio", "d3", "ffmpeg", "ffprobe", "mux", "encode", "media_production", "dispatch"):
        if data.get("execution_authority", {}).get(key) != 0:
            raise RouteError(f"CHVIS190_POLICY_PROHIBITED_EXECUTION_NOT_ZERO:{key}")
    scope = data.get("scope", {})
    if scope.get("process_count") != 18 or scope.get("max_concurrency") != 1 or scope.get("sample_frame_descriptors") != 117 or scope.get("png_captures") != 234:
        raise RouteError("CHVIS190_POLICY_COUNTS_INVALID")
    if scope.get("selectors") != list(SELECTORS) or scope.get("top_level_rows") != 6 or scope.get("nested_probes") != 18:
        raise RouteError("CHVIS190_POLICY_SELECTOR_SCOPE_INVALID")
    capture = data.get("capture_protocol", {})
    if capture.get("per_sample_order") != ["NATIVE_PRE_D", "COMPOSED_POST_D"] or capture.get("source_canvas") != {"width": 540, "height": 960}:
        raise RouteError("CHVIS190_POLICY_CAPTURE_PROTOCOL_INVALID")
    if data.get("integration", {}).get("headless") is not False or data.get("integration", {}).get("validate_only") is not False:
        raise RouteError("CHVIS190_POLICY_RENDER_MODE_INVALID")
    if data.get("output_allowlist", {}).get("root") != RUNTIME_OUTPUT_REL or data.get("output_allowlist", {}).get("expected_png_files") != 234:
        raise RouteError("CHVIS190_POLICY_OUTPUT_ALLOWLIST_INVALID")
    return {"path": POLICY_REL, "bytes": path.stat().st_size, "sha256": digest}

def validate_sources(root: Path, upstream: Any) -> dict[str, Any]:
    protected = [upstream.verify_pin(root, pin) for pin in upstream.PROTECTED_PINS]
    route = [upstream.verify_pin(root, pin) for pin in upstream.ROUTE_PINS]
    if len(protected) != 24 or len(route) != 16:
        raise RouteError("SOURCE_PIN_CARDINALITY_INVALID")
    for rel, expected in ((CONSUMER_REL, None), (CONTROLLER_REL, None), (SCENE_REL, None)):
        p = resolve_inside(root, rel)
        if p.stat().st_size <= 0:
            raise RouteError(f"NEW_SOURCE_EMPTY:{rel}")
    return {"protected_pins": protected, "route_pins": route, "counts": {"protected": 24, "route": 16}}

def prepare_records(root: Path, run_id: str, upstream: dict[str, Any], invocations: list[dict[str, Any]], policy: dict[str, Any], sources: dict[str, Any], now: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    descriptor_rows = []
    descriptors = []
    requests = []
    # Descriptor files are bound to the exact plan SHA after the plan bytes are frozen.
    for item in invocations:
        ordinal = int(item["ordinal"])
        desc_path = f"INVOCATION_{ordinal:03d}.json"
        auth_path = f"AUTHORIZATION_REQUEST_{ordinal:03d}.json"
        descriptor_rows.append({"ordinal": ordinal, "selector": item["selector"], "variant": item["variant"], "path": desc_path, "status": "PREPARED_NOT_EXECUTED"})
        descriptors.append((desc_path, item))
        requests.append((auth_path, ordinal, desc_path))
    plan = {
        "schema": "C11E-CHVIS190-PREPARE-ONLY-PLAN-V1",
        "status": "PASS_D_OWNED_PIXEL_CAPTURE_ROUTE_PREPARE_ONLY_RUNTIME_HELD",
        "run_id": run_id,
        "created_utc": now,
        "upstream_chvis180": {"run_id": upstream["run_id"], "marker": upstream["marker"], "plan": upstream["plan"], "report": upstream["report"], "receipt": upstream["receipt"]},
        "policy": policy,
        "scope": {"rows": 6, "nested_probes": 18, "invocation_processes": 18, "max_concurrency": 1, "sample_frame_descriptors": 117, "capture_pairs": 117, "png_images": 234},
        "selectors": list(SELECTORS),
        "variants": list(VARIANTS),
        "invocation_descriptors": descriptor_rows,
        "source_evidence": {"protected_pins": sources["protected_pins"], "route_pins": sources["route_pins"], "counts": sources["counts"]},
        "integration": {"scene": "res://" + SCENE_REL, "base_scene": "res://Main.tscn", "base_script": "res://GeneradorMaestro.gd", "base_script_mutated": False, "controller": "res://" + CONTROLLER_REL, "consumer": "res://" + CONSUMER_REL, "overrides": ["_configure_c11e_live_editorial_consumer", "_apply_c11e_live_editorial_after_native_bind", "_process_audio_export_pipeline"], "legacy_e4a_scope_preserved": "CHALLENGE_004_ONLY"},
        "capture_protocol": {"order": ["NATIVE_PRE_D", "COMPOSED_POST_D"], "signal": "RenderingServer.frame_post_draw", "readback": "ViewportTexture.get_image", "process_pause_between_captures": 1, "source_canvas": {"width": 540, "height": 960}, "body_region": {"x": 0, "y": 144, "width": 540, "height": 672}, "header_region": {"x": 0, "y": 0, "width": 540, "height": 144}, "footer_region": {"x": 0, "y": 816, "width": 540, "height": 144}, "assertions": ["BODY_PIXELS_IDENTICAL_PRE_D_VS_POST_D", "HEADER_FOOTER_EDGE_SAMPLES_OPAQUE_BLACK", "EXACT_HALF_OPEN_ENVELOPE_VISIBILITY", "PLAYER_NAME_CHALLENGE_LABEL_NOT_DRAWN", "LANGUAGE_METADATA_ONLY", "NATIVE_CTA_OWNER_MEASURED"]},
        "runtime_authority": {"status": "HELD_REQUIRES_SEPARATE_ONE_SHOT_OPERATOR_AUTHORIZATION", "runtime_authorized": False, "godot_path": None, "godot_version": None, "godot_executable_sha256": None, "exact_argv": "MUST_BE_REVIEWED_AND_BOUND_PER_INVOCATION", "timeout_seconds": 180, "timeout_status": "PROPOSED_DEFAULT_NOT_APPROVED", "failure_policy": "STOP_FIRST_FAILURE", "process_count": 18, "max_concurrency": 1},
        "music_boundary": {"engine": "D3_V5", "profile": "challenge_8bit_v1", "tempo_bpm": None, "duration_policy": None, "engine_invoked": False, "audio_created": False, "operator_decisions_pending": ["TEMPO_BPM", "MUSIC_DURATION_POLICY"]},
        "layout_boundary": {"logical_canvas": {"width": 540, "height": 960}, "header": {"x": 0, "y": 0, "width": 540, "height": 144}, "body": {"x": 0, "y": 144, "width": 540, "height": 672}, "footer": {"x": 0, "y": 816, "width": 540, "height": 144}, "delivery_720x1280": "POST_CAPTURE_RELATION_NOT_MEASURED", "master_1080x1920": "NOT_VERIFIED_DO_NOT_APPLY", "safe_area": "UNKNOWN", "cta_geometry": "UNKNOWN", "typography": "OBSERVED_C11C_METRICS_NOT_NEW_POLICY", "asset_fit_crop": "UNKNOWN"},
        "editorial_boundary": {"title_subtitle": "HEADER_HOOK_HALF_OPEN_FROM_EXACT_ENVELOPE", "call_to_action": "FOOTER_CTA_HALF_OPEN_FROM_EXACT_ENVELOPE", "player_name": "BLOCKED_NOT_DRAWN", "challenge_label": "BLOCKED_NOT_DRAWN", "language": "METADATA_ONLY_NOT_DRAWN", "empty_zero_width": "SUPPRESS_NO_FALLBACK", "d9_9_production_policy": "NOT_APPROVED"},
        "execution": {"godot": 0, "renderer": 0, "pixels": 0, "png": 0, "d3": 0, "audio": 0, "ffmpeg": 0, "ffprobe": 0, "mux": 0, "encode": 0, "media": 0, "dispatch": 0, "runtime_authorized": False},
        "governance": {"e6_accepted": "0/18", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"}
    }
    return plan, descriptors, requests

def write_exclusive(path: Path, raw: bytes) -> tuple[int, str, str]:
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    digest = sha256_bytes(raw)
    side_raw = f"{digest}  {path.name}\n".encode("ascii")
    fd2 = os.open(Path(str(path) + ".sha256"), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd2, "wb") as f:
        f.write(side_raw)
        f.flush()
        os.fsync(f.fileno())
    return len(raw), digest, sha256_bytes(side_raw)

def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CHVIS190 D-owned visual pixel capture PREPARE_ONLY")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args(argv)
    root = Path(args.project_root).resolve()
    if os.name == "nt" and str(root).casefold() != ACTIVE_ROOT.casefold():
        raise RouteError("ACTIVE_PROJECT_ROOT_MISMATCH")
    upstream_helper = load_upstream_module(root)
    for rel in (CONSUMER_REL, CONTROLLER_REL, SCENE_REL, POLICY_REL):
        resolve_inside(root, rel)
    sources = validate_sources(root, upstream_helper)
    policy = validate_policy(root)
    upstream = load_unique_upstream_run(root)
    v174 = upstream_helper.audit_v174(root)
    if v174.get("status") != "PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD":
        raise RouteError("V174_PREDECESSOR_NOT_PASS")
    invocations = build_invocations(root, upstream["plan_data"])
    runtime_root = resolve_inside(root, RUNTIME_OUTPUT_REL, must_exist=False)
    if runtime_root.exists() or runtime_root.is_symlink():
        raise RouteError("RUNTIME_OUTPUT_ROOT_ALREADY_EXISTS_NO_REPEAT")
    outroot = resolve_inside(root, OUTPUT_REL.as_posix(), must_exist=False)
    if outroot.exists() or outroot.is_symlink():
        raise RouteError("PREPARE_OUTPUT_ROOT_ALREADY_EXISTS_NO_REPEAT")

    now = datetime.now(timezone.utc).isoformat()
    run_id = RUN_PREFIX + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    run_dir_rel = OUTPUT_REL / run_id

    # The binding hash is deliberately computed over the plan core BEFORE
    # descriptor hashes are attached. This avoids a circular self-hash while
    # still binding every descriptor and pending authorization request to one
    # immutable plan content digest.
    plan_core = {
        "schema": "C11E-CHVIS190-PREPARE-ONLY-PLAN-V1",
        "status": "PASS_D_OWNED_PIXEL_CAPTURE_ROUTE_PREPARE_ONLY_RUNTIME_HELD",
        "run_id": run_id,
        "created_utc": now,
        "upstream_chvis180": {"run_id": upstream["run_id"], "marker": upstream["marker"], "plan": upstream["plan"], "report": upstream["report"], "receipt": upstream["receipt"]},
        "upstream_v174": v174,
        "policy": policy,
        "scope": {"rows": 6, "nested_probes": 18, "invocation_processes": 18, "max_concurrency": 1, "sample_frame_descriptors": 117, "capture_pairs": 117, "png_images": 234},
        "selectors": list(SELECTORS),
        "variants": list(VARIANTS),
        "invocation_descriptor_paths": [f"INVOCATION_{i:03d}.json" for i in range(1, 19)],
        "authorization_request_paths": [f"AUTHORIZATION_REQUEST_{i:03d}.json" for i in range(1, 19)],
        "run_directory": run_dir_rel.as_posix(),
        "source_evidence": {"protected_pins": sources["protected_pins"], "route_pins": sources["route_pins"], "counts": sources["counts"]},
        "integration": {"scene": "res://" + SCENE_REL, "base_scene": "res://Main.tscn", "base_script": "res://GeneradorMaestro.gd", "base_script_mutated": False, "controller": "res://" + CONTROLLER_REL, "consumer": "res://" + CONSUMER_REL, "overrides": ["_configure_c11e_live_editorial_consumer", "_apply_c11e_live_editorial_after_native_bind", "_process_audio_export_pipeline"], "legacy_e4a_scope_preserved": "CHALLENGE_004_ONLY"},
        "capture_protocol": {"order": ["NATIVE_PRE_D", "COMPOSED_POST_D"], "signal": "RenderingServer.frame_post_draw", "readback": "ViewportTexture.get_image", "process_pause_between_captures": 1, "source_canvas": {"width": 540, "height": 960}, "body_region": {"x": 0, "y": 144, "width": 540, "height": 672}, "header_region": {"x": 0, "y": 0, "width": 540, "height": 144}, "footer_region": {"x": 0, "y": 816, "width": 540, "height": 144}, "assertions": ["BODY_PIXELS_IDENTICAL_PRE_D_VS_POST_D", "HEADER_FOOTER_EDGE_SAMPLES_OPAQUE_BLACK", "EXACT_HALF_OPEN_ENVELOPE_VISIBILITY", "PLAYER_NAME_CHALLENGE_LABEL_NOT_DRAWN", "LANGUAGE_METADATA_ONLY", "NATIVE_CTA_OWNER_MEASURED"]},
        "runtime_authority": {"status": "HELD_REQUIRES_SEPARATE_ONE_SHOT_OPERATOR_AUTHORIZATION", "runtime_authorized": False, "godot_path": None, "godot_version": None, "godot_executable_sha256": None, "exact_argv": "MUST_BE_REVIEWED_AND_BOUND_PER_INVOCATION", "timeout_seconds": 180, "timeout_status": "PROPOSED_DEFAULT_NOT_APPROVED", "failure_policy": "STOP_FIRST_FAILURE", "process_count": 18, "max_concurrency": 1},
        "music_boundary": {"engine": "D3_V5", "profile": "challenge_8bit_v1", "tempo_bpm": None, "duration_policy": None, "engine_invoked": False, "audio_created": False, "operator_decisions_pending": ["TEMPO_BPM", "MUSIC_DURATION_POLICY"]},
        "layout_boundary": {"logical_canvas": {"width": 540, "height": 960}, "header": {"x": 0, "y": 0, "width": 540, "height": 144}, "body": {"x": 0, "y": 144, "width": 540, "height": 672}, "footer": {"x": 0, "y": 816, "width": 540, "height": 144}, "delivery_720x1280": "POST_CAPTURE_RELATION_NOT_MEASURED", "master_1080x1920": "NOT_VERIFIED_DO_NOT_APPLY", "safe_area": "UNKNOWN", "cta_geometry": "UNKNOWN", "typography": "OBSERVED_C11C_METRICS_NOT_NEW_POLICY", "asset_fit_crop": "UNKNOWN"},
        "editorial_boundary": {"title_subtitle": "HEADER_HOOK_HALF_OPEN_FROM_EXACT_ENVELOPE", "call_to_action": "FOOTER_CTA_HALF_OPEN_FROM_EXACT_ENVELOPE", "player_name": "BLOCKED_NOT_DRAWN", "challenge_label": "BLOCKED_NOT_DRAWN", "language": "METADATA_ONLY_NOT_DRAWN", "empty_zero_width": "SUPPRESS_NO_FALLBACK", "d9_9_production_policy": "NOT_APPROVED"},
        "execution": {"godot": 0, "renderer": 0, "pixels": 0, "png": 0, "d3": 0, "audio": 0, "ffmpeg": 0, "ffprobe": 0, "mux": 0, "encode": 0, "media": 0, "dispatch": 0, "runtime_authorized": False},
        "governance": {"e6_accepted": "0/18", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"}
    }
    plan_binding_sha = sha256_bytes(canonical_json_bytes(plan_core))

    descriptor_files: list[tuple[str, bytes]] = []
    authorization_files: list[tuple[str, bytes]] = []
    descriptor_rows: list[dict[str, Any]] = []
    for item in invocations:
        ordinal = int(item["ordinal"])
        descriptor = dict(item)
        descriptor["plan_binding_sha256"] = plan_binding_sha
        descriptor["output_relative_path"] = f"{RUNTIME_OUTPUT_REL}/{run_id}/{ordinal:03d}_{item['selector']}_{item['variant']}"
        desc_name = f"INVOCATION_{ordinal:03d}.json"
        desc_raw = canonical_json_bytes(descriptor)
        desc_sha = sha256_bytes(desc_raw)
        desc_side_sha = sha256_bytes(f"{desc_sha}  {desc_name}\n".encode("ascii"))
        descriptor_files.append((desc_name, desc_raw))
        descriptor_rows.append({"ordinal": ordinal, "selector": item["selector"], "variant": item["variant"], "path": desc_name, "bytes": len(desc_raw), "sha256": desc_sha, "sidecar_sha256": desc_side_sha})

    plan = dict(plan_core)
    plan["plan_binding_sha256"] = plan_binding_sha
    plan["invocation_descriptors"] = descriptor_rows
    plan_raw = canonical_json_bytes(plan)
    plan_file_sha = sha256_bytes(plan_raw)

    # Pending requests reference the final plan-file SHA as well as the
    # non-circular core binding SHA embedded in every descriptor.
    for ordinal, desc_name, desc_raw in (
        (int(row["ordinal"]), str(row["path"]), next(raw for name, raw in descriptor_files if name == str(row["path"])))
        for row in descriptor_rows
    ):
        desc_sha = sha256_bytes(desc_raw)
        request = {
            "schema": "C11E-CHVIS190-RUNTIME-AUTHORIZATION-REQUEST-V1",
            "status": "PENDING_OPERATOR_AUTHORIZATION",
            "runtime_authorized": False,
            "run_id": run_id,
            "project_root": ACTIVE_ROOT,
            "invocation_ordinal": ordinal,
            "invocation_descriptor_path": desc_name,
            "invocation_sha256": desc_sha,
            "plan_path": "PLAN_V1.json",
            "plan_sha256": plan_file_sha,
            "plan_binding_sha256": plan_binding_sha,
            "policy_path": policy["path"],
            "policy_sha256": policy["sha256"],
            "godot_executable_path": None,
            "godot_version": None,
            "godot_executable_sha256": None,
            "exact_argv": None,
            "output_root": RUNTIME_OUTPUT_REL,
            "output_relative_path": f"{RUNTIME_OUTPUT_REL}/{run_id}/{ordinal:03d}_{descriptor_rows[ordinal-1]['selector']}_{descriptor_rows[ordinal-1]['variant']}",
            "timeout_seconds": 180,
            "authorization_text": None,
            "timeout_requires_operator_approval": True,
            "timeout_operator_approved": False,
            "failure_policy": "STOP_FIRST_FAILURE",
            "process_count": 18,
            "max_concurrency": 1,
            "audio": 0, "d3": 0, "ffmpeg": 0, "ffprobe": 0, "mux": 0, "encode": 0, "media": 0, "dispatch": 0,
            "release_authority": "NONE"
        }
        auth_name = f"AUTHORIZATION_REQUEST_{ordinal:03d}.json"
        authorization_files.append((auth_name, canonical_json_bytes(request)))

    authorization_request_refs = [
        make_sidecar_bound_reference(name, raw, "PENDING_OPERATOR_AUTHORIZATION")
        for name, raw in authorization_files
    ]

    report = {
        "schema": "C11E-CHVIS190-PREPARE-ONLY-REPORT-V1",
        "status": plan["status"],
        "run_id": run_id,
        "plan": {"path": "PLAN_V1.json", "bytes": len(plan_raw), "sha256": plan_file_sha, "sidecar_sha256": sha256_bytes(f"{plan_file_sha}  PLAN_V1.json\n".encode("ascii"))},
        "plan_binding_sha256": plan_binding_sha,
        "invocation_descriptors": descriptor_rows,
        "authorization_requests": authorization_request_refs,
        "authorization_request_count": len(authorization_request_refs),
        "authorization_request_manifest_sha256": sha256_bytes(canonical_json_bytes(authorization_request_refs)),
        "counts": plan["scope"],
        "governance": plan["governance"],
        "execution": plan["execution"]
    }
    report_raw = canonical_json_bytes(report)
    report_sha = sha256_bytes(report_raw)
    report_side_sha = sha256_bytes(f"{report_sha}  REPORT_V1.json\n".encode("ascii"))
    marker = {"schema": "C11E-CHVIS190-PREPARE-ONLY-MARKER-V1", "run_id": run_id, "status": "CREATED_PREPARE_ONLY_NO_RUNTIME_AUTHORIZATION", "created_utc": now, "godot": False, "pixels": False, "audio": False, "media": False, "release_authority": "NONE"}
    marker_raw = canonical_json_bytes(marker)
    receipt = {
        "schema": "C11E-CHVIS190-PREPARE-ONLY-RECEIPT-V1",
        "status": plan["status"],
        "run_id": run_id,
        "plan": {"path": "PLAN_V1.json", "bytes": len(plan_raw), "sha256": plan_file_sha, "sidecar_sha256": sha256_bytes(f"{plan_file_sha}  PLAN_V1.json\n".encode("ascii"))},
        "report": {"path": "REPORT_V1.json", "bytes": len(report_raw), "sha256": report_sha, "sidecar_sha256": report_side_sha},
        "marker": {"path": (OUTPUT_REL / MARKER_NAME).as_posix(), "sha256": sha256_bytes(marker_raw)},
        "descriptor_count": 18,
        "authorization_requests": 18,
        "authorization_request_manifest_sha256": sha256_bytes(canonical_json_bytes(authorization_request_refs)),
        "plan_binding_sha256": plan_binding_sha,
        "runtime_authorized": False,
        "execution": plan["execution"],
        "governance": plan["governance"]
    }
    receipt_raw = canonical_json_bytes(receipt)

    # Check every intended output is absent before the first write.
    run_dir = root / run_dir_rel
    if run_dir.exists() or run_dir.is_symlink():
        raise RouteError("RUN_OUTPUT_DIRECTORY_ALREADY_EXISTS_NO_REPEAT")
    outroot.mkdir(parents=True, exist_ok=False)
    marker_path = outroot / MARKER_NAME
    write_exclusive(marker_path, marker_raw)
    run_dir.mkdir(exist_ok=False)
    try:
        _, written_plan_sha, _ = write_exclusive(run_dir / "PLAN_V1.json", plan_raw)
        _, written_report_sha, _ = write_exclusive(run_dir / "REPORT_V1.json", report_raw)
        for name, raw in descriptor_files:
            write_exclusive(run_dir / name, raw)
        for name, raw in authorization_files:
            write_exclusive(run_dir / name, raw)
        if len(authorization_request_refs) != 18:
            raise RouteError("AUTHORIZATION_REQUEST_REFERENCE_CARDINALITY_INVALID")
        for ref in authorization_request_refs:
            auth_path = run_dir / str(ref["path"])
            auth_sidecar_path = Path(str(auth_path) + ".sha256")
            if not auth_path.is_file() or auth_path.stat().st_size != int(ref["bytes"]) or sha256_file(auth_path) != str(ref["sha256"]):
                raise RouteError("AUTHORIZATION_REQUEST_POST_WRITE_REHASH_MISMATCH:" + str(ref["path"]))
            side_line = auth_sidecar_path.read_text(encoding="ascii").strip()
            if side_line != f"{ref['sha256']}  {auth_path.name}" or sha256_file(auth_sidecar_path) != str(ref["sidecar_sha256"]):
                raise RouteError("AUTHORIZATION_REQUEST_SIDECAR_POST_WRITE_REHASH_MISMATCH:" + str(ref["path"]))
        _, written_receipt_sha, _ = write_exclusive(run_dir / "RECEIPT_V1.json", receipt_raw)
        for path, digest in ((run_dir / "PLAN_V1.json", written_plan_sha), (run_dir / "REPORT_V1.json", written_report_sha), (run_dir / "RECEIPT_V1.json", written_receipt_sha)):
            if sha256_file(path) != digest:
                raise RouteError(f"POST_WRITE_REHASH_MISMATCH:{path.name}")
        print("CHVIS190_STATUS=" + plan["status"])
        print("CHVIS190_RUN_ID=" + run_id)
        print("CHVIS190_ROWS=6; PROBES=18; INVOCATIONS=18; SAMPLES=117; PNG_PLANNED=234")
        print("CHVIS190_SOURCE_PINS=24/24; ROUTE_SOURCES=16/16")
        print("CHVIS190_INVOCATION_DESCRIPTORS=18/18_WITH_SIDECARS; AUTHORIZATION_REQUESTS=18/18_PENDING_WITH_SIDECARS")
        print("CHVIS190_AUTHORIZATION_REQUEST_FILES=18/18_REHASHED_AND_SIDECAR_LINKED")
        print("CHVIS190_PLAN_BINDING_SHA256=" + plan_binding_sha)
        print("CHVIS190_RUNTIME=0; GODOT=0; RENDERER=0; PIXELS=0; D3=0; AUDIO=0; MEDIA=0")
        print("CHVIS190_PLAN=" + str(run_dir / "PLAN_V1.json")); print("CHVIS190_PLAN_SHA256=" + written_plan_sha)
        print("CHVIS190_REPORT=" + str(run_dir / "REPORT_V1.json")); print("CHVIS190_REPORT_SHA256=" + written_report_sha)
        print("CHVIS190_RECEIPT=" + str(run_dir / "RECEIPT_V1.json")); print("CHVIS190_RECEIPT_SHA256=" + written_receipt_sha)
        print("CHVIS190_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_AUDIO_MEDIA_ZERO_RELEASE_NONE")
    except Exception:
        # Preserve the single-use marker and partial files for forensics; do not auto-rerun.
        raise
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RouteError as exc:
        print("CHVIS190_ERROR=" + str(exc), file=sys.stderr)
        raise SystemExit(2)
