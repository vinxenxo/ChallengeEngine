#!/usr/bin/env python3
"""C11-E Smoke18 Challenge: current-binding six-row reconciliation, PREPARE_ONLY.

Reads the existing 19-Nov E6 editorial binding, the already-consumed 26-Nov G2
runtime readback, and Matrix V4 candidate identities. It emits one six-row
manifest with three nested A/B_REPEAT/C probes per row. It does not create E1
intents or D envelopes, invoke Godot, call MovieWriter, invoke D3/audio, use
FFmpeg/FFprobe, create media, consume BatchId, dispatch, or change authority.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping

ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_six_row_binding_prepare_only_v2")

MATRIX_REL = "definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json"
FIXTURE_REL = "definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json"
BINDING_RUN_ID = "E6CHEDITORIALBIND_20261119T074340Z_361029B4"
BINDING_ROOT_REL = f"artifacts/tests/c11e/e6_challenge_editorial_binding_prepare_only/{BINDING_RUN_ID}"
BINDING_MANIFEST_REL = f"{BINDING_ROOT_REL}/E6_CHALLENGE_EDITORIAL_BINDING_MANIFEST_V1.json"
BINDING_RECEIPT_REL = f"{BINDING_ROOT_REL}/E6_CHALLENGE_EDITORIAL_BINDING_RECEIPT_V1.json"
G2_RUN_ID = "E6CHALLENGERB_20261126T162227Z_8A803EE5"
G2_ROOT_REL = f"artifacts/tests/c11e/e6_challenge_runtime_readback/{G2_RUN_ID}"
G2_REPORT_REL = f"{G2_ROOT_REL}/C11E_E6_CHALLENGE_RUNTIME_READBACK_REPORT_V1.json"
G2_RECEIPT_REL = f"{G2_ROOT_REL}/C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json"

EXPECTED = {
    "matrix_sha256": "6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7",
    "matrix_identity_sha256": "ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa",
    "fixture_sha256": "a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa",
    "binding_manifest_sha256": "1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16a4e6a54e8ff3",
    "binding_receipt_sha256": "ef0e2b7b6c3efdbb6a715730b783da79c0c13f5ca9df34e00e2ce6cbfcbc6b83",
    "g2_report_sha256": "010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5",
    "g2_receipt_sha256": "cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94",
    "binding_manifest_run": BINDING_RUN_ID,
    "g2_run": G2_RUN_ID,
    "g2_policy_sha256": "118a009b709b13b7da2395ee7959fd247401ba6f489e2164be60bd9a89e8f9e9",
    "g2_manifest_sha256": "c503f938461b13007b41db40851b67ee6f264dc31b358bcede538a6eb7bb5025",
}

ANCHOR_PINS = (
    ("release/C11C_FREEZE_PACKAGE_MANIFEST.json", 796318, "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"),
    ("definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json", 12996, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"),
    ("AGENTS.md", 4181, "3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5"),
    (".continue/rules/CONTINUE.md", 2176, "09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728"),
    ("tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd", 26627, "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"),
    ("tools/c11d/d3/c11d_music_engine_v5.py", 5256, "03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1"),
    ("definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json", 2818, "0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de"),
    (FIXTURE_REL, 8128, EXPECTED["fixture_sha256"]),
    (MATRIX_REL, 151984, EXPECTED["matrix_sha256"]),
)

EXTRA_STATIC_PINS = (
    ("definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json", 1943, "12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8"),
    ("definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json", 3313, "8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2"),
)

CHALLENGE_SELECTORS = (
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
    "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
)
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
EXPECTED_MUSIC_SEEDS = {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002}
FIXTURE_COPY = {
    "title": "E6 · DESAFÍO EN PRUEBA",
    "subtitle": "RITMO Y PRECISIÓN EN PRUEBA",
    "call_to_action": "PROBAR DESAFÍO",
}
EXPECTED_ROW_DISPOSITIONS = {
    "CHALLENGE_001": "FRESH_REQUIRED",
    "CHALLENGE_002": "FRESH_REQUIRED",
    "CHALLENGE_004": "REUSE_CONDITIONAL_ANCHOR_ONLY",
    "CHALLENGE_005": "FRESH_REQUIRED",
    "CHALLENGE_006": "FRESH_REQUIRED",
    "CHALLENGE_007": "FRESH_REQUIRED",
}


class ReadbackError(RuntimeError):
    """Fail-closed error for Challenge row-level current-binding readback."""


def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_embedded_sha_constants() -> None:
    for key, value in EXPECTED.items():
        if key.endswith("sha256") and (not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value)):
            raise ReadbackError(f"EMBEDDED_SHA256_CONSTANT_INVALID:{key}:{len(str(value))}")
    for rel, size, digest in (*ANCHOR_PINS, *EXTRA_STATIC_PINS):
        if not re.fullmatch(r"[0-9a-f]{64}", digest) or size <= 0 or not rel:
            raise ReadbackError(f"EMBEDDED_SOURCE_PIN_INVALID:{rel}")


def safe_relative_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise ReadbackError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    raw_parts = value.split("/")
    p = PurePosixPath(value)
    if p.is_absolute() or PureWindowsPath(value).is_absolute() or any(part in ("", ".", "..") for part in raw_parts):
        raise ReadbackError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return p


def reject_reparse_chain(root: Path, candidate: Path) -> None:
    """Reject symlinks/junctions/reparse points in every existing component."""
    root_abs = root.resolve(strict=True)
    try:
        rel = candidate.relative_to(root)
    except ValueError as exc:
        raise ReadbackError(f"PATH_ESCAPES_PROJECT:{candidate}") from exc
    cursor = root_abs
    for part in rel.parts:
        cursor = cursor / part
        try:
            st = cursor.lstat()
        except FileNotFoundError as exc:
            raise ReadbackError(f"SOURCE_PATH_MISSING:{cursor}") from exc
        if stat.S_ISLNK(st.st_mode):
            raise ReadbackError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")
        attrs = getattr(st, "st_file_attributes", 0)
        reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
        if attrs & reparse_flag:
            raise ReadbackError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")


def resolve_project_file(root: Path, relative: str) -> Path:
    rel = safe_relative_path(relative)
    candidate = root.joinpath(*rel.parts)
    if not candidate.is_file():
        raise ReadbackError(f"SOURCE_FILE_MISSING:{relative}")
    reject_reparse_chain(root, candidate)
    return candidate.resolve(strict=True)


def verify_file(root: Path, relative: str, expected_sha: str, expected_bytes: int | None = None) -> dict[str, Any]:
    path = resolve_project_file(root, relative)
    size = path.stat().st_size
    digest = sha256_file(path)
    if expected_bytes is not None and size != expected_bytes:
        raise ReadbackError(f"SOURCE_BYTES_MISMATCH:{relative}:{size}:{expected_bytes}")
    if digest != expected_sha.lower():
        raise ReadbackError(f"SOURCE_SHA256_MISMATCH:{relative}:{digest}:{expected_sha}")
    return {"path": relative, "bytes": size, "sha256": digest, "status": "PASS"}


def read_json(root: Path, relative: str) -> dict[str, Any]:
    path = resolve_project_file(root, relative)
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ReadbackError(f"INVALID_JSON:{relative}:{exc}") from exc
    if not isinstance(value, dict):
        raise ReadbackError(f"JSON_ROOT_NOT_OBJECT:{relative}")
    return value


def verify_sidecar(root: Path, relative: str, expected_sha: str) -> dict[str, Any]:
    path = resolve_project_file(root, relative + ".sha256")
    try:
        text = path.read_text(encoding="ascii").strip()
    except Exception as exc:
        raise ReadbackError(f"SIDECAR_NOT_ASCII:{relative}:{exc}") from exc
    expected = f"{expected_sha.lower()}  {Path(relative).name}"
    if text != expected:
        raise ReadbackError(f"SIDECAR_IDENTITY_MISMATCH:{relative}:{text!r}:{expected!r}")
    return {"path": relative + ".sha256", "sha256": sha256_file(path), "status": "PASS"}


def verify_optional_sidecar(root: Path, relative: str, expected_sha: str) -> dict[str, Any]:
    """Verify a source sidecar when present; never synthesize missing historical sidecars.

    The content itself is always mandatory and hash-checked against the current binding
    manifest/G2 runtime evidence. Some sidecars are omitted from the representative ZIP
    snapshot, so their absence is recorded rather than guessed or repaired.
    """
    side_rel = relative + ".sha256"
    side_candidate = root.joinpath(*safe_relative_path(side_rel).parts)
    if not side_candidate.exists() and not side_candidate.is_symlink():
        return {"path": side_rel, "sha256": None, "status": "OPTIONAL_ABSENT_NOT_SYNTHESIZED"}
    return verify_sidecar(root, relative, expected_sha)


def rehash_records(root: Path, records: list[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Rehash every mandatory preimage after evidence writing; optional absent sidecars remain absent."""
    post: list[dict[str, Any]] = []
    for record in records:
        status = record.get("status")
        if status == "OPTIONAL_ABSENT_NOT_SYNTHESIZED":
            side_path = root.joinpath(*safe_relative_path(str(record["path"])).parts)
            if side_path.exists() or side_path.is_symlink():
                raise ReadbackError(f"OPTIONAL_SIDECAR_APPEARED_DURING_RUN:{record['path']}")
            post.append(dict(record))
            continue
        actual = verify_file(root, str(record["path"]), str(record["sha256"]), record.get("bytes"))
        post.append(actual)
    return post


def hash_log(root: Path, g2_root_rel: str, log_name: str, expected_sha: str) -> dict[str, Any]:
    safe_relative_path(log_name)
    relative = f"{g2_root_rel}/{log_name}"
    record = verify_file(root, relative, expected_sha)
    record["role"] = "G2_RUNTIME_LOG"
    return record


def validate_matrix_row_identity(row: Mapping[str, Any]) -> str:
    supplied = row.get("row_identity_sha256")
    if not isinstance(supplied, str) or not re.fullmatch(r"[0-9a-f]{64}", supplied):
        raise ReadbackError(f"MATRIX_ROW_IDENTITY_FIELD_INVALID:{row.get('scenario_id')}")
    payload = {k: v for k, v in row.items() if k != "row_identity_sha256"}
    actual = sha256_bytes(canonical_json_bytes(payload))
    if actual != supplied:
        raise ReadbackError(f"MATRIX_ROW_IDENTITY_MISMATCH:{row.get('scenario_id')}:{actual}:{supplied}")
    return actual


def index_outputs(binding: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    outputs = binding.get("outputs")
    if not isinstance(outputs, list) or len(outputs) != 18:
        raise ReadbackError("BINDING_OUTPUT_COUNT_NOT_18")
    result: dict[str, dict[str, Any]] = {}
    for item in outputs:
        if not isinstance(item, dict):
            raise ReadbackError("BINDING_OUTPUT_ROW_NOT_OBJECT")
        target_id = item.get("target_id")
        if not isinstance(target_id, str) or target_id in result:
            raise ReadbackError(f"BINDING_TARGET_ID_DUPLICATE_OR_INVALID:{target_id}")
        result[target_id] = item
    return result


def index_runtime(runtime_report: Mapping[str, Any]) -> dict[tuple[str, str], dict[str, Any]]:
    rows = runtime_report.get("nested_probe_rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise ReadbackError("G2_RUNTIME_PROBE_COUNT_NOT_18")
    result: dict[tuple[str, str], dict[str, Any]] = {}
    for item in rows:
        if not isinstance(item, dict):
            raise ReadbackError("G2_RUNTIME_ROW_NOT_OBJECT")
        key = (str(item.get("selector")), str(item.get("variant")))
        if key in result:
            raise ReadbackError(f"G2_RUNTIME_ROW_DUPLICATE:{key}")
        result[key] = item
    return result


def validate_g2_governance(report: Mapping[str, Any], receipt: Mapping[str, Any]) -> None:
    expected = {
        "run_id": G2_RUN_ID,
        "status": "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY",
        "policy_sha256": EXPECTED["g2_policy_sha256"],
        "manifest_sha256": EXPECTED["g2_manifest_sha256"],
        "runtime_processes_planned": 18,
        "runtime_processes_completed": 18,
        "godot_processes_planned_total": 19,
        "godot_processes_completed_total": 19,
        "max_concurrent_processes": 1,
        "media_outputs_created": 0,
        "renderer_input_emitted": False,
        "audio_generated": False,
        "ffmpeg_invoked": False,
        "ffprobe_invoked": False,
        "mux_invoked": False,
        "new_batch_id_consumed": False,
        "production_dispatch": False,
        "release_authority": "NONE",
    }
    for key, value in expected.items():
        if report.get(key) != value:
            raise ReadbackError(f"G2_REPORT_FIELD_MISMATCH:{key}:{report.get(key)!r}:{value!r}")
    if report.get("d4_8_v2") != "BLOCKED_UNCHANGED" or report.get("e6_accepted") != 0:
        raise ReadbackError("G2_GOVERNANCE_STATE_MISMATCH")
    if receipt.get("run_id") != G2_RUN_ID or receipt.get("report_sha256") != EXPECTED["g2_report_sha256"]:
        raise ReadbackError("G2_RECEIPT_REPORT_CROSSLINK_MISMATCH")
    if receipt.get("status") != "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY" or receipt.get("processes_completed") != 18:
        raise ReadbackError("G2_RECEIPT_STATUS_OR_COUNT_MISMATCH")


def validate_field_projection(envelope: Mapping[str, Any], binding_output: Mapping[str, Any], selector: str) -> dict[str, Any]:
    visible = binding_output.get("visible_fields")
    suppressed = binding_output.get("suppressed_zero_window_fields")
    if not isinstance(visible, list) or not isinstance(suppressed, list):
        raise ReadbackError(f"BINDING_FIELD_LIST_INVALID:{selector}")
    if set(visible) & set(suppressed):
        raise ReadbackError(f"VISIBLE_SUPPRESSED_OVERLAP:{selector}")
    fields = envelope.get("fields")
    if not isinstance(fields, list):
        raise ReadbackError(f"ENVELOPE_FIELDS_INVALID:{selector}")
    by_name = {f.get("field"): f for f in fields if isinstance(f, dict)}
    for name in visible:
        if name not in FIXTURE_COPY:
            raise ReadbackError(f"UNEXPECTED_VISIBLE_FIELD:{selector}:{name}")
        field = by_name.get(name)
        if not field or field.get("disposition") != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
            raise ReadbackError(f"VISIBLE_FIELD_NOT_READY:{selector}:{name}")
        if field.get("effective_value") != FIXTURE_COPY[name]:
            raise ReadbackError(f"VISIBLE_FIELD_FIXTURE_VALUE_MISMATCH:{selector}:{name}")
        if not field.get("source_frame_ranges"):
            raise ReadbackError(f"VISIBLE_FIELD_HAS_NO_SOURCE_RANGE:{selector}:{name}")
    for name in suppressed:
        field = by_name.get(name)
        if not field or field.get("disposition") != "OMITTED_EMPTY" or field.get("effective_value") != "":
            raise ReadbackError(f"ZERO_WINDOW_FIELD_NOT_OMITTED_EMPTY:{selector}:{name}")
        ranges = field.get("source_frame_ranges", [])
        if any(isinstance(r, dict) and int(r.get("end_frame", 0)) > int(r.get("start_frame", 0)) for r in ranges):
            raise ReadbackError(f"ZERO_WINDOW_FIELD_HAS_NONZERO_DRAW_RANGE:{selector}:{name}")
        if "GAME" in field.get("source_phase_windows", []):
            raise ReadbackError(f"ZERO_WINDOW_FIELD_FALLBACK_TO_GAME_FORBIDDEN:{selector}:{name}")
    return {"visible_fields": list(visible), "suppressed_zero_window_fields": list(suppressed)}


def validate_triplet_relations(row: Mapping[str, Any], nested: list[Mapping[str, Any]]) -> None:
    if len(nested) != 3:
        raise ReadbackError(f"CHALLENGE_ROW_NESTED_PROBE_COUNT_NOT_3:{row.get('selector')}")
    by_variant = {str(item.get("variant")): item for item in nested}
    if set(by_variant) != set(VARIANTS):
        raise ReadbackError(f"CHALLENGE_VARIANT_SET_MISMATCH:{row.get('selector')}:{sorted(by_variant)}")
    gameplay = {int(by_variant[v].get("gameplay_seed", -1)) for v in VARIANTS}
    if gameplay != {int(row.get("gameplay_seed", -2))}:
        raise ReadbackError(f"GAMEPLAY_SEED_NOT_SHARED_A_B_C:{row.get('selector')}")
    music = {v: int(by_variant[v].get("music_seed", -1)) for v in VARIANTS}
    if music != EXPECTED_MUSIC_SEEDS:
        raise ReadbackError(f"MUSIC_SEED_RELATION_MISMATCH:{row.get('selector')}:{music}")


def derive_rows(
    matrix: Mapping[str, Any],
    binding: Mapping[str, Any],
    runtime_report: Mapping[str, Any],
    envelopes: Mapping[str, Mapping[str, Any]],
) -> list[dict[str, Any]]:
    matrix_rows = matrix.get("rows")
    if not isinstance(matrix_rows, list) or len(matrix_rows) != 18:
        raise ReadbackError("MATRIX_ROW_COUNT_NOT_18")
    if matrix.get("matrix_identity_sha256") != EXPECTED["matrix_identity_sha256"]:
        raise ReadbackError("MATRIX_ROOT_IDENTITY_MISMATCH")
    if matrix.get("status") != "ROW_IDENTITIES_RECONCILED_CURRENT_SUPPLIED_CHECKOUT_BOUND_CANDIDATE_NOT_FROZEN_E6_NOT_ACCEPTED":
        raise ReadbackError("MATRIX_V4_STATUS_NOT_CANDIDATE_NOT_FROZEN")
    governance = matrix.get("governance", {})
    if governance.get("e6_accepted") != 0 or governance.get("matrix_frozen") is not False or governance.get("e6_media_authorized") is not False:
        raise ReadbackError("MATRIX_V4_GOVERNANCE_STATE_MISMATCH")
    if governance.get("d4_8_v2") != "BLOCKED_IMMUTABLE" or governance.get("release_authority") != "NONE":
        raise ReadbackError("MATRIX_V4_AUTHORITY_STATE_MISMATCH")
    for row in matrix_rows:
        validate_matrix_row_identity(row)
    if matrix.get("row_identity_revalidation", {}).get("count") != 18 or matrix.get("row_identity_revalidation", {}).get("status") != "PASS_18_OF_18_IDENTITIES_UNCHANGED":
        raise ReadbackError("MATRIX_IDENTITY_REVALIDATION_NOT_PASS")
    challenge_rows = [r for r in matrix_rows if r.get("family") == "challenge"]
    if len(challenge_rows) != 6 or tuple(r.get("selector") for r in challenge_rows) != CHALLENGE_SELECTORS:
        raise ReadbackError("MATRIX_CHALLENGE_ROW_SET_OR_ORDER_MISMATCH")
    if len({r.get("row_identity_sha256") for r in challenge_rows}) != 6:
        raise ReadbackError("MATRIX_CHALLENGE_ROW_IDENTITIES_NOT_UNIQUE")

    outputs = index_outputs(binding)
    runtime_rows = index_runtime(runtime_report)
    rows_out: list[dict[str, Any]] = []
    seen_targets: set[str] = set()
    for row in challenge_rows:
        selector = str(row["selector"])
        row_id = f"E6-CH-{selector[-3:]}"
        expected_disposition = EXPECTED_ROW_DISPOSITIONS[selector]
        if row.get("e6_editorial_fixture", {}).get("fixture_id") != "E6_EDITORIAL_CHALLENGE_V1":
            raise ReadbackError(f"CHALLENGE_FIXTURE_ID_MISMATCH:{selector}")
        if row.get("e6_editorial_fixture", {}).get("title") != FIXTURE_COPY["title"] or row.get("e6_editorial_fixture", {}).get("subtitle") != FIXTURE_COPY["subtitle"] or row.get("e6_editorial_fixture", {}).get("call_to_action") != FIXTURE_COPY["call_to_action"]:
            raise ReadbackError(f"CHALLENGE_FIXTURE_COPY_MISMATCH:{selector}")
        matrix_reuse_disposition = row.get("reuse", {}).get("e6_disposition")
        expected_matrix_reuse = "REUSE_CANDIDATE_NOT_ACCEPTED" if selector == "CHALLENGE_004" else "FRESH_CHALLENGE_AV_REQUIRED"
        if matrix_reuse_disposition != expected_matrix_reuse:
            raise ReadbackError(f"CHALLENGE_REUSE_DISPOSITION_MISMATCH:{selector}:{matrix_reuse_disposition}")
        if selector == "CHALLENGE_004":
            reuse_evidence = row.get("reuse", {}).get("evidence", {})
            if reuse_evidence.get("audio_listening_review") != "PENDING":
                raise ReadbackError("CH004_AUDIO_LISTENING_PREDICATE_MUST_REMAIN_PENDING")
            if reuse_evidence.get("final_mp4_reuse", "").startswith("ACCEPT"):
                raise ReadbackError("CH004_HISTORICAL_FINAL_MP4_MUST_NOT_BE_PROMOTED")
        nested_matrix = row.get("nested_probes")
        if not isinstance(nested_matrix, list):
            raise ReadbackError(f"MATRIX_NESTED_PROBES_MISSING:{selector}")
        validate_triplet_relations(row, nested_matrix)
        timebase = row.get("source_timebase", {})
        frames = int(timebase.get("frames", -1))
        fps = int(timebase.get("fps", -1))
        duration = float(timebase.get("duration_seconds", -1))
        if fps != 60 or frames <= 0 or abs(duration - frames / fps) > 1e-9:
            raise ReadbackError(f"CHALLENGE_TIMEBASE_INVALID:{selector}")
        canonical = verify_matrix_canonical_definition(row)
        music = row.get("music", {})
        for path_key, sha_key in (("style_profile_path", "style_profile_sha256"), ("engine_path", "engine_sha256")):
            if not isinstance(music.get(path_key), str) or not isinstance(music.get(sha_key), str):
                raise ReadbackError(f"CHALLENGE_MUSIC_SOURCE_PIN_MISSING:{selector}:{path_key}")
        if music.get("profile_id") != "challenge_8bit_v1" or music.get("profile_contract") != "D3_V5_TEST_ONLY":
            raise ReadbackError(f"CHALLENGE_MUSIC_PROFILE_CONTRACT_MISMATCH:{selector}")
        if music.get("e1_tempo_bpm") != "MUST_REMAIN_NULL" or music.get("e1_duration_seconds") != "MUST_REMAIN_NULL":
            raise ReadbackError(f"CHALLENGE_E1_MUSIC_NULL_POLICY_MISMATCH:{selector}")

        row_probes: list[dict[str, Any]] = []
        matrix_nested_by_variant = {str(x.get("variant")): x for x in nested_matrix}
        for variant in VARIANTS:
            target_id = f"{row_id}::{variant}"
            if target_id not in outputs:
                raise ReadbackError(f"BINDING_TARGET_MISSING:{target_id}")
            item = outputs[target_id]
            seen_targets.add(target_id)
            if item.get("selector") != selector or item.get("variant") != variant or item.get("scenario_id") != row_id:
                raise ReadbackError(f"BINDING_ROW_PROJECTION_MISMATCH:{target_id}")
            expected_nested = matrix_nested_by_variant[variant]
            for historical_key in ("historical_static_e1_intent_sha256", "historical_static_d_envelope_sha256"):
                if not isinstance(expected_nested.get(historical_key), str) or not re.fullmatch(r"[0-9a-f]{64}", expected_nested[historical_key]):
                    raise ReadbackError(f"MATRIX_HISTORICAL_REFERENCE_IDENTITY_INVALID:{target_id}:{historical_key}")
            output_rel = f"{BINDING_ROOT_REL}/{item.get('output_relative_path')}"
            envelope = envelopes.get(output_rel)
            if not isinstance(envelope, Mapping):
                raise ReadbackError(f"BOUND_ENVELOPE_NOT_LOADED:{output_rel}")
            if envelope.get("challenge_id") != selector:
                raise ReadbackError(f"BOUND_ENVELOPE_SELECTOR_MISMATCH:{target_id}")
            e1 = envelope.get("e1_intent", {})
            request = e1.get("request", {})
            selection = request.get("selection", {})
            seeds = e1.get("seed_domains", {})
            gameplay_seed = seeds.get("gameplay", {}).get("value")
            music_seed = seeds.get("music", {}).get("value")
            music_contract = e1.get("music_contract", {})
            engine = music_contract.get("engine", {})
            style_profile = music_contract.get("style_profile", {})
            engine_request = music_contract.get("engine_request", {})
            if music_contract.get("contract_sha256") != EXTRA_STATIC_PINS[0][2] or music_contract.get("contract_path") != EXTRA_STATIC_PINS[0][0]:
                raise ReadbackError(f"BOUND_ENVELOPE_MUSIC_CONTRACT_PIN_MISMATCH:{target_id}")
            if engine.get("source_sha256") != "03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1" or engine.get("source_path") != "tools/c11d/d3/c11d_music_engine_v5.py":
                raise ReadbackError(f"BOUND_ENVELOPE_D3_ENGINE_PIN_MISMATCH:{target_id}")
            if engine.get("spec_sha256") != EXTRA_STATIC_PINS[1][2] or engine.get("spec_path") != EXTRA_STATIC_PINS[1][0]:
                raise ReadbackError(f"BOUND_ENVELOPE_D3_SPEC_PIN_MISMATCH:{target_id}")
            if style_profile.get("source_sha256") != "0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de" or style_profile.get("source_path") != "definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json":
                raise ReadbackError(f"BOUND_ENVELOPE_CHALLENGE_PROFILE_PIN_MISMATCH:{target_id}")
            if engine_request.get("tempo_bpm") is not None or engine_request.get("duration_seconds") is not None:
                raise ReadbackError(f"BOUND_ENVELOPE_D3_TEMPO_DURATION_MUST_REMAIN_NULL:{target_id}")
            if selection.get("variant_id") != selector:
                raise ReadbackError(f"BOUND_ENVELOPE_INTENT_SELECTOR_MISMATCH:{target_id}")
            if gameplay_seed != row.get("gameplay_seed") or music_seed != EXPECTED_MUSIC_SEEDS[variant]:
                raise ReadbackError(f"BOUND_ENVELOPE_SEED_BINDING_MISMATCH:{target_id}")
            if seeds.get("cross_domain_sharing") != "FORBIDDEN" or seeds.get("independent_domains") is not True or seeds.get("runtime_derivation") is not False:
                raise ReadbackError(f"BOUND_ENVELOPE_SEED_DOMAIN_POLICY_MISMATCH:{target_id}")
            time_env = envelope.get("source_timebase", {})
            if time_env.get("fps") != fps or time_env.get("total_frames") != frames:
                raise ReadbackError(f"BOUND_ENVELOPE_TIMEBASE_MISMATCH:{target_id}")
            phase_ranges = envelope.get("source_phase_ranges", [])
            phase_counts: dict[str, int] = {}
            for phase in phase_ranges:
                name = str(phase.get("phase"))
                start = int(phase.get("start_frame", -1))
                end = int(phase.get("end_frame", -1))
                if start < 0 or end < start or end > frames:
                    raise ReadbackError(f"BOUND_ENVELOPE_PHASE_RANGE_INVALID:{target_id}:{name}")
                phase_counts[name] = end - start
            if sum(phase_counts.values()) != frames:
                raise ReadbackError(f"BOUND_ENVELOPE_PHASES_DO_NOT_COVER_TIMEBASE:{target_id}")
            if int(item.get("hook_frames", -1)) != phase_counts.get("HOOK", 0) or int(item.get("cta_frames", -1)) != phase_counts.get("CTA", 0):
                raise ReadbackError(f"BINDING_PHASE_COUNT_MISMATCH:{target_id}")
            if row_probes and phase_counts != row_probes[0]["phase_frame_counts"]:
                raise ReadbackError(f"A_B_C_PHASE_FRAME_COUNTS_DIFFER:{target_id}")
            field_projection = validate_field_projection(envelope, item, selector)

            runtime = runtime_rows.get((selector, variant))
            if not runtime or runtime.get("status") != "PASS_TEST_ONLY" or runtime.get("exit_code") != 0:
                raise ReadbackError(f"G2_RUNTIME_PROBE_NOT_PASS:{target_id}")
            summary = runtime.get("runtime_summary", {})
            current_intent_hash = e1.get("identity", {}).get("intent_hash")
            if summary.get("envelope_sha256") != item.get("output_sha256") or summary.get("intent_hash") != current_intent_hash:
                raise ReadbackError(f"G2_RUNTIME_BOUND_ENVELOPE_CROSSLINK_MISMATCH:{target_id}")
            if expected_nested.get("g2_runtime_envelope_sha256") != item.get("output_sha256") or expected_nested.get("g2_runtime_intent_hash") != current_intent_hash:
                raise ReadbackError(f"MATRIX_G2_ENVELOPE_CROSSLINK_MISMATCH:{target_id}")
            if summary.get("frames_seen") != frames or expected_nested.get("frames_seen") != frames:
                raise ReadbackError(f"G2_RUNTIME_FRAME_COUNT_MISMATCH:{target_id}")
            expected_header = phase_counts.get("HOOK", 0)
            expected_footer = phase_counts.get("CTA", 0)
            if summary.get("header_d_owner_frames") != expected_header or summary.get("footer_d_owner_frames") != expected_footer:
                raise ReadbackError(f"G2_RUNTIME_REGION_OWNER_FRAME_MISMATCH:{target_id}")
            for key in ("renderer_input_emitted", "media_created", "production_dispatch"):
                if summary.get(key) is not False:
                    raise ReadbackError(f"G2_RUNTIME_BOUNDARY_VIOLATION:{target_id}:{key}")

            row_probes.append({
                "target_id": target_id,
                "variant": variant,
                "gameplay_seed": int(gameplay_seed),
                "music_seed_metadata_only": int(music_seed),
                "source_intent": {"path": item["source_intent_path"], "sha256": item["source_intent_sha256"]},
                "source_d_envelope": {"path": item["source_envelope_path"], "sha256": item["source_envelope_sha256"]},
                "matrix_historical_static_references": {
                    "e1_intent_sha256": expected_nested["historical_static_e1_intent_sha256"],
                    "d_envelope_sha256": expected_nested["historical_static_d_envelope_sha256"],
                    "relationship": "SEPARATE_HISTORICAL_LINEAGE_NOT_EQUAL_TO_CURRENT_BINDING_SOURCE_INPUTS",
                },
                "e6_bound_envelope": {"path": output_rel, "sha256": item["output_sha256"], "bytes": item["output_bytes"]},
                "bound_e1_intent_hash": current_intent_hash,
                "g2_runtime": {
                    "run_id": G2_RUN_ID,
                    "status": runtime["status"],
                    "frames_seen": summary["frames_seen"],
                    "header_d_owner_frames": summary["header_d_owner_frames"],
                    "footer_d_owner_frames": summary["footer_d_owner_frames"],
                    "stdout_sha256": runtime["stdout_sha256"],
                    "stderr_sha256": runtime["stderr_sha256"],
                },
                "phase_frame_counts": phase_counts,
                "editorial": field_projection,
                "engine_request": {
                    "music_profile_id": e1.get("music_contract", {}).get("style_profile", {}).get("profile_id"),
                    "tempo_bpm": e1.get("music_contract", {}).get("engine_request", {}).get("tempo_bpm"),
                    "duration_seconds": e1.get("music_contract", {}).get("engine_request", {}).get("duration_seconds"),
                    "engine_invoked": e1.get("music_contract", {}).get("engine_invoked"),
                    "status": e1.get("music_contract", {}).get("status"),
                },
            })
        if len(row_probes) != 3:
            raise ReadbackError(f"CHALLENGE_ROW_PROBE_CLOSURE_FAILED:{selector}")
        if row_probes[0]["engine_request"]["tempo_bpm"] is not None or row_probes[0]["engine_request"]["duration_seconds"] is not None:
            raise ReadbackError(f"CHALLENGE_E1_TEMPO_DURATION_MUST_REMAIN_NULL:{selector}")
        if row_probes[0]["engine_request"]["engine_invoked"] is not False or row_probes[0]["engine_request"]["status"] != "PLANNED_NOT_RENDERED":
            raise ReadbackError(f"CHALLENGE_MUSIC_ENGINE_MUST_REMAIN_UNINVOKED:{selector}")
        rows_out.append({
            "row_id": row_id,
            "matrix_scenario_id": row["scenario_id"],
            "selector": selector,
            "matrix_row_identity_sha256": row["row_identity_sha256"],
            "canonical_definition": canonical,
            "gameplay_seed": int(row["gameplay_seed"]),
            "source_timebase": {"fps": fps, "frames": frames, "duration_seconds": duration},
            "editorial_fixture": {"fixture_id": "E6_EDITORIAL_CHALLENGE_V1", **FIXTURE_COPY},
            "reuse_disposition": expected_disposition,
            "visual_source_slot": {
                "slot_id": f"{row_id}::VISUAL_SOURCE",
                "shared_by_variants": list(VARIANTS),
                "semantics": "LOGICAL_SOURCE_SLOT_ONLY_NO_CAPTURE_NO_PIXEL_MEDIA",
            },
            "nested_probes": row_probes,
        })
    if seen_targets != {f"E6-CH-{selector[-3:]}::{variant}" for selector in CHALLENGE_SELECTORS for variant in VARIANTS}:
        raise ReadbackError("BINDING_TARGET_SET_NOT_EXACTLY_18")
    if set(runtime_rows) != {(s, v) for s in CHALLENGE_SELECTORS for v in VARIANTS}:
        raise ReadbackError("G2_RUNTIME_TARGET_SET_NOT_EXACTLY_18")
    return rows_out


def verify_matrix_canonical_definition(row: Mapping[str, Any]) -> dict[str, Any]:
    path = row.get("canonical_definition_path")
    sha = row.get("canonical_definition_sha256")
    size = row.get("canonical_definition_bytes")
    if not isinstance(path, str) or not isinstance(sha, str) or not isinstance(size, int):
        raise ReadbackError(f"MATRIX_CANONICAL_DEFINITION_IDENTITY_INVALID:{row.get('selector')}")
    return {"path": path, "bytes": size, "sha256": sha}


def verify_runtime_logs(root: Path, report: Mapping[str, Any]) -> list[dict[str, Any]]:
    checked: list[dict[str, Any]] = []
    for item in report.get("nested_probe_rows", []):
        checked.append(hash_log(root, G2_ROOT_REL, str(item["stdout_path"]), str(item["stdout_sha256"])))
        checked.append(hash_log(root, G2_ROOT_REL, str(item["stderr_path"]), str(item["stderr_sha256"])))
    editor = report.get("editor_import_receipt", {})
    for path_key, sha_key in (("stdout_path", "stdout_sha256"), ("stderr_path", "stderr_sha256")):
        checked.append(hash_log(root, G2_ROOT_REL, str(editor[path_key]), str(editor[sha_key])))
    if len(checked) != 38:
        raise ReadbackError(f"G2_LOG_CHECK_COUNT_NOT_38:{len(checked)}")
    return checked


def validate_binding_source_component_counts(records: list[Mapping[str, Any]]) -> dict[str, int]:
    """Validate 54 mandatory content files and 54 optional adjacent sidecar records.

    verify_optional_sidecar() emits PASS when a sidecar is present and exact, or
    OPTIONAL_ABSENT_NOT_SYNTHESIZED when it is absent. Both are valid optional
    outcomes. Count the content and sidecar records independently so present
    sidecars are not misclassified as extra mandatory source files.
    """
    content_records = [r for r in records if not str(r.get("path", "")).endswith(".sha256")]
    sidecar_records = [r for r in records if str(r.get("path", "")).endswith(".sha256")]
    if len(content_records) != 54 or any(r.get("status") != "PASS" for r in content_records):
        raise ReadbackError(
            f"BINDING_SOURCE_CONTENT_COUNT_INVALID:files={len(content_records)}"
        )
    if len(sidecar_records) != 54:
        raise ReadbackError(
            f"BINDING_SOURCE_SIDECAR_RECORD_COUNT_INVALID:records={len(sidecar_records)}"
        )
    allowed_sidecar_statuses = {"PASS", "OPTIONAL_ABSENT_NOT_SYNTHESIZED"}
    invalid = [str(r.get("path")) for r in sidecar_records if r.get("status") not in allowed_sidecar_statuses]
    if invalid:
        raise ReadbackError("BINDING_SOURCE_SIDECAR_STATUS_INVALID:" + ",".join(invalid))
    sidecars_present = sum(1 for r in sidecar_records if r.get("status") == "PASS")
    sidecars_absent = sum(1 for r in sidecar_records if r.get("status") == "OPTIONAL_ABSENT_NOT_SYNTHESIZED")
    if sidecars_present + sidecars_absent != 54:
        raise ReadbackError("BINDING_SOURCE_SIDECAR_ACCOUNTING_INVALID")
    return {
        "mandatory_content_files": len(content_records),
        "optional_sidecars_present_and_verified": sidecars_present,
        "optional_sidecars_absent_not_synthesized": sidecars_absent,
        "component_records_total": len(records),
    }


def load_and_validate_inputs(root: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    pre: list[dict[str, Any]] = []
    for rel, size, sha in ANCHOR_PINS:
        pre.append(verify_file(root, rel, sha, size))
    for rel, size, sha in EXTRA_STATIC_PINS:
        pre.append(verify_file(root, rel, sha, size))

    matrix = read_json(root, MATRIX_REL)
    binding = read_json(root, BINDING_MANIFEST_REL)
    binding_receipt = read_json(root, BINDING_RECEIPT_REL)
    g2_report = read_json(root, G2_REPORT_REL)
    g2_receipt = read_json(root, G2_RECEIPT_REL)
    fixture = read_json(root, FIXTURE_REL)

    for rel, sha in ((MATRIX_REL, EXPECTED["matrix_sha256"]), (FIXTURE_REL, EXPECTED["fixture_sha256"]),
                     (BINDING_MANIFEST_REL, EXPECTED["binding_manifest_sha256"]),
                     (BINDING_RECEIPT_REL, EXPECTED["binding_receipt_sha256"]),
                     (G2_REPORT_REL, EXPECTED["g2_report_sha256"]), (G2_RECEIPT_REL, EXPECTED["g2_receipt_sha256"])):
        actual = sha256_file(resolve_project_file(root, rel))
        if actual != sha:
            raise ReadbackError(f"UPSTREAM_EVIDENCE_SHA_MISMATCH:{rel}:{actual}:{sha}")
        pre.append({"path": rel, "sha256": actual, "status": "PASS"})
    for rel, sha in ((BINDING_MANIFEST_REL, EXPECTED["binding_manifest_sha256"]),
                     (BINDING_RECEIPT_REL, EXPECTED["binding_receipt_sha256"]),
                     (G2_REPORT_REL, EXPECTED["g2_report_sha256"]), (G2_RECEIPT_REL, EXPECTED["g2_receipt_sha256"])):
        pre.append(verify_sidecar(root, rel, sha))

    challenge_fixture = fixture.get("family_fixtures", {}).get("challenge", {})
    if challenge_fixture.get("fixture_id") != "E6_EDITORIAL_CHALLENGE_V1":
        raise ReadbackError("FAMILY_FIXTURE_CHALLENGE_ID_MISMATCH")
    for key, value in FIXTURE_COPY.items():
        if challenge_fixture.get(key) != value:
            raise ReadbackError(f"FAMILY_FIXTURE_CHALLENGE_COPY_MISMATCH:{key}")
    if binding.get("run_id") != BINDING_RUN_ID or binding.get("status") != "PASS_PREPARE_ONLY_18_CHALLENGE_ENVELOPES_27_VISIBLE_27_SUPPRESSED":
        raise ReadbackError("BINDING_MANIFEST_STATUS_OR_RUN_MISMATCH")
    binding_gov = binding.get("governance", {})
    if binding_gov.get("audio_generated") is not False or binding_gov.get("media_created") is not False or binding_gov.get("renderer") != "OFF" or binding_gov.get("release_authority") != "NONE":
        raise ReadbackError("BINDING_GOVERNANCE_BOUNDARY_MISMATCH")
    if binding.get("schema") != "C11E-E6-CHALLENGE-EDITORIAL-BINDING-MANIFEST-V1":
        raise ReadbackError("BINDING_MANIFEST_SCHEMA_MISMATCH")
    counts = binding.get("counts", {})
    if counts.get("selectors") != 6 or counts.get("nested_probes") != 18 or counts.get("bound_envelopes") != 18 or counts.get("visible_slots") != 27 or counts.get("intentionally_suppressed_zero_window_slots") != 27:
        raise ReadbackError("BINDING_MANIFEST_COUNTS_MISMATCH")
    if binding_receipt.get("manifest_sha256") != EXPECTED["binding_manifest_sha256"] or binding_receipt.get("run_id") != BINDING_RUN_ID:
        raise ReadbackError("BINDING_RECEIPT_CROSSLINK_MISMATCH")
    if binding_receipt.get("runtime_editorial_readback") != "NOT_PROVEN":
        raise ReadbackError("BINDING_RECEIPT_HISTORICAL_RUNTIME_STATE_UNEXPECTED")
    validate_g2_governance(g2_report, g2_receipt)

    outputs = index_outputs(binding)
    selector_rows = binding.get("selectors")
    if not isinstance(selector_rows, list) or len(selector_rows) != 6:
        raise ReadbackError("BINDING_SELECTOR_COUNT_NOT_6")
    selector_targets: set[str] = set()
    for selector_row in selector_rows:
        selector_name = selector_row.get("selector")
        targets = selector_row.get("targets")
        if selector_name not in CHALLENGE_SELECTORS or not isinstance(targets, list) or len(targets) != 3:
            raise ReadbackError(f"BINDING_SELECTOR_TARGETS_INVALID:{selector_name}")
        for target in targets:
            target_id = f"{selector_row['selector'] and 'E6-CH-' + str(selector_row['selector'])[-3:]}::{target.get('variant')}"
            if target_id not in outputs or outputs[target_id].get("output_sha256") != target.get("output_sha256"):
                raise ReadbackError(f"BINDING_SELECTOR_TARGET_OUTPUT_MISMATCH:{target_id}")
            selector_targets.add(target_id)
    if selector_targets != set(outputs):
        raise ReadbackError("BINDING_SELECTOR_OUTPUT_SET_NOT_EXACTLY_18")
    envelope_objects: dict[str, Mapping[str, Any]] = {}
    nested_sources_checked: list[dict[str, Any]] = []
    for target_id, item in outputs.items():
        for key in ("source_intent_path", "source_envelope_path"):
            rel = item.get(key)
            sha = item.get(key.replace("_path", "_sha256"))
            if not isinstance(rel, str) or not isinstance(sha, str):
                raise ReadbackError(f"BINDING_SOURCE_REFERENCE_INVALID:{target_id}:{key}")
            nested_sources_checked.append(verify_file(root, rel, sha))
            nested_sources_checked.append(verify_optional_sidecar(root, rel, sha))
        rel = f"{BINDING_ROOT_REL}/{item.get('output_relative_path')}"
        record = verify_file(root, rel, str(item.get("output_sha256")), int(item.get("output_bytes", -1)))
        nested_sources_checked.append(record)
        nested_sources_checked.append(verify_optional_sidecar(root, rel, str(item.get("output_sha256"))))
        envelope_objects[rel] = read_json(root, rel)
    binding_source_counts = validate_binding_source_component_counts(nested_sources_checked)

    # Six canonical Challenge definitions are separately pinned by Matrix V4.
    matrix_rows = matrix.get("rows", [])
    challenge_rows = [r for r in matrix_rows if r.get("family") == "challenge"]
    for row in challenge_rows:
        canonical = verify_matrix_canonical_definition(row)
        pre.append(verify_file(root, canonical["path"], canonical["sha256"], canonical["bytes"]))

    # D3 metadata dependencies are read/hashed only; the engine is not imported or called.
    pre.append(verify_file(root, "definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json", EXTRA_STATIC_PINS[0][2], EXTRA_STATIC_PINS[0][1]))
    pre.append(verify_file(root, "definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json", EXTRA_STATIC_PINS[1][2], EXTRA_STATIC_PINS[1][1]))
    for selector in CHALLENGE_SELECTORS:
        row = next(r for r in challenge_rows if r.get("selector") == selector)
        music = row.get("music", {})
        pre.append(verify_file(root, music["style_profile_path"], music["style_profile_sha256"]))
        pre.append(verify_file(root, music["engine_path"], music["engine_sha256"]))

    logs = verify_runtime_logs(root, g2_report)
    rows = derive_rows(matrix, binding, g2_report, envelope_objects)
    return {
        "matrix": matrix,
        "binding": binding,
        "binding_receipt": binding_receipt,
        "g2_report": g2_report,
        "g2_receipt": g2_receipt,
        "rows": rows,
        "source_pin_checks": pre,
        "binding_source_checks": nested_sources_checked,
        "binding_source_counts": binding_source_counts,
        "g2_log_checks": logs,
        "fixture": fixture,
    }, pre


def write_exclusive_json(path: Path, value: Any) -> tuple[int, str]:
    data = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    return len(data), sha256_bytes(data)


def write_sidecar(path: Path, digest: str) -> str:
    sidecar = Path(str(path) + ".sha256")
    data = f"{digest}  {path.name}\n".encode("ascii")
    with sidecar.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    return sha256_file(sidecar)


def run(project_root: str) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    if os.name == "nt" and str(root).lower() != ACTIVE_ROOT.lower():
        raise ReadbackError("PROJECT_ROOT_MUST_BE_SINGLE_ACTIVE_CHECKOUT")
    validate_embedded_sha_constants()
    inputs, pins_before = load_and_validate_inputs(root)
    pins_after_inputs = [verify_file(root, p["path"], p["sha256"], p.get("bytes")) for p in pins_before]
    if [(p["path"], p["sha256"]) for p in pins_before] != [(p["path"], p["sha256"]) for p in pins_after_inputs]:
        raise ReadbackError("SOURCE_PINS_CHANGED_DURING_READBACK")

    now = datetime.now(timezone.utc)
    run_id = "CHALLE6ROWBIND_" + now.strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    matrix = inputs["matrix"]
    binding = inputs["binding"]
    g2_report = inputs["g2_report"]
    report = {
        "schema": "C11E-E6-CHALLENGE-SIX-ROW-BINDING-REPORT-V1",
        "status": "PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY",
        "created_utc": now.isoformat(),
        "run_id": run_id,
        "source_baseline": {
            "matrix_v4_candidate_sha256": EXPECTED["matrix_sha256"],
            "matrix_identity_sha256": EXPECTED["matrix_identity_sha256"],
            "binding_run_id": BINDING_RUN_ID,
            "binding_manifest_sha256": EXPECTED["binding_manifest_sha256"],
            "binding_receipt_sha256": EXPECTED["binding_receipt_sha256"],
            "g2_run_id": G2_RUN_ID,
            "g2_report_sha256": EXPECTED["g2_report_sha256"],
            "g2_receipt_sha256": EXPECTED["g2_receipt_sha256"],
            "g2_run_repeated": False,
        },
        "counts": {
            "smoke18_top_level_rows": 18,
            "challenge_rows": 6,
            "loop_rows": 6,
            "drill_rows": 6,
            "challenge_nested_probes": 18,
            "logical_visual_source_slots": 6,
            "current_bound_envelopes": 18,
            "source_e1_intents": 18,
            "historical_source_d_envelopes": 18,
            "binding_source_files_rehashed": inputs["binding_source_counts"]["mandatory_content_files"],
            "optional_sidecars_present_and_verified": inputs["binding_source_counts"]["optional_sidecars_present_and_verified"],
            "optional_sidecars_absent_not_synthesized": inputs["binding_source_counts"]["optional_sidecars_absent_not_synthesized"],
            "binding_source_component_records": inputs["binding_source_counts"]["component_records_total"],
            "runtime_log_files_rehashed": len(inputs["g2_log_checks"]),
            "matrix_row_identities_recomputed": 18,
        },
        "rows": inputs["rows"],
        "evidence_checks": {
            "authority_and_static_source_pins": inputs["source_pin_checks"],
            "binding_intent_envelope_and_sidecar_checks": inputs["binding_source_checks"],
            "g2_runtime_log_checks": inputs["g2_log_checks"],
        },
        "fixture_consumption_adjudication": {
            "status": "PASS_TEST_ONLY_BOUND_ENVELOPE_AND_REGION_OWNER_COUNTER_RECONCILIATION_NO_VIEWPORT_PIXEL_OR_HUMAN_VISUAL_ACCEPTANCE",
            "runtime_probes": 18,
            "exact_bound_envelope_hash_matches": 18,
            "header_footer_owner_frame_counters_reconciled": 18,
            "viewport_pixel_hashes": 0,
            "human_visual_acceptance": False,
        },
        "music_boundary": {
            "challenge_profile_id": "challenge_8bit_v1",
            "music_seed_A_B_REPEAT": 840001,
            "music_seed_C_CHANGED": 840002,
            "music_seed_values_are_metadata_only": True,
            "e1_tempo_bpm": None,
            "e1_duration_seconds": None,
            "music_engine_invoked": False,
            "audio_generated": False,
            "audio_playback_or_listening": False,
        },
        "governance": {
            "e6_accepted": "0/18",
            "matrix_v4": "CANDIDATE_NOT_FROZEN",
            "g3b": "NOT_COMPLETE",
            "g4": "BLOCKED",
            "g5": "NOT_AUTHORIZED",
            "d4_8_v2": "BLOCKED_IMMUTABLE",
            "renderer": "OFF",
            "ffmpeg": False,
            "ffprobe": False,
            "godot_invoked_by_this_run": False,
            "audio_generated": False,
            "mux": False,
            "media_created": False,
            "batch_id_consumed": False,
            "dispatch": False,
            "release_authority": "NONE",
        },
    }
    manifest = {
        "schema": "C11E-E6-CHALLENGE-SIX-ROW-CURRENT-BINDING-MANIFEST-V1",
        "status": "PASS_PREPARE_ONLY_SIX_ROW_18_NESTED_PROBE_BINDING_RECONCILIATION_TEST_ONLY",
        "run_id": run_id,
        "created_utc": now.isoformat(),
        "rows": inputs["rows"],
        "matrix_v4_candidate_sha256": EXPECTED["matrix_sha256"],
        "matrix_identity_sha256": EXPECTED["matrix_identity_sha256"],
        "binding_manifest_sha256": EXPECTED["binding_manifest_sha256"],
        "g2_report_sha256": EXPECTED["g2_report_sha256"],
        "logical_visual_source_slots": [row["visual_source_slot"] for row in inputs["rows"]],
        "execution_boundary": "NO_NEW_E1_INTENTS_NO_NEW_D_ENVELOPES_NO_G2_RERUN_NO_MOVIEWRITER_NO_AUDIO_NO_MEDIA_NO_BATCHID_NO_DISPATCH",
        "e6_accepted": "0/18",
        "g4": "BLOCKED",
        "g5": "NOT_AUTHORIZED",
        "release_authority": "NONE",
    }

    evidence_root = root / OUTPUT_REL
    cursor = root
    for part in OUTPUT_REL.parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            st = cursor.lstat()
            attrs = getattr(st, "st_file_attributes", 0)
            if stat.S_ISLNK(st.st_mode) or (attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
                raise ReadbackError(f"OUTPUT_REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")
    evidence_root.mkdir(parents=True, exist_ok=True)
    reject_reparse_chain(root, evidence_root)
    run_dir = evidence_root / run_id
    run_dir.mkdir(parents=False, exist_ok=False)
    outputs_created: list[Path] = []
    try:
        manifest_path = run_dir / "CHALLENGE_SIX_ROW_BINDING_MANIFEST_V1.json"
        report_path = run_dir / "REPORT_V1.json"
        manifest_size, manifest_sha = write_exclusive_json(manifest_path, manifest)
        outputs_created.append(manifest_path)
        manifest_side = write_sidecar(manifest_path, manifest_sha)
        outputs_created.append(Path(str(manifest_path) + ".sha256"))
        report["manifest"] = {"path": manifest_path.name, "bytes": manifest_size, "sha256": manifest_sha, "sidecar_sha256": manifest_side}
        report_size, report_sha = write_exclusive_json(report_path, report)
        outputs_created.append(report_path)
        report_side = write_sidecar(report_path, report_sha)
        outputs_created.append(Path(str(report_path) + ".sha256"))
        # Rehash all upstream file preimages after writing the report; sidecars absent
        # from the representative snapshot stay explicitly absent and are not synthesized.
        post_static = rehash_records(root, pins_before)
        if [(x["path"], x.get("sha256")) for x in pins_before] != [(x["path"], x.get("sha256")) for x in post_static]:
            raise ReadbackError("SOURCE_ANCHORS_CHANGED_DURING_OUTPUT_WRITE")
        post_binding = rehash_records(root, inputs["binding_source_checks"])
        if [(x["path"], x.get("sha256"), x.get("status")) for x in inputs["binding_source_checks"]] != [(x["path"], x.get("sha256"), x.get("status")) for x in post_binding]:
            raise ReadbackError("CHALLENGE_BINDING_SOURCE_CHANGED_DURING_OUTPUT_WRITE")
        post_logs = rehash_records(root, inputs["g2_log_checks"])
        if [(x["path"], x.get("sha256")) for x in inputs["g2_log_checks"]] != [(x["path"], x.get("sha256")) for x in post_logs]:
            raise ReadbackError("G2_RUNTIME_LOGS_CHANGED_DURING_OUTPUT_WRITE")
        receipt = {
            "schema": "C11E-E6-CHALLENGE-SIX-ROW-BINDING-RECEIPT-V1",
            "status": report["status"],
            "run_id": run_id,
            "report": {"path": report_path.name, "bytes": report_size, "sha256": report_sha, "sidecar_sha256": report_side},
            "manifest": {"path": manifest_path.name, "bytes": manifest_size, "sha256": manifest_sha, "sidecar_sha256": manifest_side},
            "counts": report["counts"],
            "post_write_rehash": {
                "static_and_authority_pins": len(post_static),
                "binding_source_records": len(post_binding),
                "g2_runtime_logs": len(post_logs),
                "all_mandatory_preimages_unchanged": True,
                "optional_absent_sidecars_synthesized": 0,
            },
            "governance": report["governance"],
        }
        receipt_path = run_dir / "RECEIPT_V1.json"
        receipt_size, receipt_sha = write_exclusive_json(receipt_path, receipt)
        outputs_created.append(receipt_path)
        receipt_side = write_sidecar(receipt_path, receipt_sha)
        outputs_created.append(Path(str(receipt_path) + ".sha256"))

        print("CHALLENGE_E6_SIX_ROW_BINDING_STATUS=" + report["status"])
        print("CHALLENGE_E6_SIX_ROW_BINDING_RUN=" + run_id)
        print("CHALLENGE_E6_SIX_ROW_BINDING_ROWS=6")
        print("CHALLENGE_E6_SIX_ROW_BINDING_NESTED_PROBES=18")
        print("CHALLENGE_E6_SIX_ROW_BINDING_VISUAL_SOURCE_SLOTS=6")
        print("CHALLENGE_E6_SIX_ROW_BINDING_BINDING_ENVELOPES=18")
        print("CHALLENGE_E6_SIX_ROW_BINDING_SOURCE_INTENTS=18")
        print("CHALLENGE_E6_SIX_ROW_BINDING_SOURCE_D_ENVELOPES=18")
        print("CHALLENGE_E6_SIX_ROW_BINDING_RUNTIME_LOGS_REHASHED=38")
        print("CHALLENGE_E6_SIX_ROW_BINDING_MATRIX_IDENTITIES=18/18")
        print("CHALLENGE_E6_SIX_ROW_BINDING_MANIFEST=" + str(manifest_path))
        print("CHALLENGE_E6_SIX_ROW_BINDING_MANIFEST_SHA256=" + manifest_sha)
        print("CHALLENGE_E6_SIX_ROW_BINDING_REPORT=" + str(report_path))
        print("CHALLENGE_E6_SIX_ROW_BINDING_REPORT_SHA256=" + report_sha)
        print("CHALLENGE_E6_SIX_ROW_BINDING_RECEIPT=" + str(receipt_path))
        print("CHALLENGE_E6_SIX_ROW_BINDING_RECEIPT_SHA256=" + receipt_sha)
        print("GODOT=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; ENCODE=0; MEDIA_FILES=0; DISPATCH=0; BATCH_ID=0; E6_ACCEPTED=0/18; G4=BLOCKED; G5=NOT_AUTHORIZED; RELEASE_AUTHORITY=NONE")
        return report
    except Exception:
        # Remove only output files created by this invocation; never touch source evidence.
        for path in reversed(outputs_created):
            try:
                path.unlink(missing_ok=True)
            except Exception:
                pass
        try:
            run_dir.rmdir()
        except OSError:
            pass
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()
    try:
        run(args.project_root)
        return 0
    except (ReadbackError, OSError, ValueError, KeyError, TypeError) as exc:
        print("CHALLENGE_E6_SIX_ROW_BINDING_STATUS=BLOCKED")
        print(f"CHALLENGE_E6_SIX_ROW_BINDING_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
