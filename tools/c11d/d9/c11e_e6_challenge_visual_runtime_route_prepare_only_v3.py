#!/usr/bin/env python3
"""C11-E Challenge visual runtime route reconciliation V1.7.3 (PREPARE_ONLY).

Consumes the already-accepted CHPIXELLAYOUTPREP V1.6.0 evidence and performs a
focused, read-only source audit of the Challenge visual/editorial runtime route.
It writes a six-selector / 18-envelope invocation proposal and findings only.
It never invokes Godot, QImage, Movie Maker, FFmpeg, FFprobe, audio, mux,
encoding, dispatch or any pixel/media renderer.

The audit intentionally distinguishes a valid static route inventory from a
runtime-ready route. The current E4A policy remains CHALLENGE_004-only; the
existing consumer hard-pins it, and no D9 six-selector Movie Maker orchestrator
or proven visual-only pixel runner is asserted by this helper.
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

UPSTREAM_ROOT = Path("artifacts/tests/c11e/e6_challenge_pixel_layout_prepare_only_v1/CHPIXELLAYOUTPREP_20261202T202922Z_F4CC4FF1")
UPSTREAM_PLAN_REL = (UPSTREAM_ROOT / "CHALLENGE_PIXEL_LAYOUT_PLAN_V1.json").as_posix()
UPSTREAM_REPORT_REL = (UPSTREAM_ROOT / "REPORT_V1.json").as_posix()
UPSTREAM_RECEIPT_REL = (UPSTREAM_ROOT / "RECEIPT_V1.json").as_posix()
UPSTREAM_PLAN_SHA = "471a19b7756ad995e5a67f3d9fdc6cba5854cb7836f977300ef05fe597f7dd0a"
UPSTREAM_REPORT_SHA = "7564a0406bd523e15ce30dcc20621200a4ccb2c15239182b33ae25c7bc889e3f"
UPSTREAM_RECEIPT_SHA = "fc6e4c08bf9857874c81f83eb3890a40eb40d58f5769ec5597b73d45a9e20026"
UPSTREAM_RUN_ID = "CHPIXELLAYOUTPREP_20261202T202922Z_F4CC4FF1"
UPSTREAM_POLICY_REL = "definitions/c11e/test_only/C11E_E6_CHALLENGE_PIXEL_LAYOUT_POLICY_PROPOSAL_V1.json"
UPSTREAM_POLICY_SHA = "313dc319e374a2a06c7c2491e7c9035e69dd20243753f0096802d2fba3bfebf4"

POLICY_REL = "definitions/c11e/test_only/c11e_visual_runtime_route_v1_7_3/C11E_E6_CHALLENGE_VISUAL_RUNTIME_ROUTE_POLICY_PROPOSAL_V1.json"
POLICY_SHA256 = "a810d4eec58b56e4afc40bd2de8e5991a9d6c88aa507efe98762c4dc36d17eb9"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2")
MARKER_NAME = "PREPARE_ONLY_CONSUMPTION_MARKER_V2.json"
RUN_ID_PREFIX = "CHVISROUTEPREP3_"
HELPER_FILE_NAME = "c11e_e6_challenge_visual_runtime_route_prepare_only_v3.py"

SELECTORS = (
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
    "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
)
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")

# New route evidence, fingerprinted from the latest read-only snapshot. The
# V1.6.0 helper already rehashed the 24 protected pins + 3 layout dependencies;
# only route/documentation evidence not represented there is rechecked here.
ROUTE_PINS = (
    ("docs/current/d/D1.1_CHALLENGE_VISUAL_EDITORIAL_MAPPING_V1.0.md", 2260, "7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84"),
    ("docs/current/d/D1.7_CHALLENGE_VISUAL_EDITORIAL_DECLARATIVE_MAPPING.md", 1797, "283a659af9c9d8c482355ef77fedd0ccc7bfc7461b60b867ecc1a9ac3a60950a"),
    ("artifacts/tests/c11d_d1/d1_1_visual_editorial_mapping.json", 44857, "667ea84a5e26dd2d218ec18c75d217e3dedaac0370ea47120673c494d81723c6"),
    ("artifacts/tests/c11d_d1/d1_7_challenge_mapping/d1_7_challenge_visual_editorial_mapping.json", 48247, "c78fe0d5f06387a6297a1dc8cf6f464b0df945968e2c81b328701f4e9a0e0b66"),
    ("artifacts/tests/c11d_d1/d1_5_layout_profile_instagram_reels_v1.json", 2193, "8d63102432cdac3c85ef2f04c4e3b87fae7c185a92434b329a996b5d748ab7fa"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_CONSUMPTION_AUDIT_CHECKPOINT_V1.md", 5560, "a4b540dce0797cf47bb3b6bc9405a9aedf792bfbb60ea8149322eecaac60a489"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_ROUTING_VISIBILITY_RECONCILIATION_CHECKPOINT_V1.md", 4606, "db2ed4a6565315e1446bec153b34bbe2fc6fc28e8083ecbee22e0dc5856312c3"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_WINDOW_PROPOSAL_CHECKPOINT_V1.md", 3766, "0eff10de60f321dfb4d831da660016c457261379db1f52b7da3fc0df909260fd"),
)

# Exact source hashes are repeated here as route-specific evidence. They are
# already in V1.6.0 protected pins; this is not a full 24-pin rerun.
EXECUTION_ROUTE_PINS = (
    ("GeneradorMaestro.gd", 39767, "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82"),
    ("Main.tscn", 1086, "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"),
    ("project.godot", 868, "d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"),
    ("tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd", 26627, "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"),
    ("tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd", 14167, "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"),
    ("core/presentation/PresentationProfile.gd", 8837, "187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24"),
    ("core/presentation/C11CVisualEditorialLayer.gd", 19047, "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d"),
    ("tools/c11d/d9/c11e_e4a_challenge_pixel_review.py", 21702, "939a12f369df9eaa0dbaf5b06b0635a0d4dc906e14fd7d5bdf9c12b3ec2b97a0"),
)


class RouteAuditError(RuntimeError):
    """Fail-closed error for Challenge visual runtime route PREPARE_ONLY."""


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise RouteAuditError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    parts = value.split("/")
    pure = PurePosixPath(value)
    if pure.is_absolute() or PureWindowsPath(value).is_absolute() or any(x in ("", ".", "..") for x in parts):
        raise RouteAuditError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return pure


def resolve_file(root: Path, relative: str) -> Path:
    pure = safe_relative(relative)
    candidate = root.joinpath(*pure.parts)
    if not candidate.is_file():
        raise RouteAuditError(f"SOURCE_FILE_MISSING:{relative}")
    cursor = root
    for part in pure.parts:
        cursor = cursor / part
        st = cursor.lstat()
        if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & 0x400):
            raise RouteAuditError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{relative}")
    return candidate


def verify_file(root: Path, relative: str, expected_sha: str, expected_bytes: int | None = None) -> dict[str, Any]:
    path = resolve_file(root, relative)
    size = path.stat().st_size
    digest = sha256_file(path)
    if expected_bytes is not None and size != expected_bytes:
        raise RouteAuditError(f"SOURCE_BYTES_MISMATCH:{relative}:{size}:{expected_bytes}")
    if digest != expected_sha:
        raise RouteAuditError(f"SOURCE_SHA256_MISMATCH:{relative}:{digest}:{expected_sha}")
    return {"path": relative, "bytes": size, "sha256": digest, "status": "PASS"}


def verify_source_pin_group(root: Path, records: Sequence[tuple[str, int, str | None]]) -> list[dict[str, Any]]:
    """Verify pin tuples declared as (relative_path, expected_bytes, expected_sha256)."""
    verified: list[dict[str, Any]] = []
    for relative, expected_bytes, expected_sha in records:
        if expected_sha is None:
            continue
        # verify_file's API is (root, path, expected_sha, expected_bytes).
        verified.append(verify_file(root, relative, expected_sha, expected_bytes))
    return verified


def verify_route_source_pins(root: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Use one tuple-order adapter for both route and execution source pins."""
    return (
        verify_source_pin_group(root, ROUTE_PINS),
        verify_source_pin_group(root, EXECUTION_ROUTE_PINS),
    )


def read_json_value(root: Path, relative: str) -> Any:
    """Read any valid JSON root type from an already-validated relative file."""
    path = resolve_file(root, relative)
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise RouteAuditError(f"INVALID_JSON:{relative}:{exc}") from exc


def read_json(root: Path, relative: str) -> dict[str, Any]:
    result = read_json_value(root, relative)
    if not isinstance(result, dict):
        raise RouteAuditError(f"JSON_ROOT_NOT_OBJECT:{relative}")
    return result


def verify_sidecar(root: Path, relative: str, expected_sha: str) -> dict[str, Any]:
    side_relative = relative + ".sha256"
    side = resolve_file(root, side_relative)
    expected_text = f"{expected_sha}  {Path(relative).name}"
    actual_text = side.read_text(encoding="ascii").strip()
    if actual_text != expected_text:
        raise RouteAuditError(f"SIDECAR_CONTENT_MISMATCH:{side_relative}")
    return {"path": side_relative, "sha256": sha256_file(side), "expected_content_sha256": expected_sha, "status": "PASS"}


def verify_json_with_sidecar(root: Path, relative: str, expected_sha: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    content = verify_file(root, relative, expected_sha)
    sidecar = verify_sidecar(root, relative, expected_sha)
    return read_json(root, relative), content, sidecar


def require_tokens(text: str, tokens: Sequence[str], label: str) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise RouteAuditError(f"ROUTE_SOURCE_TOKENS_MISSING:{label}:{'|'.join(missing)}")


def derive_d1_7_findings(mapping: Mapping[str, Any], selected: Sequence[str]) -> dict[str, Any]:
    rows = mapping.get("mappings")
    if mapping.get("schema") != "C11-D-D1.7-CHALLENGE-VISUAL-EDITORIAL-MAPPING-V1" or mapping.get("status") != "PASS":
        raise RouteAuditError("D1_7_MAPPING_SCHEMA_OR_STATUS_INVALID")
    if mapping.get("challenge_count") != 9 or not isinstance(rows, list) or len(rows) != 9:
        raise RouteAuditError("D1_7_MAPPING_CARDINALITY_INVALID")
    by_id = {str(row.get("challenge_id")): row for row in rows if isinstance(row, dict)}
    if len(by_id) != 9 or not set(selected).issubset(by_id):
        raise RouteAuditError("D1_7_SELECTED_MAPPING_SET_INVALID")
    per_selector: list[dict[str, Any]] = []
    for selector in selected:
        row = by_id[selector]
        layout = row.get("canonical_layout", {})
        visual = row.get("visual_binding", {})
        if layout.get("layout_profile_id") != "instagram_reels_v1" or layout.get("logical_canvas") != "540x960" or layout.get("delivery") != "720x1280" or layout.get("challenge_override_allowed") is not False:
            raise RouteAuditError(f"D1_7_LAYOUT_INHERITANCE_INVALID:{selector}")
        unknown_keys = ("video_status", "presentation_status", "delivery_profile_status", "timing_status", "geometry_status")
        if any(visual.get(key) != "UNKNOWN" for key in unknown_keys):
            raise RouteAuditError(f"D1_7_VISUAL_BINDING_STATUS_NOT_UNKNOWN:{selector}")
        for key in ("editorial_copy", "typography", "safe_areas", "cta", "asset_fit"):
            if visual.get(key, {}).get("status") != "UNKNOWN":
                raise RouteAuditError(f"D1_7_VISUAL_UNKNOWN_NOT_PRESERVED:{selector}:{key}")
        per_selector.append({
            "selector": selector,
            "layout_profile": layout["layout_profile_id"],
            "challenge_override_allowed": False,
            "timing": "UNKNOWN",
            "geometry": "UNKNOWN",
            "editorial_copy": "UNKNOWN",
            "typography": "UNKNOWN",
            "safe_areas": "UNKNOWN",
            "cta_geometry": "UNKNOWN",
            "asset_fit": "UNKNOWN",
            "status": "PASS_MAPPING_ONLY_NOT_RENDERER_INPUT",
        })
    return {"total_d1_7_mappings": 9, "selected_mappings": len(per_selector), "rows": per_selector}



def derive_d1_1_findings(rows: Any, selected: Sequence[str]) -> dict[str, Any]:
    if not isinstance(rows, list) or len(rows) != 9:
        raise RouteAuditError("D1_1_MAPPING_CARDINALITY_INVALID")
    by_id = {str(row.get("challenge_id")): row for row in rows if isinstance(row, dict)}
    if len(by_id) != 9 or not set(selected).issubset(by_id):
        raise RouteAuditError("D1_1_SELECTED_MAPPING_SET_INVALID")
    selected_rows: list[dict[str, Any]] = []
    for selector in selected:
        row = by_id[selector]
        vm = row.get("visual_mapping", {})
        statuses = {
            key: vm.get(key, {}).get("status")
            for key in ("source_video", "source_presentation", "delivery_profile", "native_timing", "logical_geometry", "assets")
        }
        if statuses["source_video"] != "RECOVERED" or statuses["source_presentation"] != "RECOVERED" or statuses["native_timing"] != "UNKNOWN" or statuses["logical_geometry"] != "UNKNOWN":
            raise RouteAuditError(f"D1_1_SOURCE_OR_UNKNOWN_STATUS_DRIFT:{selector}")
        if statuses["assets"] != "RECOVERED":
            raise RouteAuditError(f"D1_1_ASSET_REFERENCE_STATUS_DRIFT:{selector}")
        selected_rows.append({
            "selector": selector,
            "source_video": statuses["source_video"],
            "source_presentation": statuses["source_presentation"],
            "delivery_profile": statuses["delivery_profile"],
            "native_timing": "UNKNOWN_NOT_PROMOTED_FROM_HISTORICAL_SOURCE_VIDEO",
            "logical_geometry": "UNKNOWN_NOT_PROMOTED_FROM_HISTORICAL_PRESENTATION_COORDINATES",
            "assets": statuses["assets"],
            "status": "PASS_MAPPING_EVIDENCE_ONLY_NOT_RUNTIME_INPUT",
        })
    return {"total_d1_1_mappings": 9, "selected_mappings": 6, "rows": selected_rows}


def derive_renderer_gap_findings(consumption_doc: str, routing_doc: str, window_doc: str) -> dict[str, Any]:
    require_tokens(consumption_doc, [
        "review_chain_parity=14/14",
        "visual_payload_consumed=0/14",
        "The current Godot visual-payload harnesses do not consume the D9.9 editorial values",
    ], "D_RENDERER_FIELD_CONSUMPTION")
    require_tokens(routing_doc, [
        "Challenge D9.9 universal fields:",
        "Challenge D9.9 field-window mapping is not declared",
        "Current visual payload consumption | 0/14",
        "Evaluated visibility windows | 0",
    ], "D_RENDERER_ROUTING_VISIBILITY")
    require_tokens(window_doc, [
        "proposed, not approved",
        "No editorial field-window mapping is declared for Visual Loops or Visual Drills",
        "Challenge D9.9 universal-field windows remain undeclared",
        "The Challenge-only phase mapping (`hook`, `reveal`, `cta`) is distinct from D9.9 universal producer fields",
    ], "D_RENDERER_WINDOW_PROPOSAL")
    return {
        "canonical_to_review_chain_parity": "14/14",
        "visual_payload_consumption": "0/14",
        "visual_field_payload_members_confirmed": 0,
        "challenge_d9_9_universal_visual_fields": 5,
        "challenge_d9_9_universal_fields_with_approved_windows": 0,
        "evaluated_visibility_windows": 0,
        "loop_drill_window_rules": "PROPOSALS_NOT_EVALUATED",
        "phase_namespace": "hook/reveal/cta_NOT_ALIASES_FOR_title/subtitle/call_to_action",
        "semantic_regions": "PROPOSALS_ONLY_NOT_APPROVED_RENDERER_INPUT",
        "status": "PASS_GAP_EVIDENCE_RECONCILED_NOT_RENDERER_READY",
    }


def scan_d9_movie_maker_invokers(root: Path) -> dict[str, Any]:
    """Find actual D9 Movie Maker argv construction, not mere forbidden-token references."""
    d9_root = root / "tools/c11d/d9"
    if not d9_root.is_dir():
        raise RouteAuditError("D9_SOURCE_DIRECTORY_MISSING")
    references: list[dict[str, Any]] = []
    invokers: list[dict[str, Any]] = []
    suffixes = {".py", ".ps1", ".cmd", ".bat"}
    for path in sorted(d9_root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in suffixes:
            continue
        rel_path = path.relative_to(root).as_posix()
        if path.name.lower().startswith("test_") or "__pycache__" in path.parts:
            continue
        if path.name in {"c11e_e6_challenge_visual_runtime_route_prepare_only_v1.py", "c11e_e6_challenge_visual_runtime_route_prepare_only_v2.py", "c11e_e6_challenge_visual_runtime_route_prepare_only_v3.py", "c11e_e6_challenge_capture_route_audit_v1.py"}:
            continue
        try:
            source = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError as exc:
            raise RouteAuditError(f"D9_SOURCE_SCAN_FAILED:{path}:{exc}") from exc
        if "--write-movie" not in source:
            continue
        matching_lines = [
            {"line": index + 1, "text": line.strip()[:240]}
            for index, line in enumerate(source.splitlines())
            if "--write-movie" in line
        ]
        # A true candidate must place the Movie Maker flag in a constructed command/argv,
        # not merely forbid, audit, document or search for that token.
        invocation_lines = [
            row for row in matching_lines
            if re.search(r"(?i)(argv|command|args|arguments|append|insert|godot).*--write-movie|--write-movie.*(argv|command|args|arguments)", row["text"])
            and not re.search(r"(?i)(forbidden|prohibited|deny|reject|audit|scan|assert|test|not allowed)", row["text"])
        ]
        record = {
            "path": path.relative_to(root).as_posix(),
            "sha256": sha256_file(path),
            "bytes": path.stat().st_size,
            "token_reference_lines": matching_lines,
            "classification": "MOVIE_MAKER_INVOCATION_CANDIDATE" if invocation_lines else "FORBIDDEN_TOKEN_REFERENCE_ONLY",
            "invocation_lines": invocation_lines,
        }
        references.append(record)
        if invocation_lines:
            invokers.append(record)
    return {"token_reference_files": references, "movie_maker_invocation_candidates": invokers}

def analyze_route_sources(consumer: str, generator: str, adapter: str, e4a_pixel_runner: str, d9_movie_invocation_candidates: Sequence[str], renderer_gaps: Mapping[str, Any]) -> dict[str, Any]:
    require_tokens(consumer, [
        'const ApprovedPolicyPath := "res://definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json"',
        'const ApprovedPolicySha := "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5"',
        'const ExpectedWindows :=', '"title": ["HOOK"]', '"subtitle": ["HOOK"]',
        '"player_name": ["HOOK", "GAME"]', '"challenge_label": ["HOOK", "GAME"]',
        '"call_to_action": ["CTA"]', '314159,', 'func configure_from_file(', 'func apply_after_native_bind(',
    ], "C11E_LIVE_CONSUMER")
    require_tokens(generator, [
        'get_cli_arg_value("--c11e-editorial-envelope")',
        '_configure_c11e_live_editorial_consumer()', 'configure_from_file(',
        '_apply_c11e_live_editorial_after_native_bind(rm)',
        'if not _process_audio_export_pipeline():',
        'if validate_only and not has_user_flag("--c11b-visibility-audit")',
        'func _process(_delta: float) -> void:', 'if validate_only or timeline == null:',
        'func _process_audio_export_pipeline() -> bool:', 'if validate_only:',
        '{"audio_enabled": false}',
    ], "GENERADOR_MAESTRO")
    require_tokens(adapter, [
        'field_name == "title" and region == "HEADER"',
        'field_name == "subtitle" and region == "HEADER"',
        'field_name == "call_to_action" and region == "FOOTER"',
        'Unapproved Challenge visual field/region reached the shared layer',
    ], "CHALLENGE_PRESENTATION_ADAPTER")
    if "CHALLENGE_004" in consumer:
        raise RouteAuditError("LIVE_CONSUMER_HAS_SELECTOR_ID_HARDCODE")
    if "CHALLENGE_004" not in e4a_pixel_runner or "materialize_challenge_visual_payload_in_memory.gd" not in e4a_pixel_runner or "pixel_artifacts" not in e4a_pixel_runner:
        raise RouteAuditError("LEGACY_E4A_PIXEL_RUNNER_SCOPE_NOT_RECOGNIZED")
    if renderer_gaps.get("visual_payload_consumption") != "0/14" or renderer_gaps.get("challenge_d9_9_universal_fields_with_approved_windows") != 0:
        raise RouteAuditError("D_RENDERER_FIELD_CONSUMPTION_GAP_NOT_RECONCILED")
    return {
        "existing_entrypoint": "Main.tscn -> GeneradorMaestro.gd",
        "consumer_identity": "GENERIC_CHALLENGE_IDENTITY_AND_NATIVE_TIMEBASE_CHECKS_PRESENT",
        "consumer_policy": "LEGACY_E4A_CHALLENGE_004_POLICY_HASH_HARD_PINNED",
        "consumer_expected_windows": {
            "title": ["HOOK"], "subtitle": ["HOOK"],
            "player_name": ["HOOK", "GAME"], "challenge_label": ["HOOK", "GAME"],
            "call_to_action": ["CTA"],
        },
        "consumer_editorial_seed": 314159,
        "adapter_supported_branch_fields": ["title", "subtitle", "call_to_action"],
        "adapter_rejects_other_visual_fields": True,
        "actual_d9_9_visual_payload_consumption": "0/14_CONFIRMED_BY_PINNED_D_RENDERER_AUDIT",
        "editorial_visibility_windows": "CHALLENGE_UNIVERSAL_FIELDS_0_OF_5_APPROVED; ZERO_EVALUATED",
        "renderer_field_gap": dict(renderer_gaps),
        "player_name_geometry": "BLOCKED_NOT_DRAWN",
        "challenge_label_geometry": "BLOCKED_NOT_DRAWN",
        "language": "METADATA_ONLY",
        "generator_optional_envelope_argument": True,
        "generator_consumes_d_after_native_bind_in_four_phases": True,
        "validate_only_behavior": "CALLS_AUDIO_EXPORT_HOOK_WHICH_RETURNS_AUDIO_DISABLED_WHEN_VALIDATE_ONLY_TRUE; THEN_EXITS_BEFORE_FRAME_PROCESSING; NOT_PIXEL_CAPTURE",
        "non_validate_only_audio_hook": "PRESENT; MUST_NOT_BE_USED_AS_UNGUARDED_VISUAL_ONLY_ROUTE",
        "legacy_pixel_backend": "EXISTS_E4A_CHALLENGE_004_ONLY",
        "six_selector_pixel_backend": "NOT_PROVEN_NOT_FOUND",
        "d9_movie_maker_invocation_candidates": list(d9_movie_invocation_candidates),
        "d9_six_selector_movie_orchestrator": "NOT_FOUND" if not d9_movie_invocation_candidates else "REQUIRES_REVIEW",
        "g2_runtime_readback": "EXISTING_18_PROBE_ONE_SHOT_ALREADY_CONSUMED_NO_REPEAT; NOT_PIXEL_CAPTURE",
        "runtime_route_status": "BLOCKED_E4A_CH004_ONLY_PIXEL_SCOPE_NO_APPROVED_SIX_SELECTOR_FIELD_WINDOWS_OR_PIXEL_COORDINATOR",
    }


def validate_upstream(root: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], list[dict[str, Any]]]:
    plan, p_file, p_side = verify_json_with_sidecar(root, UPSTREAM_PLAN_REL, UPSTREAM_PLAN_SHA)
    report, r_file, r_side = verify_json_with_sidecar(root, UPSTREAM_REPORT_REL, UPSTREAM_REPORT_SHA)
    receipt, x_file, x_side = verify_json_with_sidecar(root, UPSTREAM_RECEIPT_REL, UPSTREAM_RECEIPT_SHA)
    if plan.get("schema") != "C11E-E6-CHALLENGE-PIXEL-LAYOUT-PREPARE-ONLY-PLAN-V1" or plan.get("status") != "PASS_PREPARE_ONLY_GEOMETRY_RECONCILED_NOT_RENDERED_TEST_ONLY" or plan.get("run_id") != UPSTREAM_RUN_ID:
        raise RouteAuditError("CHPIX160_PLAN_IDENTITY_OR_STATUS_MISMATCH")
    if report.get("run_id") != UPSTREAM_RUN_ID or receipt.get("run_id") != UPSTREAM_RUN_ID:
        raise RouteAuditError("CHPIX160_PLAN_REPORT_RECEIPT_RUN_MISMATCH")
    if report.get("plan", {}).get("sha256") != UPSTREAM_PLAN_SHA or receipt.get("plan", {}).get("sha256") != UPSTREAM_PLAN_SHA:
        raise RouteAuditError("CHPIX160_PLAN_CROSSLINK_MISMATCH")
    if report.get("status") != plan.get("status") or receipt.get("status") != plan.get("status"):
        raise RouteAuditError("CHPIX160_PLAN_REPORT_RECEIPT_STATUS_MISMATCH")
    expected_counts = {"rows": 6, "probe_descriptors": 18, "source_slots": 6, "sample_frame_descriptors": 117,
                       "envelope_content_files_rehashed": 18, "envelope_sidecars_checked": 18,
                       "envelope_lineage_total_checks": 36, "canonical_definitions_rehashed": 6,
                       "protected_pins_rehashed": 24, "additional_layout_dependencies_rehashed": 3,
                       "layout_source_files_rehashed": 27}
    for key, value in expected_counts.items():
        if plan.get("counts", {}).get(key) != value or report.get("counts", {}).get(key) != value or receipt.get("counts", {}).get(key) != value:
            raise RouteAuditError(f"CHPIX160_COUNTS_MISMATCH:{key}")
    if plan.get("execution_boundary") != {"godot": 0, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0,
            "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0, "pixel_capture": 0, "human_visual_acceptance": False}:
        raise RouteAuditError("CHPIX160_EXECUTION_BOUNDARY_CHANGED")
    rows = plan.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        raise RouteAuditError("CHPIX160_ROWS_NOT_SIX")
    descriptors: list[dict[str, Any]] = []
    for idx, (selector, row) in enumerate(zip(SELECTORS, rows), start=1):
        if row.get("selector") != selector or row.get("visual_triplet_projection_matches") is not True:
            raise RouteAuditError(f"CHPIX160_SELECTOR_OR_PROJECTION_MISMATCH:{selector}")
        probes = row.get("probe_descriptors")
        if not isinstance(probes, list) or len(probes) != 3 or tuple(x.get("variant") for x in probes) != VARIANTS:
            raise RouteAuditError(f"CHPIX160_PROBE_TRIPLET_INVALID:{selector}")
        for p_index, probe in enumerate(probes, start=1):
            envelope = probe.get("envelope", {})
            canonical = probe.get("canonical_definition", {})
            samples = probe.get("sample_frame_descriptors")
            if not isinstance(envelope, dict) or not SHA_RE.fullmatch(str(envelope.get("sha256", ""))):
                raise RouteAuditError(f"CHPIX160_ENVELOPE_IDENTITY_INVALID:{selector}:{p_index}")
            if canonical.get("path") != f"challenges/{selector}.json" or not SHA_RE.fullmatch(str(canonical.get("sha256", ""))):
                raise RouteAuditError(f"CHPIX160_CANONICAL_IDENTITY_INVALID:{selector}:{p_index}")
            if not isinstance(samples, list) or len(samples) != probe.get("sample_frame_count"):
                raise RouteAuditError(f"CHPIX160_SAMPLE_DESCRIPTORS_INVALID:{selector}:{p_index}")
            tb = probe.get("timebase", {})
            if not isinstance(tb, dict) or not isinstance(tb.get("fps"), int) or not isinstance(tb.get("total_frames"), int):
                raise RouteAuditError(f"CHPIX160_TIMEBASE_INVALID:{selector}:{p_index}")
            descriptors.append({
                "order": len(descriptors) + 1,
                "consumer_instance_id": f"{selector}::{probe['variant']}",
                "row_id": row.get("row_id"), "selector": selector,
                "variant": probe.get("variant"),
                "canonical_definition": canonical,
                "envelope": envelope,
                "source_timebase": tb,
                "sample_frame_descriptors": samples,
                "sample_frame_count": len(samples),
                "future_process_contract": {"one_envelope_per_process": True, "concurrency_slot": 1,
                    "process_id": len(descriptors) + 1, "argv": "NOT_DEFINED_NOT_AUTHORIZED",
                    "output_path": "NOT_ASSIGNED_NO_RUNTIME_OUTPUT_ROOT"},
            })
    if len(descriptors) != 18 or sum(x["sample_frame_count"] for x in descriptors) != 117:
        raise RouteAuditError("CHPIX160_DESCRIPTOR_TOTAL_MISMATCH")
    return plan, report, receipt, [p_file, p_side, r_file, r_side, x_file, x_side]


def build_future_invocation_plan(upstream_plan: Mapping[str, Any]) -> list[dict[str, Any]]:
    rows = upstream_plan.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        raise RouteAuditError("UPSTREAM_ROWS_NOT_SIX")
    result: list[dict[str, Any]] = []
    for row in rows:
        for probe in row.get("probe_descriptors", []):
            envelope = probe.get("envelope", {})
            canonical = probe.get("canonical_definition", {})
            samples = probe.get("sample_frame_descriptors")
            if not isinstance(samples, list) or len(samples) != probe.get("sample_frame_count"):
                raise RouteAuditError("INVOCATION_SAMPLE_SET_INVALID")
            if not SHA_RE.fullmatch(str(envelope.get("sha256", ""))):
                raise RouteAuditError("INVOCATION_ENVELOPE_SHA_INVALID")
            item = {
                "order": len(result) + 1,
                "consumer_instance_id": f"{row['selector']}::{probe['variant']}",
                "row_id": row.get("row_id"), "selector": row.get("selector"),
                "variant": probe.get("variant"),
                "canonical_definition": canonical, "envelope": envelope,
                "source_timebase": probe.get("timebase"),
                "sample_frame_descriptors": samples,
                "sample_frame_count": len(samples),
                "process_contract": {"one_envelope_per_process": True, "max_concurrency": 1,
                    "process_order": len(result) + 1, "argv": "NOT_DEFINED_NOT_AUTHORIZED",
                    "output_path": "NOT_ASSIGNED"},
            }
            result.append(item)
    if len(result) != 18 or len({x["consumer_instance_id"] for x in result}) != 18 or sum(x["sample_frame_count"] for x in result) != 117:
        raise RouteAuditError("INVOCATION_PLAN_CARDINALITY_INVALID")
    if [x["variant"] for x in result] != [v for _ in SELECTORS for v in VARIANTS]:
        raise RouteAuditError("INVOCATION_PLAN_ORDER_INVALID")
    return result


def build_policy_proposal() -> dict[str, Any]:
    return {
        "schema": "C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-POLICY-PROPOSAL-V1",
        "schema_version": "1.0",
        "status": "DRAFT_NOT_APPROVED_NOT_EXECUTABLE",
        "scope": {"family": "CHALLENGE", "selectors": list(SELECTORS), "variants": list(VARIANTS),
                  "top_level_rows": 6, "nested_probe_consumers": 18},
        "layout_authority": {
            "profile_id": "instagram_reels_v1", "logical_source_canvas": [540, 960],
            "delivery_canvas": [720, 1280], "delivery_relation": "POST_CAPTURE_TRANSFORM_FROM_LOGICAL_CANVAS",
            "master_output_canvas": [1080, 1920], "master_transform": "NOT_RUNTIME_VERIFIED_DO_NOT_APPLY_AS_PIXEL_TRANSFORM",
            "regions": {"header": [0, 0, 540, 144], "body": [0, 144, 540, 672], "footer": [0, 816, 540, 144]},
            "safe_area": "UNKNOWN_NO_INSET_OR_PADDING_INVENTED",
            "cta_geometry": "UNKNOWN_NO_GEOMETRY_INVENTED",
            "generic_typography": "UNKNOWN_NO_GENERIC_CONSTRAINT_INVENTED",
            "asset_fit_crop": "UNKNOWN_NO_RULE_INVENTED",
        },
        "editorial_fields": {
            "title": {"proposed_semantic_region": "HEADER", "region_status": "PROPOSAL_NOT_APPROVED_RENDERER_INPUT", "visibility_window": "UNDECLARED_D9_9_CHALLENGE_POLICY_REQUIRED"},
            "subtitle": {"proposed_semantic_region": "HEADER", "region_status": "PROPOSAL_NOT_APPROVED_RENDERER_INPUT", "visibility_window": "UNDECLARED_D9_9_CHALLENGE_POLICY_REQUIRED"},
            "call_to_action": {"proposed_semantic_region": "FOOTER", "region_status": "PROPOSAL_NOT_APPROVED_RENDERER_INPUT", "visibility_window": "UNDECLARED_D9_9_CHALLENGE_POLICY_REQUIRED"},
            "player_name": {"region": None, "disposition": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN"},
            "challenge_label": {"region": None, "disposition": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN"},
            "language": {"region": "METADATA", "disposition": "METADATA_ONLY_NOT_DRAWN"},
        },
        "renderer_gap": {"canonical_to_review_chain_parity": "14/14", "visual_payload_consumption": "0/14", "challenge_universal_fields_with_approved_windows": 0, "evaluated_visibility_windows": 0},
        "namespace_rule": "D9.9 universal fields title/subtitle/call_to_action/player_name/challenge_label are NOT aliases for Challenge phase keys hook/reveal/cta. Preserve raw envelope fields and their provenance; do not invent display windows.",
        "legacy_route": {"consumer": "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd",
                         "approved_policy": "definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json",
                         "approved_policy_sha256": "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5",
                         "approved_scope": "CHALLENGE_004_ONLY", "reuse_for_six_selectors": False},
        "required_successor_work": [
            "D-owned successor consumer must accept a new exact policy hash without modifying the current pinned E4A consumer.",
            "D-owned sequential orchestrator must bind one canonical selector and one exact D envelope per runtime process; 18 instances, max concurrency 1.",
            "A proven visual-only pixel capture path must exist; validate-only calls the audio hook in disabled mode and exits before frame processing, while non-validate-only uses an audio/export-capable route.",
            "Exact Godot executable path/version/SHA, project args, output allowlist, timeout/process limits, stop-on-first-failure and receipt schema must be fixed in a future manifest.",
            "Explicitly resolve whether player_name/challenge_label remain omitted or gain approved geometry; no implicit draw.",
        ],
        "execution": {"runtime_authorized": False, "pixel_capture": False, "godot": False, "qimage": False,
                      "renderer": False, "ffmpeg": False, "ffprobe": False, "audio": False, "mux": False,
                      "encode": False, "media_files": False, "batch_id": False, "dispatch": False},
        "governance": {"e6_accepted": "0/18", "g3b": "NOT_COMPLETE", "g4": "BLOCKED",
                       "g5": "NOT_AUTHORIZED", "release_authority": "NONE"},
    }


def run(project_root: str) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    if os.name == "nt" and str(root).casefold() != ACTIVE_ROOT.casefold():
        raise RouteAuditError("ACTIVE_CHECKOUT_ROOT_MISMATCH")

    upstream_plan, upstream_report, upstream_receipt, upstream_records = validate_upstream(root)
    # The V1.6.0 report already rehashed 24 protected pins and 3 geometry dependencies.
    # This successor only checks the route-specific source files and D1.1/D1.7 evidence.
    route_records, execution_records = verify_route_source_pins(root)
    policy_bytes = resolve_file(root, UPSTREAM_POLICY_REL).read_bytes()
    if sha256_bytes(policy_bytes) != UPSTREAM_POLICY_SHA:
        raise RouteAuditError("UPSTREAM_CHPIX160_POLICY_CHANGED")
    policy_seed = json.loads(policy_bytes.decode("utf-8-sig"))
    if policy_seed.get("status") != "DRAFT_NOT_APPROVED_NOT_EXECUTABLE" or policy_seed.get("authorization", {}).get("runtime_authorized") is not False:
        raise RouteAuditError("UPSTREAM_CHPIX160_POLICY_NOT_DRAFT")

    d1_1 = read_json_value(root, "artifacts/tests/c11d_d1/d1_1_visual_editorial_mapping.json")
    d1_1_findings = derive_d1_1_findings(d1_1, SELECTORS)
    d1_7 = read_json(root, "artifacts/tests/c11d_d1/d1_7_challenge_mapping/d1_7_challenge_visual_editorial_mapping.json")
    mapping = derive_d1_7_findings(d1_7, SELECTORS)
    d1_5 = read_json(root, "artifacts/tests/c11d_d1/d1_5_layout_profile_instagram_reels_v1.json")
    if d1_5.get("layout_profile_id") != "instagram_reels_v1" or d1_5.get("canvas", {}).get("logical_width") != 540 or d1_5.get("canvas", {}).get("logical_height") != 960:
        raise RouteAuditError("D1_5_LAYOUT_PROFILE_IDENTITY_INVALID")
    if d1_5.get("safe_areas", {}).get("status") != "UNKNOWN" or d1_5.get("cta", {}).get("status") != "UNKNOWN" or d1_5.get("text_constraints", {}).get("status") != "UNKNOWN" or d1_5.get("asset_fit", {}).get("status") != "UNKNOWN":
        raise RouteAuditError("D1_5_UNKNOWN_CONTRACTS_WERE_NORMALIZED")

    consumer = resolve_file(root, "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd").read_text(encoding="utf-8-sig")
    generator = resolve_file(root, "GeneradorMaestro.gd").read_text(encoding="utf-8-sig")
    adapter = resolve_file(root, "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd").read_text(encoding="utf-8-sig")
    e4a_runner = resolve_file(root, "tools/c11d/d9/c11e_e4a_challenge_pixel_review.py").read_text(encoding="utf-8-sig")

    consumption_doc = resolve_file(root, "docs/current/d/D_RENDERER_EDITORIAL_FIELD_CONSUMPTION_AUDIT_CHECKPOINT_V1.md").read_text(encoding="utf-8-sig")
    routing_doc = resolve_file(root, "docs/current/d/D_RENDERER_EDITORIAL_FIELD_ROUTING_VISIBILITY_RECONCILIATION_CHECKPOINT_V1.md").read_text(encoding="utf-8-sig")
    window_doc = resolve_file(root, "docs/current/d/D_RENDERER_EDITORIAL_FIELD_WINDOW_PROPOSAL_CHECKPOINT_V1.md").read_text(encoding="utf-8-sig")
    renderer_gaps = derive_renderer_gap_findings(consumption_doc, routing_doc, window_doc)
    d9_inventory = scan_d9_movie_maker_invokers(root)
    d9_movie_invocation_candidates = [row["path"] for row in d9_inventory["movie_maker_invocation_candidates"]]
    route = analyze_route_sources(consumer, generator, adapter, e4a_runner, d9_movie_invocation_candidates, renderer_gaps)

    all_descriptors = build_future_invocation_plan(upstream_plan)

    proposal = build_policy_proposal()
    live_policy_bytes = resolve_file(root, POLICY_REL).read_bytes()
    if sha256_bytes(live_policy_bytes) != POLICY_SHA256 or json.loads(live_policy_bytes.decode("utf-8-sig")) != proposal:
        raise RouteAuditError("INSTALLED_ROUTE_POLICY_PROPOSAL_IDENTITY_MISMATCH")

    run_id = RUN_ID_PREFIX + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    output_root = root / OUTPUT_REL
    cursor = root
    for part in OUTPUT_REL.parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            st = cursor.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & 0x400):
                raise RouteAuditError(f"OUTPUT_REPARSE_POINT_FORBIDDEN:{cursor}")
        else:
            cursor.mkdir()
    marker_path = output_root / MARKER_NAME
    marker = {"schema": "C11E-CHALLENGE-VISUAL-RUNTIME-ROUTE-MARKER-V2", "run_id": run_id,
              "status": "STARTED_ONCE_PREPARE_ONLY", "created_utc": datetime.now(timezone.utc).isoformat(),
              "godot": False, "pixels": False, "media": False}
    marker_bytes = (json.dumps(marker, sort_keys=True, indent=2) + "\n").encode("utf-8")
    try:
        fd = os.open(marker_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise RouteAuditError("ROUTE_PREPARE_ONLY_ALREADY_CONSUMED_NO_REPEAT") from exc
    with os.fdopen(fd, "wb") as stream:
        stream.write(marker_bytes); stream.flush(); os.fsync(stream.fileno())

    run_dir = output_root / run_id
    run_dir.mkdir(exist_ok=False)
    route_plan = {
        "schema": "C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-PREPARE-ONLY-PLAN-V1",
        "status": "PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD",
        "run_id": run_id, "created_utc": datetime.now(timezone.utc).isoformat(),
        "upstream_chpix160": {"run_id": UPSTREAM_RUN_ID, "plan_sha256": UPSTREAM_PLAN_SHA,
                              "report_sha256": UPSTREAM_REPORT_SHA, "receipt_sha256": UPSTREAM_RECEIPT_SHA},
        "route_source_findings": route,
        "d1_1_mapping": d1_1_findings,
        "d1_7_mapping": mapping,
        "d9_movie_maker_inventory": d9_inventory,
        "layout_contract": {"logical_canvas": [540, 960], "delivery_canvas": [720, 1280],
                            "delivery_relation": "POST_CAPTURE_TRANSFORM", "master_output_canvas": [1080, 1920],
                            "master_transform": "NOT_RUNTIME_VERIFIED", "safe_areas": "UNKNOWN",
                            "cta_geometry": "UNKNOWN", "typography": "UNKNOWN", "asset_fit": "UNKNOWN"},
        "future_invocation_plan": all_descriptors,
        "counts": {"selected_rows": 6, "nested_probes": 18, "future_consumer_instances": 18,
                   "sample_frame_descriptors": 117, "d1_1_mapping_rows": 9, "d1_7_mapping_rows": 9,
                   "selected_mapping_rows": 6, "d_renderer_audit_findings": 14,
                   "route_specific_source_files_rehashed": len(route_records) + len(execution_records),
                   "d1_1_d1_7_route_document_files_rehashed": len(route_records)},
        "required_next_implementation": [
            "Implement a D-owned successor field consumer that exposes exact D9.9 values as actual visual-payload members; current D renderer audit records 0/14 consumption.",
            "Obtain an approved Challenge universal-field routing and visibility-window contract; do not reuse the CH004-only E4A policy or alias hook/reveal/cta to title/subtitle/call_to_action.",
            "Implement a D-owned sequential six-selector / 18-envelope visual capture coordinator; one envelope per process, max concurrency 1; do not repeat the already-consumed G2 runtime readback.",
            "Build a proven visual-only frame capture path that bypasses GeneradorMaestro's frame-suppressed validate-only path without invoking its unguarded audio/export route.",
            "Define exact Godot executable path/version/SHA, scene/project argv, sample capture mechanism, per-probe output allowlist, timeout and stop-first-failure behavior.",
            "Resolve or explicitly suppress player_name/challenge_label; do not draw either field while geometry is unknown.",
            "Keep 540x960 logical source, 720x1280 delivery, and 1080x1920 master coordinates distinct; qualify both transforms before pixel comparison.",
        ],
        "execution": {"godot": 0, "qimage": 0, "renderer": 0, "pixel_capture": 0, "ffmpeg": 0,
                      "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0,
                      "batch_id": 0, "dispatch": 0, "runtime_authorized": False},
        "governance": {"e6_accepted": "0/18", "g3b": "NOT_COMPLETE", "g4": "BLOCKED",
                       "g5": "NOT_AUTHORIZED", "release_authority": "NONE"},
    }
    report = {
        "schema": "C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-REPORT-V1",
        "status": route_plan["status"], "run_id": run_id,
        "plan": None,
        "route_disposition": {"static_route_audit": "PASS", "runtime_route": "BLOCKED_NOT_EXECUTABLE",
                               "reason": route["runtime_route_status"]},
        "counts": route_plan["counts"],
        "source_evidence": {"upstream_v160_records": upstream_records,
                             "route_sources": route_records, "execution_sources": execution_records},
        "findings": {"route": route, "d1_1": d1_1_findings, "d1_7": mapping,
                     "d9_movie_maker_inventory": d9_inventory, "field_policy": proposal},
        "governance": route_plan["governance"], "execution": route_plan["execution"],
    }
    plan_path = run_dir / "CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json"
    report_path = run_dir / "REPORT_V1.json"
    receipt_path = run_dir / "RECEIPT_V1.json"

    def write_exclusive(path: Path, value: Mapping[str, Any]) -> tuple[int, str, str]:
        raw = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
        digest = sha256_bytes(raw)
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw); stream.flush(); os.fsync(stream.fileno())
        side_path = Path(str(path) + ".sha256")
        side_text = f"{digest}  {path.name}\n".encode("ascii")
        side_fd = os.open(side_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(side_fd, "wb") as stream:
            stream.write(side_text); stream.flush(); os.fsync(stream.fileno())
        return len(raw), digest, sha256_bytes(side_text)

    plan_bytes, plan_sha, plan_side_sha = write_exclusive(plan_path, route_plan)
    report["plan"] = {"path": plan_path.name, "bytes": plan_bytes, "sha256": plan_sha, "sidecar_sha256": plan_side_sha}
    report_bytes, report_sha, report_side_sha = write_exclusive(report_path, report)
    receipt = {
        "schema": "C11E-E6-CHALLENGE-VISUAL-RUNTIME-ROUTE-RECEIPT-V1",
        "status": route_plan["status"], "run_id": run_id,
        "plan": report["plan"], "report": {"path": report_path.name, "bytes": report_bytes,
                                             "sha256": report_sha, "sidecar_sha256": report_side_sha},
        "upstream_chpix160_run": UPSTREAM_RUN_ID,
        "policy_proposal_sha256": POLICY_SHA256,
        "marker": {"path": marker_path.relative_to(root).as_posix(), "sha256": sha256_bytes(marker_bytes),
                   "status": "CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION"},
        "governance": route_plan["governance"], "execution": route_plan["execution"],
    }
    receipt_bytes, receipt_sha, receipt_side_sha = write_exclusive(receipt_path, receipt)

    # Post-write: rehash the newly emitted run evidence and unchanged source inputs.
    for record_path, expected_sha in ((plan_path, plan_sha), (report_path, report_sha), (receipt_path, receipt_sha), (marker_path, sha256_bytes(marker_bytes))):
        if sha256_file(record_path) != expected_sha:
            raise RouteAuditError(f"POST_WRITE_REHASH_MISMATCH:{record_path.name}")
    verify_route_source_pins(root)

    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_STATUS=" + route_plan["status"])
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_RUN=" + run_id)
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_UPSTREAM_CHPIX160=" + UPSTREAM_RUN_ID)
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_ROWS=6; PROBES=18; CONSUMER_INSTANCES=18; SAMPLE_FRAMES=117")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_D1_1_D1_7_MAPPINGS=9/9_EACH; SELECTED_MAPPINGS=6/6")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_D_RENDERER_COPY_PARITY=14/14; VISUAL_PAYLOAD_CONSUMPTION=0/14; CHALLENGE_WINDOWS_APPROVED=0/5")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_D1_1_D1_5_D1_7=PASS_SOURCE_EVIDENCE")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_ROUTE_SOURCES=" + str(len(route_records) + len(execution_records)) + "/" + str(len(route_records) + len(execution_records)))
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_CONSUMER=GENERIC_IDENTITY_BUT_LEGACY_E4A_POLICY_CH004_ONLY")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_MOVIE_ORCHESTRATOR=" + route["d9_six_selector_movie_orchestrator"])
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_LEGACY_PIXEL_BACKEND=E4A_CHALLENGE_004_ONLY; SIX_SELECTOR_PIXEL_BACKEND=NOT_PROVEN")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_POLICY=DRAFT_NOT_APPROVED_NOT_EXECUTABLE")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_DISPOSITION=STATIC_AUDIT_PASS_RUNTIME_HELD")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_GODOT=0; QIMAGE=0; PIXELS=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; ENCODE=0; MEDIA_FILES=0; DISPATCH=0")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN=" + str(plan_path))
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_SHA256=" + plan_sha)
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_REPORT=" + str(report_path))
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_REPORT_SHA256=" + report_sha)
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_RECEIPT=" + str(receipt_path))
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_RECEIPT_SHA256=" + receipt_sha)
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_POST_AUDIT=PASS")
    print("CHALLENGE_VISUAL_RUNTIME_ROUTE_MARKER_SHA256=" + sha256_bytes(marker_bytes))
    return receipt


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Challenge visual runtime route PREPARE_ONLY source audit")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args(argv)
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        run(args.project_root)
        return 0
    except Exception as exc:
        print("CHALLENGE_VISUAL_RUNTIME_ROUTE_STATUS=BLOCKED")
        print(f"CHALLENGE_VISUAL_RUNTIME_ROUTE_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
