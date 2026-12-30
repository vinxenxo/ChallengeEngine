from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

R43_RECEIPT_REL = "artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json"
R43_RECEIPT_SHA256 = "b24ece04b960812fc3e3b1ea92bb00c2767aea7c6fcdb242e34d8ebc8d794d1c"
R43_SIDECAR_SHA256 = "f0d19365f72606893037a03b9c94f9d5e8690e3cbd2e428574ff699b95693381"
R43_SCHEMA = "C11DE-H1-V2-R4_3-SMOKE18-CHALLENGE-PREPARE-ONLY-RECEIPT-V1"
SELECTORS = ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007")
SELECTOR_CONTRACT = {
    "CHALLENGE_001": {"seed": 193847, "frames": 540},
    "CHALLENGE_002": {"seed": 987654, "frames": 600},
    "CHALLENGE_004": {"seed": 314159, "frames": 900},
    "CHALLENGE_005": {"seed": 998877, "frames": 420},
    "CHALLENGE_006": {"seed": 884422, "frames": 540},
    "CHALLENGE_007": {"seed": 7770001, "frames": 600},
}


class R43MaterializerError(RuntimeError):
    pass


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def _is_reparse(path: Path) -> bool:
    is_junction = getattr(path, "is_junction", None)
    try:
        return path.is_symlink() or bool(is_junction() if callable(is_junction) else False)
    except OSError:
        return True


def _safe_project_file(root: Path, relative: str, *, expected_bytes: int | None = None, expected_sha256: str | None = None) -> Path:
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or "\\" in relative or not rel.parts:
        raise R43MaterializerError(f"UNSAFE_R43_PAYLOAD_PATH:{relative}")
    candidate = root.joinpath(*rel.parts)
    current = root
    for part in rel.parts:
        current = current / part
        if current.exists() and _is_reparse(current):
            raise R43MaterializerError(f"R43_PAYLOAD_REPARSE_POINT:{relative}")
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (ValueError, FileNotFoundError) as exc:
        raise R43MaterializerError(f"R43_PAYLOAD_MISSING_OR_ESCAPES:{relative}") from exc
    if not resolved.is_file():
        raise R43MaterializerError(f"R43_PAYLOAD_NOT_REGULAR_FILE:{relative}")
    raw = resolved.read_bytes()
    if expected_bytes is not None and len(raw) != expected_bytes:
        raise R43MaterializerError(f"R43_PAYLOAD_BYTE_COUNT_MISMATCH:{relative}")
    actual = _sha(raw)
    if expected_sha256 is not None and actual != expected_sha256:
        raise R43MaterializerError(f"R43_PAYLOAD_SHA256_MISMATCH:{relative}:{actual}")
    return resolved


def _sha_sidecar(path: Path, expected_payload_sha: str, expected_sidecar_sha: str | None = None) -> dict[str, Any]:
    sidecar_path = Path(str(path) + ".sha256")
    if not sidecar_path.is_file() or _is_reparse(sidecar_path):
        raise R43MaterializerError(f"R43_SIDECAR_MISSING_OR_UNSAFE:{sidecar_path.name}")
    sidecar_bytes = sidecar_path.read_bytes()
    sidecar_sha = _sha(sidecar_bytes)
    if expected_sidecar_sha and sidecar_sha != expected_sidecar_sha:
        raise R43MaterializerError(f"R43_SIDECAR_FILE_SHA256_MISMATCH:{sidecar_path.name}")
    try:
        fields = sidecar_bytes.decode("ascii", errors="strict").strip().split()
    except UnicodeDecodeError as exc:
        raise R43MaterializerError(f"R43_SIDECAR_NOT_ASCII:{sidecar_path.name}") from exc
    if len(fields) != 2 or fields[0].lower() != expected_payload_sha or fields[1] != path.name:
        raise R43MaterializerError(f"R43_SIDECAR_CONTENT_MISMATCH:{sidecar_path.name}")
    return {"path": str(sidecar_path), "bytes": len(sidecar_bytes), "sha256": sidecar_sha}


def _validate_challenge_intent(intent: Mapping[str, Any], selector: str, request_id: str) -> dict[str, Any]:
    if intent.get("schema") != "C11-E-PRODUCTION-INTENT-V1" or intent.get("schema_version") != "1.1":
        raise R43MaterializerError(f"R43_E1_INTENT_SCHEMA_MISMATCH:{selector}")
    if intent.get("service_version") != "0.4.0-E4C" or intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise R43MaterializerError(f"R43_E1_HISTORICAL_VERSION_OR_STATUS_MISMATCH:{selector}")
    request = intent.get("request")
    selection = request.get("selection") if isinstance(request, Mapping) else None
    if not isinstance(selection, Mapping) or request.get("content_type") != "challenges" or selection.get("variant_id") != selector or request.get("request_id") != request_id:
        raise R43MaterializerError(f"R43_E1_INTENT_SELECTOR_OR_REQUEST_MISMATCH:{selector}")
    if intent.get("delivery", {}).get("audio_enabled") is not False:
        raise R43MaterializerError(f"R43_E1_INTENT_AUDIO_NOT_FALSE:{selector}")
    if intent.get("family_adapter", {}).get("status") != "NOT_CONNECTED_E1":
        raise R43MaterializerError(f"R43_E1_SEALED_ADAPTER_STATE_NOT_PRESERVED:{selector}")
    boundary = intent.get("execution_boundary", {})
    expected = {
        "dispatch_authorized": False,
        "renderer_input_emitted": False,
        "renderer_dispatch_invoked": False,
        "renderer_activation": False,
        "production_execution": False,
        "media_created": False,
        "d4_8": "BLOCKED",
        "release_authority": "NONE",
    }
    if boundary != expected:
        raise R43MaterializerError(f"R43_E1_INTENT_GOVERNANCE_MISMATCH:{selector}")
    supplied = intent.get("intent_sha256")
    unsigned = dict(intent)
    unsigned.pop("intent_sha256", None)
    if supplied != _sha(canonical_json(unsigned)):
        raise R43MaterializerError(f"R43_E1_INTENT_FILE_SELF_HASH_MISMATCH:{selector}")
    if not isinstance(intent.get("identity"), Mapping) or not re.fullmatch(r"[0-9a-f]{64}", str(intent["identity"].get("intent_hash", ""))):
        raise R43MaterializerError(f"R43_E1_INTENT_CANONICAL_IDENTITY_MISSING:{selector}")
    return {"intent_sha256": supplied, "intent_hash": intent["identity"]["intent_hash"], "request_id": request_id, "service_version": intent["service_version"]}


def _validate_challenge_envelope(envelope: Mapping[str, Any], intent: Mapping[str, Any], selector: str, expected_frames: int) -> dict[str, Any]:
    if envelope.get("schema") != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1" or envelope.get("schema_version") != "1.0" or envelope.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise R43MaterializerError(f"R43_D_ENVELOPE_SCHEMA_OR_STATUS_MISMATCH:{selector}")
    if envelope.get("content_type") != "challenges" or envelope.get("challenge_id") != selector:
        raise R43MaterializerError(f"R43_D_ENVELOPE_SELECTOR_MISMATCH:{selector}")
    if envelope.get("request_id") != intent.get("request", {}).get("request_id") or envelope.get("intent_hash") != intent.get("identity", {}).get("intent_hash"):
        raise R43MaterializerError(f"R43_D_ENVELOPE_INTENT_IDENTITY_MISMATCH:{selector}")
    fields = envelope.get("fields")
    expected_fields = {
        "title": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "subtitle": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "player_name": "BLOCKED_GEOMETRY_UNRESOLVED",
        "challenge_label": "BLOCKED_GEOMETRY_UNRESOLVED",
        "call_to_action": "READY_FOR_ISOLATED_TEST_PIXEL_DRAW",
        "language": "METADATA_ONLY",
    }
    if not isinstance(fields, list):
        raise R43MaterializerError(f"R43_D_ENVELOPE_FIELDS_MISSING:{selector}")
    actual_fields: dict[str, str] = {}
    for item in fields:
        if not isinstance(item, Mapping) or not isinstance(item.get("field"), str) or item["field"] in actual_fields:
            raise R43MaterializerError(f"R43_D_ENVELOPE_FIELD_ROW_DUPLICATE_OR_INVALID:{selector}")
        actual_fields[item["field"]] = item.get("disposition")
    if actual_fields != expected_fields:
        raise R43MaterializerError(f"R43_D_ENVELOPE_FIELD_DISPOSITIONS_MISMATCH:{selector}")
    governance = envelope.get("governance", {})
    locks = {
        "d4_8": "BLOCKED", "d9_10": "PREPARE_ONLY", "d10": "BLOCKED_FOR_PROMOTION",
        "production_dispatch": False, "renderer_input_emitted": False, "media_created": False,
        "release_authority": "NONE",
    }
    if any(governance.get(key) != value for key, value in locks.items()):
        raise R43MaterializerError(f"R43_D_ENVELOPE_GOVERNANCE_MISMATCH:{selector}")
    tb = envelope.get("source_timebase", {})
    if tb.get("fps") != 60 or tb.get("total_frames") != expected_frames:
        raise R43MaterializerError(f"R43_D_ENVELOPE_SOURCE_TIMEBASE_MISMATCH:{selector}")
    phases = envelope.get("source_phase_ranges")
    if not isinstance(phases, list) or not phases:
        raise R43MaterializerError(f"R43_D_ENVELOPE_PHASE_RANGES_MISSING:{selector}")
    cursor = 0
    boundaries = []
    for phase in phases:
        start, end = phase.get("start_frame"), phase.get("end_frame")
        if type(start) is not int or type(end) is not int or start != cursor or end < start or end > expected_frames or start % 2 or end % 2:
            raise R43MaterializerError(f"R43_D_ENVELOPE_PHASE_RANGE_INVALID:{selector}")
        boundaries.append({"phase": phase.get("phase"), "start_frame": start, "end_frame": end})
        cursor = end
    if cursor != expected_frames:
        raise R43MaterializerError(f"R43_D_ENVELOPE_PHASE_COVERAGE_INVALID:{selector}")
    return {"schema": envelope["schema"], "status": envelope["status"], "source_fps": 60, "source_frames": expected_frames, "phase_boundaries": boundaries, "visible_fields": ["title", "subtitle", "call_to_action"], "blocked_fields": ["player_name", "challenge_label"]}


def verify_r43_source_set(project_root: Path | str, receipt_path: Path | str | None = None) -> dict[str, Any]:
    """Verify the complete R4.3 receipt and all twelve payload entries for each selector."""
    root = Path(project_root).resolve(strict=True)
    receipt_file = Path(receipt_path) if receipt_path is not None else root / Path(*PurePosixPath(R43_RECEIPT_REL).parts)
    if not receipt_file.is_absolute():
        receipt_file = root / receipt_file
    try:
        resolved = receipt_file.resolve(strict=True)
        resolved.relative_to(root)
    except (ValueError, FileNotFoundError) as exc:
        raise R43MaterializerError("R43_MASTER_RECEIPT_MISSING_OR_ESCAPES_PROJECT") from exc
    if not resolved.is_file() or _is_reparse(resolved):
        raise R43MaterializerError("R43_MASTER_RECEIPT_NOT_REGULAR")
    raw = resolved.read_bytes()
    receipt_sha = _sha(raw)
    if receipt_sha != R43_RECEIPT_SHA256:
        raise R43MaterializerError(f"R43_MASTER_RECEIPT_SHA256_MISMATCH:{receipt_sha}")
    sidecar = _sha_sidecar(resolved, receipt_sha, R43_SIDECAR_SHA256)
    value = json.loads(raw.decode("utf-8-sig"))
    if value.get("schema") != R43_SCHEMA or value.get("status") != "PASS_PREPARE_ONLY_6_OF_6_RUNTIME_AND_POLICY_HELD":
        raise R43MaterializerError("R43_MASTER_RECEIPT_SCHEMA_OR_STATUS_INVALID")
    if value.get("release_authority") != "NONE" or value.get("media_created") is not False or value.get("runtime_authorization_files_created") != 0:
        raise R43MaterializerError("R43_MASTER_RECEIPT_GOVERNANCE_NOT_FAIL_CLOSED")
    if value.get("runtime_invocations") != {"audio": 0, "d3": 0, "dispatch": 0, "ffmpeg": 0, "ffprobe": 0, "godot": 0, "mux": 0}:
        raise R43MaterializerError("R43_MASTER_RECEIPT_RUNTIME_COUNTERS_NONZERO")
    matrix_counts = value.get("matrix", {}).get("counts", {})
    if matrix_counts.get("source_frames") != 3600 or matrix_counts.get("delivery_frames") != 1800 or matrix_counts.get("selectors") != 6 or matrix_counts.get("phase_boundaries_checked") != 48 or matrix_counts.get("phase_boundaries_odd") != 0:
        raise R43MaterializerError("R43_MASTER_RECEIPT_MATRIX_CARDINALITY_INVALID")
    rows = value.get("rows")
    if not isinstance(rows, list) or [row.get("selector") for row in rows] != list(SELECTORS):
        raise R43MaterializerError("R43_MASTER_RECEIPT_SELECTOR_ORDER_INVALID")
    verified_rows: list[dict[str, Any]] = []
    for row in rows:
        selector = row.get("selector")
        contract = SELECTOR_CONTRACT[selector]
        if row.get("status") != "PASS_PREPARE_ONLY_VERIFIED" or row.get("request_id") != f"C11DE-SMOKE18-H3-{selector[-3:]}-REVIEW-20261220":
            # CH004 has the same request-id shape but was an in-memory canary.
            raise R43MaterializerError(f"R43_ROW_STATUS_OR_REQUEST_ID_INVALID:{selector}")
        if selector == "CHALLENGE_004":
            if row.get("source_preparation") != "CH004_SMOKE18_H3_PREPARE_IN_MEMORY_CANARY_NOT_REEXECUTED":
                raise R43MaterializerError("R43_CH004_CANARY_PROVENANCE_INVALID")
        elif row.get("source_preparation") != "REUSED_ACCEPTED_H3_PREPARE_ONLY_NO_RERUN":
            raise R43MaterializerError(f"R43_H3_REUSE_PROVENANCE_INVALID:{selector}")
        entries = row.get("payload_entries")
        if not isinstance(entries, list) or len(entries) != 12:
            raise R43MaterializerError(f"R43_PAYLOAD_ENTRY_COUNT_INVALID:{selector}")
        entry_map: dict[str, dict[str, Any]] = {}
        row_prefix = str(row.get("output_relative", "")) + "/"
        for entry in entries:
            if not isinstance(entry, Mapping) or not str(entry.get("path", "")).startswith(row_prefix):
                raise R43MaterializerError(f"R43_PAYLOAD_ENTRY_OUTSIDE_ROW:{selector}")
            path = str(entry["path"])
            if path in entry_map:
                raise R43MaterializerError(f"R43_PAYLOAD_ENTRY_DUPLICATE:{selector}:{path}")
            file_path = _safe_project_file(root, path, expected_bytes=int(entry["bytes"]), expected_sha256=str(entry["sha256"]))
            entry_map[path] = dict(entry)
        expected_names = {
            "E1_INTENT_V1.json", "E1_INTENT_V1.json.sha256",
            "D_EDITORIAL_ENVELOPE_V1.json", "D_EDITORIAL_ENVELOPE_V1.json.sha256",
        }
        if not expected_names.issubset({PurePosixPath(p).name for p in entry_map}):
            raise R43MaterializerError(f"R43_REQUIRED_E1_D_PAYLOADS_MISSING:{selector}")
        intent_rel = row_prefix + "E1_INTENT_V1.json"
        envelope_rel = row_prefix + "D_EDITORIAL_ENVELOPE_V1.json"
        intent_path = _safe_project_file(root, intent_rel, expected_bytes=entry_map[intent_rel]["bytes"], expected_sha256=entry_map[intent_rel]["sha256"])
        envelope_path = _safe_project_file(root, envelope_rel, expected_bytes=entry_map[envelope_rel]["bytes"], expected_sha256=entry_map[envelope_rel]["sha256"])
        intent_sidecar = _sha_sidecar(intent_path, entry_map[intent_rel]["sha256"], entry_map[intent_rel + ".sha256"]["sha256"])
        envelope_sidecar = _sha_sidecar(envelope_path, entry_map[envelope_rel]["sha256"], entry_map[envelope_rel + ".sha256"]["sha256"])
        intent = json.loads(intent_path.read_text(encoding="utf-8-sig"))
        envelope = json.loads(envelope_path.read_text(encoding="utf-8-sig"))
        intent_result = _validate_challenge_intent(intent, selector, row["request_id"])
        envelope_result = _validate_challenge_envelope(envelope, intent, selector, contract["frames"])
        config_path = _safe_project_file(root, f"challenges/{selector}.json")
        config_raw = config_path.read_bytes()
        config = json.loads(config_raw.decode("utf-8-sig"))
        video = config.get("video", {})
        generation = config.get("generation", {})
        duration = sum(float(video.get(name, 0)) for name in ("hook_duration", "game_duration", "reveal_duration", "cta_duration"))
        config_frames = round(duration * int(video.get("fps", 0)))
        if config.get("challenge_id", config.get("id")) != selector or generation.get("seed") != contract["seed"] or video.get("fps") != 60 or config_frames != contract["frames"]:
            raise R43MaterializerError(f"R43_CANONICAL_SOURCE_CONFIG_CONTRACT_MISMATCH:{selector}")
        if config.get("audio") not in (None, {}, False):
            raise R43MaterializerError(f"R43_CANONICAL_SOURCE_CONFIG_AUDIO_PRESENT:{selector}")
        # Every row payload file must be part of the signed receipt; do not silently
        # accept an extra file in its evidence directory.
        row_dir = root.joinpath(*PurePosixPath(row_prefix.rstrip("/")).parts)
        actual_row_files = {p.relative_to(root).as_posix() for p in row_dir.rglob("*") if p.is_file() and not _is_reparse(p)}
        if actual_row_files != set(entry_map):
            raise R43MaterializerError(f"R43_ROW_PAYLOAD_INVENTORY_MISMATCH:{selector}")
        verified_rows.append({
            "selector": selector,
            "request_id": row["request_id"],
            "source_preparation": row["source_preparation"],
            "output_relative": row["output_relative"],
            "row_payload_entries": entry_map,
            "intent_path": str(intent_path),
            "intent_file_sha256": entry_map[intent_rel]["sha256"],
            "intent_sha256": intent_result["intent_sha256"],
            "intent_hash": intent_result["intent_hash"],
            "intent_sidecar_sha256": intent_sidecar["sha256"],
            "envelope_path": str(envelope_path),
            "envelope_file_sha256": entry_map[envelope_rel]["sha256"],
            "envelope_sidecar_sha256": envelope_sidecar["sha256"],
            "envelope_contract": envelope_result,
            "source_config_path": str(config_path),
            "source_config_sha256": _sha(config_raw),
            "gameplay_seed": contract["seed"],
            "expected_frames": contract["frames"],
            "fps": 60,
            "viewport_size": [540, 960],
            "legacy_service_version": "0.4.0-E4C",
            "r43_receipt_sha256": receipt_sha,
            "r43_row_identity_sha256": _sha(canonical_json(row)),
        })
    return {
        "schema": "C11DE-E1-CHALLENGE-VIEWPORT-R43-SOURCE-VERIFICATION-V1",
        "status": "PASS_R43_PREPARE_ONLY_SOURCE_REUSE_6_OF_6",
        "project_root": str(root),
        "receipt_path": str(resolved),
        "receipt_sha256": receipt_sha,
        "receipt_sidecar_sha256": sidecar["sha256"],
        "rows": verified_rows,
        "total_source_frames": 3600,
        "source_fps": 60,
        "runtime_authorization_files_created": 0,
        "runtime_invocations": 0,
        "media_created": False,
        "release_authority": "NONE",
    }


def write_prepared_batch_descriptor(
    *,
    project_root: Path | str,
    batch_output_directory: Path | str,
    verified_source_set: Mapping[str, Any],
    bindings: Mapping[str, Mapping[str, Any]],
    source_config_pins: Mapping[str, str],
    e1_service_sha256: str,
    process_owner_sha256: str,
    godot_executable_path: Path | str,
    godot_executable_sha256: str,
    godot_version: str,
    cache_redirect_plan: Mapping[str, Any],
    canonical_lock_path: Path | str,
    wrapper_scene: str,
    capture_source_pins: Mapping[str, str],
) -> dict[str, Any]:
    """E1-facing serializer for a non-dispatchable batch descriptor; creates no auth/D4.8 files."""
    root = Path(project_root).resolve(strict=True)
    output = Path(batch_output_directory)
    if not output.is_absolute():
        raise R43MaterializerError("BATCH_OUTPUT_DIRECTORY_MUST_BE_ABSOLUTE")
    parent = output.parent.resolve(strict=True)
    try:
        parent.relative_to(root)
    except ValueError:
        pass
    else:
        raise R43MaterializerError("BATCH_OUTPUT_DIRECTORY_MUST_BE_OUTSIDE_PROJECT")
    if output.exists() or _is_reparse(output):
        raise R43MaterializerError("BATCH_OUTPUT_DIRECTORY_EXISTS_OR_REPARSE")
    for part in (output,):
        if _is_reparse(part.parent):
            raise R43MaterializerError("BATCH_OUTPUT_PARENT_REPARSE_POINT")
    if set(bindings) != set(SELECTORS):
        raise R43MaterializerError("VIEWPORT_BINDING_SET_NOT_EXACTLY_SIX_SELECTORS")
    if set(source_config_pins) != set(SELECTORS):
        raise R43MaterializerError("SOURCE_CONFIG_PIN_SET_NOT_EXACTLY_SIX_SELECTORS")
    if verified_source_set.get("status") != "PASS_R43_PREPARE_ONLY_SOURCE_REUSE_6_OF_6" or len(verified_source_set.get("rows", [])) != 6:
        raise R43MaterializerError("R43_VERIFIED_SOURCE_SET_REQUIRED")
    for row in verified_source_set["rows"]:
        selector = row["selector"]
        if source_config_pins[selector] != row["source_config_sha256"]:
            raise R43MaterializerError(f"SOURCE_CONFIG_PIN_MISMATCH:{selector}")
        binding = bindings[selector]
        if not isinstance(binding, Mapping) or not isinstance(binding.get("binding"), Mapping):
            raise R43MaterializerError(f"VIEWPORT_BINDING_RECORD_INVALID:{selector}")
        binding_path = Path(str(binding.get("binding_path", "")))
        binding_file_sha = str(binding.get("binding_file_sha256", ""))
        try:
            resolved_binding = binding_path.resolve(strict=True)
        except (OSError, RuntimeError) as exc:
            raise R43MaterializerError(f"VIEWPORT_BINDING_FILE_MISSING:{selector}") from exc
        if not binding_path.is_absolute() or resolved_binding != binding_path or not resolved_binding.is_file() or _is_reparse(binding_path):
            raise R43MaterializerError(f"VIEWPORT_BINDING_FILE_UNSAFE:{selector}")
        try:
            resolved_binding.relative_to(root)
        except ValueError:
            pass
        else:
            raise R43MaterializerError(f"VIEWPORT_BINDING_MUST_BE_OUTSIDE_PROJECT:{selector}")
        binding_raw = resolved_binding.read_bytes()
        if _sha(binding_raw) != binding_file_sha:
            raise R43MaterializerError(f"VIEWPORT_BINDING_FILE_SHA256_MISMATCH:{selector}")
        record = dict(binding["binding"])
        record_unsigned = dict(record)
        record_hash = record_unsigned.pop("binding_sha256", None)
        if record_hash != _sha(canonical_json(record_unsigned)) or record.get("status") != "CHALLENGE_VIEWPORT_BOUND_PREPARE_ONLY_NOT_DISPATCHED":
            raise R43MaterializerError(f"VIEWPORT_BINDING_SELF_HASH_OR_STATUS_INVALID:{selector}")
        if record.get("selection", {}).get("value") != selector or record.get("intent_hash") != row["intent_hash"] or record.get("source_identity", {}).get("editorial_envelope_sha256") != row["envelope_file_sha256"]:
            raise R43MaterializerError(f"VIEWPORT_BINDING_SOURCE_IDENTITY_MISMATCH:{selector}")
    if output.exists() or _is_reparse(output):
        raise R43MaterializerError("BATCH_OUTPUT_DIRECTORY_EXISTS_OR_REPARSE")
    output.mkdir(parents=False, exist_ok=False)
    auth_path = output / "authorization" / "CHALLENGE_VIEWPORT_BATCH_ONE_SHOT_AUTHORIZATION.json"
    d4_8_path = output / "authorization" / "CHALLENGE_VIEWPORT_D4_8_TEST_ONLY_RESOLUTION.json"
    lock = Path(canonical_lock_path)
    if not lock.is_absolute():
        raise R43MaterializerError("CANONICAL_PROCESS_LOCK_PATH_MUST_BE_ABSOLUTE")
    try:
        lock.parent.resolve(strict=False).relative_to(root)
    except ValueError:
        pass
    else:
        raise R43MaterializerError("CANONICAL_PROCESS_LOCK_PATH_MUST_BE_OUTSIDE_PROJECT")
    if not re.fullmatch(r"[0-9a-f]{64}", e1_service_sha256) or not re.fullmatch(r"[0-9a-f]{64}", process_owner_sha256) or not re.fullmatch(r"[0-9a-f]{64}", godot_executable_sha256):
        raise R43MaterializerError("BATCH_SOURCE_PIN_MALFORMED")
    if not capture_source_pins or any(not re.fullmatch(r"[0-9a-f]{64}", str(v)) for v in capture_source_pins.values()):
        raise R43MaterializerError("CAPTURE_SOURCE_PINS_MALFORMED")
    jobs: list[dict[str, Any]] = []
    for row in verified_source_set["rows"]:
        selector = row["selector"]
        contract = SELECTOR_CONTRACT[selector]
        binding = bindings[selector]
        binding_path = Path(str(binding["binding_path"]))
        jobs.append({
            "selector": selector,
            "gameplay_seed": contract["seed"],
            "expected_frames": contract["frames"],
            "fps": 60,
            "viewport_size": [540, 960],
            "source_config_path": row["source_config_path"],
            "source_config_sha256": source_config_pins[selector],
            "editorial_envelope_path": row["envelope_path"],
            "editorial_envelope_sha256": row["envelope_file_sha256"],
            "e1_intent_path": row["intent_path"],
            "e1_intent_file_sha256": row["intent_file_sha256"],
            "e1_intent_sha256": row["intent_sha256"],
            "e1_intent_hash": row["intent_hash"],
            "e1_viewport_binding_path": str(binding_path),
            "e1_viewport_binding_file_sha256": binding["binding_file_sha256"],
            "e1_viewport_binding_sha256": binding["binding"]["binding_sha256"],
            "r43_provenance": {
                "receipt_path": verified_source_set["receipt_path"],
                "receipt_sha256": verified_source_set["receipt_sha256"],
                "row_identity_sha256": row["r43_row_identity_sha256"],
                "legacy_service_version": row["legacy_service_version"],
                "intent_payload_sha256": row["intent_file_sha256"],
                "envelope_payload_sha256": row["envelope_file_sha256"],
            },
            "output_dir": str(output / "capture" / selector),
            "capture_manifest_path": str(output / "manifests" / f"{selector}_FRAME_CAPTURE_MANIFEST.json"),
            "child_runtime_authorization_path": str(output / "authorization" / f"{selector}_CHILD_AUTH.json"),
            "child_consumption_receipt_path": str(output / "consumption" / f"{selector}_CHILD_CONSUMPTION.json"),
            "log_path": str(output / "logs" / f"{selector}_godot.log"),
        })
    descriptor = {
        "schema": "C11DE-E1-CHALLENGE-VIEWPORT-BATCH-DESCRIPTOR-V2",
        "status": "PREPARED_E1_NOT_DISPATCHED",
        "batch_mode": "R43_HISTORICAL_PREPARE_REUSE_NO_RERUN",
        "project_root": str(root),
        "e1_service_sha256": e1_service_sha256,
        "process_owner_sha256": process_owner_sha256,
        "godot_executable_path": str(Path(godot_executable_path)),
        "godot_executable_sha256": godot_executable_sha256,
        "godot_version": godot_version,
        "wrapper_scene": wrapper_scene,
        "capture_route_id": "C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V3",
        "fps": 60,
        "viewport_size": [540, 960],
        "selectors": list(SELECTORS),
        "total_frames": 3600,
        "total_native_duration_seconds": 60,
        "r43_source_set": {
            "receipt_path": verified_source_set["receipt_path"],
            "receipt_sha256": verified_source_set["receipt_sha256"],
            "receipt_sidecar_sha256": verified_source_set["receipt_sidecar_sha256"],
        },
        "cache_redirect_plan": dict(cache_redirect_plan),
        "cache_redirect_plan_sha256": cache_redirect_plan.get("plan_sha256"),
        "cache_redirect_transaction_root": cache_redirect_plan.get("external_transaction_root"),
        "runtime_authorization_path": str(auth_path),
        "d4_8_resolution_path": str(d4_8_path),
        "d4_8_resolution_sha256": None,
        "batch_consumption_receipt_path": str(output / "consumption" / "BATCH_CONSUMPTION.json"),
        "batch_receipt_path": str(output / "receipts" / "BATCH_RECEIPT.json"),
        "lock_path": str(lock),
        "capture_source_pins": dict(capture_source_pins),
        "jobs": jobs,
        "authorization_materialization": {
            "runtime_authorization_file_created": False,
            "d4_8_resolution_file_created": False,
            "one_shot_consumed": False,
            "operator_approval_required": True,
            "governance_approval_required": True,
        },
        "governance": {
            "process_owner": "E1_SERVICE_ONLY", "max_concurrent_godot_processes": 1,
            "dispatch_authorized": False, "runtime_authorized": False,
            "project_cache_redirect_runtime_authorized": False,
            "project_source_files_modified": False, "project_cache_modified_during_prepare": False,
            "movie_writer": False, "audio_output": False, "pcm_artifacts": False,
            "ffmpeg": False, "ffprobe": False, "mux": False,
            "media_created": False, "release_authority": "NONE",
        },
    }
    unsigned = dict(descriptor)
    descriptor["descriptor_sha256"] = _sha(canonical_json(unsigned))
    descriptor_path = output / "CHALLENGE_VIEWPORT_BATCH_DESCRIPTOR_V2.json"
    payload = (json.dumps(descriptor, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    fd = os.open(str(descriptor_path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "wb", closefd=False) as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(fd)
    return {"descriptor": descriptor, "descriptor_path": str(descriptor_path), "descriptor_file_sha256": _sha(payload), "status": "PASS_CHALLENGE_VIEWPORT_BATCH_PREPARE_ONLY"}
