#!/usr/bin/env python3
"""Build a no-media visual-consumer contract for six Challenge selectors.

This is strictly PREPARE_ONLY: it verifies current source/binding evidence,
constructs deterministic sample-frame descriptors, and writes JSON evidence.
It never imports Godot/PySide, decodes video, composes QImages, invokes a
subprocess, creates media, consumes a BatchId, dispatches, or changes authority.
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
from typing import Any, Mapping, Sequence

ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
V2_RUN_ID = "CHALLE6ROWBIND_20261201T230115Z_BAE38A63"
V2_ROOT_REL = f"artifacts/tests/c11e/e6_challenge_six_row_binding_prepare_only_v2/{V2_RUN_ID}"
V2_MANIFEST = f"{V2_ROOT_REL}/CHALLENGE_SIX_ROW_BINDING_MANIFEST_V1.json"
V2_REPORT = f"{V2_ROOT_REL}/REPORT_V1.json"
V2_RECEIPT = f"{V2_ROOT_REL}/RECEIPT_V1.json"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2")

V2_HASHES = {
    "manifest": "4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0",
    "report": "3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16",
    "receipt": "f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf",
}
POLICY_SHA = "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5"
LAYOUT_SHA = "3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461"
MUSIC_CONTRACT_SHA = "12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8"
MUSIC_ENGINE_SHA = "03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1"
MUSIC_SPEC_SHA = "8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2"
STYLE_PROFILE_SHA = "0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de"
CHALLENGE_SELECTORS = (
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
    "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
)
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
MUSIC_SEEDS = {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002}
ROW_DISPOSITIONS = {
    "CHALLENGE_001": "FRESH_REQUIRED", "CHALLENGE_002": "FRESH_REQUIRED",
    "CHALLENGE_004": "REUSE_CONDITIONAL_ANCHOR_ONLY", "CHALLENGE_005": "FRESH_REQUIRED",
    "CHALLENGE_006": "FRESH_REQUIRED", "CHALLENGE_007": "FRESH_REQUIRED",
}
FIXTURE_COPY = {
    "title": "E6 · DESAFÍO EN PRUEBA",
    "subtitle": "RITMO Y PRECISIÓN EN PRUEBA",
    "call_to_action": "PROBAR DESAFÍO",
}
FIELD_RULES = {
    "title": {"region": "HEADER", "windows": ("HOOK",), "kind": "visual_text"},
    "subtitle": {"region": "HEADER", "windows": ("HOOK",), "kind": "visual_text"},
    "player_name": {"region": "CHALLENGE_OVERLAY", "windows": ("HOOK", "GAME"), "kind": "visual_text"},
    "challenge_label": {"region": "CHALLENGE_OVERLAY", "windows": ("HOOK", "GAME"), "kind": "visual_text"},
    "call_to_action": {"region": "FOOTER", "windows": ("CTA",), "kind": "visual_text"},
    "language": {"region": "METADATA", "windows": (), "kind": "metadata_only"},
}
PHASES = ("HOOK", "GAME", "REVEAL", "CTA")

# 24 exact source pins; 4 immutable/governance anchors + 20 D/presentation inputs.
SOURCE_PINS = (
    ("release/C11C_FREEZE_PACKAGE_MANIFEST.json", 796318, "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"),
    ("definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json", 12996, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"),
    ("AGENTS.md", 4181, "3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5"),
    (".continue/rules/CONTINUE.md", 2176, "09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728"),
    ("tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd", 26627, "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"),
    ("tools/c11d/d3/c11d_music_engine_v5.py", 5256, MUSIC_ENGINE_SHA),
    ("definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json", 2818, STYLE_PROFILE_SHA),
    ("definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json", 8128, "a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa"),
    ("definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json", 151984, "6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7"),
    ("definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json", 1943, MUSIC_CONTRACT_SHA),
    ("definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json", 3313, MUSIC_SPEC_SHA),
    ("tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd", 14167, "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"),
    ("core/presentation/C11CVisualEditorialLayer.gd", 19047, "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d"),
    ("core/presentation/C11CVisualTypography.gd", 2211, "9ee823a28cef721a26f66436b5b168d92f5b9d1597ed6e4e3f518debb0910633"),
    ("tools/prototypes/c11c_common/C11CHeaderAnimatorV2.gd", 9631, "44c4a9a11c334e6e84fcc1413667accac175781787866c3d6b894beeba3ea255"),
    ("core/presentation/UnifiedSocialFrame.gd", 2087, "d80c07103f56a2abfe34be60547285e61b0d03b50a5ed93c3c72d4241f6585ba"),
    ("core/presentation/UnifiedSocialFrame.tscn", 1471, "a89051019ab78bc35757acaa8b46a3b62526432bfa86582f07a66187e80e1b4b"),
    ("core/timeline/VideoTimeline.gd", 384, "0887364e8ca682e729908cef337c5d7877343d9b85e27954312ca1d104450114"),
    ("GeneradorMaestro.gd", 39767, "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82"),
    ("Main.tscn", 1086, "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"),
    ("project.godot", 868, "d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"),
    ("definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json", 4200, POLICY_SHA),
    ("docs/current/d/D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md", 2907, LAYOUT_SHA),
    ("tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v2.py", 55517, "9e14bf0deb065ae94537ce1814c992d28ad61277790d7422e1318bed63108128"),
)

class ContractError(RuntimeError):
    """Fail-closed error for the Challenge consumer contract."""


def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_relative_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise ContractError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    parts = value.split("/")
    p = PurePosixPath(value)
    if p.is_absolute() or PureWindowsPath(value).is_absolute() or any(x in ("", ".", "..") for x in parts):
        raise ContractError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return p


def reject_reparse_chain(root: Path, candidate: Path) -> None:
    try:
        relative = candidate.relative_to(root)
    except ValueError as exc:
        raise ContractError(f"PATH_ESCAPES_ROOT:{candidate}") from exc
    cursor = root
    for part in relative.parts:
        cursor = cursor / part
        st = cursor.lstat()
        if stat.S_ISLNK(st.st_mode):
            raise ContractError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")
        attrs = getattr(st, "st_file_attributes", 0)
        if attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
            raise ContractError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")


def resolve_file(root: Path, rel: str) -> Path:
    p = safe_relative_path(rel)
    candidate = root.joinpath(*p.parts)
    if not candidate.is_file():
        raise ContractError(f"SOURCE_FILE_MISSING:{rel}")
    reject_reparse_chain(root, candidate)
    return candidate


def verify_file(root: Path, rel: str, expected_sha: str, expected_bytes: int | None = None) -> dict[str, Any]:
    p = resolve_file(root, rel)
    size = p.stat().st_size
    digest = sha256_file(p)
    if expected_bytes is not None and size != expected_bytes:
        raise ContractError(f"SOURCE_BYTES_MISMATCH:{rel}:{size}:{expected_bytes}")
    if digest != expected_sha:
        raise ContractError(f"SOURCE_SHA256_MISMATCH:{rel}:{digest}:{expected_sha}")
    return {"path": rel, "bytes": size, "sha256": digest, "status": "PASS"}


def read_json(root: Path, rel: str) -> dict[str, Any]:
    p = resolve_file(root, rel)
    try:
        obj = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ContractError(f"INVALID_JSON:{rel}:{exc}") from exc
    if not isinstance(obj, dict):
        raise ContractError(f"JSON_ROOT_NOT_OBJECT:{rel}")
    return obj


def verify_sidecar(root: Path, rel: str, digest: str, optional: bool = False) -> dict[str, Any]:
    side_rel = rel + ".sha256"
    side_path = root.joinpath(*safe_relative_path(side_rel).parts)
    if optional and not side_path.exists() and not side_path.is_symlink():
        return {"path": side_rel, "sha256": None, "expected_content_sha256": digest, "status": "OPTIONAL_ABSENT_NOT_SYNTHESIZED"}
    if not side_path.is_file():
        raise ContractError(f"SIDECAR_MISSING:{side_rel}")
    reject_reparse_chain(root, side_path)
    text = side_path.read_text(encoding="ascii").strip()
    expected = f"{digest}  {Path(rel).name}"
    if text != expected:
        raise ContractError(f"SIDECAR_MISMATCH:{side_rel}:{text!r}:{expected!r}")
    return {"path": side_rel, "bytes": side_path.stat().st_size, "sha256": sha256_file(side_path), "expected_content_sha256": digest, "status": "PASS"}


def verify_json_with_sidecar(root: Path, rel: str, digest: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    record = verify_file(root, rel, digest)
    side = verify_sidecar(root, rel, digest)
    return read_json(root, rel), [record, side]


def validate_phase_ranges(ranges: Sequence[Mapping[str, Any]], total_frames: int) -> list[dict[str, Any]]:
    if not isinstance(ranges, (list, tuple)) or len(ranges) != 4:
        raise ContractError("PHASE_RANGE_SET_MUST_CONTAIN_FOUR_PHASES")
    out: list[dict[str, Any]] = []
    cursor = 0
    for expected_name, item in zip(PHASES, ranges):
        if not isinstance(item, Mapping) or item.get("phase") != expected_name:
            raise ContractError(f"PHASE_ORDER_OR_NAME_INVALID:{expected_name}")
        start, end = item.get("start_frame"), item.get("end_frame")
        if isinstance(start, bool) or isinstance(end, bool) or not isinstance(start, int) or not isinstance(end, int) or start != cursor or end < start or end > total_frames:
            raise ContractError(f"PHASE_RANGE_INVALID:{expected_name}:{start}:{end}")
        if item.get("timebase") != "SOURCE_FPS_HALF_OPEN":
            raise ContractError(f"PHASE_TIMEBASE_INVALID:{expected_name}")
        out.append({"phase": expected_name, "start_frame": start, "end_frame": end, "timebase": "SOURCE_FPS_HALF_OPEN"})
        cursor = end
    if cursor != total_frames:
        raise ContractError("PHASE_RANGES_DO_NOT_COVER_SOURCE_TIMEBASE")
    return out


def sample_frame_targets(ranges: Sequence[Mapping[str, Any]], total_frames: int) -> list[dict[str, Any]]:
    """Deterministic frame targets: source endpoints, phase first/mid/last, boundary sides."""
    if total_frames <= 0:
        raise ContractError("TOTAL_FRAMES_MUST_BE_POSITIVE")
    reasons: dict[int, set[str]] = {}
    def add(frame: int, reason: str) -> None:
        if 0 <= frame < total_frames:
            reasons.setdefault(frame, set()).add(reason)
    add(0, "SOURCE_FIRST_FRAME")
    add(total_frames - 1, "SOURCE_LAST_FRAME")
    for r in ranges:
        start, end, phase = int(r["start_frame"]), int(r["end_frame"]), str(r["phase"])
        if end > start:
            add(start, f"{phase}_FIRST_FRAME")
            add((start + end - 1) // 2, f"{phase}_MIDPOINT_FRAME")
            add(end - 1, f"{phase}_LAST_FRAME")
        add(start - 1, f"BOUNDARY_BEFORE_{phase}_START")
        add(start, f"BOUNDARY_AT_{phase}_START")
        add(end - 1, f"BOUNDARY_BEFORE_{phase}_END")
        add(end, f"BOUNDARY_AT_{phase}_END")
    result = []
    for frame in sorted(reasons):
        phase = next((str(r["phase"]) for r in ranges if int(r["start_frame"]) <= frame < int(r["end_frame"])), "OUTSIDE_PHASE_RANGE")
        result.append({"frame_index": frame, "expected_phase": phase, "reasons": sorted(reasons[frame])})
    return result


def _ranges_for_windows(ranges: Sequence[Mapping[str, Any]], windows: Sequence[str]) -> list[dict[str, Any]]:
    return [{"phase": r["phase"], "start_frame": r["start_frame"], "end_frame": r["end_frame"], "timebase": "SOURCE_FPS_HALF_OPEN"}
            for r in ranges if r["phase"] in windows]


def validate_editorial_fields(envelope: Mapping[str, Any]) -> dict[str, Any]:
    fields = envelope.get("fields")
    if not isinstance(fields, list) or len(fields) != 6:
        raise ContractError("ENVELOPE_FIELD_CARDINALITY_NOT_SIX")
    by_name = {f.get("field"): f for f in fields if isinstance(f, dict)}
    if set(by_name) != set(FIELD_RULES):
        raise ContractError("ENVELOPE_FIELD_SET_MISMATCH")
    phases = envelope.get("source_phase_ranges", [])
    total = envelope.get("source_timebase", {}).get("total_frames")
    ranges = validate_phase_ranges(phases, int(total))
    projected = []
    for name in ("title", "subtitle", "player_name", "challenge_label", "call_to_action", "language"):
        field = by_name[name]
        rule = FIELD_RULES[name]
        value = field.get("effective_value")
        if not isinstance(value, str):
            raise ContractError(f"FIELD_EFFECTIVE_VALUE_MUST_BE_STRING:{name}")
        value_sha = hashlib.sha256(value.encode("utf-8")).hexdigest()
        if field.get("region") != rule["region"] or field.get("source_phase_windows") != list(rule["windows"]):
            raise ContractError(f"FIELD_REGION_OR_WINDOW_MISMATCH:{name}")
        if field.get("kind") != rule["kind"]:
            raise ContractError(f"FIELD_KIND_MISMATCH:{name}")
        if field.get("policy_sha256") != POLICY_SHA or field.get("layout_contract_sha256") != LAYOUT_SHA:
            raise ContractError(f"FIELD_POLICY_OR_LAYOUT_PIN_MISMATCH:{name}")
        if field.get("value_sha256") != value_sha:
            raise ContractError(f"FIELD_VALUE_HASH_MISMATCH:{name}")
        expected_ranges = _ranges_for_windows(ranges, rule["windows"])
        if field.get("source_frame_ranges") != expected_ranges:
            raise ContractError(f"FIELD_SOURCE_RANGES_MISMATCH:{name}")
        disposition = field.get("disposition")
        if name == "language":
            if disposition not in ("METADATA_ONLY", "OMITTED_EMPTY") or value != "" or expected_ranges:
                raise ContractError("LANGUAGE_MUST_REMAIN_METADATA_ONLY")
        elif value == "":
            if disposition != "OMITTED_EMPTY":
                raise ContractError(f"EMPTY_FIELD_MUST_BE_OMITTED:{name}")
        else:
            if disposition not in ("READY_FOR_ISOLATED_TEST_PIXEL_DRAW", "BLOCKED_GEOMETRY_UNRESOLVED"):
                raise ContractError(f"NONEMPTY_FIELD_DISPOSITION_INVALID:{name}:{disposition}")
            if name in ("title", "subtitle", "call_to_action") and disposition != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
                raise ContractError(f"HEADER_FOOTER_FIELD_NOT_PIXEL_DRAW_READY:{name}")
            if name in ("player_name", "challenge_label") and disposition != "BLOCKED_GEOMETRY_UNRESOLVED":
                raise ContractError(f"CHALLENGE_OVERLAY_GEOMETRY_MUST_REMAIN_BLOCKED:{name}")
            if not any(r["end_frame"] > r["start_frame"] for r in expected_ranges):
                raise ContractError(f"FIELD_VISIBLE_WITH_ZERO_WINDOW:{name}")
        if name in ("title", "subtitle") and not any(r["phase"] == "HOOK" and r["end_frame"] > r["start_frame"] for r in expected_ranges):
            if disposition != "OMITTED_EMPTY":
                raise ContractError(f"ZERO_HOOK_WINDOW_FALLBACK_FORBIDDEN:{name}")
        if name == "call_to_action" and not any(r["phase"] == "CTA" and r["end_frame"] > r["start_frame"] for r in expected_ranges):
            if disposition != "OMITTED_EMPTY":
                raise ContractError("ZERO_CTA_WINDOW_FALLBACK_FORBIDDEN")
        projected.append({
            "field": name, "region": rule["region"], "kind": rule["kind"],
            "source_phase_windows": list(rule["windows"]), "source_frame_ranges": expected_ranges,
            "effective_value": value, "value_sha256": value_sha,
            "disposition": disposition,
        })
    return {"fields": projected}


def editorial_projection_field_sets(fields: Sequence[Mapping[str, Any]]) -> tuple[set[str], set[str]]:
    """Return visible display fields and true zero-window suppressions only.

    player_name and challenge_label are challenge-overlay fields. Their empty
    values are not HOOK/CTA zero-window suppressions, even when their
    disposition is OMITTED_EMPTY. Only title, subtitle and call_to_action
    participate in the editorial header/footer visibility projection.
    A display field counts as zero-window-suppressed only when it is omitted
    and every declared source range is zero-width.
    """
    display_fields = {"title", "subtitle", "call_to_action"}
    visible: set[str] = set()
    suppressed: set[str] = set()
    for field in fields:
        name = str(field.get("field", ""))
        disposition = field.get("disposition")
        if disposition == "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
            visible.add(name)
            continue
        if name not in display_fields or disposition != "OMITTED_EMPTY":
            continue
        ranges = field.get("source_frame_ranges")
        if not isinstance(ranges, list) or not ranges:
            continue
        zero_width = True
        for source_range in ranges:
            if not isinstance(source_range, Mapping):
                zero_width = False
                break
            start, end = source_range.get("start_frame"), source_range.get("end_frame")
            if not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int) or isinstance(end, bool) or end != start:
                zero_width = False
                break
        if zero_width:
            suppressed.add(name)
    return visible, suppressed


def _phase_for_frame(ranges: Sequence[Mapping[str, Any]], frame: int) -> str:
    return next((str(r["phase"]) for r in ranges if int(r["start_frame"]) <= frame < int(r["end_frame"])), "OUTSIDE_PHASE_RANGE")


def build_sample_states(ranges: Sequence[Mapping[str, Any]], fields: Mapping[str, Any], frames: int) -> list[dict[str, Any]]:
    targets = sample_frame_targets(ranges, frames)
    state_fields = fields["fields"]
    result = []
    for target in targets:
        frame = target["frame_index"]
        visible = []
        for field in state_fields:
            if field["disposition"] == "READY_FOR_ISOLATED_TEST_PIXEL_DRAW" and any(
                int(r["start_frame"]) <= frame < int(r["end_frame"]) for r in field["source_frame_ranges"]
            ):
                visible.append(field["field"])
        phase = _phase_for_frame(ranges, frame)
        header = phase == "HOOK"
        footer = phase == "CTA"
        result.append({
            "source_frame": frame,
            "expected_phase": phase,
            "reasons": list(target["reasons"]),
            "expected_editorial_state": {
                "visible_fields": visible,
                "header_active": header,
                "footer_active": footer,
                "native_cta_owner": "D_C11C_SHARED_FOOTER" if footer else "C_CHALLENGE_PRESENTATION_UI",
                "reserved_header_background": "OPAQUE_BLACK",
                "reserved_footer_background": "OPAQUE_BLACK",
                "inactive_region_text_and_rule": "HIDDEN",
            },
        })
    return result


def visual_projection_hash(
    row: Mapping[str, Any],
    probe: Mapping[str, Any],
    envelope: Mapping[str, Any],
    derived_editorial: Mapping[str, Any],
) -> str:
    """Hash validated visual fields; V2 producer probes carry only field-set summaries."""
    projection = {
        "selector": row["selector"],
        "canonical_definition_sha256": row["canonical_definition"]["sha256"],
        "gameplay_seed": row["gameplay_seed"],
        "source_timebase": row["source_timebase"],
        "phase_frame_counts": probe["phase_frame_counts"],
        "source_phase_ranges": envelope["source_phase_ranges"],
        "presentation_options": envelope.get("presentation_options", {}),
        "editorial_fixture": row["editorial_fixture"],
        "fields": derived_editorial["fields"],
        "policy_sha256": envelope.get("policy_sha256"),
        "layout_contract_sha256": envelope.get("layout_contract_sha256"),
    }
    return sha256_bytes(canonical_json_bytes(projection))


def _validate_v2(report: Mapping[str, Any], manifest: Mapping[str, Any], receipt: Mapping[str, Any]) -> None:
    if manifest.get("schema") != "C11E-E6-CHALLENGE-SIX-ROW-CURRENT-BINDING-MANIFEST-V1" or manifest.get("status") != "PASS_PREPARE_ONLY_SIX_ROW_18_NESTED_PROBE_BINDING_RECONCILIATION_TEST_ONLY":
        raise ContractError("V2_MANIFEST_SCHEMA_OR_STATUS_MISMATCH")
    if report.get("schema") != "C11E-E6-CHALLENGE-SIX-ROW-BINDING-REPORT-V1" or report.get("status") != "PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY":
        raise ContractError("V2_REPORT_SCHEMA_OR_STATUS_MISMATCH")
    if receipt.get("schema") != "C11E-E6-CHALLENGE-SIX-ROW-BINDING-RECEIPT-V1" or receipt.get("status") != report.get("status"):
        raise ContractError("V2_RECEIPT_SCHEMA_OR_STATUS_MISMATCH")
    for obj in (manifest, report, receipt):
        if obj.get("run_id") != V2_RUN_ID:
            raise ContractError("V2_RUN_ID_MISMATCH")
    counts = report.get("counts", {})
    expected = {
        "smoke18_top_level_rows": 18, "challenge_rows": 6, "loop_rows": 6, "drill_rows": 6,
        "challenge_nested_probes": 18, "logical_visual_source_slots": 6, "current_bound_envelopes": 18,
        "source_e1_intents": 18, "historical_source_d_envelopes": 18,
        "runtime_log_files_rehashed": 38, "matrix_row_identities_recomputed": 18,
    }
    for key, value in expected.items():
        if counts.get(key) != value:
            raise ContractError(f"V2_REPORT_COUNT_MISMATCH:{key}:{counts.get(key)}:{value}")
    if receipt.get("report", {}).get("sha256") != V2_HASHES["report"] or receipt.get("manifest", {}).get("sha256") != V2_HASHES["manifest"]:
        raise ContractError("V2_RECEIPT_UPSTREAM_HASH_MISMATCH")
    if report.get("rows") != manifest.get("rows"):
        raise ContractError("V2_REPORT_MANIFEST_ROW_CROSSCHECK_MISMATCH")
    if len(manifest.get("logical_visual_source_slots", [])) != 6:
        raise ContractError("V2_LOGICAL_VISUAL_SLOT_COUNT_NOT_SIX")
    post = receipt.get("post_write_rehash", {})
    if post.get("all_mandatory_preimages_unchanged") is not True or post.get("optional_absent_sidecars_synthesized") != 0:
        raise ContractError("V2_RECEIPT_POSTWRITE_REHASH_GOVERNANCE_MISMATCH")
    if report.get("fixture_consumption_adjudication", {}).get("viewport_pixel_hashes") != 0 or report.get("fixture_consumption_adjudication", {}).get("human_visual_acceptance") is not False:
        raise ContractError("V2_PIXEL_OR_HUMAN_ACCEPTANCE_CLAIM_UNEXPECTED")
    if report.get("source_baseline", {}).get("g2_run_id") != "E6CHALLENGERB_20261126T162227Z_8A803EE5" or report.get("source_baseline", {}).get("g2_run_repeated") is not False:
        raise ContractError("V2_G2_ONE_SHOT_REUSE_STATE_INVALID")
    if manifest.get("matrix_v4_candidate_sha256") != "6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7" or manifest.get("matrix_identity_sha256") != "ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa":
        raise ContractError("V2_MATRIX_IDENTITY_REFERENCE_MISMATCH")
    if receipt.get("counts") != counts:
        raise ContractError("V2_RECEIPT_REPORT_COUNTS_MISMATCH")
    music = report.get("music_boundary", {})
    if music.get("music_seed_values_are_metadata_only") is not True or music.get("e1_tempo_bpm") is not None or music.get("e1_duration_seconds") is not None or music.get("music_engine_invoked") is not False or music.get("audio_generated") is not False:
        raise ContractError("V2_MUSIC_METADATA_ONLY_BOUNDARY_MISMATCH")
    gov = report.get("governance", {})
    expected_gov = {"e6_accepted": "0/18", "matrix_v4": "CANDIDATE_NOT_FROZEN", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE", "renderer": "OFF", "ffmpeg": False, "ffprobe": False, "godot_invoked_by_this_run": False, "audio_generated": False, "mux": False, "media_created": False, "batch_id_consumed": False, "dispatch": False}
    for key, value in expected_gov.items():
        if gov.get(key) != value:
            raise ContractError(f"V2_GOVERNANCE_MISMATCH:{key}")


def _load_bound_envelope(root: Path, probe: Mapping[str, Any], selector: str, variant: str, fps: int, frames: int) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    meta = probe.get("e6_bound_envelope", {})
    rel, digest = meta.get("path"), meta.get("sha256")
    if not isinstance(rel, str) or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ContractError(f"BOUND_ENVELOPE_IDENTITY_INVALID:{selector}:{variant}")
    record = verify_file(root, rel, digest, meta.get("bytes"))
    side = verify_sidecar(root, rel, digest)
    env = read_json(root, rel)
    if env.get("schema") != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1" or env.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise ContractError(f"BOUND_ENVELOPE_SCHEMA_OR_STATUS_MISMATCH:{selector}:{variant}")
    if env.get("challenge_id") != selector or env.get("intent_hash") != probe.get("bound_e1_intent_hash"):
        raise ContractError(f"BOUND_ENVELOPE_SELECTOR_OR_INTENT_HASH_MISMATCH:{selector}:{variant}")
    e1 = env.get("e1_intent", {})
    if e1.get("identity", {}).get("intent_hash") != probe.get("bound_e1_intent_hash"):
        raise ContractError(f"BOUND_E1_INTENT_IDENTITY_MISMATCH:{selector}:{variant}")
    if e1.get("request", {}).get("selection", {}).get("variant_id") != selector:
        raise ContractError(f"BOUND_E1_SELECTOR_MISMATCH:{selector}:{variant}")
    seeds = e1.get("seed_domains", {})
    if seeds.get("gameplay", {}).get("value") != probe.get("gameplay_seed") or seeds.get("music", {}).get("value") != probe.get("music_seed_metadata_only"):
        raise ContractError(f"BOUND_E1_SEEDS_MISMATCH:{selector}:{variant}")
    if seeds.get("cross_domain_sharing") != "FORBIDDEN" or seeds.get("independent_domains") is not True or seeds.get("runtime_derivation") is not False:
        raise ContractError(f"BOUND_E1_SEED_DOMAIN_POLICY_MISMATCH:{selector}:{variant}")
    if env.get("source_timebase", {}).get("fps") != fps or env.get("source_timebase", {}).get("total_frames") != frames or env.get("source_timebase", {}).get("kind") != "SOURCE_FRAME_INDEX":
        raise ContractError(f"BOUND_ENVELOPE_TIMEBASE_MISMATCH:{selector}:{variant}")
    if env.get("policy_sha256") != POLICY_SHA or env.get("layout_contract_sha256") != LAYOUT_SHA:
        raise ContractError(f"BOUND_ENVELOPE_POLICY_LAYOUT_PIN_MISMATCH:{selector}:{variant}")
    music = e1.get("music_contract", {})
    engine_req = music.get("engine_request", {})
    if music.get("contract_sha256") != MUSIC_CONTRACT_SHA or music.get("contract_path") != "definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json":
        raise ContractError(f"BOUND_MUSIC_CONTRACT_PIN_MISMATCH:{selector}:{variant}")
    if music.get("status") != "PLANNED_NOT_RENDERED" or music.get("audio_created") is not False or music.get("renderer_invoked") is not False or music.get("dispatch_authorized") is not False or music.get("ffmpeg_mux_invoked") is not False:
        raise ContractError(f"BOUND_MUSIC_GOVERNANCE_BOUNDARY_MISMATCH:{selector}:{variant}")
    if engine_req.get("tempo_bpm") is not None or engine_req.get("duration_seconds") is not None or music.get("engine_invoked") is not False:
        raise ContractError(f"BOUND_MUSIC_ENGINE_MUST_REMAIN_UNINVOKED:{selector}:{variant}")
    if music.get("engine", {}).get("source_sha256") != MUSIC_ENGINE_SHA or music.get("engine", {}).get("source_path") != "tools/c11d/d3/c11d_music_engine_v5.py":
        raise ContractError(f"BOUND_MUSIC_ENGINE_PIN_MISMATCH:{selector}:{variant}")
    if music.get("engine", {}).get("spec_sha256") != MUSIC_SPEC_SHA or music.get("engine", {}).get("spec_path") != "definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json":
        raise ContractError(f"BOUND_MUSIC_SPEC_PIN_MISMATCH:{selector}:{variant}")
    if music.get("style_profile", {}).get("source_sha256") != STYLE_PROFILE_SHA or music.get("style_profile", {}).get("source_path") != "definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json":
        raise ContractError(f"BOUND_STYLE_PROFILE_PIN_MISMATCH:{selector}:{variant}")
    if music.get("style_profile", {}).get("profile_id") != "challenge_8bit_v1":
        raise ContractError(f"BOUND_STYLE_PROFILE_ID_MISMATCH:{selector}:{variant}")
    env_gov = env.get("governance", {})
    if env_gov.get("renderer_input_emitted") is not False or env_gov.get("production_dispatch") is not False or env_gov.get("media_created") is not False or env_gov.get("release_authority") != "NONE" or env_gov.get("d4_8") != "BLOCKED" or env_gov.get("d9_10") != "PREPARE_ONLY":
        raise ContractError(f"BOUND_ENVELOPE_GOVERNANCE_VIOLATION:{selector}:{variant}")
    if not isinstance(env.get("presentation_options", {}).get("show_hook_countdown"), bool):
        raise ContractError(f"PRESENTATION_OPTION_NOT_RESOLVED:{selector}:{variant}")
    return env, [record, side]


def _rehash_source_lineage(root: Path, probe: Mapping[str, Any]) -> list[dict[str, Any]]:
    checks = []
    for key in ("source_intent", "source_d_envelope"):
        item = probe.get(key, {})
        rel, digest = item.get("path"), item.get("sha256")
        if not isinstance(rel, str) or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ContractError(f"SOURCE_LINEAGE_IDENTITY_INVALID:{key}")
        checks.append(verify_file(root, rel, digest))
        checks.append(verify_sidecar(root, rel, digest, optional=True))
    return checks


def validate_source_lineage_checks(checks: Sequence[Mapping[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Separate 36 source-content hashes from their 36 sidecar checks.

    verify_sidecar() returns a PASS record too when the sidecar exists.  It is
    therefore incorrect to count every PASS record as a source file.  Sidecar
    records are explicitly identified by expected_content_sha256 and must
    point back to the exact content digest for their base path.
    """
    content_records: list[dict[str, Any]] = []
    sidecar_records: list[dict[str, Any]] = []
    for raw in checks:
        if not isinstance(raw, Mapping):
            raise ContractError("SOURCE_LINEAGE_RECORD_NOT_OBJECT")
        rec = dict(raw)
        rel = rec.get("path")
        if not isinstance(rel, str) or not rel:
            raise ContractError("SOURCE_LINEAGE_RECORD_PATH_INVALID")
        if "expected_content_sha256" in rec:
            if not rel.endswith(".sha256"):
                raise ContractError(f"SOURCE_LINEAGE_SIDECAR_PATH_INVALID:{rel}")
            if rec.get("status") not in ("PASS", "OPTIONAL_ABSENT_NOT_SYNTHESIZED"):
                raise ContractError(f"SOURCE_LINEAGE_SIDECAR_STATUS_INVALID:{rel}")
            sidecar_records.append(rec)
        else:
            if rel.endswith(".sha256"):
                raise ContractError(f"SOURCE_LINEAGE_CONTENT_PATH_INVALID:{rel}")
            if rec.get("status") != "PASS":
                raise ContractError(f"SOURCE_LINEAGE_CONTENT_STATUS_INVALID:{rel}")
            digest = rec.get("sha256")
            if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise ContractError(f"SOURCE_LINEAGE_CONTENT_HASH_INVALID:{rel}")
            content_records.append(rec)

    content_by_path = {rec["path"]: rec["sha256"] for rec in content_records}
    if len(content_by_path) != len(content_records):
        raise ContractError("SOURCE_LINEAGE_CONTENT_PATH_DUPLICATE")
    content_identities = {(rec["path"], rec["sha256"]) for rec in content_records}
    if len(content_records) != 36 or len(content_identities) != 36:
        raise ContractError(
            f"SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:records={len(content_records)};unique={len(content_identities)}"
        )
    if len(sidecar_records) != 36:
        raise ContractError(f"SOURCE_LINEAGE_SIDECAR_CHECK_COUNT_NOT_36:{len(sidecar_records)}")

    seen_sidecars: set[str] = set()
    for rec in sidecar_records:
        side_path = rec["path"]
        content_path = side_path[:-7]
        if content_path not in content_by_path:
            raise ContractError(f"SOURCE_LINEAGE_SIDECAR_WITHOUT_CONTENT:{side_path}")
        if content_path in seen_sidecars:
            raise ContractError(f"SOURCE_LINEAGE_SIDECAR_DUPLICATE:{side_path}")
        seen_sidecars.add(content_path)
        if rec.get("expected_content_sha256") != content_by_path[content_path]:
            raise ContractError(f"SOURCE_LINEAGE_SIDECAR_CONTENT_LINK_MISMATCH:{side_path}")
    if seen_sidecars != set(content_by_path):
        raise ContractError("SOURCE_LINEAGE_SIDECAR_COVERAGE_NOT_36")
    return content_records, sidecar_records


def _derive_probe(row: Mapping[str, Any], probe: Mapping[str, Any], envelope: Mapping[str, Any]) -> dict[str, Any]:
    ranges = validate_phase_ranges(envelope.get("source_phase_ranges", []), int(row["source_timebase"]["frames"]))
    counts = {r["phase"]: r["end_frame"] - r["start_frame"] for r in ranges}
    if probe.get("phase_frame_counts") != counts:
        raise ContractError(f"V2_PHASE_FRAME_COUNTS_MISMATCH:{probe.get('target_id')}")
    editorial = validate_editorial_fields(envelope)
    expected = probe.get("editorial", {})
    if set(expected.get("visible_fields", [])) & set(expected.get("suppressed_zero_window_fields", [])):
        raise ContractError(f"V2_EDITORIAL_VISIBLE_SUPPRESSED_OVERLAP:{probe.get('target_id')}")
    visible, suppressed = editorial_projection_field_sets(editorial["fields"])
    expected_visible = set(expected.get("visible_fields", []))
    expected_suppressed = set(expected.get("suppressed_zero_window_fields", []))
    if visible != expected_visible or suppressed != expected_suppressed:
        raise ContractError(
            f"V2_EDITORIAL_PROJECTION_MISMATCH:{probe.get('target_id')}:"
            f"visible={sorted(visible)}:expected_visible={sorted(expected_visible)}:"
            f"suppressed_zero_window={sorted(suppressed)}:expected_suppressed_zero_window={sorted(expected_suppressed)}"
        )
    samples = build_sample_states(ranges, editorial, int(row["source_timebase"]["frames"]))
    runtime = probe.get("g2_runtime", {})
    if runtime.get("status") != "PASS_TEST_ONLY" or runtime.get("run_id") != "E6CHALLENGERB_20261126T162227Z_8A803EE5" or runtime.get("frames_seen") != row["source_timebase"]["frames"]:
        raise ContractError(f"G2_RUNTIME_SUMMARY_NOT_RECONCILED:{probe.get('target_id')}")
    if runtime.get("header_d_owner_frames") != counts["HOOK"] or runtime.get("footer_d_owner_frames") != counts["CTA"]:
        raise ContractError(f"G2_D_REGION_OWNER_COUNTER_MISMATCH:{probe.get('target_id')}")
    if any(probe.get("engine_request", {}).get(k) is not None for k in ("tempo_bpm", "duration_seconds")) or probe.get("engine_request", {}).get("engine_invoked") is not False:
        raise ContractError(f"D3_ENGINE_REQUEST_NOT_METADATA_ONLY:{probe.get('target_id')}")
    return {
        "target_id": probe["target_id"], "variant": probe["variant"],
        "gameplay_seed": probe["gameplay_seed"], "music_seed_metadata_only": probe["music_seed_metadata_only"],
        "e6_bound_envelope": dict(probe["e6_bound_envelope"]),
        "source_intent": dict(probe["source_intent"]), "source_d_envelope": dict(probe["source_d_envelope"]),
        "bound_e1_intent_hash": probe["bound_e1_intent_hash"],
        "source_phase_ranges": ranges, "phase_frame_counts": counts,
        "editorial_fields": editorial, "sample_frame_descriptors": samples,
        "sample_frame_count": len(samples),
        "g2_runtime_crosscheck": {
            "run_id": runtime["run_id"], "status": runtime["status"],
            "frames_seen": runtime["frames_seen"],
            "header_d_owner_frames": runtime["header_d_owner_frames"],
            "footer_d_owner_frames": runtime["footer_d_owner_frames"],
            "native_cta_owner_frames": None,
            "native_cta_owner_frames_status": "NOT_RECORDED_BY_G2_EVIDENCE_NOT_INFERRED",
        },
    }


def build_contract_rows(rows: Sequence[Mapping[str, Any]], envelopes_by_target: Mapping[str, Mapping[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    if len(rows) != 6:
        raise ContractError("V2_ROW_COUNT_NOT_SIX")
    contracts = []
    total_samples = 0
    seen_selectors = []
    for row in rows:
        selector = row.get("selector")
        seen_selectors.append(selector)
        if selector not in ROW_DISPOSITIONS or row.get("reuse_disposition") != ROW_DISPOSITIONS[selector]:
            raise ContractError(f"ROW_SELECTOR_OR_REUSE_DISPOSITION_INVALID:{selector}")
        if row.get("row_id") != f"E6-CH-{str(selector)[-3:]}" or not re.fullmatch(r"[0-9a-f]{64}", str(row.get("matrix_row_identity_sha256", ""))):
            raise ContractError(f"ROW_ID_OR_MATRIX_IDENTITY_INVALID:{selector}")
        if row.get("visual_source_slot", {}).get("shared_by_variants") != list(VARIANTS):
            raise ContractError(f"LOGICAL_VISUAL_SLOT_VARIANTS_INVALID:{selector}")
        if row.get("visual_source_slot", {}).get("slot_id") != f"{row.get('row_id')}::VISUAL_SOURCE":
            raise ContractError(f"LOGICAL_VISUAL_SLOT_ID_INVALID:{selector}")
        if tuple(p.get("variant") for p in row.get("nested_probes", [])) != VARIANTS:
            raise ContractError(f"ROW_NESTED_PROBE_COUNT_OR_ORDER_INVALID:{selector}")
        probe_contracts = []
        projection_hashes = []
        for probe in row["nested_probes"]:
            variant = probe.get("variant")
            if variant not in VARIANTS or probe.get("target_id") != f"{row['row_id']}::{variant}" or probe.get("music_seed_metadata_only") != MUSIC_SEEDS[variant] or probe.get("gameplay_seed") != row.get("gameplay_seed"):
                raise ContractError(f"ROW_PROBE_SEED_VARIANT_OR_TARGET_INVALID:{selector}:{variant}")
            env = envelopes_by_target[probe["target_id"]]
            item = _derive_probe(row, probe, env)
            projection_sha = visual_projection_hash(row, probe, env, item["editorial_fields"])
            item["visual_projection_sha256"] = projection_sha
            item.update({
                "status": "PREPARED_NOT_EXECUTED",
                "source": {
                    "e6_bound_envelope": dict(probe["e6_bound_envelope"]),
                    "source_intent": dict(probe["source_intent"]),
                    "source_d_envelope": dict(probe["source_d_envelope"]),
                    "matrix_historical_static_references": dict(probe.get("matrix_historical_static_references", {})),
                },
                "seeds": {
                    "gameplay_seed": probe["gameplay_seed"],
                    "music_seed_metadata_only": probe["music_seed_metadata_only"],
                    "music_seed_is_metadata_only": True,
                },
                "visual_projection": {"sha256": projection_sha, "triplet_equivalence_expected": True},
                "timebase": {"fps": row["source_timebase"]["fps"], "total_frames": row["source_timebase"]["frames"], "duration_seconds": row["source_timebase"]["duration_seconds"], "kind": "SOURCE_FRAME_INDEX"},
                "phase_ranges": item["source_phase_ranges"],
                "field_contract": item["editorial_fields"],
                "sampling_contract": {
                    "selection_method": "FIRST_MID_LAST_PER_NONEMPTY_PHASE_PLUS_BOTH_SIDES_OF_PHASE_BOUNDARIES_PLUS_SOURCE_ENDPOINTS",
                    "samples": item["sample_frame_descriptors"],
                    "viewport_pixel_hashes": 0,
                    "full_frame_pass_not_claimed": True,
                },
                "expected_consumer_summary_if_later_authorized": {
                    "header_d_owner_frames": item["g2_runtime_crosscheck"]["header_d_owner_frames"],
                    "footer_d_owner_frames": item["g2_runtime_crosscheck"]["footer_d_owner_frames"],
                    "native_cta_owner_frames": None,
                    "native_cta_owner_frames_status": "NOT_RECORDED_BY_G2_EVIDENCE_NOT_INFERRED",
                    "shared_layer_mounts_per_consumer_instance": 1,
                },
                "execution_boundary": {
                    "godot_processes_started": 0, "renderer_invoked": False,
                    "media_created": False, "release_authority": "NONE",
                },
            })
            projection_hashes.append(projection_sha)
            total_samples += item["sample_frame_count"]
            probe_contracts.append(item)
        if len(set(projection_hashes)) != 1:
            raise ContractError(f"A_B_C_VISUAL_PROJECTION_MISMATCH:{selector}")
        canonical = row.get("canonical_definition", {})
        if not isinstance(canonical.get("sha256"), str) or canonical.get("bytes", 0) <= 0:
            raise ContractError(f"CANONICAL_DEFINITION_IDENTITY_MISSING:{selector}")
        tb = row.get("source_timebase", {})
        if tb.get("fps") != 60 or not isinstance(tb.get("frames"), int) or tb.get("duration_seconds") != tb.get("frames") / 60:
            raise ContractError(f"ROW_SOURCE_TIMEBASE_INVALID:{selector}")
        if row.get("editorial_fixture", {}).get("fixture_id") != "E6_EDITORIAL_CHALLENGE_V1":
            raise ContractError(f"ROW_EDITORIAL_FIXTURE_ID_INVALID:{selector}")
        for field_name, expected_value in FIXTURE_COPY.items():
            if row.get("editorial_fixture", {}).get(field_name) != expected_value:
                raise ContractError(f"ROW_EDITORIAL_FIXTURE_COPY_MISMATCH:{selector}:{field_name}")
        contracts.append({
            "row_id": row["row_id"], "selector": selector,
            "matrix_row_identity_sha256": row["matrix_row_identity_sha256"],
            "canonical_definition": dict(canonical),
            "gameplay_seed": row["gameplay_seed"], "source_timebase": dict(row["source_timebase"]),
            "editorial_fixture": dict(row["editorial_fixture"]),
            "reuse_disposition": row["reuse_disposition"],
            "visual_source_slot": dict(row["visual_source_slot"]),
            "nested_consumer_probes": probe_contracts,
            "triplet_visual_projection_sha256": projection_hashes[0],
            "visual_triplet_projection_matches": True,
        })
    if tuple(seen_selectors) != CHALLENGE_SELECTORS:
        raise ContractError("CHALLENGE_SELECTOR_ORDER_MISMATCH")
    return contracts, total_samples


def _validate_source_root(root: Path) -> None:
    if not root.is_dir():
        raise ContractError(f"PROJECT_ROOT_NOT_DIRECTORY:{root}")
    if os.name == "nt" and str(root).casefold() != ACTIVE_ROOT.casefold():
        raise ContractError("ACTIVE_CHECKOUT_ROOT_MISMATCH")


def _run_id() -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return f"CHALLESIXVISCONTRACT_{stamp}_{uuid.uuid4().hex[:8].upper()}"


def _write_json_exclusive(path: Path, value: Mapping[str, Any]) -> tuple[int, str]:
    data = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False).encode("utf-8") + b"\n"
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    return len(data), sha256_bytes(data)


def _write_sidecar(path: Path, digest: str) -> str:
    side = Path(str(path) + ".sha256")
    fd = os.open(side, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    content = f"{digest}  {path.name}\n".encode("ascii")
    with os.fdopen(fd, "wb") as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())
    return sha256_bytes(content)


def run(project_root: str) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    _validate_source_root(root)
    pins_before = [verify_file(root, rel, digest, size) for rel, size, digest in SOURCE_PINS]
    producer_files = []
    manifest, rec = verify_json_with_sidecar(root, V2_MANIFEST, V2_HASHES["manifest"]); producer_files += rec
    report, rec = verify_json_with_sidecar(root, V2_REPORT, V2_HASHES["report"]); producer_files += rec
    receipt, rec = verify_json_with_sidecar(root, V2_RECEIPT, V2_HASHES["receipt"]); producer_files += rec
    _validate_v2(report, manifest, receipt)
    if report.get("manifest", {}).get("sha256") != V2_HASHES["manifest"]:
        raise ContractError("V2_REPORT_MANIFEST_CROSSLINK_MISMATCH")
    if receipt.get("manifest", {}).get("sha256") != V2_HASHES["manifest"] or receipt.get("report", {}).get("sha256") != V2_HASHES["report"]:
        raise ContractError("V2_RECEIPT_CROSSLINK_MISMATCH")

    rows = manifest.get("rows")
    envelopes_by_target: dict[str, dict[str, Any]] = {}
    envelope_checks: list[dict[str, Any]] = []
    lineage_checks: list[dict[str, Any]] = []
    canonical_checks: list[dict[str, Any]] = []
    for row in rows if isinstance(rows, list) else []:
        selector = row.get("selector")
        for probe in row.get("nested_probes", []):
            target = probe.get("target_id")
            if target in envelopes_by_target:
                raise ContractError(f"DUPLICATE_PROBE_TARGET:{target}")
            env, checks = _load_bound_envelope(root, probe, selector, probe.get("variant"), row["source_timebase"]["fps"], row["source_timebase"]["frames"])
            envelopes_by_target[target] = env
            envelope_checks += checks
            lineage_checks += _rehash_source_lineage(root, probe)
        canonical = row.get("canonical_definition", {})
        canonical_rel, canonical_sha, canonical_bytes = canonical.get("path"), canonical.get("sha256"), canonical.get("bytes")
        if not isinstance(canonical_rel, str) or not isinstance(canonical_sha, str) or not isinstance(canonical_bytes, int):
            raise ContractError(f"CANONICAL_DEFINITION_IDENTITY_INVALID:{selector}")
        canonical_checks.append(verify_file(root, canonical_rel, canonical_sha, canonical_bytes))
    if len(canonical_checks) != 6:
        raise ContractError("CANONICAL_DEFINITION_COUNT_NOT_SIX")
    if len(envelopes_by_target) != 18:
        raise ContractError("BOUND_ENVELOPE_COUNT_NOT_18")

    contracts, sample_count = build_contract_rows(rows, envelopes_by_target)
    projection_matches = sum(1 for row in contracts if row["visual_triplet_projection_matches"])
    lineage_content, lineage_sidecars = validate_source_lineage_checks(lineage_checks)

    run_id = _run_id()
    now = datetime.now(timezone.utc).isoformat()
    pin_by_path = {p[0]: p[2] for p in SOURCE_PINS}
    contract = {
        "schema": "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-CONTRACT-V1",
        "status": "PASS_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_PREPARE_ONLY_NO_MEDIA_TEST_ONLY",
        "run_id": run_id,
        "created_utc": now,
        "source_reconciliation": {
            "run_id": V2_RUN_ID,
            "manifest": {"path": V2_MANIFEST, "sha256": V2_HASHES["manifest"]},
            "report": {"path": V2_REPORT, "sha256": V2_HASHES["report"]},
            "receipt": {"path": V2_RECEIPT, "sha256": V2_HASHES["receipt"]},
            "rows": 6, "nested_probes": 18, "visual_source_slots": 6,
            "matrix_identities": 18, "g2_runtime_logs_rehashed": 38,
            "source_lineage_content_files": len(lineage_content),
            "source_lineage_sidecar_checks": len(lineage_sidecars),
        },
        "consumer_source_contract": {
            "consumer_path": "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd",
            "consumer_sha256": pin_by_path["tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd"],
            "adapter_path": "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd",
            "adapter_sha256": pin_by_path["tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd"],
            "activation_contract": {
                "configuration_entrypoint": "configure_from_file",
                "input_cardinality": "ONE_D_ENVELOPE_PER_CONSUMER_INSTANCE",
                "mandatory_envelope_sidecar": True,
                "per_frame_entrypoint": "apply_after_native_bind",
                "native_cta_owner_when_d_footer_inactive": "C_CHALLENGE_PRESENTATION_UI",
                "d_footer_owner_when_cta_active": "D_C11C_SHARED_FOOTER",
            },
            "execution_cardinality": "18_INDEPENDENT_PROBE_DESCRIPTORS; ONE_ENVELOPE_PER_FUTURE_CONSUMER_INSTANCE; NO_MULTISELECTOR_MOVIE_ORCHESTRATOR_ASSERTED",
            "future_godot_readback_requires_separate_one_shot_authorization": True,
        },
        "sampling_contract": {
            "timebase": "SOURCE_FPS_HALF_OPEN",
            "selection_method": "FIRST_MID_LAST_PER_NONEMPTY_PHASE_PLUS_BOTH_SIDES_OF_PHASE_BOUNDARIES_PLUS_SOURCE_ENDPOINTS",
            "deduplication": "MERGE_REASON_TAGS_BY_FRAME_INDEX",
            "samples_are_in_memory_visual_qa_targets_only": True,
            "no_viewport_pixels_generated": True,
            "no_pixel_hash_or_human_visual_acceptance_claimed": True,
        },
        "rows": contracts,
        "source_checks": pins_before + producer_files + envelope_checks + lineage_checks + canonical_checks,
        "governance": {"e6_accepted": "0/18", "matrix_v4": "CANDIDATE_NOT_FROZEN", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "godot": False, "media_created": False, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0, "release_authority": "NONE"},
    }
    output_root = root / OUTPUT_REL
    # Create output subtree only after all inputs have passed validation.
    cursor = root
    for part in OUTPUT_REL.parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            st = cursor.lstat(); attrs = getattr(st, "st_file_attributes", 0)
            if stat.S_ISLNK(st.st_mode) or attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
                raise ContractError(f"OUTPUT_REPARSE_POINT_FORBIDDEN:{cursor}")
        else:
            cursor.mkdir()
    run_dir = output_root / run_id
    run_dir.mkdir(exist_ok=False)
    created: list[Path] = []
    try:
        contract_path = run_dir / "CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_V1.json"
        report_path = run_dir / "REPORT_V1.json"
        receipt_path = run_dir / "RECEIPT_V1.json"
        c_bytes, c_sha = _write_json_exclusive(contract_path, contract); created.append(contract_path)
        c_side_sha = _write_sidecar(contract_path, c_sha); created.append(Path(str(contract_path)+".sha256"))
        report = {
            "schema": "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-REPORT-V1",
            "status": contract["status"], "run_id": run_id, "contract": {"path": contract_path.name, "bytes": c_bytes, "sha256": c_sha, "sidecar_sha256": c_side_sha},
            "producer_run_id": V2_RUN_ID,
            "counts": {"challenge_rows": 6, "nested_probe_descriptors": 18, "logical_visual_source_slots": 6, "sample_frame_descriptors": sample_count, "visual_triplet_projection_matches": projection_matches, "source_pins_rehashed": 24, "v2_producer_artifacts_rehashed": 6, "current_bound_envelopes_rehashed": 18, "source_lineage_files_rehashed": len(lineage_content), "source_lineage_sidecars_checked": len(lineage_sidecars), "canonical_definitions_rehashed": 6, "prior_g2_logs_rehashed_again": 0, "godot_processes_started": 0},
            "evidence": {"source_pins": pins_before, "v2_producer_files_and_sidecars": producer_files, "current_bound_envelopes_and_sidecars": envelope_checks, "source_lineage_content_and_optional_sidecars": lineage_checks, "canonical_definitions": canonical_checks},
            "pixel_or_human_visual_acceptance": False,
            "native_cta_owner_frames": None,
            "governance": contract["governance"],
        }
        r_bytes, r_sha = _write_json_exclusive(report_path, report); created.append(report_path)
        r_side_sha = _write_sidecar(report_path, r_sha); created.append(Path(str(report_path)+".sha256"))
        # Rehash all upstream files after output creation; do not repair/synthesize any sidecars.
        post_pins = [verify_file(root, rel, digest, size) for rel, size, digest in SOURCE_PINS]
        post_canonical = [verify_file(root, x["path"], x["sha256"], x["bytes"]) for x in canonical_checks]
        post_producer = []
        for rec in producer_files:
            if rec["path"].endswith(".sha256"):
                post_producer.append(verify_sidecar(root, rec["path"][:-7], rec["expected_content_sha256"]))
            else:
                post_producer.append(verify_file(root, rec["path"], rec["sha256"], rec["bytes"]))
        post_envelopes = []
        for rec in envelope_checks:
            if rec["path"].endswith(".sha256"):
                expected_side = rec["expected_content_sha256"]
                post_envelopes.append(verify_sidecar(root, rec["path"][:-7], expected_side))
            else:
                post_envelopes.append(verify_file(root, rec["path"], rec["sha256"], rec["bytes"]))
        post_lineage = []
        for rec in lineage_checks:
            if rec["path"].endswith(".sha256"):
                base = rec["path"][:-7]
                if rec["status"] == "OPTIONAL_ABSENT_NOT_SYNTHESIZED":
                    side = root.joinpath(*safe_relative_path(rec["path"]).parts)
                    if side.exists() or side.is_symlink():
                        raise ContractError(f"OPTIONAL_SIDECAR_APPEARED:{rec['path']}")
                    post_lineage.append(dict(rec))
                else:
                    post_lineage.append(verify_sidecar(root, base, rec["expected_content_sha256"]))
            else:
                post_lineage.append(verify_file(root, rec["path"], rec["sha256"], rec["bytes"]))
        if [(x["path"],x["sha256"]) for x in pins_before] != [(x["path"],x["sha256"]) for x in post_pins]:
            raise ContractError("PROTECTED_SOURCE_PINS_CHANGED_DURING_RUN")
        receipt = {
            "schema": "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-RECEIPT-V1",
            "status": contract["status"], "run_id": run_id,
            "contract": report["contract"],
            "report": {"path": report_path.name, "bytes": r_bytes, "sha256": r_sha, "sidecar_sha256": r_side_sha},
            "counts": report["counts"],
            "post_write_rehash": {"source_pins": len(post_pins), "v2_producer_records": len(post_producer), "canonical_definitions": len(post_canonical), "current_bound_envelope_records": len(post_envelopes), "source_lineage_records": len(post_lineage), "source_lineage_content_files": len(lineage_content), "source_lineage_sidecar_checks": len(lineage_sidecars), "all_mandatory_preimages_unchanged": True, "optional_sidecars_synthesized": 0},
            "execution": {"godot": 0, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0},
            "governance": contract["governance"],
        }
        receipt_bytes, receipt_sha = _write_json_exclusive(receipt_path, receipt); created.append(receipt_path)
        receipt_side_sha = _write_sidecar(receipt_path, receipt_sha); created.append(Path(str(receipt_path)+".sha256"))
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_STATUS=" + contract["status"])
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_RUN=" + run_id)
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_ROWS=6")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_PROBE_DESCRIPTORS=18")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SOURCE_SLOTS=6")
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SAMPLE_FRAMES={sample_count}")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_PROJECTION_MATCHES=6/6")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SOURCE_PINS=24/24")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_PRODUCER_ARTIFACTS_REHASHED=6")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_BOUND_ENVELOPES_REHASHED=18")
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SOURCE_LINEAGE_CONTENT_FILES_REHASHED={len(lineage_content)}")
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SOURCE_LINEAGE_SIDECARS_CHECKED={len(lineage_sidecars)}")
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_SOURCE_LINEAGE_TOTAL_REHASH_RECORDS={len(post_lineage)}")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_G2_LOGS_REHASHED_AGAIN=0")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_GODOT=0; QIMAGE=0; RENDERER=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; ENCODE=0; MEDIA_FILES=0; BATCH_ID=0; DISPATCH=0; E6_ACCEPTED=0/18; G4=BLOCKED; G5=NOT_AUTHORIZED; RELEASE_AUTHORITY=NONE")
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT=" + str(contract_path))
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_SHA256=" + c_sha)
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_REPORT=" + str(report_path))
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_REPORT_SHA256=" + r_sha)
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_RECEIPT=" + str(receipt_path))
        print("CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_RECEIPT_SHA256=" + receipt_sha)
        return report
    except Exception:
        for p in reversed(created):
            try: p.unlink(missing_ok=True)
            except OSError: pass
        try: run_dir.rmdir()
        except OSError: pass
        raise


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Challenge six-selector visual consumer contract PREPARE_ONLY")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args(argv)
    try:
        run(args.project_root)
        return 0
    except Exception as exc:
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_STATUS=BLOCKED")
        print(f"CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
