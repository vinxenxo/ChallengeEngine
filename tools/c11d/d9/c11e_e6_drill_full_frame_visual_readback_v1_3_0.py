#!/usr/bin/env python3
"""C11-E Smoke18 Drill: full-frame silent visual consumption readback V1.3.0, TEST_ONLY.

Consumes the six already-prepared E6 Drill plans and their previously PASSed
PLAN_ONLY, sampled QImage, and 18-WAV source readback receipts. For each of the
six existing native gameplay MP4 files, FFmpeg decodes the original video
stream to an RGB24 stdout pipe (decode only). Each of the 4,380 frames is
composed in memory by the pinned D-owned E4C QImage consumer. No image or media
file is written. Only one decoded/source/composed frame is resident at a time.

This is not A/V mux, audio playback, generation, encoding, production render,
renderer dispatch, or E6 acceptance. G4/G5/release authority remain blocked.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, BinaryIO, Mapping

PLAN_RUN_ID = "DRILLE6PLAN_20261201T194427Z_6E0D0E1D"
PLAN_REPORT_SHA256 = "07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4"
PLAN_RECEIPT_SHA256 = "6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152"
VISUAL_RUN_ID = "DRILLE6VISUALTEST_20261201T195905Z_AB887645"
VISUAL_REPORT_SHA256 = "87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699"
VISUAL_RECEIPT_SHA256 = "2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a"
AUDIO_RUN_ID = "DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463"
AUDIO_REPORT_SHA256 = "63f1b488a2563398ced1e447b711d6824e5b6c50020afeb381752693ed27d757"
AUDIO_RECEIPT_SHA256 = "9c035c98807b29b04649c530f5941a331b40bfae9385b1cbd476ab8843678b16"

ADAPTER_REL = "tools/c11d/d9/c11e_e6_smoke18_drill_editorial_consumer_v1.py"
CONSUMER_REL = "tools/c11d/d9/c11e_e4c_drill_visual_composition_consumer.py"
V3_LEDGER_REL = "docs/current/e/smoke18/20261130/SMOKE18_ROW_RECONCILIATION_AUDIT_ONLY_20261130_V3.json"
SOURCE_BINDINGS_REL = "docs/current/e/smoke18/20261130/C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_drill_full_frame_visual_readback_v1")
EXPECTED_ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
EXPECTED_ROWS = tuple(f"E6-DR-{i:02d}" for i in range(1, 7))
EXPECTED_TIMEBASE = {
    "E6-DR-01": {"total": 810, "pre": 90, "game": 630, "end": 90},
    "E6-DR-02": {"total": 690, "pre": 90, "game": 510, "end": 90},
    "E6-DR-03": {"total": 690, "pre": 90, "game": 510, "end": 90},
    "E6-DR-04": {"total": 690, "pre": 90, "game": 510, "end": 90},
    "E6-DR-05": {"total": 810, "pre": 90, "game": 630, "end": 90},
    "E6-DR-06": {"total": 690, "pre": 90, "game": 510, "end": 90},
}
EXPECTED_COPY = {
    "title": "E6 · DRILL EN PRUEBA",
    "subtitle": "CONTROL DE SERIES EN PRUEBA",
    "call_to_action": "INICIAR SERIE",
}
EXPECTED_COMPONENT_ROLES = {
    "E4C_RECEIPT": 6,
    "NATIVE_GAMEPLAY_MP4": 6,
    "FAMILY_MUSIC_WAV_A": 6,
    "FAMILY_MUSIC_WAV_B": 6,
    "FAMILY_MUSIC_WAV_C": 6,
}
WIDTH = 720
HEIGHT = 1280
CHANNELS = 3
FRAME_BYTES = WIDTH * HEIGHT * CHANNELS
FPS = 30
EXPECTED_TOTAL_FRAMES = 4380
MAX_DECODE_SECONDS_PER_ROW = 1800


class ReadbackError(RuntimeError):
    """Fail-closed error for the full-frame silent Drill readback."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ReadbackError(f"INVALID_JSON:{path}:{exc}") from exc
    if not isinstance(value, dict):
        raise ReadbackError(f"JSON_ROOT_NOT_OBJECT:{path}")
    return value


def reject_reparse(path: Path) -> None:
    try:
        st = path.lstat()
    except FileNotFoundError as exc:
        raise ReadbackError(f"FILE_MISSING:{path}") from exc
    attrs = getattr(st, "st_file_attributes", 0)
    reparse_flag = getattr(__import__("stat"), "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    if path.is_symlink() or (attrs & reparse_flag):
        raise ReadbackError(f"REPARSE_POINT_BLOCKED:{path}")


def resolve_project_file(root: Path, raw_path: str) -> Path:
    """Resolve POSIX relative or absolute checkout paths; reject escape/reparse."""
    if not isinstance(raw_path, str) or not raw_path:
        raise ReadbackError("EMPTY_SOURCE_PATH")
    root = root.resolve(strict=True)
    raw_windows = PureWindowsPath(raw_path)
    if raw_windows.is_absolute():
        root_windows = PureWindowsPath(str(root))
        raw_norm = str(raw_windows).replace("/", "\\").casefold()
        root_norm = str(root_windows).replace("/", "\\").rstrip("\\").casefold() + "\\"
        if not raw_norm.startswith(root_norm):
            raise ReadbackError(f"ABSOLUTE_SOURCE_OUTSIDE_ACTIVE_CHECKOUT:{raw_path}")
        relative_text = str(raw_windows)[len(str(root_windows).rstrip("\\")) + 1 :]
        parts = PureWindowsPath(relative_text).parts
    else:
        if "\\" in raw_path:
            raise ReadbackError(f"NONCANONICAL_RELATIVE_SOURCE_PATH:{raw_path}")
        pure = PurePosixPath(raw_path)
        if pure.is_absolute():
            raise ReadbackError(f"ABSOLUTE_POSIX_SOURCE_PATH:{raw_path}")
        if pure.as_posix() != raw_path:
            raise ReadbackError(f"NONCANONICAL_POSIX_SOURCE_PATH:{raw_path}")
        parts = pure.parts
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise ReadbackError(f"UNSAFE_SOURCE_PATH:{raw_path}")
    candidate = root.joinpath(*parts)
    cursor = root
    for part in parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            reject_reparse(cursor)
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (ValueError, FileNotFoundError) as exc:
        raise ReadbackError(f"SOURCE_MISSING_OR_OUTSIDE_CHECKOUT:{raw_path}") from exc
    if not resolved.is_file():
        raise ReadbackError(f"SOURCE_NOT_FILE:{resolved}")
    return resolved


def canonical_path_key(path: Path) -> str:
    return os.path.normcase(os.path.normpath(str(path.resolve(strict=True)))).casefold()


def verify_sidecar(path: Path, expected_sha: str) -> None:
    sidecar = Path(str(path) + ".sha256")
    reject_reparse(sidecar)
    expected = f"{expected_sha}  {path.name}"
    if sidecar.read_text(encoding="ascii").strip() != expected:
        raise ReadbackError(f"SIDECAR_IDENTITY_MISMATCH:{path.name}")


def verify_evidence_file(path: Path, expected_sha: str) -> dict[str, Any]:
    reject_reparse(path)
    actual = sha256_file(path)
    if actual != expected_sha:
        raise ReadbackError(f"UPSTREAM_EVIDENCE_SHA_MISMATCH:{path.name}:{actual}")
    verify_sidecar(path, actual)
    return {"path": path.name, "bytes": path.stat().st_size, "sha256": actual}


def evidence_dir(root: Path, base: str, run_id: str) -> Path:
    relative = Path(base) / run_id
    cursor = root.resolve(strict=True)
    for part in relative.parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            reject_reparse(cursor)
    candidate = root / relative
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise ReadbackError(f"UPSTREAM_EVIDENCE_DIRECTORY_INVALID:{relative}") from exc
    return resolved


def verify_report_receipt(root: Path, base: str, run_id: str, report_sha: str, receipt_sha: str) -> tuple[dict[str, Any], dict[str, Any], Path]:
    directory = evidence_dir(root, base, run_id)
    report_path = directory / "REPORT_V1.json"
    receipt_path = directory / "RECEIPT_V1.json"
    report_meta = verify_evidence_file(report_path, report_sha)
    receipt_meta = verify_evidence_file(receipt_path, receipt_sha)
    report = read_json(report_path)
    receipt = read_json(receipt_path)
    if report.get("run_id") != run_id or receipt.get("run_id") != run_id:
        raise ReadbackError(f"UPSTREAM_RUN_ID_MISMATCH:{run_id}")
    if receipt.get("status") != report.get("status"):
        raise ReadbackError(f"UPSTREAM_RECEIPT_STATUS_MISMATCH:{run_id}")
    report_binding = receipt.get("report", {})
    if report_binding.get("path") != "REPORT_V1.json" or report_binding.get("bytes") != report_meta["bytes"] or report_binding.get("sha256") != report_sha:
        raise ReadbackError(f"UPSTREAM_RECEIPT_REPORT_BINDING_MISMATCH:{run_id}")
    if receipt.get("counts") != report.get("counts"):
        raise ReadbackError(f"UPSTREAM_COUNTS_CROSS_LINK_MISMATCH:{run_id}")
    return report, receipt, directory


def identity_component(item: Mapping[str, Any]) -> tuple[Any, ...]:
    return (item.get("row_id"), item.get("role"), item.get("path"), item.get("bytes"), item.get("sha256"))


def verify_upstream_evidence(root: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Path], list[dict[str, Any]]]:
    plan, plan_receipt, plan_dir = verify_report_receipt(root, "artifacts/tests/c11e/e6_drill_editorial_consumer_v1", PLAN_RUN_ID, PLAN_REPORT_SHA256, PLAN_RECEIPT_SHA256)
    visual, visual_receipt, visual_dir = verify_report_receipt(root, "artifacts/tests/c11e/e6_drill_visual_fixture_readback_v1", VISUAL_RUN_ID, VISUAL_REPORT_SHA256, VISUAL_RECEIPT_SHA256)
    audio, audio_receipt, audio_dir = verify_report_receipt(root, "artifacts/tests/c11e/e6_drill_audio_source_readback_v1", AUDIO_RUN_ID, AUDIO_REPORT_SHA256, AUDIO_RECEIPT_SHA256)

    if plan.get("status") != "PASS_SIX_DERIVED_PLANS_PREPARED_TEST_ONLY_NOT_RENDERED":
        raise ReadbackError("PLAN_ONLY_UPSTREAM_STATUS_NOT_PASS")
    if plan.get("counts") != {"rows": 6, "derived_plans": 6, "source_components": 30, "source_component_checks_pre": 30, "source_component_checks_post": 30, "source_anchor_pins": 11, "total_frames": 4380}:
        raise ReadbackError("PLAN_ONLY_UPSTREAM_COUNTS_MISMATCH")
    if plan_receipt.get("e6_accepted") != "0/18" or plan_receipt.get("g4") != "BLOCKED" or plan_receipt.get("g5") != "NOT_AUTHORIZED":
        raise ReadbackError("PLAN_ONLY_GOVERNANCE_STATE_MISMATCH")
    plan_boundary = plan.get("execution_boundary", {})
    if plan_boundary.get("mode") != "PLAN_ONLY" or plan_boundary.get("visual_fixture_consumption") != "NOT_PROVEN_NO_FRAMES_COMPOSED":
        raise ReadbackError("PLAN_ONLY_BOUNDARY_MISMATCH")
    for key in ("godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_generated", "mux_invoked", "media_created", "renderer_invoked", "dispatch_invoked"):
        if plan_boundary.get(key) is not False:
            raise ReadbackError(f"PLAN_ONLY_FORBIDDEN_FLAG:{key}")

    if visual.get("status") != "PASS_6_ROW_18_FRAME_IN_MEMORY_QIMAGE_FIXTURE_CONSUMPTION_TEST_ONLY":
        raise ReadbackError("SAMPLED_VISUAL_UPSTREAM_STATUS_NOT_PASS")
    if visual.get("source_plan_run") != {"run_id": PLAN_RUN_ID, "report_sha256": PLAN_REPORT_SHA256, "receipt_sha256": PLAN_RECEIPT_SHA256}:
        raise ReadbackError("SAMPLED_VISUAL_TO_PLAN_CROSSLINK_MISMATCH")
    if visual.get("counts") != {"drill_rows": 6, "qimage_frames_composed_in_memory": 18, "source_components_rehashed_pre": 30, "source_components_rehashed_post": 30, "source_anchor_pins_pre": 11, "source_anchor_pins_post": 11, "native_mp4_sources": 6}:
        raise ReadbackError("SAMPLED_VISUAL_UPSTREAM_COUNTS_MISMATCH")
    if visual_receipt.get("source_plan_run_id") != PLAN_RUN_ID or visual_receipt.get("source_plan_report_sha256") != PLAN_REPORT_SHA256 or visual_receipt.get("source_plan_receipt_sha256") != PLAN_RECEIPT_SHA256:
        raise ReadbackError("SAMPLED_VISUAL_RECEIPT_TO_PLAN_CROSSLINK_MISMATCH")
    visual_boundary = visual.get("execution_boundary", {})
    if visual_boundary.get("ffmpeg_decode_invocations") != 6 or visual_boundary.get("ffmpeg_encode_invocations") != 0:
        raise ReadbackError("SAMPLED_VISUAL_FFMPEG_BOUNDARY_MISMATCH")
    for key in ("ffprobe_invocations", "godot_invocations"):
        if visual_boundary.get(key) != 0:
            raise ReadbackError(f"SAMPLED_VISUAL_FORBIDDEN_TOOL_COUNT:{key}")
    for key in ("audio_generation", "wav_reads", "mux", "png_written", "mp4_written", "wav_written", "media_files_created", "renderer_dispatch", "batch_id_consumed", "e6_accepted"):
        if visual_boundary.get(key) not in (False, 0):
            raise ReadbackError(f"SAMPLED_VISUAL_FORBIDDEN_FLAG:{key}")

    if audio.get("status") != "PASS_6_ROW_18_EXISTING_WAV_PCM_SOURCE_READBACK_TEST_ONLY":
        raise ReadbackError("AUDIO_SOURCE_UPSTREAM_STATUS_NOT_PASS")
    if audio.get("source_evidence") != {
        "plan_run_id": PLAN_RUN_ID,
        "plan_report_sha256": PLAN_REPORT_SHA256,
        "plan_receipt_sha256": PLAN_RECEIPT_SHA256,
        "visual_run_id": VISUAL_RUN_ID,
        "visual_report_sha256": VISUAL_REPORT_SHA256,
        "visual_receipt_sha256": VISUAL_RECEIPT_SHA256,
        "source_bindings_sha256": "915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe",
    }:
        raise ReadbackError("AUDIO_SOURCE_EVIDENCE_CROSSLINK_MISMATCH")
    if audio.get("counts") != {"drill_rows": 6, "wav_sources": 18, "source_components_rehashed_pre": 30, "source_components_rehashed_post": 30, "source_anchor_pins_pre": 11, "source_anchor_pins_post": 11, "ab_repeat_pairs": 6, "c_changed_seed_variants": 6}:
        raise ReadbackError("AUDIO_SOURCE_UPSTREAM_COUNTS_MISMATCH")
    if audio_receipt.get("e6_accepted") != "0/18" or audio_receipt.get("g4") != "BLOCKED" or audio_receipt.get("g5") != "NOT_AUTHORIZED" or audio_receipt.get("release_authority") != "NONE":
        raise ReadbackError("AUDIO_SOURCE_GOVERNANCE_STATE_MISMATCH")
    audio_boundary = audio.get("execution_boundary", {})
    for key in ("audio_generated", "audio_played", "ffmpeg_invoked", "ffprobe_invoked", "godot_invoked", "mux_invoked", "encode_invoked", "media_files_created", "renderer_dispatch_invoked", "batch_id_consumed"):
        if audio_boundary.get(key) is not False:
            raise ReadbackError(f"AUDIO_SOURCE_FORBIDDEN_FLAG:{key}")

    plan_components = plan.get("source_summary", {}).get("source_components_pre", [])
    plan_components_post = plan.get("source_summary", {}).get("source_components_post", [])
    visual_components = visual.get("source_components_pre", [])
    visual_components_post = visual.get("source_components_post", [])
    audio_components = audio.get("source_component_checks_pre", [])
    audio_components_post = audio.get("source_component_checks_post", [])
    if any(len(x) != 30 for x in (plan_components, plan_components_post, visual_components, visual_components_post, audio_components, audio_components_post)):
        raise ReadbackError("UPSTREAM_COMPONENT_CARDINALITY_NOT_30")
    identity = lambda rows: [identity_component(item) for item in rows]
    if not (identity(plan_components) == identity(plan_components_post) == identity(visual_components) == identity(visual_components_post) == identity(audio_components) == identity(audio_components_post)):
        raise ReadbackError("UPSTREAM_COMPONENT_IDENTITY_CROSSLINK_MISMATCH")
    role_counts: dict[str, int] = {}
    component_keys: set[tuple[str, str]] = set()
    component_paths: set[str] = set()
    for item in visual_components:
        row_id, role = str(item.get("row_id")), str(item.get("role"))
        if row_id not in EXPECTED_ROWS or role not in EXPECTED_COMPONENT_ROLES:
            raise ReadbackError(f"UNKNOWN_NATIVE_SOURCE_COMPONENT:{row_id}:{role}")
        key = (row_id, role)
        path_key = str(item.get("path", "")).casefold()
        if key in component_keys or not path_key or path_key in component_paths:
            raise ReadbackError(f"DUPLICATE_NATIVE_SOURCE_COMPONENT:{key}")
        component_keys.add(key)
        component_paths.add(path_key)
        role_counts[role] = role_counts.get(role, 0) + 1
    if role_counts != EXPECTED_COMPONENT_ROLES or len(component_keys) != 30:
        raise ReadbackError(f"NATIVE_SOURCE_COMPONENT_ROLE_COUNTS_INVALID:{role_counts}")

    written = plan.get("written_plans", [])
    if len(written) != 6:
        raise ReadbackError("DERIVED_PLAN_FILE_COUNT_NOT_6")
    wrappers: dict[str, Path] = {}
    for item in written:
        name = item.get("path")
        digest = item.get("sha256")
        if not isinstance(name, str) or Path(name).name != name or not isinstance(digest, str):
            raise ReadbackError("DERIVED_PLAN_PATH_OR_HASH_INVALID")
        path = plan_dir / name
        reject_reparse(path)
        if path.stat().st_size != item.get("bytes") or sha256_file(path) != digest:
            raise ReadbackError(f"DERIVED_PLAN_HASH_MISMATCH:{name}")
        verify_sidecar(path, digest)
        wrapper = read_json(path)
        row_id = wrapper.get("row_id")
        if row_id not in EXPECTED_ROWS or row_id in wrappers or wrapper.get("media_created") is not False or wrapper.get("status") != "PLAN_ONLY_TEST_ONLY_NOT_RENDERED":
            raise ReadbackError(f"DERIVED_PLAN_WRAPPER_INVALID:{name}")
        if wrapper.get("composition_plan", {}).get("text", {}).get("visible_fields") != EXPECTED_COPY:
            raise ReadbackError(f"DERIVED_PLAN_COPY_MISMATCH:{row_id}")
        overlay = wrapper.get("composition_plan", {}).get("e6_overlay_binding", {})
        if overlay.get("row_id") != row_id or overlay.get("mode") != "PLAN_ONLY_TEST_ONLY_NOT_RENDERED":
            raise ReadbackError(f"DERIVED_PLAN_E6_BINDING_MISMATCH:{row_id}")
        wrappers[row_id] = path
    if tuple(sorted(wrappers)) != EXPECTED_ROWS:
        raise ReadbackError("DERIVED_PLAN_ROW_SET_MISMATCH")

    sampled_rows = visual.get("rows", [])
    if len(sampled_rows) != 6:
        raise ReadbackError("SAMPLED_VISUAL_ROW_COUNT_NOT_6")
    for row in sampled_rows:
        if row.get("row_id") not in EXPECTED_ROWS or row.get("fixture_visual_consumption") != "PASS_PRE_ROLL_TITLE_GAME_TITLE_SUBTITLE_CTA_END_CTA_NATIVE_PASSTHROUGH":
            raise ReadbackError("SAMPLED_VISUAL_ROW_RECEIPT_INVALID")
        if [x.get("phase") for x in row.get("samples", [])] != ["PRE_ROLL", "GAME", "END_CTA"]:
            raise ReadbackError(f"SAMPLED_VISUAL_PHASES_INVALID:{row.get('row_id')}")

    audio_rows = audio.get("rows", [])
    if len(audio_rows) != 6 or {x.get("row_id") for x in audio_rows} != set(EXPECTED_ROWS):
        raise ReadbackError("AUDIO_SOURCE_ROW_SET_MISMATCH")
    return plan, visual, audio, plan_receipt, visual_receipt, audio_receipt, wrappers, visual_components


def load_adapter_and_consumer(root: Path) -> tuple[Any, Any, list[dict[str, Any]], list[dict[str, Any]]]:
    if sys.version_info[:3] != (3, 13, 14):
        raise ReadbackError(f"PYTHON_VERSION_MISMATCH:{sys.version.split()[0]}")
    try:
        from importlib.metadata import version
        pyside_version = version("PySide6")
    except Exception as exc:
        raise ReadbackError(f"PYSIDE6_NOT_INSTALLED:{exc}") from exc
    if pyside_version != "6.11.2":
        raise ReadbackError(f"PYSIDE6_VERSION_MISMATCH:{pyside_version}")
    adapter_path = resolve_project_file(root, ADAPTER_REL)
    consumer_path = resolve_project_file(root, CONSUMER_REL)
    spec = importlib.util.spec_from_file_location("c11e_e6_drill_adapter_full_frame_pinned", adapter_path)
    if spec is None or spec.loader is None:
        raise ReadbackError("PLAN_ADAPTER_IMPORT_SPEC_FAILED")
    adapter = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = adapter
    spec.loader.exec_module(adapter)
    pins_pre = adapter.verify_all_pins(root)
    if len(pins_pre) != 11 or any(x.get("status") != "PASS" for x in pins_pre):
        raise ReadbackError(f"AUTHORITY_PINS_PRE_NOT_11_PASS:{len(pins_pre)}")
    consumer_spec = importlib.util.spec_from_file_location("c11e_e4c_visual_consumer_full_frame_pinned", consumer_path)
    if consumer_spec is None or consumer_spec.loader is None:
        raise ReadbackError("E4C_CONSUMER_IMPORT_SPEC_FAILED")
    consumer = importlib.util.module_from_spec(consumer_spec)
    sys.modules[consumer_spec.name] = consumer
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    consumer_spec.loader.exec_module(consumer)
    consumer._ensure_qt_app()
    return adapter, consumer, pins_pre, []


def verify_ledger_video_metadata(root: Path, wrappers: Mapping[str, Path]) -> dict[str, dict[str, Any]]:
    ledger_path = resolve_project_file(root, V3_LEDGER_REL)
    bindings_path = resolve_project_file(root, SOURCE_BINDINGS_REL)
    ledger = read_json(ledger_path)
    bindings = read_json(bindings_path)
    if bindings_path.stat().st_size != 24209 or sha256_file(bindings_path) != "915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe":
        raise ReadbackError("DRILL_SOURCE_BINDINGS_PIN_CHANGED")
    rows = {x.get("row_id"): x for x in ledger.get("rows", []) if x.get("family") == "DRILL"}
    binding_rows = {x.get("row_id"): x for x in bindings.get("rows", [])}
    if set(rows) != set(EXPECTED_ROWS) or set(binding_rows) != set(EXPECTED_ROWS):
        raise ReadbackError("DRILL_LEDGER_OR_BINDING_ROW_SET_INVALID")
    metadata: dict[str, dict[str, Any]] = {}
    for row_id in EXPECTED_ROWS:
        tb = EXPECTED_TIMEBASE[row_id]
        row = rows[row_id]
        if row.get("timebase", {}).get("fps") != FPS or row.get("timebase", {}).get("frames") != tb["total"] or row.get("timebase", {}).get("phase_frames") != {"PRE_ROLL": tb["pre"], "GAME": tb["game"], "END_CTA": tb["end"]}:
            raise ReadbackError(f"DRILL_LEDGER_TIMEBASE_MISMATCH:{row_id}")
        stream_rows = row.get("native_source_mp4", {}).get("ffprobe", {}).get("streams", [])
        video = next((x for x in stream_rows if x.get("codec_type") == "video"), None)
        if not isinstance(video, dict):
            raise ReadbackError(f"DRILL_LEDGER_VIDEO_STREAM_MISSING:{row_id}")
        if int(video.get("width", 0)) != WIDTH or int(video.get("height", 0)) != HEIGHT:
            raise ReadbackError(f"DRILL_LEDGER_VIDEO_DIMENSIONS_MISMATCH:{row_id}")
        if video.get("avg_frame_rate") != "30/1" or str(video.get("nb_frames")) != str(tb["total"]):
            raise ReadbackError(f"DRILL_LEDGER_VIDEO_CADENCE_OR_FRAMECOUNT_MISMATCH:{row_id}")
        if row.get("native_source_mp4", {}).get("sha256") != binding_rows[row_id].get("native_gameplay_mp4", {}).get("sha256"):
            raise ReadbackError(f"DRILL_LEDGER_BINDING_MP4_HASH_MISMATCH:{row_id}")
        if row.get("native_source_mp4", {}).get("bytes") != binding_rows[row_id].get("native_gameplay_mp4", {}).get("bytes"):
            raise ReadbackError(f"DRILL_LEDGER_BINDING_MP4_SIZE_MISMATCH:{row_id}")
        wrapper = read_json(wrappers[row_id])
        if wrapper.get("total_frames") != tb["total"] or wrapper.get("fps") != FPS or wrapper.get("phase_frames") != row["timebase"]["phase_frames"]:
            raise ReadbackError(f"PLAN_LEDGER_TIMEBASE_CROSSLINK_MISMATCH:{row_id}")
        metadata[row_id] = {"width": WIDTH, "height": HEIGHT, "fps": FPS, "total_frames": tb["total"], "phase_frames": tb, "codec": video.get("codec_name"), "pixel_format": video.get("pix_fmt"), "color_range": video.get("color_range"), "color_space": video.get("color_space")}
    return metadata


def rehash_components(root: Path, components: list[dict[str, Any]]) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in components:
        path = resolve_project_file(root, str(item.get("path", "")))
        key = canonical_path_key(path)
        if key in seen:
            raise ReadbackError(f"DUPLICATE_SOURCE_COMPONENT_PATH:{path}")
        seen.add(key)
        size = path.stat().st_size
        digest = sha256_file(path)
        if size != item.get("bytes") or digest != item.get("sha256"):
            raise ReadbackError(f"SOURCE_COMPONENT_HASH_MISMATCH:{item.get('row_id')}:{item.get('role')}")
        output.append({"row_id": item.get("row_id"), "role": item.get("role"), "path": item.get("path"), "bytes": size, "sha256": digest, "status": "PASS"})
    if len(output) != 30:
        raise ReadbackError(f"SOURCE_COMPONENT_REHASH_CARDINALITY:{len(output)}")
    return output


def ffmpeg_version(ffmpeg: Path) -> str:
    completed = subprocess.run([str(ffmpeg), "-version"], cwd=None, capture_output=True, timeout=30, check=False)
    first = completed.stdout.decode("utf-8", "replace").splitlines()[0] if completed.stdout else ""
    if completed.returncode != 0 or "ffmpeg version" not in first.lower():
        raise ReadbackError(f"FFMPEG_VERSION_CHECK_FAILED:{completed.returncode}:{first}")
    return first


def build_decode_command(ffmpeg: Path, mp4: Path) -> list[str]:
    return [
        str(ffmpeg), "-hide_banner", "-nostdin", "-loglevel", "error",
        "-i", str(mp4), "-map", "0:v:0", "-an", "-sn", "-dn",
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1",
    ]


def read_exact(stream: BinaryIO, size: int) -> bytes:
    chunks: list[bytes] = []
    remaining = size
    while remaining:
        chunk = stream.read(remaining)
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def phase_for_frame(frame_index: int, timing: Mapping[str, int]) -> tuple[str, int]:
    if frame_index < timing["pre"]:
        return "PRE_ROLL", frame_index
    game_end = timing["pre"] + timing["game"]
    if frame_index < game_end:
        return "GAME", frame_index - timing["pre"]
    if frame_index < timing["total"]:
        return "END_CTA", frame_index
    raise ReadbackError(f"FRAME_INDEX_OUT_OF_RANGE:{frame_index}")


def compose_one_frame(consumer: Any, root: Path, wrapper: dict[str, Any], raw: bytes, phase: str, phase_index: int, gameplay_frames: int) -> tuple[str, str, dict[str, Any]]:
    source = consumer.QImage(raw, WIDTH, HEIGHT, WIDTH * CHANNELS, consumer.QImage.Format.Format_RGB888).copy()
    if source.isNull() or source.width() != WIDTH or source.height() != HEIGHT:
        raise ReadbackError(f"QIMAGE_SOURCE_INVALID:{wrapper['row_id']}:{phase}")
    source_sha = consumer._image_rgb_sha256(source)
    result = consumer.compose_frame(source, wrapper["composition_plan"], phase, phase_index, gameplay_frames, FPS, 1, root)
    image = result.get("image")
    if image is None or image.isNull() or (image.width(), image.height()) != (WIDTH, HEIGHT):
        raise ReadbackError(f"QIMAGE_OUTPUT_INVALID:{wrapper['row_id']}:{phase}:{phase_index}")
    if result.get("source_unchanged") is not True or consumer._image_rgb_sha256(source) != source_sha:
        raise ReadbackError(f"QIMAGE_SOURCE_MUTATED:{wrapper['row_id']}:{phase}:{phase_index}")
    output_sha = consumer._image_rgb_sha256(image)
    mapping = result.get("mapping", {})
    if mapping.get("phase") != phase:
        raise ReadbackError(f"QIMAGE_PHASE_MAPPING_MISMATCH:{wrapper['row_id']}:{phase}:{phase_index}")
    if mapping.get("d_editorial_visible") is not (phase == "GAME"):
        raise ReadbackError(f"QIMAGE_EDITORIAL_VISIBILITY_MISMATCH:{wrapper['row_id']}:{phase}:{phase_index}")
    if phase in ("PRE_ROLL", "GAME"):
        if result.get("d_editorial_title_visible") is not True or result.get("family_title_render", {}).get("visible") is not True:
            raise ReadbackError(f"D_FAMILY_TITLE_NOT_CONSUMED:{wrapper['row_id']}:{phase}:{phase_index}")
        if output_sha == source_sha:
            raise ReadbackError(f"EDITORIAL_PIXEL_DELTA_MISSING:{wrapper['row_id']}:{phase}:{phase_index}")
    if phase == "PRE_ROLL":
        if result.get("native_body_pixel_identity") is not True or result.get("native_footer_pixel_identity") is not True:
            raise ReadbackError(f"PRE_ROLL_NATIVE_REGION_MUTATION:{wrapper['row_id']}:{phase_index}")
    elif phase == "GAME":
        if result.get("native_body_pixel_identity") is not True:
            raise ReadbackError(f"GAME_NATIVE_BODY_MUTATION:{wrapper['row_id']}:{phase_index}")
        roles = result.get("editorial_role_render", {})
        if roles.get("subtitle", {}).get("visible") is not True or roles.get("call_to_action", {}).get("visible") is not True:
            raise ReadbackError(f"GAME_SUBTITLE_CTA_NOT_CONSUMED:{wrapper['row_id']}:{phase_index}")
    elif phase == "END_CTA":
        if result.get("d_editorial_title_visible") is not False or result.get("native_full_frame_identity") is not True or output_sha != source_sha:
            raise ReadbackError(f"NATIVE_END_CTA_NOT_PASSTHROUGH:{wrapper['row_id']}:{phase_index}")
    else:
        raise ReadbackError(f"UNSUPPORTED_PHASE:{phase}")
    # Compact per-row/phase digest avoids retaining or writing any images.
    proof = {
        "source_sha256": source_sha,
        "composed_sha256": output_sha,
        "phase": phase,
        "phase_frame_index": phase_index,
        "mapping_final_index": mapping.get("final_presentation_frame_index"),
        "title_visible": result.get("d_editorial_title_visible"),
        "native_body_pixel_identity": result.get("native_body_pixel_identity"),
        "native_footer_pixel_identity": result.get("native_footer_pixel_identity"),
        "native_full_frame_identity": result.get("native_full_frame_identity"),
    }
    del image
    del source
    return source_sha, output_sha, proof


def decode_compose_row(ffmpeg: Path, mp4: Path, root: Path, consumer: Any, wrapper: dict[str, Any], timing: Mapping[str, int]) -> dict[str, Any]:
    command = build_decode_command(ffmpeg, mp4)
    if any(token in command for token in ("-vf", "-filter:v", "-filter_complex", "-s", "-r", "-c:v", "libx264", "libx265", "-y", "-ss", "-to")):
        raise ReadbackError("DECODE_COMMAND_CONTAINS_FILTER_SCALE_RATE_OR_ENCODER")
    stderr_parts: list[bytes] = []
    stderr_lock = threading.Lock()
    proc = subprocess.Popen(command, cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, bufsize=0)
    if proc.stdout is None or proc.stderr is None:
        proc.kill()
        raise ReadbackError("FFMPEG_PIPE_CREATION_FAILED")

    def collect_stderr() -> None:
        while True:
            chunk = proc.stderr.read(65536)
            if not chunk:
                break
            with stderr_lock:
                if sum(map(len, stderr_parts)) < 1024 * 1024:
                    stderr_parts.append(chunk[: max(0, 1024 * 1024 - sum(map(len, stderr_parts)))])

    stderr_thread = threading.Thread(target=collect_stderr, name=f"ffmpeg-stderr-{wrapper['row_id']}", daemon=True)
    stderr_thread.start()
    timer = threading.Timer(MAX_DECODE_SECONDS_PER_ROW, proc.kill)
    timer.daemon = True
    timer.start()
    start = time.monotonic()
    phase_counts = {"PRE_ROLL": 0, "GAME": 0, "END_CTA": 0}
    phase_hashers = {name: hashlib.sha256() for name in phase_counts}
    total_hasher = hashlib.sha256()
    first_frame_sha: str | None = None
    last_frame_sha: str | None = None
    first_composed_sha: str | None = None
    last_composed_sha: str | None = None
    samples: dict[str, dict[str, Any]] = {}
    processed = 0
    try:
        for frame_index in range(timing["total"]):
            raw = read_exact(proc.stdout, FRAME_BYTES)
            if len(raw) != FRAME_BYTES:
                raise ReadbackError(f"FFMPEG_FRAME_STREAM_EARLY_OR_PARTIAL_EOF:{wrapper['row_id']}:{frame_index}:{len(raw)}")
            phase, phase_index = phase_for_frame(frame_index, timing)
            source_sha, composed_sha, proof = compose_one_frame(consumer, root, wrapper, raw, phase, phase_index, timing["game"])
            proof_bytes = (f"{frame_index}|{phase}|{source_sha}|{composed_sha}\n").encode("ascii")
            phase_hashers[phase].update(proof_bytes)
            total_hasher.update(proof_bytes)
            phase_counts[phase] += 1
            first_frame_sha = first_frame_sha or source_sha
            last_frame_sha = source_sha
            first_composed_sha = first_composed_sha or composed_sha
            last_composed_sha = composed_sha
            if phase not in samples:
                samples[phase] = {"first": proof}
            samples[phase]["last"] = proof
            processed += 1
            del raw
            if time.monotonic() - start > MAX_DECODE_SECONDS_PER_ROW:
                raise ReadbackError(f"FFMPEG_ROW_DECODE_TIMEOUT:{wrapper['row_id']}")
        extra = proc.stdout.read(1)
        if extra:
            raise ReadbackError(f"FFMPEG_FRAME_STREAM_OVERRUN:{wrapper['row_id']}")
        return_code = proc.wait(timeout=45)
        timer.cancel()
        stderr_thread.join(timeout=10)
        if return_code != 0:
            with stderr_lock:
                detail = b"".join(stderr_parts).decode("utf-8", "replace")[-4000:]
            raise ReadbackError(f"FFMPEG_DECODE_EXIT:{wrapper['row_id']}:{return_code}:{detail}")
        if processed != timing["total"] or phase_counts != {"PRE_ROLL": timing["pre"], "GAME": timing["game"], "END_CTA": timing["end"]}:
            raise ReadbackError(f"FRAME_PHASE_CARDINALITY_MISMATCH:{wrapper['row_id']}:{phase_counts}")
        return {
            "row_id": wrapper["row_id"],
            "source_mp4_path": str(mp4),
            "source_mp4_sha256": sha256_file(mp4),
            "fps": FPS,
            "dimensions": [WIDTH, HEIGHT],
            "total_frames_decoded": processed,
            "phase_frame_counts": phase_counts,
            "phase_proof_sha256": {name: phase_hashers[name].hexdigest() for name in phase_hashers},
            "row_frame_proof_sha256": total_hasher.hexdigest(),
            "first_source_frame_sha256": first_frame_sha,
            "last_source_frame_sha256": last_frame_sha,
            "first_composed_frame_sha256": first_composed_sha,
            "last_composed_frame_sha256": last_composed_sha,
            "phase_edge_samples": samples,
            "ffmpeg_decode_return_code": return_code,
            "ffmpeg_encode_invocations": 0,
            "media_files_written": 0,
            "elapsed_seconds": round(time.monotonic() - start, 3),
            "status": "PASS_ALL_ROW_FRAMES_COMPOSED_IN_MEMORY",
        }
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass
        try:
            proc.wait(timeout=10)
        except Exception:
            pass
        raise
    finally:
        timer.cancel()
        try:
            proc.stdout.close()
        except Exception:
            pass
        try:
            proc.stderr.close()
        except Exception:
            pass
        stderr_thread.join(timeout=5)


def write_exclusive(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def run(root: Path, ffmpeg_override: str | None = None) -> dict[str, Any]:
    root = root.resolve(strict=True)
    if str(root).casefold() != EXPECTED_ACTIVE_ROOT.casefold() or not root.is_dir():
        raise ReadbackError("PROJECT_ROOT_MUST_BE_THE_SINGLE_ACTIVE_CHECKOUT")
    adapter_path = resolve_project_file(root, ADAPTER_REL)
    spec = importlib.util.spec_from_file_location("c11e_e6_drill_adapter_pins_full_frame", adapter_path)
    if spec is None or spec.loader is None:
        raise ReadbackError("PLAN_ADAPTER_IMPORT_SPEC_FAILED")
    adapter = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = adapter
    spec.loader.exec_module(adapter)
    pins_pre = adapter.verify_all_pins(root)
    if len(pins_pre) != 11 or any(x.get("status") != "PASS" for x in pins_pre):
        raise ReadbackError(f"AUTHORITY_PINS_PRE_NOT_11_PASS:{len(pins_pre)}")

    plan, visual, audio, plan_receipt, visual_receipt, audio_receipt, wrappers, components = verify_upstream_evidence(root)
    component_checks_pre = rehash_components(root, components)
    mp4_map: dict[str, Path] = {}
    for item in components:
        if item.get("role") == "NATIVE_GAMEPLAY_MP4":
            row_id = str(item.get("row_id"))
            if row_id in mp4_map:
                raise ReadbackError(f"DUPLICATE_NATIVE_MP4_ROW:{row_id}")
            mp4_map[row_id] = resolve_project_file(root, str(item.get("path")))
    if set(mp4_map) != set(EXPECTED_ROWS):
        raise ReadbackError("NATIVE_MP4_ROW_SET_INVALID")
    metadata = verify_ledger_video_metadata(root, wrappers)

    _, consumer, _, _ = load_adapter_and_consumer(root)
    ffmpeg_candidate = ffmpeg_override or os.environ.get("FFMPEG_BIN") or shutil.which("ffmpeg.exe") or shutil.which("ffmpeg")
    if not ffmpeg_candidate:
        raise ReadbackError("FFMPEG_NOT_FOUND: supply --ffmpeg or set FFMPEG_BIN")
    ffmpeg = Path(ffmpeg_candidate).resolve(strict=True)
    if not ffmpeg.is_file():
        raise ReadbackError("FFMPEG_NOT_FILE")
    ffmpeg_build = ffmpeg_version(ffmpeg)

    row_results: list[dict[str, Any]] = []
    for row_id in EXPECTED_ROWS:
        wrapper = read_json(wrappers[row_id])
        plan_doc = wrapper.get("composition_plan")
        if not isinstance(plan_doc, dict):
            raise ReadbackError(f"COMPOSITION_PLAN_MISSING:{row_id}")
        consumer.validate_plan(plan_doc)
        timing = EXPECTED_TIMEBASE[row_id]
        if wrapper.get("total_frames") != timing["total"] or wrapper.get("fps") != FPS:
            raise ReadbackError(f"PLAN_ROW_TIMEBASE_MISMATCH:{row_id}")
        row_results.append(decode_compose_row(ffmpeg, mp4_map[row_id], root, consumer, wrapper, timing))

    total_frames = sum(x["total_frames_decoded"] for x in row_results)
    if total_frames != EXPECTED_TOTAL_FRAMES or len(row_results) != 6:
        raise ReadbackError(f"FULL_FRAME_TOTAL_MISMATCH:{len(row_results)}:{total_frames}")
    phase_totals = {
        phase: sum(row["phase_frame_counts"][phase] for row in row_results)
        for phase in ("PRE_ROLL", "GAME", "END_CTA")
    }
    if phase_totals != {"PRE_ROLL": 540, "GAME": 3300, "END_CTA": 540}:
        raise ReadbackError(f"AGGREGATE_PHASE_TOTALS_MISMATCH:{phase_totals}")

    component_checks_post = rehash_components(root, components)
    pre_identity = [identity_component(x) for x in component_checks_pre]
    post_identity = [identity_component(x) for x in component_checks_post]
    if pre_identity != post_identity:
        raise ReadbackError("SOURCE_COMPONENTS_CHANGED_DURING_FULL_FRAME_READBACK")
    pins_post = adapter.verify_all_pins(root)
    if pins_pre != pins_post:
        raise ReadbackError("AUTHORITY_PINS_CHANGED_DURING_FULL_FRAME_READBACK")

    run_id = "DRILLE6FULLFRAME_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    return {
        "schema": "C11E-E6-DRILL-FULL-FRAME-VISUAL-READBACK-TEST-ONLY-V1_3_0",
        "status": "PASS_6_ROW_4380_FRAME_FULL_IN_MEMORY_QIMAGE_COMPOSITION_TEST_ONLY",
        "run_id": run_id,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_evidence": {
            "plan_run_id": PLAN_RUN_ID,
            "plan_report_sha256": PLAN_REPORT_SHA256,
            "plan_receipt_sha256": PLAN_RECEIPT_SHA256,
            "sampled_visual_run_id": VISUAL_RUN_ID,
            "sampled_visual_report_sha256": VISUAL_REPORT_SHA256,
            "sampled_visual_receipt_sha256": VISUAL_RECEIPT_SHA256,
            "audio_readback_run_id": AUDIO_RUN_ID,
            "audio_readback_report_sha256": AUDIO_REPORT_SHA256,
            "audio_readback_receipt_sha256": AUDIO_RECEIPT_SHA256,
        },
        "toolchain": {"python": sys.version.split()[0], "pyside6": "6.11.2", "ffmpeg": ffmpeg_build, "ffmpeg_decode_invocations": 6, "ffmpeg_version_check_invocations": 1, "ffmpeg_process_invocations_total": 7, "ffmpeg_mode": "DECODE_ONLY_RAW_RGB24_STDOUT_PIPE"},
        "counts": {
            "drill_rows": 6,
            "native_mp4_sources": 6,
            "frames_decoded": total_frames,
            "qimages_composed_in_memory": total_frames,
            "pre_roll_frames": phase_totals["PRE_ROLL"],
            "game_frames": phase_totals["GAME"],
            "end_cta_frames": phase_totals["END_CTA"],
            "d_family_title_frames": 3840,
            "subtitle_frames": 3300,
            "call_to_action_frames": 3300,
            "source_components_rehashed_pre": len(component_checks_pre),
            "source_components_rehashed_post": len(component_checks_post),
            "source_anchor_pins_pre": len(pins_pre),
            "source_anchor_pins_post": len(pins_post),
        },
        "rows": row_results,
        "source_component_checks_pre": component_checks_pre,
        "source_component_checks_post": component_checks_post,
        "source_anchor_pins_pre": pins_pre,
        "source_anchor_pins_post": pins_post,
        "ledger_video_metadata": metadata,
        "execution_boundary": {
            "purpose": "PRE_G5_TEST_ONLY_FULL_DRILL_FRAME_VISUAL_CONSUMPTION_NO_MEDIA_OUTPUT",
            "ffmpeg_decode_invocations": 6,
            "ffmpeg_encode_invocations": 0,
            "ffprobe_invocations": 0,
            "godot_invocations": 0,
            "audio_files_read_by_this_gate": 0,
            "audio_generated": False,
            "audio_played": False,
            "mux_invoked": False,
            "encode_invoked": False,
            "png_written": False,
            "mp4_written": False,
            "wav_written": False,
            "media_files_created": False,
            "renderer_dispatch_invoked": False,
            "batch_id_consumed": False,
            "e6_accepted": False,
            "g4": "BLOCKED",
            "g5": "NOT_AUTHORIZED",
            "release_authority": "NONE",
        },
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--ffmpeg", default=None)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = run(Path(args.project_root), args.ffmpeg)
        root = Path(args.project_root).resolve(strict=True)
        evidence_root = root / OUTPUT_REL
        cursor = root
        for part in OUTPUT_REL.parts:
            cursor = cursor / part
            if cursor.exists() or cursor.is_symlink():
                reject_reparse(cursor)
        run_dir = evidence_root / report["run_id"]
        if run_dir.exists():
            raise ReadbackError(f"OUTPUT_RUN_DIRECTORY_COLLISION:{run_dir}")
        report_bytes = canonical_json_bytes(report)
        report_sha = hashlib.sha256(report_bytes).hexdigest()
        report_path = run_dir / "REPORT_V1.json"
        receipt = {
            "schema": "C11E-E6-DRILL-FULL-FRAME-VISUAL-READBACK-RECEIPT-V1_3_0",
            "status": report["status"],
            "run_id": report["run_id"],
            "report": {"path": report_path.name, "bytes": len(report_bytes), "sha256": report_sha},
            "counts": report["counts"],
            "source_evidence": report["source_evidence"],
            "execution_boundary": report["execution_boundary"],
            "e6_accepted": "0/18",
            "g4": "BLOCKED",
            "g5": "NOT_AUTHORIZED",
            "release_authority": "NONE",
        }
        receipt_bytes = canonical_json_bytes(receipt)
        receipt_sha = hashlib.sha256(receipt_bytes).hexdigest()
        write_exclusive(report_path, report_bytes)
        write_exclusive(Path(str(report_path) + ".sha256"), f"{report_sha}  {report_path.name}\n".encode("ascii"))
        receipt_path = run_dir / "RECEIPT_V1.json"
        write_exclusive(receipt_path, receipt_bytes)
        write_exclusive(Path(str(receipt_path) + ".sha256"), f"{receipt_sha}  {receipt_path.name}\n".encode("ascii"))
        print("DRILL_E6_FULL_FRAME_VISUAL_STATUS=" + report["status"])
        print("DRILL_E6_FULL_FRAME_VISUAL_RUN=" + report["run_id"])
        print("DRILL_E6_FULL_FRAME_VISUAL_ROWS=6")
        print("DRILL_E6_FULL_FRAME_VISUAL_FRAMES=4380")
        print("DRILL_E6_FULL_FRAME_VISUAL_QIMAGES=4380")
        print("DRILL_E6_FULL_FRAME_VISUAL_PREROLL=540")
        print("DRILL_E6_FULL_FRAME_VISUAL_GAME=3300")
        print("DRILL_E6_FULL_FRAME_VISUAL_END_CTA=540")
        print("DRILL_E6_FULL_FRAME_VISUAL_COMPONENTS_PRE=30")
        print("DRILL_E6_FULL_FRAME_VISUAL_COMPONENTS_POST=30")
        print("DRILL_E6_FULL_FRAME_VISUAL_PINS_PRE=11")
        print("DRILL_E6_FULL_FRAME_VISUAL_PINS_POST=11")
        print("DRILL_E6_FULL_FRAME_VISUAL_REPORT=" + str(report_path))
        print("DRILL_E6_FULL_FRAME_VISUAL_REPORT_SHA256=" + report_sha)
        print("DRILL_E6_FULL_FRAME_VISUAL_RECEIPT=" + str(receipt_path))
        print("DRILL_E6_FULL_FRAME_VISUAL_RECEIPT_SHA256=" + receipt_sha)
        print("FFMPEG=DECODE_ONLY_6_INVOCATIONS; FFPROBE=0; GODOT=0; AUDIO=0; MUX=0; ENCODE=0; MEDIA_FILES=0; DISPATCH=0; E6_ACCEPTED=0/18; G4=BLOCKED; G5=NOT_AUTHORIZED; RELEASE_AUTHORITY=NONE")
        return 0
    except Exception as exc:
        print("DRILL_E6_FULL_FRAME_VISUAL_STATUS=BLOCKED")
        print(f"DRILL_E6_FULL_FRAME_VISUAL_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
