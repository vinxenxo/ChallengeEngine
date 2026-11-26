#!/usr/bin/env python3
"""Read-only C11-E E6 Challenge/Drill next-gate preparation.

This tool rehashes already accepted/static evidence and writes new plan artifacts only.
It never launches Godot, FFmpeg, FFprobe, audio, mux, or media generation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import ntpath
import os
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA = "C11E-E6-CHALLENGE-DRILL-NEXT-GATE-PREPARE-V1"
PROJECT_WIN = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
AUDIT_RUN_FOLDER = "E6CDREADBACK_20261125T191800Z_FCEBD2BB"
AUDIT_BASE = Path("artifacts/tests/c11e/e6_challenge_drill_readback_audit") / AUDIT_RUN_FOLDER
REPORT_REL = AUDIT_BASE / "result/C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_REPORT_V1.json"
RECEIPT_REL = AUDIT_BASE / "result/C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_RECEIPT_V1.json"
REPORT_SHA = "024bd018965cbc81daae8189164a90883972de94b5d2afbb039539a42816db9b"
RECEIPT_SHA = "04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867"
C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
ARTIFACTS_GDIGNORE_PATH = "artifacts/.gdignore"
ARTIFACTS_GDIGNORE_BYTES = 0
ARTIFACTS_GDIGNORE_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
ARTIFACTS_SCAN_EXCLUSION = {
    "path": ARTIFACTS_GDIGNORE_PATH,
    "bytes": ARTIFACTS_GDIGNORE_BYTES,
    "sha256": ARTIFACTS_GDIGNORE_SHA256,
    "mechanism": "EMPTY_GODOT_GDIGNORE",
    "scope": "ENTIRE_ARTIFACTS_SUBTREE_EXCLUDED_FROM_GODOT_FILESYSTEM_SCAN_AND_IMPORT",
    "runtime_access": "ABSOLUTE_OS_PATH_WITH_FILEACCESS_FOR_BOUND_D_ENVELOPES",
}
CHALLENGE_PLAN_SHA = "e6ee9c9ac850df2a5579c26743c116392ade1ae349fb905a36b55f907dd43e82"
CHALLENGE_PLAN_RECEIPT_SHA = "b12e3e45e48917b6f4af7aa6b0e54f113473e17825641482f6c39763feab1eb0"
DRILL_DECISION_SHA = "bceef9a22c27447ccbef5487339c25626e4cb4c5d32509809b832411655914e8"
DRILL_TIMEBASE_PROPOSAL_SHA = "44ab3b0fa09a6f7d42cd8cf2f1122cada6cbffe16a7a6b53c2af5e88d5daddc8"
GODOT_PATH = r"C:\Users\vinxe\AppData\Local\Microsoft\Winget\Packages\GodotEngine.GodotEngine.Mono_Microsoft.Winget.Source_8wekyb3d8bbwe\Godot_v4.7.1-stable_mono_win64\godot.exe"
GODOT_SHA = "8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d"
GODOT_BYTES = 179589128
GODOT_VERSION = "4.7.1.stable.mono.official.a13da4feb"
CHALLENGE_IDS = ["CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"]
VARIANTS = ["A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"]
EXPECTED_CANONICAL = {
    "CHALLENGE_001": (1085, "ec8925fa5b4ab996a791c8cf7f5b139470774720f57880c5b01b2d0aa5b57bea"),
    "CHALLENGE_002": (1218, "db5d70a28c460e986e785c6787447529372ac5ea3b5a7ff0507667decbe2a160"),
    "CHALLENGE_004": (1543, "6a674c02c2d8831a872691954f1cc40e2492193f9b136f60656730a7be686b71"),
    "CHALLENGE_005": (917, "e173736fcbb0e340cd250be1111fa9d38489934d55cc0e0c93835c66f9596e30"),
    "CHALLENGE_006": (1097, "2d7d7397cbb0a2109f300859a5d7c0830ded0553522a5120f61750f5bc0b5694"),
    "CHALLENGE_007": (1388, "269f9588e5a6b7d253e2e944440cc41dc3a9db8967775ffa819edebe729a3a61"),
}
EXPECTED_DRILL = {
    "E6-DR-01": ("artifacts/production/c11e/E4C-TRK-T2-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83131, "f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7", 27, 810, "FLOWING_VECTOR"),
    "E6-DR-02": ("artifacts/production/c11e/E4C-PRS-T1-b3abbe94/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83156, "57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7", 23, 690, "ORGANIC_BLOOM"),
    "E6-DR-03": ("artifacts/production/c11e/E4C-SAC-T1-57fdf44b/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83133, "930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606", 23, 690, "CIRCUIT_PULSE"),
    "E6-DR-04": ("artifacts/production/c11e/E4C-PSC-T1-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83256, "eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b", 23, 690, "ORBITAL_RITUAL"),
    "E6-DR-05": ("artifacts/production/c11e/E4C-TRK-T5-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83132, "6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61", 27, 810, "FLOWING_VECTOR"),
    "E6-DR-06": ("artifacts/production/c11e/E4C-PSC-T5-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json", 83256, "5644ffa386c2d1388e7dd657cb566c796a87de93b22c28db84197dbb8ad3a224", 23, 690, "ORBITAL_RITUAL"),
}

class AuditError(RuntimeError):
    pass

def windows_project_path(relative_path: str) -> str:
    """Return a canonical Windows absolute path independent of the host OS."""
    rel = relative_path.replace("/", "\\")
    value = ntpath.normpath(ntpath.join(PROJECT_WIN, rel))
    prefix = PROJECT_WIN.rstrip("\\") + "\\"
    if not value.lower().startswith(prefix.lower()):
        raise AuditError(f"RUNTIME_PATH_ESCAPES_PROJECT:{relative_path}")
    return value


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise AuditError(f"JSON_READ_FAILED:{path}:{exc}") from exc
    if not isinstance(value, dict):
        raise AuditError(f"JSON_ROOT_NOT_OBJECT:{path}")
    return value

def assert_hash(path: Path, expected: str, expected_bytes: int | None = None, label: str = "") -> None:
    if not path.is_file():
        raise AuditError(f"REQUIRED_FILE_MISSING:{label or path}")
    if expected_bytes is not None and path.stat().st_size != expected_bytes:
        raise AuditError(f"BYTE_COUNT_MISMATCH:{label or path}")
    actual = sha256(path)
    if actual != expected:
        raise AuditError(f"SHA256_MISMATCH:{label or path}:EXPECTED={expected}:ACTUAL={actual}")

def assert_sidecar(path: Path, expected: str) -> None:
    side = Path(str(path) + ".sha256")
    if not side.is_file():
        raise AuditError(f"SIDECAR_MISSING:{side}")
    text = side.read_text(encoding="ascii").strip()
    wanted = f"{expected}  {path.name}"
    if text != wanted:
        raise AuditError(f"SIDECAR_MISMATCH:{side}")

def safe_project_file(root: Path, rel: str) -> Path:
    p = (root / Path(rel.replace("/", os.sep))).resolve()
    r = root.resolve()
    try:
        p.relative_to(r)
    except ValueError as exc:
        raise AuditError(f"PATH_ESCAPE:{rel}") from exc
    return p


# The hash-pinned 2026-11-25 audit report records the original consumer preimage.
# The E6 empty-value SHA repair is a separately verified, intentional postimage.
# Preserve the historical report pin, but bind the execution manifest to the exact
# installed postimage for this one runtime dependency only.
CHALLENGE_CONSUMER_REL = "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd"
CHALLENGE_CONSUMER_AUDIT_BYTES = 26367
CHALLENGE_CONSUMER_AUDIT_SHA256 = "eba81fff4c24ca75033c8f963665df1961136046c41fee0e88681fe55a631203"
CHALLENGE_CONSUMER_RUNTIME_BYTES = 26627
CHALLENGE_CONSUMER_RUNTIME_SHA256 = "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"

def bind_runtime_dependency_pin(root: Path, dep: dict[str, Any]) -> dict[str, Any]:
    """Validate historical provenance and return the current runtime pin."""
    rel = str(dep["path"])
    path = safe_project_file(root, rel)
    if rel == CHALLENGE_CONSUMER_REL:
        if (dep.get("bytes") != CHALLENGE_CONSUMER_AUDIT_BYTES or
                dep.get("sha256") != CHALLENGE_CONSUMER_AUDIT_SHA256):
            raise AuditError("CHALLENGE_CONSUMER_HISTORICAL_AUDIT_PIN_MISMATCH")
        current = dict(dep)
        current["bytes"] = CHALLENGE_CONSUMER_RUNTIME_BYTES
        current["sha256"] = CHALLENGE_CONSUMER_RUNTIME_SHA256
        assert_hash(path, CHALLENGE_CONSUMER_RUNTIME_SHA256,
                    CHALLENGE_CONSUMER_RUNTIME_BYTES,
                    "Challenge runtime dependency " + rel)
        return current
    assert_hash(path, dep["sha256"], dep["bytes"],
                f"Challenge runtime dependency {rel}")
    return dict(dep)


def validate_artifact_scan_exclusion(root: Path, challenge_runtime_dependencies: list[dict[str, Any]]) -> dict[str, Any]:
    """Require .gdignore/FileAccess and scan only the pinned Challenge runtime closure."""
    ignore_path = safe_project_file(root, ARTIFACTS_GDIGNORE_PATH)
    assert_hash(ignore_path, ARTIFACTS_GDIGNORE_SHA256, ARTIFACTS_GDIGNORE_BYTES, "Godot artifacts scan exclusion")
    consumer_path = safe_project_file(root, "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd")
    consumer = consumer_path.read_text(encoding="utf-8-sig")
    required_access = (
        "FileAccess.file_exists(envelope_path)",
        "FileAccess.open(envelope_path, FileAccess.READ)",
    )
    if any(token not in consumer for token in required_access):
        raise AuditError("CHALLENGE_ENVELOPE_FILEACCESS_CONTRACT_MISSING")
    if re.search(r"ResourceLoader\.load\s*\(\s*envelope_path|\bload\s*\(\s*envelope_path", consumer):
        raise AuditError("CHALLENGE_ENVELOPE_RESOURCELOADER_CONTRACT_FORBIDDEN")

    # The source report is hash-pinned before collect() reaches this function. Its
    # eleven Challenge dependencies plus GeneradorMaestro.gd define the exact active
    # project/scene/script closure for this bounded runtime. Do not sweep unrelated
    # historical tests, tools, or prototypes: their strings are not runtime deps.
    expected_paths = {
        "project.godot",
        "Main.tscn",
        "core/authoring/ChallengeMigrationAdapter.gd",
        "core/execution/ChallengeTimelineBuilder.gd",
        "core/authoring/ChallengeTimeLiine.gd",
        "core/authoring/TemporalCore.gd",
        "core/validation/ChallengeDefinitionValidator.gd",
        "core/presentation/PresentationProfile.gd",
        "core/validation/PresentationProfileValidator.gd",
        "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd",
        "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd",
        "GeneradorMaestro.gd",
    }
    supplied_paths = [str(row.get("path", "")) for row in challenge_runtime_dependencies]
    if len(supplied_paths) != 12 or len(set(supplied_paths)) != 12 or set(supplied_paths) != expected_paths:
        raise AuditError("CHALLENGE_RUNTIME_SCAN_CLOSURE_MISMATCH")

    source_extensions = {".gd", ".tscn", ".tres", ".godot", ".gdshader", ".cs"}
    resource_reference = re.compile(r"(?i)(?<![A-Za-z0-9_])res://(?:\./)?artifacts(?:[\\/]|(?![A-Za-z0-9_.-]))")
    for row in challenge_runtime_dependencies:
        relative_path = str(row["path"])
        candidate = safe_project_file(root, relative_path)
        assert_hash(candidate, str(row["sha256"]), int(row["bytes"]), f"Challenge runtime dependency {relative_path}")
        if candidate.suffix.lower() not in source_extensions:
            continue
        raw = candidate.read_bytes()
        if len(raw) > 4 * 1024 * 1024:
            raise AuditError(f"GODOT_SOURCE_FILE_EXCEEDS_SCAN_LIMIT:{relative_path}")
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise AuditError(f"GODOT_SOURCE_FILE_NOT_UTF8:{relative_path}") from exc
        if resource_reference.search(text):
            raise AuditError(f"GODOT_SOURCE_REFERENCES_IGNORED_ARTIFACTS:{relative_path}")
    return dict(ARTIFACTS_SCAN_EXCLUSION)

def union_interval_frames(env: dict[str, Any], allowed_fields: set[str]) -> int:
    intervals: list[tuple[int, int]] = []
    total = int(env["source_timebase"]["total_frames"])
    for row in env.get("fields", []):
        if row.get("field") not in allowed_fields or row.get("disposition") != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
            continue
        if not str(row.get("effective_value", "")).strip():
            continue
        for span in row.get("source_frame_ranges", []):
            start, end = int(span["start_frame"]), int(span["end_frame"])
            if start < 0 or end < start or end > total:
                raise AuditError("CHALLENGE_EDITORIAL_FRAME_RANGE_INVALID")
            if end > start:
                intervals.append((start, end))
    if not intervals:
        return 0
    intervals.sort()
    start, end = intervals[0]
    count = 0
    for next_start, next_end in intervals[1:]:
        if next_start <= end:
            end = max(end, next_end)
        else:
            count += end - start
            start, end = next_start, next_end
    return count + end - start

def validate_drill_receipt(receipt: dict[str, Any], row: dict[str, Any], scenario_id: str) -> dict[str, Any]:
    """Validate the E4C receipt's row-level visual/editorial/timebase contract.

    Historical A/V bytes remain governed by the accepted Hydration V2 receipt.
    This function rehashes the E4C JSON receipt and its source pins, not the old MP4/WAV set.
    """
    if receipt.get("schema") != "C11E-E4C-DRILL-SHARED-EXECUTION-RECEIPT-V1":
        raise AuditError(f"DRILL_RECEIPT_SCHEMA_MISMATCH:{scenario_id}")
    status = str(receipt.get("status", ""))
    if not status.startswith("PASS_E4C_DRILL_"):
        raise AuditError(f"DRILL_RECEIPT_STATUS_NOT_PASS:{scenario_id}:{status}")
    if receipt.get("family") != row.get("family") or int(receipt.get("tier", -1)) != int(row.get("tier", -2)):
        raise AuditError(f"DRILL_RECEIPT_IDENTITY_MISMATCH:{scenario_id}")
    if receipt.get("d_postcomposition") is not True:
        raise AuditError(f"DRILL_D_POSTCOMPOSITION_NOT_ACCEPTED:{scenario_id}")
    if receipt.get("d4_8") != "BLOCKED_OUTSIDE_THIS_EXPLICIT_TEST_AUTHORIZATION":
        raise AuditError(f"DRILL_D4_8_SCOPE_LINEAGE_MISMATCH:{scenario_id}")
    if receipt.get("d9_10") != "PREPARE_ONLY_CANONICAL_INTENT_CONSUMED_BY_D_OWNED_EXECUTION_ADAPTER":
        raise AuditError(f"DRILL_D9_10_BOUNDARY_MISMATCH:{scenario_id}")
    if receipt.get("production_dispatch") is not False or receipt.get("production_release") is not False or receipt.get("release_authority") != "NONE":
        raise AuditError(f"DRILL_PRODUCTION_GOVERNANCE_MISMATCH:{scenario_id}")
    if receipt.get("c11c_frozen_manifest_unchanged") is not True or receipt.get("c11c_manifest_sha256") != C11C_SHA or receipt.get("c11c_source_mutation") is not False:
        raise AuditError(f"DRILL_C11C_IMMUTABILITY_MISMATCH:{scenario_id}")

    expected_total = int(row["total_frames"])
    expected_duration = float(row["duration_seconds"])
    expected_game = expected_total - 180
    native = receipt.get("native_timeline", {})
    expected_native = {
        "duration_seconds": expected_duration,
        "fps": 30,
        "pre_roll_frames": 90,
        "gameplay_frames": expected_game,
        "end_cta_frames": 90,
        "total_frames": expected_total,
    }
    for field, expected in expected_native.items():
        if native.get(field) != expected:
            raise AuditError(f"DRILL_NATIVE_TIMELINE_MISMATCH:{scenario_id}:{field}:{native.get(field)}")

    comp = receipt.get("d_composition", {})
    if comp.get("frames_expected") != expected_total or comp.get("frames_composed") != expected_total:
        raise AuditError(f"DRILL_COMPOSITION_FRAME_COUNT_MISMATCH:{scenario_id}")
    expected_phases = {"PRE_ROLL": 90, "GAME": expected_game, "END_CTA": 90}
    if comp.get("phase_counts") != expected_phases:
        raise AuditError(f"DRILL_COMPOSITION_PHASE_COUNTS_MISMATCH:{scenario_id}")
    samples = comp.get("sampled_frames", [])
    if len(samples) < 5:
        raise AuditError(f"DRILL_COMPOSITION_SAMPLE_CARDINALITY:{scenario_id}")
    if samples[0].get("phase") != "PRE_ROLL" or samples[-1].get("phase") != "END_CTA":
        raise AuditError(f"DRILL_COMPOSITION_SAMPLE_PHASE_BOUNDARIES:{scenario_id}")
    if any(not re.fullmatch(r"[0-9a-f]{64}", str(x.get("source_rgb_sha256", ""))) or not re.fullmatch(r"[0-9a-f]{64}", str(x.get("composed_rgb_sha256", ""))) for x in samples):
        raise AuditError(f"DRILL_COMPOSITION_SAMPLE_HASH_INVALID:{scenario_id}")

    editorial = receipt.get("d_editorial_visible_fields", {})
    editorial_values = {name: editorial.get(name) for name in ("title", "subtitle", "call_to_action")}
    if any(not isinstance(value, str) or not value.strip() for value in editorial_values.values()):
        raise AuditError(f"DRILL_EDITORIAL_FIELDS_INCOMPLETE:{scenario_id}")

    profile = row["profile"]
    if receipt.get("family_music_profile") != profile or receipt.get("family_music", {}).get("profile_id") != profile:
        raise AuditError(f"DRILL_FAMILY_MUSIC_PROFILE_MISMATCH:{scenario_id}")
    music = receipt.get("family_music", {})
    if music.get("same_seed_ab_identical") is not True or music.get("changed_seed_c_distinct") is not True:
        raise AuditError(f"DRILL_FAMILY_MUSIC_REPEATABILITY_MISMATCH:{scenario_id}")
    if receipt.get("gameplay_seed") != 12345 or receipt.get("music_seed_a") != 840001 or receipt.get("music_seed_b") != 840001 or receipt.get("music_seed_c_changed") != 840002:
        raise AuditError(f"DRILL_SEED_DOMAIN_MISMATCH:{scenario_id}")
    bitstream = receipt.get("bitstream_isolation", {})
    if bitstream.get("video_stream_identical") is not True or bitstream.get("audio_stream_changed") is not True:
        raise AuditError(f"DRILL_AV_BITSTREAM_ISOLATION_MISMATCH:{scenario_id}")
    if receipt.get("e1_validation", {}).get("valid") is not True or receipt.get("e1_validation", {}).get("status") != "PASS_E1_PREPARATION_ONLY":
        raise AuditError(f"DRILL_E1_PREPARATION_RECEIPT_MISMATCH:{scenario_id}")
    if receipt.get("family_adapter_execution", {}).get("gui_and_cli_use_same_implementation") is not True:
        raise AuditError(f"DRILL_GUI_CLI_PARITY_MISMATCH:{scenario_id}")

    canonical = json.dumps(receipt, sort_keys=True)
    if profile not in canonical:
        raise AuditError(f"DRILL_RECEIPT_PROFILE_MISSING:{scenario_id}:{profile}")
    for forbidden in ('"production_dispatch": true', '"c11c_source_mutation": true', '"production_release": true'):
        if forbidden in canonical:
            raise AuditError(f"DRILL_RECEIPT_GOVERNANCE_VIOLATION:{scenario_id}:{forbidden}")
    return editorial_values

def collect(root: Path) -> dict[str, Any]:
    # Main audit evidence and immutable authority anchors.
    report_path = safe_project_file(root, str(REPORT_REL))
    receipt_path = safe_project_file(root, str(RECEIPT_REL))
    assert_hash(report_path, REPORT_SHA, label="Challenge+Drill audit report")
    assert_hash(receipt_path, RECEIPT_SHA, label="Challenge+Drill audit receipt")
    assert_sidecar(report_path, REPORT_SHA)
    assert_sidecar(receipt_path, RECEIPT_SHA)
    report = read_json(report_path)
    receipt = read_json(receipt_path)
    if report.get("schema") != "C11E-E6-CHALLENGE-DRILL-READBACK-AUDIT-V1" or report.get("status") != "PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD":
        raise AuditError("CHALLENGE_DRILL_AUDIT_STATUS_NOT_ACCEPTED")
    if report.get("run_id") != "E6CDREADBACK_20261125T191801Z_55EEE4A1":
        raise AuditError("CHALLENGE_DRILL_AUDIT_RUN_ID_MISMATCH")
    if receipt.get("report_sha256") != REPORT_SHA or receipt.get("e6_accepted") != 0 or receipt.get("release_authority") != "NONE":
        raise AuditError("CHALLENGE_DRILL_AUDIT_RECEIPT_GOVERNANCE_MISMATCH")

    # Protected authorities remain exactly immutable.
    c11c = safe_project_file(root, "release/C11C_FREEZE_PACKAGE_MANIFEST.json")
    d48 = safe_project_file(root, "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json")
    assert_hash(c11c, C11C_SHA, 796318, "C11-C frozen manifest")
    assert_hash(d48, D48_SHA, 12996, "D4.8 V2")

    gov = report["governance"]
    for flag in ("godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_generated", "mux_invoked", "media_created", "production_dispatch", "new_batch_id_consumed"):
        if gov.get(flag) is not False:
            raise AuditError(f"AUDIT_GOVERNANCE_FLAG_NOT_FALSE:{flag}")
    if gov.get("e6_accepted") != 0 or gov.get("matrix_frozen") is not False or gov.get("release_authority") != "NONE":
        raise AuditError("AUDIT_GOVERNANCE_STATE_MISMATCH")

    # Challenge accepted static plan and original D envelopes.
    ch = report["challenge"]
    if ch.get("status") != "PASS_STATIC_EVIDENCE_RECONCILED_RUNTIME_HELD" or ch.get("runtime_readback") != "NOT_PERFORMED":
        raise AuditError("CHALLENGE_AUDIT_STATUS_MISMATCH")
    if ch.get("plan_counts") != {"envelopes_static_compatible": 18, "frame_sample_vectors": 117, "omitted_zero_window_field_slots": 27, "probes": 18, "selectors": 6, "visible_field_slots": 27}:
        raise AuditError("CHALLENGE_STATIC_COUNTS_MISMATCH")
    plan_info = ch["readback_plan"]
    plan_path = safe_project_file(root, plan_info["path"])
    assert_hash(plan_path, plan_info["sha256"], plan_info["bytes"], "Challenge live readback plan")
    assert_sidecar(plan_path, plan_info["sha256"])
    plan = read_json(plan_path)
    plan_receipt_info = ch["readback_receipt"]
    plan_receipt_path = safe_project_file(root, plan_receipt_info["path"])
    assert_hash(plan_receipt_path, plan_receipt_info["sha256"], plan_receipt_info["bytes"], "Challenge live readback receipt")
    assert_sidecar(plan_receipt_path, plan_receipt_info["sha256"])
    plan_receipt = read_json(plan_receipt_path)
    if plan.get("status") != "PASS_STATIC_CONSUMER_CONTRACT_18_ENVELOPES_RUNTIME_READBACK_NOT_PERFORMED" or plan.get("runtime_readback") != "NOT_PERFORMED":
        raise AuditError("CHALLENGE_PLAN_STATUS_MISMATCH")
    if len(plan.get("outputs", [])) != 18 or len(plan.get("runtime_frame_plans", [])) != 18:
        raise AuditError("CHALLENGE_PLAN_ROW_CARDINALITY_MISMATCH")
    if plan_receipt.get("status") != plan.get("status") or plan_receipt.get("runtime_editorial_readback") != "NOT_PERFORMED":
        raise AuditError("CHALLENGE_PLAN_RECEIPT_MISMATCH")

    env_checks = ch.get("bound_envelopes", [])
    if len(env_checks) != 18 or ch.get("bound_envelope_checks") != 18:
        raise AuditError("CHALLENGE_BOUND_ENVELOPE_CARDINALITY_MISMATCH")
    env_by_key: dict[tuple[str, str], dict[str, Any]] = {}
    env_details: dict[tuple[str, str], dict[str, Any]] = {}
    for row in env_checks:
        rel = row["path"]
        p = safe_project_file(root, rel)
        assert_hash(p, row["sha256"], row["bytes"], f"D envelope {row.get('selector')} {row.get('variant')}")
        assert_sidecar(p, row["sha256"])
        env = read_json(p)
        key = (row["selector"], row["variant"])
        if key in env_by_key:
            raise AuditError(f"DUPLICATE_CHALLENGE_ENVELOPE:{key}")
        env_by_key[key] = row
        env_details[key] = env
        intent = env.get("e1_intent", {})
        if intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
            raise AuditError(f"CHALLENGE_INTENT_NOT_PREPARED:{key}")
        if intent.get("execution_boundary", {}).get("production_execution") is not False:
            raise AuditError(f"CHALLENGE_INTENT_BOUNDARY_MISMATCH:{key}")

    if set(env_by_key) != {(s, v) for s in CHALLENGE_IDS for v in VARIANTS}:
        raise AuditError("CHALLENGE_SELECTOR_VARIANT_MATRIX_MISMATCH")
    out_rows = {(r["selector"], r["variant"]): r for r in plan["outputs"]}
    frame_rows = {(r["selector"], r["variant"]): r for r in plan["runtime_frame_plans"]}
    invocation_rows = []
    frames_total = 0
    for selector in CHALLENGE_IDS:
        group = {v: env_details[(selector, v)] for v in VARIANTS}
        seeds = {v: int(group[v]["e1_intent"]["seed_domains"]["gameplay"]["value"]) for v in VARIANTS}
        music = {v: int(group[v]["e1_intent"]["seed_domains"]["music"]["value"]) for v in VARIANTS}
        if len(set(seeds.values())) != 1 or music["A"] != music["B_REPEAT"] or music["C_CHANGED_MUSIC_SEED"] == music["A"]:
            raise AuditError(f"CHALLENGE_SEED_DOMAIN_RELATION_MISMATCH:{selector}")
        cfg_rel = f"challenges/{selector}.json"
        cfg = safe_project_file(root, cfg_rel)
        expected_bytes, expected_sha = EXPECTED_CANONICAL[selector]
        assert_hash(cfg, expected_sha, expected_bytes, f"Canonical Challenge {selector}")
        cfg_json = read_json(cfg)
        if cfg_json.get("challenge_id") != selector or cfg_json.get("generation", {}).get("seed") != seeds["A"]:
            raise AuditError(f"CHALLENGE_CANONICAL_SEED_OR_ID_MISMATCH:{selector}")
        if "audio" in cfg_json:
            raise AuditError(f"CHALLENGE_CANONICAL_AUDIO_PROPERTY_PRESENT:{selector}")
        for variant in VARIANTS:
            key = (selector, variant)
            env_row = env_by_key[key]
            plan_row = out_rows[key]
            frame = frame_rows[key]
            if env_row["sha256"] != plan_row["bound_envelope_sha256"] or env_row["sha256"] != plan_row.get("bound_envelope_sha256"):
                raise AuditError(f"CHALLENGE_ENV_PLAN_SHA_MISMATCH:{key}")
            env = group[variant]
            if frame["source_fps"] != 60 or len(frame["frame_samples"]) != plan_row["frame_sample_count"] or frame["total_frames"] != env["source_timebase"]["total_frames"]:
                raise AuditError(f"CHALLENGE_FRAME_PLAN_MISMATCH:{key}")
            if env["source_timebase"]["total_frames"] != frame["total_frames"] or env["source_timebase"]["fps"] != 60:
                raise AuditError(f"CHALLENGE_ENVELOPE_TIMEBASE_MISMATCH:{key}")
            args = [
                "--headless", "--path", PROJECT_WIN, "--scene", "res://Main.tscn", "--",
                "--config=" + windows_project_path(cfg_rel),
                "--c11e-editorial-envelope=" + windows_project_path(env_row["path"]),
            ]
            frames_total += frame["total_frames"]
            invocation_rows.append({
                "ordinal": len(invocation_rows) + 1,
                "smoke18_parent_row": selector,
                "probe_variant": variant,
                "probe_is_nested_not_top_level_row": True,
                "canonical_config": {"path": cfg_rel, "bytes": expected_bytes, "sha256": expected_sha},
                "envelope": {"path": env_row["path"], "bytes": env_row["bytes"], "sha256": env_row["sha256"]},
                "gameplay_seed": seeds[variant],
                "music_seed_metadata_only_not_invoked": music[variant],
                "source_fps": 60,
                "total_frames": frame["total_frames"],
                "phase_frames": frame["phase_frames"],
                "frame_sample_count": len(frame["frame_samples"]),
                "expected_mount_count": 1,
                "expected_reserved_band_black_frames": frame["total_frames"],
                "expected_header_d_owner_frames": union_interval_frames(env, {"title", "subtitle"}),
                "expected_footer_d_owner_frames": union_interval_frames(env, {"call_to_action"}),
                "expected_native_cta_owner_frames": max(0, int(frame["phase_frames"].get("CTA", {}).get("duration", 0)) - union_interval_frames(env, {"call_to_action"})),
                "argv": args,
                "prohibited_argv_tokens": ["--write-movie", "--audio-output", "--path-to-movie", "--movie", "--render"],
                "expected_completion_marker": "C11E_E4A6_LIVE_CONSUMER_SUMMARY=",
                "status": "PREPARED_NOT_AUTHORIZED_NOT_EXECUTED",
            })

    # Source dependency closure, including the active Challenge consumer seam.
    dependencies = list(ch.get("additional_runtime_route_dependencies", [])) + list(ch.get("consumer_and_adapter", []))
    dependency_map: dict[str, dict[str, Any]] = {}
    for dep in dependencies:
        rel = dep["path"]
        if rel in dependency_map:
            continue
        dependency_map[rel] = bind_runtime_dependency_pin(root, dep)
    generator_path = safe_project_file(root, "GeneradorMaestro.gd")
    assert_hash(generator_path, "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82", 39767, "GeneradorMaestro.gd known D postimage")
    if len(ch.get("additional_runtime_route_dependencies", [])) != 9 or ch.get("verified_additional_route_dependencies") != 9:
        raise AuditError("CHALLENGE_ROUTE_DEPENDENCY_COUNT_MISMATCH")
    if len(ch.get("consumer_and_adapter", [])) != 2 or len(dependency_map) != 11:
        raise AuditError("CHALLENGE_CONSUMER_ADAPTER_DEPENDENCY_COUNT_MISMATCH")

    # Reject ignored-artifact references only in the hash-pinned active Challenge
    # runtime closure, not in unrelated historical tests/prototypes elsewhere in repo.
    artifact_scan_exclusion = validate_artifact_scan_exclusion(
        root,
        list(dependency_map.values()) + [{
            "path": "GeneradorMaestro.gd",
            "bytes": 39767,
            "sha256": "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82",
            "status": "PASS",
        }],
    )

    # Drill: rehash only the six accepted receipts, 91 source files and approved timebase records.
    dr = report["drill"]
    if dr.get("status") != "PASS_6_OF_6_E4C_REUSE_EVIDENCE_RECONCILED_RUNTIME_READBACK_NOT_PERFORMED" or dr.get("runtime_readback") != "NOT_PERFORMED":
        raise AuditError("DRILL_AUDIT_STATUS_MISMATCH")
    if dr.get("receipt_count") != 6 or dr.get("receipt_hash_pins_passed") != 6 or dr.get("unique_source_pin_files_verified") != 91:
        raise AuditError("DRILL_AUDIT_CARDINALITY_MISMATCH")
    if dr.get("historical_nested_file_checks_passed") != 1680 or dr.get("direct_media_files_rehashed_now") != 0:
        raise AuditError("DRILL_HISTORICAL_CHECK_COUNTS_MISMATCH")
    source_checks = dr.get("source_pin_file_checks", [])
    if len(source_checks) != 91:
        raise AuditError("DRILL_SOURCE_PIN_CHECK_LIST_CARDINALITY_MISMATCH")
    for pin in source_checks:
        p = safe_project_file(root, pin["path"])
        assert_hash(p, pin["sha256"], pin["bytes"], f"Drill source pin {pin['path']}")

    timebase = dr["timebase_decision"]
    decision = timebase["decision_record"]
    proposal = timebase["timebase_proposal"]
    assert_hash(safe_project_file(root, decision["path"]), DRILL_DECISION_SHA, decision["bytes"], "Drill operator timebase decision V2")
    assert_hash(safe_project_file(root, proposal["path"]), DRILL_TIMEBASE_PROPOSAL_SHA, proposal["bytes"], "Drill timebase proposal V1")
    if timebase.get("status") != "APPROVED_DESIGN_TIMEBASE_ONLY_NOT_RUNTIME_AUTHORITY" or timebase.get("godot_invocation_authorized") is not False or timebase.get("media_creation_authorized") is not False:
        raise AuditError("DRILL_TIMEBASE_DECISION_SCOPE_MISMATCH")
    if dr.get("end_cta_owner") != "C11C_PRESENTATION_UI_CTA_COMPONENT_IN_HEADER" or dr.get("game_to_final_presentation_mapping") != "final_presentation_frame_index = pre_roll_frames + game_payload_frame_index":
        raise AuditError("DRILL_PHASE_OWNERSHIP_MISMATCH")

    drill_rows = []
    rows_by_id = {r["scenario_id"]: r for r in dr.get("rows", [])}
    if set(rows_by_id) != set(EXPECTED_DRILL):
        raise AuditError("DRILL_ROW_SET_MISMATCH")
    for scenario_id, (receipt_rel, receipt_bytes, receipt_sha, duration, total_frames, profile) in EXPECTED_DRILL.items():
        row = rows_by_id[scenario_id]
        if row["receipt"]["path"] != receipt_rel or row["receipt"]["sha256"] != receipt_sha or row["receipt"]["bytes"] != receipt_bytes:
            raise AuditError(f"DRILL_ROW_RECEIPT_PIN_MISMATCH:{scenario_id}")
        rpath = safe_project_file(root, receipt_rel)
        assert_hash(rpath, receipt_sha, receipt_bytes, f"Drill E4C receipt {scenario_id}")
        receipt_json = read_json(rpath)
        editorial_fields = validate_drill_receipt(receipt_json, row, scenario_id)
        if row["duration_seconds"] != duration or row["total_frames"] != total_frames or row["profile"] != profile or row["fps"] != 30:
            raise AuditError(f"DRILL_ROW_TIMING_OR_PROFILE_MISMATCH:{scenario_id}")
        if row["source_pin_count_per_stage"] != 91 or row["source_pin_stages_equal"] is not True or row["historical_nested_file_checks"] != 280:
            raise AuditError(f"DRILL_ROW_SOURCE_LINEAGE_MISMATCH:{scenario_id}")
        if row["music_seed_relation"] != "A_B_840001_IDENTICAL_C_840002_DISTINCT" or row["video_audio_isolation"] != "VIDEO_A_C_IDENTICAL_AUDIO_A_C_DISTINCT":
            raise AuditError(f"DRILL_ROW_SEED_OR_MEDIA_ISOLATION_MISMATCH:{scenario_id}")
        phases = row["phase_frames"]
        if phases != {"PRE_ROLL": 90, "GAME": total_frames - 180, "END_CTA": 90}:
            raise AuditError(f"DRILL_PHASE_COUNTS_MISMATCH:{scenario_id}")
        for final in row["final_checks"]:
            if final["status"] != "PASS" or final["duration_seconds"] != duration or final["video_frames"] != total_frames or final["video"] != "H264_HIGH_720x1280_YUV420P_TV_30FPS" or final["audio"] != "AAC_LC_48KHZ_STEREO" or final["av_start_delta_seconds"] != 0.0:
                raise AuditError(f"DRILL_FINAL_MEDIA_QA_MISMATCH:{scenario_id}:{final.get('artifact')}")
        drill_rows.append({
            "scenario_id": scenario_id,
            "family": row["family"], "tier": row["tier"], "profile": profile,
            "duration_seconds": duration, "fps": 30, "total_frames": total_frames,
            "phase_frames": phases,
            "E4C_receipt": {"path": receipt_rel, "bytes": receipt_bytes, "sha256": receipt_sha},
            "source_pins": {"unique_files": 91, "pre_mid_post_equal": True, "historical_nested_checks_passed": 280},
            "media_rehash_current_run": "NOT_PERFORMED_REUSED_HISTORIC_HYDRATION_1680_PASS",
            "A_B_music_seed": 840001, "C_music_seed": 840002,
            "video_A_C_identity": "PASS", "audio_A_C_difference": "PASS",
            "ffprobe": {"video": "H264_HIGH_720x1280_YUV420P_TV_30FPS", "audio": "AAC_LC_48KHZ_STEREO", "av_start_delta_seconds": 0.0},
            "visual_audio_review": "E4C_OPERATOR_APPROVED_REUSED_NOT_REPEATED",
            "row_level_editorial_readback": editorial_fields,
            "d_composition": {"frames_expected": row["total_frames"], "frames_composed": row["total_frames"], "phase_counts": phases, "sampled_frame_hashes_present": True},
            "e6_disposition": "REUSE_CANDIDATE_READY_FOR_FROZEN_SMOKE18_MATRIX_NOT_E6_ACCEPTED",
        })

    # Policy/manifest documents describe a proposed, not effective, Challenge runtime exception.
    policy = {
        "schema": "C11E-D4_8-CHALLENGE-RUNTIME-READBACK-SUCCESSOR-POLICY-DRAFT-V1",
        "status": "DRAFT_NOT_APPROVED_NOT_EFFECTIVE",
        "purpose": "Bounded Challenge D consumer runtime readback only; one isolated Godot editor import/cache pass plus 18 headless nested probes; no Smoke18 A/V output.",
        "immutable_predecessor": {"path": "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json", "sha256": D48_SHA, "status": "UNCHANGED_BLOCKED"},
        "artifact_scan_exclusion": dict(artifact_scan_exclusion),
        "proposed_scope": {"selectors": CHALLENGE_IDS, "nested_probes_per_selector": VARIANTS, "top_level_smoke18_rows_added": 0, "editor_import_processes": 1, "challenge_runtime_invocations": 18, "godot_processes_total": 19, "max_concurrent_godot_processes": 1, "max_processes_per_attempt": 19, "source_fps": 60, "audio": False, "ffmpeg": False, "ffprobe": False, "mux": False, "media_output": False, "production_dispatch": False, "renderer_release": False, "batch_id": False},
        "runtime_requirements": {"editor_import_before_runtime": True, "require_artifacts_scan_exclusion": True, "artifact_scan_exclusion_path": ARTIFACTS_GDIGNORE_PATH, "artifact_envelopes_read_by_absolute_fileaccess": True, "require_global_script_class_cache": ".godot/global_script_class_cache.cfg", "required_global_classes": ["VideoTimeline", "FrameSnapshot", "SimulationResult", "ChallengeRuntimeContext", "UnifiedSocialFrame", "PresentationProfile", "CoordinateMapper"], "one_process_per_nested_probe": True, "stop_on_first_nonzero_exit": True, "require_runtime_summary": "C11E_E4A6_LIVE_CONSUMER_SUMMARY=", "require_frames_seen_equal_canonical_total": True, "require_mount_count": 1, "require_reserved_band_black_frames_equal_total": True, "require_consumer_failed_false": True, "require_envelope_hash_and_intent_hash_match": True},
        "prohibited": ["Godot MovieWriter", "--write-movie", "--audio-output", "D3/D3.3 music pipeline", "FFmpeg", "FFprobe", "audio generation", "mux", "media files", "production dispatch", "BatchId reservation", "Smoke18 acceptance", "release authority"],
        "approval_gate": "REQUIRES_SEPARATE_GOVERNANCE_SUCCESSOR_REVIEW_AND_EXACT_OPERATOR_APPROVAL_OF_POLICY_AND_MANIFEST_HASHES; THIS DRAFT DOES NOT OVERRIDE D4.8 V2",
        "governance": {"E1": "PREPARE_ONLY", "family_adapter": "NOT_CONNECTED_E1", "D4_8_V2": "BLOCKED_UNCHANGED", "renderer": "OFF", "dispatch": False, "media": False, "smoke18": False, "e6_accepted": 0, "release_authority": "NONE"},
    }
    manifest = {
        "schema": "C11E-E6-CHALLENGE-RUNTIME-READBACK-EXECUTION-MANIFEST-DRAFT-V1",
        "status": "DRAFT_NOT_AUTHORIZED_NOT_EXECUTED",
        "policy_ref": "TO_BE_BOUND_TO_THIS_PREPARE_RUN_POLICY_RELATIVE_PATH",
        "godot": {"path": GODOT_PATH, "version": GODOT_VERSION, "bytes": GODOT_BYTES, "sha256": GODOT_SHA},
        "project_root": PROJECT_WIN,
        "scene": "res://Main.tscn",
        "import_preflight": {"process_count": 1, "argv": ["--headless", "--editor", "--path", PROJECT_WIN, "--import"], "timeout_seconds": 300, "required_exit_code": 0, "required_stderr_bytes": 0, "global_script_class_cache": ".godot/global_script_class_cache.cfg", "required_global_classes": ["VideoTimeline", "FrameSnapshot", "SimulationResult", "ChallengeRuntimeContext", "UnifiedSocialFrame", "PresentationProfile", "CoordinateMapper"]},
        "artifact_scan_exclusion": dict(artifact_scan_exclusion),
        "process_model": {"sequential": True, "max_concurrent": 1, "total_godot_processes": 19, "editor_import_processes": 1, "runtime_invocations": 18, "stop_on_first_failure": True, "timeout_seconds_per_process": 300},
        "invocations": invocation_rows,
        "outputs": {"allowed": ["one editor-import stdout log", "one editor-import stderr log", "one stdout log per runtime invocation", "one stderr log per runtime invocation", "one JSON process receipt per invocation", "one summary receipt", "sidecars", "compact evidence ZIP", "Godot .godot import/class cache only"], "forbidden": ["PNG", "JPG", "MP4", "WAV", "PCM", "AAC", "MP3", "AVI", "muxed files", "MovieWriter", "BatchId", "any canonical source mutation", "any C11-C/D4.8 write"]},
        "runtime_expected_frame_total_across_nested_probes": frames_total,
        "music_seed_usage": "metadata_only; no D3 or audio component is invoked",
        "execution_argv_template": ["<pinned-godot.exe>", "--headless", "--path", PROJECT_WIN, "--scene", "res://Main.tscn", "--", "--config=<absolute canonical Challenge JSON>", "--c11e-editorial-envelope=<absolute bound D envelope JSON>"],
        "prohibited_argv_tokens": ["--write-movie", "--audio-output", "--movie", "--path-to-movie", "--render"],
        "policy_sha256": "TO_BE_FILLED_BY_PREPARE_RUNNER",
        "source_dependency_pins": [],
        "runtime_support": [],
        "manifest_sha256_binding": "EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD",
        "authorization": {"one_shot": True, "operator_identity": "Vicente", "policy_sha256": "TO_BE_FILLED_BY_PREPARE_RUNNER", "manifest_sha256_binding": "EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD", "governance_approval_required": "APPROVE_D4_8_SUCCESSOR_FOR_CHALLENGE_ONE_IMPORT_PLUS_18_RUNTIME_READBACK_ONLY_NO_MEDIA_TEST_ONLY", "final_consent_required": "AUTHORIZE_E6_CHALLENGE_ONE_EDITOR_IMPORT_PLUS_18_NESTED_HEADLESS_D_CONSUMER_READBACK_NO_MEDIA_TEST_ONLY", "status": "NOT_AUTHORIZED"},
        "governance": policy["governance"],
    }
    return {
        "report": report,
        "receipt": receipt,
        "challenge_plan": plan,
        "challenge_plan_receipt": plan_receipt,
        "challenge_invocations": invocation_rows,
        "challenge_dependencies": list(dependency_map.values()) + [{"path": "GeneradorMaestro.gd", "bytes": 39767, "sha256": "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82", "status": "PASS"}],
        "drill_rows": drill_rows,
        "policy": policy,
        "manifest": manifest,
        "artifact_scan_exclusion": artifact_scan_exclusion,
        "challenge_frames_total": frames_total,
        "report_path": str(REPORT_REL).replace("\\", "/"),
        "receipt_path": str(RECEIPT_REL).replace("\\", "/"),
    }

def write_exclusive(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

def write_json_exclusive(path: Path, obj: dict[str, Any]) -> str:
    data = (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    write_exclusive(path, data)
    return hashlib.sha256(data).hexdigest()

def run(root: Path) -> Path:
    source = collect(root)
    base = root / "artifacts/tests/c11e/e6_challenge_drill_next_gate_prepare"
    base.mkdir(parents=True, exist_ok=True)
    # Run IDs are collision-safe; no overwriting is possible.
    run_id = "E6CDPREP_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + hashlib.sha256(os.urandom(32)).hexdigest()[:8].upper()
    run_dir = base / run_id
    run_dir.mkdir(exist_ok=False)

    # Draft policy and manifest are included as run artefacts. Policy/manifest hashes
    # are embedded into the manifest only after policy is serialized once.
    policy_path = run_dir / "C11E_E6_CHALLENGE_RUNTIME_READBACK_POLICY_DRAFT_V1.json"
    policy_sha = write_json_exclusive(policy_path, source["policy"])
    policy_rel = policy_path.relative_to(root).as_posix()
    source["manifest"]["policy_ref"] = policy_rel
    source["manifest"]["policy_sha256"] = policy_sha
    source["manifest"]["authorization"]["policy_sha256"] = policy_sha
    support_rel = [
        "tools/c11d/d9/c11e_e6_challenge_drill_next_gate_prepare_v1.py",
        "tools/c11d/d9/c11e_e6_challenge_runtime_readback_execute_v1.py",
        "tools/c11d/d9/RUN_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1",
        "tools/c11d/d9/APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1",
    ]
    source["manifest"]["source_dependency_pins"] = list(source["challenge_dependencies"])
    source["manifest"]["runtime_support"] = []
    for rel in support_rel:
        sp = safe_project_file(root, rel)
        source["manifest"]["runtime_support"].append({"path": rel, "bytes": sp.stat().st_size, "sha256": sha256(sp)})
    manifest_path = run_dir / "C11E_E6_CHALLENGE_RUNTIME_READBACK_EXECUTION_MANIFEST_DRAFT_V1.json"
    manifest_sha = write_json_exclusive(manifest_path, source["manifest"])

    # Add hash sidecars for immutable draft docs.
    write_exclusive(Path(str(policy_path) + ".sha256"), f"{policy_sha}  {policy_path.name}\n".encode("ascii"))
    write_exclusive(Path(str(manifest_path) + ".sha256"), f"{manifest_sha}  {manifest_path.name}\n".encode("ascii"))

    challenge_plan = {
        "schema": "C11E-E6-CHALLENGE-RUNTIME-READBACK-PLAN-DRAFT-V1",
        "status": "PREPARED_NOT_AUTHORIZED_NOT_EXECUTED",
        "source_audit_report_sha256": REPORT_SHA,
        "source_readback_plan_sha256": CHALLENGE_PLAN_SHA,
        "selector_count": 6,
        "nested_probe_count": 18,
        "nested_probe_count_is_not_top_level_smoke18_count": True,
        "source_frame_total_across_18_probes": source["challenge_frames_total"],
        "godot_processes": {"planned_total": 19, "editor_import": 1, "runtime_invocations": 18, "max_concurrent": 1, "executed": 0},
        "import_preflight": source["manifest"]["import_preflight"],
        "artifact_scan_exclusion": source["artifact_scan_exclusion"],
        "godot": {"path": GODOT_PATH, "version": GODOT_VERSION, "bytes": GODOT_BYTES, "sha256": GODOT_SHA},
        "invocations": source["challenge_invocations"],
        "forbidden_side_effects": ["image/video/audio outputs", "D3", "FFmpeg", "FFprobe", "mux", "production dispatch", "BatchId", "Smoke18 acceptance"],
        "policy_sha256": policy_sha,
        "manifest_sha256": manifest_sha,
    }
    challenge_plan_sha = write_json_exclusive(run_dir / "E6_CHALLENGE_RUNTIME_READBACK_PLAN_DRAFT_V1.json", challenge_plan)
    write_exclusive(run_dir / "E6_CHALLENGE_RUNTIME_READBACK_PLAN_DRAFT_V1.json.sha256", f"{challenge_plan_sha}  E6_CHALLENGE_RUNTIME_READBACK_PLAN_DRAFT_V1.json\n".encode("ascii"))

    drill_matrix = {
        "schema": "C11E-E6-DRILL-REUSE-QUALIFICATION-MATRIX-DRAFT-V1",
        "status": "PASS_SIX_E4C_REUSE_CANDIDATES_NOT_E6_ACCEPTED",
        "source_audit_report_sha256": REPORT_SHA,
        "source_hydration_report_sha256": "11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77",
        "historical_nested_file_checks": {"total": 1680, "passed": 1680, "current_media_rehash": 0},
        "source_pins": {"unique_files": 91, "pre_mid_post_consistent": True},
        "timebase_decision": {"path": "docs/current/e/C11E_E4C_DRILL_COMPOSITION_OPERATOR_DECISION_RECORD_20261112_V2.json", "sha256": DRILL_DECISION_SHA, "status": "APPROVED_DESIGN_TIMEBASE_ONLY_NOT_RUNTIME_AUTHORITY", "runtime_authority": False},
        "timebase_proposal_sha256": DRILL_TIMEBASE_PROPOSAL_SHA,
        "timebase_disposition": "APPROVED_DESIGN_TIMEBASE_ONLY_NOT_RUNTIME_AUTHORITY",
        "rows": source["drill_rows"],
        "e6_accepted": 0,
        "matrix_frozen": False,
        "release_authority": "NONE",
    }
    drill_sha = write_json_exclusive(run_dir / "E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json", drill_matrix)
    write_exclusive(run_dir / "E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json.sha256", f"{drill_sha}  E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json\n".encode("ascii"))

    summary = {
        "schema": SCHEMA,
        "schema_version": "1.0",
        "run_id": run_id,
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": "PASS_CHALLENGE_STATIC_READBACK_PLAN_AND_DRILL_REUSE_QUALIFICATION_DRAFT_RUNTIME_NOT_AUTHORIZED",
        "input_audit": {"path": str(REPORT_REL).replace("\\", "/"), "report_sha256": REPORT_SHA, "receipt_sha256": RECEIPT_SHA, "status": "PASS"},
        "challenge": {"static_envelopes": 18, "frame_vectors": 117, "runtime_readback_probes_planned": 18, "editor_import_processes_planned": 1, "godot_processes_planned_total": 19, "total_source_frames_across_nested_probes": source["challenge_frames_total"], "runtime_executed": 0, "D9_multi_selector_orchestrator": "PLAN_AND_MANIFEST_PREPARED_NOT_EXECUTED", "policy_sha256": policy_sha, "execution_manifest_sha256": manifest_sha, "disposition": "WAIT_FOR_SEPARATE_D4_8_SUCCESSOR_GOVERNANCE_AND_EXACT_TEST_ONLY_APPROVAL"},
        "drill": {"reuse_rows": 6, "historical_nested_checks": 1680, "historical_nested_passed": 1680, "source_pin_files": 91, "source_pins_rehashed_this_run": 91, "media_files_rehashed_this_run": 0, "E4C_reruns": 0, "runtime_executed": 0, "disposition": "SIX_E4C_REUSE_CANDIDATES_READY_FOR_FROZEN_SMOKE18_MATRIX_NOT_E6_ACCEPTED"},
        "artifacts": {"challenge_plan": "E6_CHALLENGE_RUNTIME_READBACK_PLAN_DRAFT_V1.json", "challenge_plan_sha256": challenge_plan_sha, "drill_matrix": "E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json", "drill_matrix_sha256": drill_sha, "policy": policy_path.name, "policy_sha256": policy_sha, "execution_manifest": manifest_path.name, "execution_manifest_sha256": manifest_sha},
        "governance": {"godot_invoked": False, "ffmpeg_invoked": False, "ffprobe_invoked": False, "audio_generated": False, "mux_invoked": False, "media_created": False, "production_dispatch": False, "new_batch_id_consumed": False, "renderer": "OFF", "d4_8_v2": "BLOCKED_UNCHANGED", "smoke18": False, "e6_accepted": 0, "matrix_frozen": False, "release_authority": "NONE", "source_mutation": False, "git_checks": "SKIPPED", "commits": "OPERATOR_MANAGED", "source_file_pins": "ENFORCED"},
        "protected_authorities": {"c11c_manifest_sha256": C11C_SHA, "d4_8_v2_sha256": D48_SHA},
        "artifact_scan_exclusion": source["artifact_scan_exclusion"],
    }
    report_sha = write_json_exclusive(run_dir / "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json", summary)
    write_exclusive(run_dir / "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json.sha256", f"{report_sha}  C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json\n".encode("ascii"))
    receipt = {
        "schema": "C11E-E6-CHALLENGE-DRILL-NEXT-GATE-PREPARE-RECEIPT-V1",
        "run_id": run_id,
        "status": summary["status"],
        "report_path": "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json",
        "report_sha256": report_sha,
        "challenge_policy_sha256": policy_sha,
        "challenge_execution_manifest_sha256": manifest_sha,
        "drill_matrix_sha256": drill_sha,
        "godot_invoked": False,
        "godot_processes_planned": 19,
        "media_created": False,
        "e6_accepted": 0,
        "release_authority": "NONE",
    }
    receipt_sha = write_json_exclusive(run_dir / "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_RECEIPT_V1.json", receipt)
    write_exclusive(run_dir / "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_RECEIPT_V1.json.sha256", f"{receipt_sha}  C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_RECEIPT_V1.json\n".encode("ascii"))

    zip_path = run_dir / (run_id + "_EVIDENCE.zip")
    with zipfile.ZipFile(zip_path, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in sorted(run_dir.iterdir()):
            if p.is_file() and p != zip_path:
                zf.write(p, p.name)
    zip_sha = sha256(zip_path)
    zip_side = zip_path.with_suffix(zip_path.suffix + ".sha256")
    write_exclusive(zip_side, f"{zip_sha}  {zip_path.name}\n".encode("ascii"))
    print("ARTIFACT_SCAN_EXCLUSION=PASS/EMPTY_GDIGNORE; SCOPE=ARTIFACTS_SUBTREE; ENVELOPE_ACCESS=ABSOLUTE_FILEACCESS")
    print(f"CHALLENGE_STATIC=PASS/18_ENVELOPES_117_VECTORS")
    print(f"DRILL_REUSE=PASS/6_ROWS_1680_HISTORICAL_CHECKS_91_SOURCE_PINS")
    print(f"CHALLENGE_RUNTIME_PLAN=PREPARED/1_EDITOR_IMPORT_PLUS_18_NESTED_PROBES; GODOT=NOT_RUN")
    print(f"DRILL_REUSE_MATRIX=PREPARED/6_CANDIDATES; E4C_RERUNS=0; MEDIA_REHASH=0")
    print(f"CHALLENGE_POLICY_SHA256={policy_sha}")
    print(f"CHALLENGE_EXECUTION_MANIFEST_SHA256={manifest_sha}")
    print(f"EVIDENCE_REPORT={run_dir / 'C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json'}")
    print(f"EVIDENCE_RECEIPT_SHA256={receipt_sha}")
    print(f"EVIDENCE_ZIP={zip_path}")
    print(f"EVIDENCE_ZIP_SHA256={zip_sha}")
    print("PREPARE_ONLY=TRUE; GODOT=0; MEDIA=0; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE")
    return zip_path

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args()
    root = Path(args.project_root).resolve()
    if os.name == "nt" and str(root).lower() != PROJECT_WIN.lower():
        raise AuditError("ACTIVE_CHECKOUT_PATH_MISMATCH")
    if not root.is_dir():
        raise AuditError("PROJECT_ROOT_MISSING")
    try:
        run(root)
    except Exception as exc:
        print(f"CHALLENGE_DRILL_PREPARE_FAILED={type(exc).__name__}:{exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
