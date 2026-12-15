"""Smoke18 Matrix V5 D9.10 D-only semantic composition consumer V1.

This is a versioned downstream extension over the existing D9.9/D9.10 chain.
It consumes a validated bridge record, D-only adapter envelope, renderer-binding
preview, logical composition plan, Matrix V5 row and D9.11 field-window proposal.
It emits only a deterministic semantic composition-binding request. It does
not import Qt/QImage, inspect pixels, decode media, launch Godot, call a renderer,
write artifacts, generate audio, mux, dispatch, or change C11-C.
"""
from __future__ import annotations

import copy
import hashlib
import json
from collections.abc import Mapping
from pathlib import Path, PureWindowsPath
from typing import Any

from d_render_adapter import validate_d_only_adapter_envelope
from d_renderer_candidate import validate_renderer_binding_preview
from d_renderer_logical_composition import validate_logical_composition_plan

CONTRACT_REL = Path("definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json")
MATRIX_FILE_SHA256 = "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f"
MATRIX_INTERNAL_SHA256 = "7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9"
OUTPUT_SCHEMA = "C11E-SMOKE18-D9.10-D-ONLY-COMPOSITION-BINDING-V1"
OUTPUT_STATUS = "PREPARATION_ONLY_D_ONLY_COMPOSITION_BINDING_NOT_RENDERER_INPUT"


class Smoke18DOnlyConsumerError(ValueError):
    """Raised when any Smoke18 D-only binding input violates its pinned contract."""


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonical(value[k]) for k in sorted(value, key=lambda x: str(x))}
    if isinstance(value, (list, tuple)):
        return [_canonical(x) for x in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha_file(path: Path) -> str:
    if not path.is_file():
        raise Smoke18DOnlyConsumerError(f"Pinned source file is missing: {path}")
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Smoke18DOnlyConsumerError(f"Cannot read required JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise Smoke18DOnlyConsumerError(f"Expected a JSON object at {path}")
    return value


def _root(project_root: Path | str | None) -> Path:
    if project_root is None:
        return Path(__file__).resolve().parents[3]
    return Path(project_root).resolve()


def _load_contract(root: Path, contract_path: Path | str | None = None) -> tuple[dict[str, Any], str]:
    path = Path(contract_path).resolve() if contract_path is not None else root / CONTRACT_REL
    contract = _read_json(path)
    if contract.get("schema") != "C11E-SMOKE18-D9.10-D-ONLY-COMPOSITION-CONSUMER-CONTRACT-V1":
        raise Smoke18DOnlyConsumerError("Smoke18 D9.10 consumer contract identity mismatch")
    if contract.get("schema_version") != "1.0":
        raise Smoke18DOnlyConsumerError("Unsupported Smoke18 D9.10 consumer contract version")
    matrix = contract.get("matrix", {})
    if matrix.get("file_sha256") != MATRIX_FILE_SHA256 or matrix.get("internal_identity_sha256") != MATRIX_INTERNAL_SHA256:
        raise Smoke18DOnlyConsumerError("Contract is not bound to the operator-confirmed Matrix V5 identity")
    if contract.get("status") != "OPERATOR_APPROVED_D_ONLY_CONSUMER_MAPPING_PREPARATION_ONLY_NOT_RENDERER_INPUT":
        raise Smoke18DOnlyConsumerError("Consumer contract status cannot claim renderer readiness")
    approval = contract.get("operator_approval")
    if not isinstance(approval, Mapping):
        raise Smoke18DOnlyConsumerError("Explicit operator mapping approval record is missing")
    if approval.get("authority") != "EXPLICIT_OPERATOR_APPROVAL_IN_CONVERSATION":
        raise Smoke18DOnlyConsumerError("Operator approval provenance mismatch")
    if sha256_json(approval) != contract.get("operator_approval_sha256"):
        raise Smoke18DOnlyConsumerError("Operator approval record SHA-256 mismatch")
    if approval.get("matrix_v5_file_sha256") != MATRIX_FILE_SHA256:
        raise Smoke18DOnlyConsumerError("Operator approval is not bound to Matrix V5")
    required_rules = {
        "UNKNOWN_AND_EMPTY_VALUES_ARE_NOT_VISIBLE",
        "LANGUAGE_IS_METADATA_ONLY",
        "CANONICAL_EDITORIAL_VALUES_AND_SHA256_PROVENANCE_ARE_PRESERVED",
        "NO_NATIVE_C11C_CONTENT_REMOVAL_OR_REPLACEMENT_EXCEPT_RESERVED_PRE_ROLL_TITLE_SLOT",
        "DRILL_END_CTA_FULL_NATIVE_FRAME_PASSTHROUGH",
        "LOOP_COLOR_UNDECLARED_NO_INFERENCE",
        "DRILL_STYLE_AND_PALETTE_ONLY_FROM_R6_CONTRACTS",
        "SOURCE_FRAMES_AND_NATIVE_MEDIA_IDENTITIES_PRESERVED",
    }
    if set(approval.get("mandatory_rules", [])) != required_rules:
        raise Smoke18DOnlyConsumerError("Operator-approved mandatory mapping rules changed")
    pins = contract.get("source_pins")
    if not isinstance(pins, list) or len(pins) != 25:
        raise Smoke18DOnlyConsumerError("Exact 25-source D9.10/editorial pin set is required")
    for item in pins:
        if not isinstance(item, Mapping):
            raise Smoke18DOnlyConsumerError("Malformed source pin row")
        rel = item.get("path")
        if not isinstance(rel, str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
            raise Smoke18DOnlyConsumerError("Unsafe source pin path")
        source = root / rel
        if source.stat().st_size != item.get("bytes") or _sha_file(source) != item.get("sha256"):
            raise Smoke18DOnlyConsumerError(f"D9.10/editorial source pin mismatch: {rel}")
    contract_digest = sha256_bytes(path.read_bytes())
    return contract, contract_digest


def _assert_matrix(matrix: Mapping[str, Any], row: Mapping[str, Any]) -> None:
    if matrix.get("schema") != "C11E-E6-SMOKE18-ROW-IDENTITY-RECONCILIATION-V1" or str(matrix.get("schema_version")) != "5":
        raise Smoke18DOnlyConsumerError("Unsupported Matrix V5 schema")
    if matrix.get("matrix_identity_sha256") != MATRIX_INTERNAL_SHA256:
        raise Smoke18DOnlyConsumerError("Matrix V5 internal identity mismatch")
    summary = matrix.get("summary", {})
    if summary.get("row_identity_records") != 18 or summary.get("e6_accepted_rows") != 0 or summary.get("matrix_frozen") is not False:
        raise Smoke18DOnlyConsumerError("Matrix V5 candidate governance/counts changed")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise Smoke18DOnlyConsumerError("Matrix V5 must contain exactly 18 top-level rows")
    scenario_id = row.get("scenario_id")
    matches = [item for item in rows if isinstance(item, Mapping) and item.get("scenario_id") == scenario_id]
    if len(matches) != 1 or dict(matches[0]) != dict(row):
        raise Smoke18DOnlyConsumerError("Supplied row is not the exact Matrix V5 row")
    expected_hash = row.get("row_identity_sha256")
    actual_hash = sha256_json({k: v for k, v in row.items() if k != "row_identity_sha256"})
    if expected_hash != actual_hash:
        raise Smoke18DOnlyConsumerError("Matrix V5 row identity SHA-256 mismatch")


def _safe_relative_from_windows_path(value: str) -> str:
    """Remove a user's absolute checkout prefix without changing the source identity."""
    if not isinstance(value, str) or not value:
        raise Smoke18DOnlyConsumerError("Native Drill source path is missing")
    marker = "ChallengeEngineV01_STATELESS\\"
    normalized = value.replace("/", "\\")
    at = normalized.casefold().find(marker.casefold())
    if at >= 0:
        rel = normalized[at + len(marker):]
        if rel and not rel.startswith("\\") and "..\\" not in rel:
            return rel.replace("\\", "/")
    win = PureWindowsPath(value)
    if not win.is_absolute():
        rel = win.as_posix()
        if not rel.startswith("../") and rel != "..":
            return rel
    raise Smoke18DOnlyConsumerError("Native Drill path cannot be safely rebased to the active checkout")


def _editorial_values(preview: Mapping[str, Any], logical_plan: Mapping[str, Any], fixture: Mapping[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    rows = preview.get("editorial_binding_preview")
    if not isinstance(rows, list):
        raise Smoke18DOnlyConsumerError("D9.10 preview editorial rows are missing")
    indexed: dict[str, dict[str, Any]] = {}
    for item in rows:
        if not isinstance(item, Mapping):
            raise Smoke18DOnlyConsumerError("Malformed D9.10 editorial preview row")
        field = item.get("source_field")
        value = item.get("value")
        digest = item.get("value_sha256")
        if field in indexed or field not in ("title", "subtitle", "call_to_action", "language"):
            raise Smoke18DOnlyConsumerError("Unexpected or duplicate canonical editorial field")
        if not isinstance(value, str) or digest != sha256_json(value):
            raise Smoke18DOnlyConsumerError(f"Canonical editorial value/hash mismatch: {field}")
        indexed[str(field)] = {"value": value, "sha256_utf8": digest, "role": "METADATA_ONLY" if field == "language" else "EDITORIAL_SOURCE"}
    if set(indexed) != {"title", "subtitle", "call_to_action", "language"}:
        raise Smoke18DOnlyConsumerError("D9.10 preview must bind exactly title/subtitle/CTA/language for Loop/Drill")
    for field in ("title", "subtitle", "call_to_action"):
        if indexed[field]["value"] != fixture.get(field):
            raise Smoke18DOnlyConsumerError(f"D9.10 editorial {field} differs from the Matrix V5 E6 fixture")
    if indexed["language"]["value"].casefold() != "es":
        raise Smoke18DOnlyConsumerError("Smoke18 Loop/Drill language metadata must remain the fixture's Spanish locale")
    logical_fields = {item.get("source_field"): item for item in logical_plan.get("text_elements", []) if isinstance(item, Mapping)}
    if set(logical_fields) != {"title", "subtitle", "call_to_action"}:
        raise Smoke18DOnlyConsumerError("Logical composition does not contain the three canonical semantic fields")
    for field in ("title", "subtitle", "call_to_action"):
        item = logical_fields[field]
        expected = indexed[field]
        if item.get("text_value") != expected["value"] or item.get("text_sha256") != expected["sha256_utf8"]:
            raise Smoke18DOnlyConsumerError(f"Logical composition altered the canonical {field} value/hash")
    return indexed, logical_fields


def _visible(value: str) -> tuple[bool, str | None]:
    if not value.strip():
        return False, "EMPTY_OR_WHITESPACE"
    if value.strip().casefold() == "unknown":
        return False, "CANONICAL_UNKNOWN_SENTINEL"
    return True, None


def _validate_field_window_proposal(
    proposal: Mapping[str, Any], content_type: str, expected_frames: int,
    values: Mapping[str, Mapping[str, Any]],
) -> None:
    if proposal.get("content_type") != content_type or proposal.get("frame_count") != expected_frames:
        raise Smoke18DOnlyConsumerError("D9.11 proposal content type/frame count is not bound to this Matrix V5 payload")
    if proposal.get("interval_convention") != "ZERO_BASED_HALF_OPEN" or proposal.get("policy_state") != "PROPOSED_NOT_APPROVED":
        raise Smoke18DOnlyConsumerError("D9.11 source proposal status/convention changed; retain its native state")
    if proposal.get("renderer_native_input_emitted") is not False or proposal.get("media_created") is not False:
        raise Smoke18DOnlyConsumerError("D9.11 proposal crossed its non-renderable boundary")
    windows = proposal.get("field_windows")
    if not isinstance(windows, list):
        raise Smoke18DOnlyConsumerError("D9.11 field_windows must be a list")
    indexed = {item.get("field_id"): item for item in windows if isinstance(item, Mapping)}
    if len(indexed) != len(windows):
        raise Smoke18DOnlyConsumerError("D9.11 field-window IDs must be unique")
    for field in ("title", "subtitle", "call_to_action"):
        is_visible, _ = _visible(str(values[field]["value"]))
        proposal_row = indexed.get(field)
        if is_visible:
            if not isinstance(proposal_row, Mapping):
                raise Smoke18DOnlyConsumerError(f"D9.11 source proposal is missing visible field window: {field}")
            if proposal_row.get("start_frame") != 0 or proposal_row.get("end_frame") != expected_frames or proposal_row.get("frame_count") != expected_frames:
                raise Smoke18DOnlyConsumerError(f"D9.11 source window is not full-span over its payload: {field}")
            if proposal_row.get("source_text") != values[field]["value"]:
                raise Smoke18DOnlyConsumerError(f"D9.11 source window text mismatch: {field}")
        elif proposal_row is not None:
            if proposal_row.get("source_text") != values[field]["value"]:
                raise Smoke18DOnlyConsumerError(f"Suppressed D9.11 source window lost its canonical value: {field}")


def _loop_source_binding(row: Mapping[str, Any], total_frames: int, root: Path) -> dict[str, Any]:
    source = row.get("source")
    if not isinstance(source, Mapping):
        raise Smoke18DOnlyConsumerError("Matrix V5 Loop source identity is missing")
    if source.get("branch") != "LSEQ_DIRECT_CAPTURE" or source.get("canonical_D_input") != "source_frames":
        raise Smoke18DOnlyConsumerError("Loop source must be LSEQ_DIRECT_CAPTURE/source_frames exclusively")
    if source.get("frame_count") != total_frames or source.get("png_header_checks_passed") != total_frames:
        raise Smoke18DOnlyConsumerError("Loop source-frame count/header evidence does not match Matrix V5 timebase")
    exclusions = set(source.get("canonical_input_exclusions", []))
    if "historical_av_reference_only.mp4" not in exclusions or "lseq_historical_qimage_composition_evidence.composited_frames_manifest" not in exclusions:
        raise Smoke18DOnlyConsumerError("Historical MP4/composited_frames source exclusions are missing")
    rel = source.get("source_frames_manifest_path")
    if not isinstance(rel, str) or Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise Smoke18DOnlyConsumerError("Unsafe LSEQ source_frames manifest path")
    manifest_path = root / rel
    if not manifest_path.is_file():
        raise Smoke18DOnlyConsumerError("LSEQ source_frames manifest is not present in the active checkout")
    if manifest_path.stat().st_size != source.get("source_frames_manifest_bytes") or _sha_file(manifest_path) != source.get("source_frames_manifest_sha256"):
        raise Smoke18DOnlyConsumerError("LSEQ source_frames manifest bytes/SHA mismatch")
    dims = source.get("source_dimensions", {})
    if dims.get("width") != 720 or dims.get("height") != 1280:
        raise Smoke18DOnlyConsumerError("LSEQ source-frame dimensions changed")
    return {
        "source_kind": "LSEQ_SOURCE_FRAMES_MANIFEST",
        "branch": "LSEQ_DIRECT_CAPTURE",
        "canonical_D_input": "source_frames",
        "manifest_path": rel,
        "manifest_bytes": source["source_frames_manifest_bytes"],
        "manifest_sha256": source["source_frames_manifest_sha256"],
        "frame_count": total_frames,
        "source_dimensions": copy.deepcopy(dict(dims)),
        "png_header_checks_previously_passed": total_frames,
        "historical_mp4_role": "REFERENCE_ONLY_NOT_SOURCE",
        "composited_frames_role": "REFERENCE_ONLY_NOT_SOURCE",
        "source_manifest_rehashed_by_this_call": True,
        "png_payloads_read_or_decoded_by_this_call": False,
    }


def _drill_source_binding(row: Mapping[str, Any], total_frames: int) -> dict[str, Any]:
    historical = row.get("historical_E4C_evidence", {})
    native = historical.get("native_source", {}) if isinstance(historical, Mapping) else {}
    plan_only = row.get("e6_drill_plan_only", {})
    if not isinstance(native, Mapping) or not isinstance(plan_only, Mapping):
        raise Smoke18DOnlyConsumerError("Drill native source/PLAN_ONLY evidence is missing")
    if plan_only.get("status") != "PASS_SIX_DERIVED_PLANS_PREPARED_TEST_ONLY_NOT_RENDERED" or plan_only.get("mode") != "PLAN_ONLY":
        raise Smoke18DOnlyConsumerError("Drill reuse candidate is not the accepted six-row PLAN_ONLY evidence")
    if plan_only.get("fixture_bound_in_derived_plan") is not True:
        raise Smoke18DOnlyConsumerError("Drill E6 fixture is not bound in the derived plan")
    boundary = plan_only.get("execution_boundary", {})
    fixture_state = boundary.get("visual_fixture_consumption")
    if fixture_state != "NOT_PROVEN_NO_FRAMES_COMPOSED":
        raise Smoke18DOnlyConsumerError("Drill fixture consumption must remain honestly NOT_PROVEN")
    if native.get("sha256") != plan_only.get("native_gameplay_mp4_sha256") or native.get("bytes") is None:
        raise Smoke18DOnlyConsumerError("Drill native gameplay MP4 identity differs from PLAN_ONLY source binding")
    if historical.get("receipt_sha256") != plan_only.get("source_receipt_sha256"):
        raise Smoke18DOnlyConsumerError("Drill E4C source receipt identity mismatch")
    rel = _safe_relative_from_windows_path(str(native.get("path", "")))
    phases = row.get("timebase", {}).get("phase_frames", {})
    pre, game, end = phases.get("PRE_ROLL"), phases.get("GAME"), phases.get("END_CTA")
    if any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in (pre, game, end)) or pre + game + end != total_frames:
        raise Smoke18DOnlyConsumerError("Drill PRE_ROLL/GAME/END_CTA phase counts do not sum to Matrix V5 total frames")
    if native.get("ffprobe", {}).get("streams", [{}])[0].get("avg_frame_rate") != f"{row['timebase']['fps']}/1":
        raise Smoke18DOnlyConsumerError("Drill native source FPS differs from Matrix V5")
    if native.get("ffprobe", {}).get("format", {}).get("duration") not in (str(row["timebase"]["duration_seconds"]), f"{row['timebase']['duration_seconds']:.6f}"):
        # Matrix timebase duration and native receipt duration are authoritative; allow exact decimal string forms only.
        duration = float(native.get("ffprobe", {}).get("format", {}).get("duration", -1))
        if abs(duration - float(row["timebase"]["duration_seconds"])) > 1e-6:
            raise Smoke18DOnlyConsumerError("Drill native source duration differs from Matrix V5")
    return {
        "source_kind": "EXISTING_NATIVE_GAMEPLAY_MP4_REFERENCE",
        "source_path_relative": rel,
        "source_bytes": native["bytes"],
        "source_sha256": native["sha256"],
        "source_receipt_path": historical.get("receipt_path"),
        "source_receipt_sha256": historical.get("receipt_sha256"),
        "plan_only_run_id": plan_only.get("run_id"),
        "historical_derived_plan_sha256": plan_only.get("derived_plan_sha256"),
        "historical_matrix_binding": plan_only.get("matrix_binding"),
        "matrix_v5_crosswalk_identity": row.get("row_identity_sha256"),
        "fixture_id": row.get("editorial", {}).get("E6_family_fixture", {}).get("fixture_id"),
        "fixture_sha256": row.get("editorial", {}).get("E6_family_fixture_sha256"),
        "fixture_bound_in_plan": True,
        "visual_fixture_consumption": "NOT_PROVEN_NO_FRAMES_COMPOSED",
        "native_gameplay_source_rehash_in_this_call": False,
        "audio_decode_playback_or_processing_in_this_call": False,
    }


def _make_provenance(values: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    return {field: copy.deepcopy(dict(values[field])) for field in ("title", "subtitle", "call_to_action", "language")}


def _visible_placements(family: str, field: str, total: int, phases: Mapping[str, int] | None, layout: Mapping[str, Any]) -> list[dict[str, Any]]:
    if family == "visual_loop":
        slot = layout["text_slots"][field]
        return [{
            "phase": "FULL_LOOP_SEQUENCE", "start_frame": 0, "end_frame": total,
            "target_region": "TOP_EDITORIAL_BAND" if field in ("title", "subtitle") else "BOTTOM_EDITORIAL_BAND",
            "target_slot": f"loop.{field}", "rect": {k: slot[k] for k in ("x", "y", "width", "height")},
            "style": {k: v for k, v in slot.items() if k not in ("x", "y", "width", "height")},
            "source_frame_overlap": False,
        }]
    assert phases is not None
    pre, game = phases["PRE_ROLL"], phases["GAME"]
    if field == "title":
        title_style = layout["game_title"]
        return [
            {
                "phase": "PRE_ROLL", "start_frame": 0, "end_frame": pre,
                "target_region": "NATIVE_RESERVED_FAMILY_TITLE_SLOT",
                "target_slot": "drill.pre_roll.reserved_title_mask",
                "rect": copy.deepcopy(layout["pre_roll_title_reserved_mask"]),
                "style": {k: v for k, v in title_style.items() if k not in ("x", "y", "width", "height")},
                "native_content_exception": "ONLY_RESERVED_PRE_ROLL_TITLE_SLOT_MAY_BE_REPLACED",
                "source_frame_overlap": "RESERVED_SLOT_BY_CONTRACT",
            },
            {
                "phase": "GAME", "start_frame": pre, "end_frame": pre + game,
                "target_region": "TOP_EDITORIAL_BAND", "target_slot": "drill.game.title",
                "rect": {k: title_style[k] for k in ("x", "y", "width", "height")},
                "style": {k: v for k, v in title_style.items() if k not in ("x", "y", "width", "height")},
                "source_frame_overlap": "NOT_VERIFIED_NATIVE_CONTENT_MUST_REMAIN_VISIBLE",
            },
        ]
    if field == "subtitle":
        style = layout["game_subtitle"]
        return [{
            "phase": "GAME", "start_frame": pre, "end_frame": pre + game,
            "target_region": "TOP_EDITORIAL_BAND", "target_slot": "drill.game.subtitle",
            "rect": {k: style[k] for k in ("x", "y", "width", "height")},
            "style": {k: v for k, v in style.items() if k not in ("x", "y", "width", "height")},
            "source_frame_overlap": "NOT_VERIFIED_NATIVE_CONTENT_MUST_REMAIN_VISIBLE",
        }]
    style = layout["game_call_to_action"]
    return [{
        "phase": "GAME", "start_frame": pre, "end_frame": pre + game,
        "target_region": "BOTTOM_EDITORIAL_BAND", "target_slot": "drill.game.call_to_action",
        "rect": {k: style[k] for k in ("x", "y", "width", "height")},
        "style": {k: v for k, v in style.items() if k not in ("x", "y", "width", "height")},
        "source_frame_overlap": "NOT_VERIFIED_NATIVE_CONTENT_MUST_REMAIN_VISIBLE",
    }]


def build_smoke18_donly_composition_binding(
    matrix: Mapping[str, Any],
    matrix_row: Mapping[str, Any],
    bridge_record: Mapping[str, Any],
    adapter_envelope: Mapping[str, Any],
    binding_preview: Mapping[str, Any],
    logical_composition: Mapping[str, Any],
    field_window_proposal: Mapping[str, Any],
    project_root: Path | str,
    contract_path: Path | str | None = None,
) -> dict[str, Any]:
    """Build one versioned Smoke18 D-only composition binding; no image/pixel operations."""
    root = _root(project_root)
    contract, contract_file_sha = _load_contract(root, contract_path)
    _assert_matrix(matrix, matrix_row)
    if matrix_row.get("family") not in ("visual_loop", "visual_drill"):
        raise Smoke18DOnlyConsumerError("D-only Loop/Drill consumer rejects Challenge rows")

    # Revalidate the exact legacy D9.10 chain without altering its V1 records or destination marker.
    try:
        validate_d_only_adapter_envelope(adapter_envelope, root)
        validate_renderer_binding_preview(binding_preview, adapter_envelope, root)
        validate_logical_composition_plan(logical_composition, binding_preview, adapter_envelope, root)
    except Exception as exc:
        raise Smoke18DOnlyConsumerError(f"Existing D9.10/preview/logical-composition chain rejected: {exc}") from exc
    if not isinstance(bridge_record, Mapping) or bridge_record.get("schema") != "C11-D-D9.10-EDITORIAL-RENDER-BRIDGE-PLAN-V1":
        raise Smoke18DOnlyConsumerError("A canonical D9.10 bridge record is required")
    bridge_hash = bridge_record.get("record_hash")
    if bridge_hash != sha256_json({k: v for k, v in bridge_record.items() if k != "record_hash"}):
        raise Smoke18DOnlyConsumerError("D9.10 bridge record self-hash mismatch")
    if bridge_record.get("status") != "PLANNING_ONLY_NOT_RENDERABLE":
        raise Smoke18DOnlyConsumerError("D9.10 bridge must remain planning-only")
    if bridge_record.get("editorial", {}).get("destination_contract") != "FUTURE_D_RENDERER_BINDER_NOT_DEFINED":
        raise Smoke18DOnlyConsumerError("Unexpected legacy D9.10 destination marker; do not silently reinterpret it")
    upstream_identity = adapter_envelope.get("source_identity", {})
    if upstream_identity.get("bridge_record_hash") != bridge_hash:
        raise Smoke18DOnlyConsumerError("D9.10 adapter envelope does not reference this exact bridge record")
    preview_source = binding_preview.get("source_identity", {})
    if preview_source.get("adapter_envelope_hash") != adapter_envelope.get("envelope_hash"):
        raise Smoke18DOnlyConsumerError("Binding preview does not reference this exact adapter envelope")
    logical_source = logical_composition.get("source_identity", {})
    if logical_source.get("binding_preview_sha256") != binding_preview.get("preview_sha256"):
        raise Smoke18DOnlyConsumerError("Logical composition does not reference this exact binding preview")

    family = str(matrix_row["family"])
    scenario_id = str(matrix_row["scenario_id"])
    timebase = matrix_row.get("timebase")
    if not isinstance(timebase, Mapping):
        raise Smoke18DOnlyConsumerError("Matrix V5 visual row lacks a timebase")
    fps = timebase.get("fps")
    total = timebase.get("frames")
    if isinstance(fps, bool) or not isinstance(fps, int) or fps <= 0 or isinstance(total, bool) or not isinstance(total, int) or total <= 0:
        raise Smoke18DOnlyConsumerError("Matrix V5 visual row contains invalid FPS/frame count")
    identity = binding_preview.get("content_identity", {})
    envelope_identity = adapter_envelope.get("content_identity", {})
    if identity != envelope_identity or logical_composition.get("content_identity") != identity:
        raise Smoke18DOnlyConsumerError("D9.10 content identity differs across envelope, preview and logical plan")

    if family == "visual_loop":
        expected_identity = {
            "content_type": "visual_loops",
            "family_id": f"c11c_{matrix_row['family_id']}_v1",
            "subtype_id": matrix_row["selector"],
            "variant_id": None,
            "variant_scope_id": f"visual-loop:c11c_{matrix_row['family_id']}_v1/{matrix_row['selector']}",
            "difficulty_tier": None,
        }
        if dict(identity) != expected_identity:
            raise Smoke18DOnlyConsumerError("D9.10 content selection does not match Matrix V5 Loop selector")
        expected_local_frames = total
        content_type = "visual_loops"
        fixture = matrix_row.get("e6_editorial_fixture", {})
        source_binding = _loop_source_binding(matrix_row, total, root)
        phases = None
        layout = copy.deepcopy(contract["layout"]["visual_loop"])
        asset_evidence = matrix_row["music"]["asset_identity_evidence"]
        if asset_evidence.get("status") == "PASS_A_B_IDENTICAL":
            pair_sha = asset_evidence.get("wav_sha256_per_repeat")
            pair_sha_a = pair_sha_b = pair_sha
        elif asset_evidence.get("status") == "PASS_NATIVE_SOURCE_WAV_IDENTITY_AND_RIFF_HEADER_NO_DECODE":
            pair_sha_a = asset_evidence.get("wav_a", {}).get("sha256")
            pair_sha_b = asset_evidence.get("wav_b", {}).get("sha256")
            if not pair_sha_a or pair_sha_a != pair_sha_b:
                raise Smoke18DOnlyConsumerError("L06 native Loop A/B WAV identities are not byte-identical by recorded SHA")
            pair_sha = pair_sha_a
        else:
            raise Smoke18DOnlyConsumerError("Loop music source evidence status is not an accepted read-only identity result")
        music = {
            "profile_id": matrix_row["music"]["profile_id"],
            "music_seed": matrix_row["music"]["music_seed"],
            "route": matrix_row["music"]["route"],
            "existing_ab_pair_sha256": pair_sha,
            "existing_a_sha256": pair_sha_a,
            "existing_b_sha256": pair_sha_b,
            "source_identity_status": asset_evidence.get("status"),
            "source_identity_evidence_run_id": asset_evidence.get("audit_run_id") or asset_evidence.get("run_id"),
            "processing_in_this_call": False,
        }
        native_policy = {
            "FULL_LOOP_SEQUENCE": "COMPLETE_LSEQ_SOURCE_FRAME_PRESERVED_IN_504x896_VIEWPORT; D_FIELDS_ONLY_IN_OUTER_BANDS",
            "source_frame_order": "IDENTITY", "source_frame_count_mutation": False,
            "crop": False, "stretch": False, "temporal_resampling": False,
        }
    else:
        expected_identity = {
            "content_type": "visual_drills",
            "family_id": matrix_row["family_id"],
            "subtype_id": None,
            "variant_id": f"tier-{int(matrix_row['tier'])}",
            "variant_scope_id": f"visual-drill:{matrix_row['family_id']}:tier-{int(matrix_row['tier'])}",
            "difficulty_tier": int(matrix_row["tier"]),
        }
        if dict(identity) != expected_identity:
            raise Smoke18DOnlyConsumerError("D9.10 content selection does not match Matrix V5 Drill selector/tier")
        phases = copy.deepcopy(dict(timebase.get("phase_frames", {})))
        expected_local_frames = phases.get("GAME")
        if not isinstance(expected_local_frames, int):
            raise Smoke18DOnlyConsumerError("Drill GAME phase frame count is missing")
        content_type = "visual_drills"
        fixture = matrix_row.get("editorial", {}).get("E6_family_fixture", {})
        source_binding = _drill_source_binding(matrix_row, total)
        layout = copy.deepcopy(contract["layout"]["visual_drill"])
        music = {
            "profile_id": matrix_row["music"]["profile_id"],
            "music_seed_A_B": matrix_row["music"]["music_seed_A_B"],
            "music_seed_C": matrix_row["music"]["music_seed_C"],
            "existing_family_music_hashes": copy.deepcopy(matrix_row["music"]["family_music_source_sha256"]),
            "route": "PRESERVE_EXISTING_C11C_FAMILY_MUSIC_V4",
            "processing_in_this_call": False,
        }
        native_policy = copy.deepcopy(layout["native_content_policy"])

    seeds = binding_preview.get("seed_contract", {})
    expected_music_seed = matrix_row["music"].get("music_seed") if family == "visual_loop" else matrix_row["music"].get("music_seed_A_B")
    if seeds.get("gameplay_seed") != matrix_row.get("gameplay_seed") or seeds.get("music_seed") != expected_music_seed:
        raise Smoke18DOnlyConsumerError("D9.10 gameplay/music seeds do not match the Matrix V5 row")
    if seeds.get("gameplay_seed_domain") != "GAMEPLAY" or seeds.get("music_seed_domain") != "MUSIC" or seeds.get("cross_domain_seed_sharing") != "FORBIDDEN":
        raise Smoke18DOnlyConsumerError("D9.10 seed-domain isolation was weakened")

    values, logical_fields = _editorial_values(binding_preview, logical_composition, fixture)
    _validate_field_window_proposal(field_window_proposal, content_type, expected_local_frames, values)

    visible_elements: list[dict[str, Any]] = []
    suppressed_fields: list[dict[str, Any]] = []
    for field in ("title", "subtitle", "call_to_action"):
        provenance = values[field]
        is_visible, reason = _visible(str(provenance["value"]))
        if not is_visible:
            suppressed_fields.append({"field_id": field, "reason": reason, "value": provenance["value"], "sha256_utf8": provenance["sha256_utf8"], "provenance_preserved": True})
            continue
        placements = _visible_placements(family, field, total, phases, layout)
        visible_elements.append({
            "field_id": field,
            "text_value": provenance["value"],
            "text_sha256": provenance["sha256_utf8"],
            "source_logical_element_id": logical_fields[field].get("element_id"),
            "placements": placements,
            "truncation": False,
            "ellipsis": False,
            "canonical_source_preserved": True,
        })

    d911_projection = {
        "source_policy_state": field_window_proposal.get("policy_state"),
        "source_windows": copy.deepcopy(field_window_proposal.get("field_windows", [])),
        "interval_convention": "ZERO_BASED_HALF_OPEN",
        "operator_approved_consumer_mapping": True,
        "operator_approval_id": contract["operator_approval"]["approval_id"],
        "source_d911_policy_file_mutated": False,
    }
    if family == "visual_loop":
        frame_windows = {
            item["field_id"]: [{"phase": "FULL_LOOP_SEQUENCE", "start_frame": 0, "end_frame": total}]
            for item in visible_elements
        }
    else:
        pre, game = phases["PRE_ROLL"], phases["GAME"]
        frame_windows = {}
        for item in visible_elements:
            field = item["field_id"]
            if field == "title":
                frame_windows[field] = [
                    {"phase": "PRE_ROLL", "start_frame": 0, "end_frame": pre},
                    {"phase": "GAME", "start_frame": pre, "end_frame": pre + game},
                ]
            else:
                frame_windows[field] = [{"phase": "GAME", "start_frame": pre, "end_frame": pre + game}]

    request: dict[str, Any] = {
        "schema": OUTPUT_SCHEMA,
        "schema_version": "1.0",
        "status": OUTPUT_STATUS,
        "destination_contract": contract["contract_id"],
        "consumer_contract_identity": {"sha256": contract_file_sha, "operator_approval_sha256": contract["operator_approval_sha256"]},
        "identity": {
            "matrix_file_sha256": MATRIX_FILE_SHA256,
            "matrix_internal_identity_sha256": MATRIX_INTERNAL_SHA256,
            "scenario_id": scenario_id,
            "row_identity_sha256": matrix_row["row_identity_sha256"],
        },
        "content_identity": copy.deepcopy(dict(identity)),
        "timebase": {
            "fps": fps, "total_frames": total,
            "phase_frames": phases,
            "interval_convention": "ZERO_BASED_HALF_OPEN",
            "field_windows": frame_windows,
        },
        "source_binding": source_binding,
        "canvas_target": copy.deepcopy(logical_composition.get("canvas_target", {})),
        "family_layout": layout,
        "native_content_policy": native_policy,
        "editorial": {
            "canonical_provenance": _make_provenance(values),
            "visible_elements": visible_elements,
            "suppressed_fields": suppressed_fields,
            "language": {"value": values["language"]["value"], "sha256_utf8": values["language"]["sha256_utf8"], "visibility": "METADATA_ONLY"},
            "visibility_authority": "EXPLICIT_OPERATOR_APPROVAL_D_ONLY_SCOPE",
        },
        "music_identity_metadata": music,
        "upstream_lineage": {
            "canonical_request_hash": adapter_envelope.get("source_identity", {}).get("request_hash"),
            "canonical_editorial_hash": adapter_envelope.get("source_identity", {}).get("editorial_hash"),
            "canonical_plan_hash": adapter_envelope.get("source_identity", {}).get("plan_hash"),
            "d910_bridge_record_hash": bridge_hash,
            "d910_adapter_envelope_hash": adapter_envelope.get("envelope_hash"),
            "binding_preview_sha256": binding_preview.get("preview_sha256"),
            "logical_composition_sha256": logical_composition.get("composition_sha256"),
            "d911_proposal_policy_state": d911_projection["source_policy_state"],
            "d911_projection": d911_projection,
        },
        "preservation": {
            "canonical_editorial_values_and_hashes_unchanged": True,
            "c11c_source_frames_mutated": False,
            "c11c_native_content_removed": False,
            "c11c_native_content_replaced": family == "visual_drill" and any(p["phase"] == "PRE_ROLL" for e in visible_elements for p in e["placements"]),
            "c11c_replacement_scope": "PRE_ROLL_RESERVED_FAMILY_TITLE_SLOT_ONLY" if family == "visual_drill" else "NONE",
            "end_cta_native_frame_passthrough": family == "visual_drill",
            "source_frame_order_mutated": False,
            "source_frame_count_mutated": False,
            "gameplay_seed_mutated": False,
            "music_seed_mutated": False,
        },
        "visual_clearance": {
            "loop_outer_band_separation": "GEOMETRICALLY_DISJOINT_FROM_SOURCE_VIEWPORT",
            "drill_native_overlay_occlusion": "NOT_VERIFIED_NO_PIXEL_READ_G4_VISUAL_REVIEW_REQUIRED" if family == "visual_drill" else "NOT_APPLICABLE",
            "renderer_may_consume_before_visual_clearance": False,
        },
        "execution_boundary": {
            "composition_mode": "IN_MEMORY_SEMANTIC_D_ONLY_BINDING_ONLY",
            "renderer_input_emitted": False,
            "renderer_dispatch_invoked": False,
            "renderer_activation": False,
            "qimage_invoked": False,
            "pixel_read_or_draw": False,
            "godot_invoked": False,
            "ffmpeg_invoked": False,
            "ffprobe_invoked": False,
            "audio_decode_or_generation": False,
            "mux_invoked": False,
            "dispatch_invoked": False,
            "media_output_created": False,
            "c11c_source_mutation": False,
            "d4_8": "BLOCKED",
            "g4": "BLOCKED",
            "g5": "NOT_AUTHORIZED",
            "release_authority": "NONE",
        },
    }
    request["request_sha256"] = sha256_json(request)
    return request


def validate_smoke18_donly_composition_binding(request: Mapping[str, Any]) -> bool:
    """Validate identity, editorial projection, family timeline, preservation and hard execution boundary."""
    if not isinstance(request, Mapping) or request.get("schema") != OUTPUT_SCHEMA or request.get("status") != OUTPUT_STATUS:
        raise Smoke18DOnlyConsumerError("Unsupported Smoke18 D-only composition binding")
    expected_hash = {k: v for k, v in request.items() if k != "request_sha256"}
    if request.get("request_sha256") != sha256_json(expected_hash):
        raise Smoke18DOnlyConsumerError("D-only composition binding SHA-256 mismatch")

    identity = request.get("identity", {})
    if identity.get("matrix_file_sha256") != MATRIX_FILE_SHA256 or identity.get("matrix_internal_identity_sha256") != MATRIX_INTERNAL_SHA256:
        raise Smoke18DOnlyConsumerError("D-only binding is not attached to the operator-confirmed Matrix V5")
    if not str(identity.get("scenario_id", "")).startswith(("E6-L-", "E6-DR-")):
        raise Smoke18DOnlyConsumerError("D-only binding is restricted to the 12 Loop/Drill rows")

    family = request.get("content_identity", {}).get("content_type")
    if family not in ("visual_loops", "visual_drills"):
        raise Smoke18DOnlyConsumerError("D-only binding content family is unsupported")
    tb = request.get("timebase", {})
    total = tb.get("total_frames")
    fps = tb.get("fps")
    if isinstance(total, bool) or not isinstance(total, int) or total <= 0 or isinstance(fps, bool) or not isinstance(fps, int) or fps <= 0:
        raise Smoke18DOnlyConsumerError("D-only binding has invalid total frame count/FPS")
    if tb.get("interval_convention") != "ZERO_BASED_HALF_OPEN":
        raise Smoke18DOnlyConsumerError("D-only windows must use zero-based half-open intervals")

    editorial = request.get("editorial", {})
    provenance = editorial.get("canonical_provenance", {})
    if set(provenance) != {"title", "subtitle", "call_to_action", "language"}:
        raise Smoke18DOnlyConsumerError("Canonical editorial provenance must preserve exactly four fields")
    for field, item in provenance.items():
        if not isinstance(item, Mapping) or not isinstance(item.get("value"), str) or item.get("sha256_utf8") != sha256_json(item.get("value")):
            raise Smoke18DOnlyConsumerError(f"Canonical editorial provenance/hash mismatch: {field}")
    if editorial.get("language", {}).get("visibility") != "METADATA_ONLY" or editorial.get("language", {}).get("value") != provenance["language"]["value"]:
        raise Smoke18DOnlyConsumerError("Language must remain metadata-only and preserve the canonical value")

    visible = editorial.get("visible_elements")
    suppressed = editorial.get("suppressed_fields")
    if not isinstance(visible, list) or not isinstance(suppressed, list):
        raise Smoke18DOnlyConsumerError("Visible/suppressed editorial projections must be explicit lists")
    visible_by_field = {item.get("field_id"): item for item in visible if isinstance(item, Mapping)}
    suppressed_by_field = {item.get("field_id"): item for item in suppressed if isinstance(item, Mapping)}
    if len(visible_by_field) != len(visible) or len(suppressed_by_field) != len(suppressed):
        raise Smoke18DOnlyConsumerError("Editorial field IDs must be unique")
    if set(visible_by_field) & set(suppressed_by_field):
        raise Smoke18DOnlyConsumerError("An editorial field cannot be visible and suppressed at once")
    if set(visible_by_field) | set(suppressed_by_field) != {"title", "subtitle", "call_to_action"}:
        raise Smoke18DOnlyConsumerError("Every visible editorial field must be represented exactly once")
    for field in ("title", "subtitle", "call_to_action"):
        value = provenance[field]["value"]
        digest = provenance[field]["sha256_utf8"]
        should_show, reason = _visible(value)
        if should_show:
            item = visible_by_field.get(field)
            if not isinstance(item, Mapping) or item.get("text_value") != value or item.get("text_sha256") != digest:
                raise Smoke18DOnlyConsumerError(f"Visible editorial value/hash mismatch: {field}")
            if item.get("canonical_source_preserved") is not True or item.get("truncation") is not False or item.get("ellipsis") is not False:
                raise Smoke18DOnlyConsumerError(f"Visible editorial projection altered canonical text: {field}")
        else:
            item = suppressed_by_field.get(field)
            if not isinstance(item, Mapping) or item.get("value") != value or item.get("sha256_utf8") != digest or item.get("provenance_preserved") is not True or item.get("reason") != reason:
                raise Smoke18DOnlyConsumerError(f"Suppressed editorial field lost its canonical provenance: {field}")

    source_windows = request.get("upstream_lineage", {}).get("d911_projection", {}).get("source_windows", [])
    d911 = request.get("upstream_lineage", {}).get("d911_projection", {})
    if d911.get("source_policy_state") != "PROPOSED_NOT_APPROVED" or d911.get("operator_approved_consumer_mapping") is not True or d911.get("source_d911_policy_file_mutated") is not False:
        raise Smoke18DOnlyConsumerError("D9.11 proposal provenance/policy state was altered")
    if not isinstance(tb.get("field_windows"), Mapping):
        raise Smoke18DOnlyConsumerError("D-only field windows are missing")
    for suppressed_item in suppressed:
        if suppressed_item.get("field_id") in tb["field_windows"]:
            raise Smoke18DOnlyConsumerError("Suppressed empty/UNKNOWN editorial fields must not retain visible time windows")

    if family == "visual_loops":
        if request.get("source_binding", {}).get("branch") != "LSEQ_DIRECT_CAPTURE" or request.get("source_binding", {}).get("canonical_D_input") != "source_frames":
            raise Smoke18DOnlyConsumerError("Loop D-only binding must consume LSEQ source_frames exclusively")
        if request.get("source_binding", {}).get("historical_mp4_role") != "REFERENCE_ONLY_NOT_SOURCE" or request.get("source_binding", {}).get("composited_frames_role") != "REFERENCE_ONLY_NOT_SOURCE":
            raise Smoke18DOnlyConsumerError("Historical Loop MP4/composited frames cannot be promoted to source")
        if tb.get("phase_frames") is not None:
            raise Smoke18DOnlyConsumerError("Loop must not acquire Drill phase windows")
        for field in visible_by_field:
            windows = tb["field_windows"].get(field, [])
            if windows != [{"phase": "FULL_LOOP_SEQUENCE", "start_frame": 0, "end_frame": total}]:
                raise Smoke18DOnlyConsumerError(f"Loop field window is not full-span: {field}")
            placements = visible_by_field[field].get("placements", [])
            expected_region = "BOTTOM_EDITORIAL_BAND" if field == "call_to_action" else "TOP_EDITORIAL_BAND"
            if len(placements) != 1 or placements[0].get("phase") != "FULL_LOOP_SEQUENCE" or placements[0].get("start_frame") != 0 or placements[0].get("end_frame") != total or placements[0].get("target_region") != expected_region:
                raise Smoke18DOnlyConsumerError(f"Loop placement does not match the approved band mapping: {field}")
        if request.get("family_layout", {}).get("text_color") != "UNDECLARED":
            raise Smoke18DOnlyConsumerError("Loop text color must remain UNDECLARED")
    else:
        phases = tb.get("phase_frames", {})
        pre, game, end = phases.get("PRE_ROLL"), phases.get("GAME"), phases.get("END_CTA")
        if any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in (pre, game, end)) or pre + game + end != total:
            raise Smoke18DOnlyConsumerError("Drill phases do not sum exactly to the Matrix V5 total frame count")
        policy = request.get("native_content_policy", {})
        if policy.get("PRE_ROLL") != "FULL_NATIVE_FRAME_PRESERVED_EXCEPT_RESERVED_TITLE_MASK_WHEN_D_TITLE_VISIBLE":
            raise Smoke18DOnlyConsumerError("Drill PRE_ROLL native preservation/reserved title exception changed")
        if policy.get("GAME") != "FULL_NATIVE_FRAME_PRESERVED; D_TEXT_IS_ADDITIVE; NO_NATIVE_HEADER_FOOTER_CROP_OR_MASK":
            raise Smoke18DOnlyConsumerError("Drill GAME must preserve the full native frame and use additive D overlays")
        if policy.get("END_CTA") != "FULL_NATIVE_FRAME_PASSTHROUGH_NO_D_OVERLAY":
            raise Smoke18DOnlyConsumerError("Drill END_CTA must be full native passthrough")
        expected_ranges = {
            "title": [("PRE_ROLL", 0, pre), ("GAME", pre, pre + game)],
            "subtitle": [("GAME", pre, pre + game)],
            "call_to_action": [("GAME", pre, pre + game)],
        }
        for field in visible_by_field:
            expected = [{"phase": phase, "start_frame": start, "end_frame": stop} for phase, start, stop in expected_ranges[field]]
            if tb["field_windows"].get(field) != expected:
                raise Smoke18DOnlyConsumerError(f"Drill global phase window mismatch: {field}")
            placements = visible_by_field[field].get("placements", [])
            expected_targets = ["NATIVE_RESERVED_FAMILY_TITLE_SLOT", "TOP_EDITORIAL_BAND"] if field == "title" else (["TOP_EDITORIAL_BAND"] if field == "subtitle" else ["BOTTOM_EDITORIAL_BAND"])
            if [x.get("target_region") for x in placements] != expected_targets:
                raise Smoke18DOnlyConsumerError(f"Drill placement region mapping mismatch: {field}")
            if field == "title":
                if placements[0].get("native_content_exception") != "ONLY_RESERVED_PRE_ROLL_TITLE_SLOT_MAY_BE_REPLACED" or placements[0].get("target_slot") != "drill.pre_roll.reserved_title_mask":
                    raise Smoke18DOnlyConsumerError("PRE_ROLL title replacement exceeds the reserved native title slot")
                if placements[1].get("source_frame_overlap") != "NOT_VERIFIED_NATIVE_CONTENT_MUST_REMAIN_VISIBLE":
                    raise Smoke18DOnlyConsumerError("Drill GAME title overlap must remain explicitly unverified")
            if any(x.get("phase") == "END_CTA" for x in placements):
                raise Smoke18DOnlyConsumerError("No Drill D overlay is allowed during END_CTA")
        source = request.get("source_binding", {})
        if source.get("visual_fixture_consumption") != "NOT_PROVEN_NO_FRAMES_COMPOSED" or source.get("fixture_bound_in_plan") is not True:
            raise Smoke18DOnlyConsumerError("Drill fixture consumption must remain honestly NOT_PROVEN")
        if request.get("visual_clearance", {}).get("drill_native_overlay_occlusion") != "NOT_VERIFIED_NO_PIXEL_READ_G4_VISUAL_REVIEW_REQUIRED":
            raise Smoke18DOnlyConsumerError("Drill native overlay clearance cannot be claimed without G4 visual review")

    preservation = request.get("preservation", {})
    if preservation.get("canonical_editorial_values_and_hashes_unchanged") is not True or preservation.get("c11c_source_frames_mutated") is not False or preservation.get("c11c_native_content_removed") is not False:
        raise Smoke18DOnlyConsumerError("D-only contract violated native C11-C/editorial preservation")
    if preservation.get("c11c_native_content_replaced") is not (family == "visual_drills" and bool(visible_by_field.get("title"))):
        raise Smoke18DOnlyConsumerError("Native replacement must be limited to visible Drill PRE_ROLL title slot")
    if preservation.get("c11c_replacement_scope") != ("PRE_ROLL_RESERVED_FAMILY_TITLE_SLOT_ONLY" if family == "visual_drills" and bool(visible_by_field.get("title")) else "NONE"):
        raise Smoke18DOnlyConsumerError("Native replacement scope differs from approved PRE_ROLL title exception")
    if preservation.get("end_cta_native_frame_passthrough") is not (family == "visual_drills"):
        raise Smoke18DOnlyConsumerError("Drill END_CTA passthrough flag mismatch")

    boundary = request.get("execution_boundary", {})
    required_false = (
        "renderer_input_emitted", "renderer_dispatch_invoked", "renderer_activation", "qimage_invoked",
        "pixel_read_or_draw", "godot_invoked", "ffmpeg_invoked", "ffprobe_invoked",
        "audio_decode_or_generation", "mux_invoked", "dispatch_invoked", "media_output_created", "c11c_source_mutation",
    )
    if any(boundary.get(key) is not False for key in required_false):
        raise Smoke18DOnlyConsumerError("D-only consumer request execution boundary was broadened")
    if boundary.get("d4_8") != "BLOCKED" or boundary.get("g4") != "BLOCKED" or boundary.get("g5") != "NOT_AUTHORIZED" or boundary.get("release_authority") != "NONE":
        raise Smoke18DOnlyConsumerError("D-only consumer request governance lock mismatch")
    if request.get("visual_clearance", {}).get("renderer_may_consume_before_visual_clearance") is not False:
        raise Smoke18DOnlyConsumerError("Renderer consumption before visual clearance must remain blocked")
    return True

