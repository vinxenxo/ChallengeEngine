#!/usr/bin/env python3
"""C11-E Smoke18 Drill: read-only A/B/C WAV source readback V1.2.1, TEST_ONLY.

This gate consumes the already-approved PLAN_ONLY and visual-fixture evidence,
rehashes the 30 existing Drill native components, and audits 18 pre-existing
PCM WAVs. It never writes or generates audio/video, launches subprocesses,
invokes FFmpeg/FFprobe/Godot, muxes, dispatches, or calls the E4C executor.
"""
from __future__ import annotations

import argparse
import array
import hashlib
import importlib.util
import json
import math
import os
import ntpath
import sys
import uuid
import wave
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping

PLAN_RUN_ID = "DRILLE6PLAN_20261201T194427Z_6E0D0E1D"
PLAN_REPORT_SHA256 = "07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4"
PLAN_RECEIPT_SHA256 = "6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152"
VISUAL_RUN_ID = "DRILLE6VISUALTEST_20261201T195905Z_AB887645"
VISUAL_REPORT_SHA256 = "87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699"
VISUAL_RECEIPT_SHA256 = "2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a"
SOURCE_BINDINGS_REL = "docs/current/e/smoke18/20261130/C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json"
SOURCE_BINDINGS_BYTES = 24209
SOURCE_BINDINGS_SHA256 = "915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe"
ADAPTER_REL = "tools/c11d/d9/c11e_e6_smoke18_drill_editorial_consumer_v1.py"
ADAPTER_BYTES = 37355
ADAPTER_SHA256 = "fda4cec58d5aaec8ccb96f228b76a92589835ef419611d54a1f74ab66bd3e243"
EXPECTED_ROWS = tuple(f"E6-DR-{i:02d}" for i in range(1, 7))
EXPECTED_WAV_ROLES = {
    "FAMILY_MUSIC_WAV_A": "A",
    "FAMILY_MUSIC_WAV_B": "B",
    "FAMILY_MUSIC_WAV_C": "C",
}
OUTPUT_REL = Path("artifacts/tests/c11e/e6_drill_audio_source_readback_v1")
EXPECTED_ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"


class ReadbackError(RuntimeError):
    """Fail-closed error for the no-generation Drill audio source audit."""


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
    if not isinstance(raw_path, str) or not raw_path:
        raise ReadbackError("EMPTY_SOURCE_PATH")
    root_resolved = root.resolve(strict=True)
    win_raw = PureWindowsPath(raw_path)
    win_root = PureWindowsPath(str(root_resolved))
    if win_raw.is_absolute():
        raw_norm = str(win_raw).replace("/", "\\").casefold()
        root_norm = str(win_root).replace("/", "\\").rstrip("\\").casefold() + "\\"
        if not raw_norm.startswith(root_norm):
            raise ReadbackError(f"SOURCE_ABSOLUTE_PATH_OUTSIDE_CHECKOUT:{raw_path}")
        relative_text = str(win_raw)[len(str(win_root).rstrip("\\")) + 1 :]
        relative = PureWindowsPath(relative_text)
        parts = relative.parts
    else:
        if "\\" in raw_path:
            raise ReadbackError(f"NONCANONICAL_SOURCE_PATH:{raw_path}")
        relative = PurePosixPath(raw_path)
        if relative.is_absolute():
            raise ReadbackError(f"ABSOLUTE_POSIX_SOURCE_PATH:{raw_path}")
        parts = relative.parts
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise ReadbackError(f"UNSAFE_SOURCE_PATH:{raw_path}")
    candidate = root_resolved.joinpath(*parts)
    try:
        candidate.resolve(strict=True).relative_to(root_resolved)
    except (ValueError, FileNotFoundError) as exc:
        raise ReadbackError(f"SOURCE_PATH_MISSING_OR_ESCAPES_CHECKOUT:{raw_path}") from exc
    resolved = candidate.resolve(strict=True)
    cursor = root_resolved
    for part in parts:
        cursor = cursor / part
        reject_reparse(cursor)
    if not resolved.is_file():
        raise ReadbackError(f"SOURCE_NOT_FILE:{resolved}")
    return resolved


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
        raise ReadbackError(f"EVIDENCE_SHA256_MISMATCH:{path.name}:{actual}")
    verify_sidecar(path, actual)
    return {"path": path.name, "bytes": path.stat().st_size, "sha256": actual}


def safe_evidence_dir(root: Path, relative: Path, expected_name: str) -> Path:
    if relative.name != expected_name:
        raise ReadbackError(f"EVIDENCE_RUN_DIRECTORY_NAME_MISMATCH:{relative}")
    candidate = root / relative
    cursor = root.resolve(strict=True)
    for part in relative.parts:
        cursor = cursor / part
        if cursor.exists():
            reject_reparse(cursor)
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise ReadbackError(f"EVIDENCE_DIRECTORY_MISSING_OR_ESCAPES_ROOT:{candidate}") from exc
    return resolved


def verify_plan_and_visual_evidence(root: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], list[dict[str, Any]]]:
    plan_dir = safe_evidence_dir(
        root,
        Path("artifacts/tests/c11e/e6_drill_editorial_consumer_v1") / PLAN_RUN_ID,
        PLAN_RUN_ID,
    )
    visual_dir = safe_evidence_dir(
        root,
        Path("artifacts/tests/c11e/e6_drill_visual_fixture_readback_v1") / VISUAL_RUN_ID,
        VISUAL_RUN_ID,
    )
    plan_report_path = plan_dir / "REPORT_V1.json"
    plan_receipt_path = plan_dir / "RECEIPT_V1.json"
    visual_report_path = visual_dir / "REPORT_V1.json"
    visual_receipt_path = visual_dir / "RECEIPT_V1.json"
    plan_report_file = verify_evidence_file(plan_report_path, PLAN_REPORT_SHA256)
    plan_receipt_file = verify_evidence_file(plan_receipt_path, PLAN_RECEIPT_SHA256)
    visual_report_file = verify_evidence_file(visual_report_path, VISUAL_REPORT_SHA256)
    visual_receipt_file = verify_evidence_file(visual_receipt_path, VISUAL_RECEIPT_SHA256)
    plan_report = read_json(plan_report_path)
    plan_receipt = read_json(plan_receipt_path)
    visual_report = read_json(visual_report_path)
    visual_receipt = read_json(visual_receipt_path)

    if plan_report_file["bytes"] != plan_receipt.get("report", {}).get("bytes") or plan_receipt.get("report", {}).get("path") != "REPORT_V1.json":
        raise ReadbackError("PLAN_ONLY_RECEIPT_REPORT_METADATA_MISMATCH")
    if plan_report.get("status") != "PASS_SIX_DERIVED_PLANS_PREPARED_TEST_ONLY_NOT_RENDERED" or plan_receipt.get("status") != plan_report.get("status"):
        raise ReadbackError("PLAN_ONLY_REPORT_STATUS_NOT_PASS")
    if plan_report.get("run_id") != PLAN_RUN_ID or plan_receipt.get("run_id") != PLAN_RUN_ID:
        raise ReadbackError("PLAN_ONLY_RUN_ID_MISMATCH")
    if plan_receipt.get("report", {}).get("sha256") != PLAN_REPORT_SHA256:
        raise ReadbackError("PLAN_ONLY_RECEIPT_REPORT_CROSS_LINK_MISMATCH")
    expected_plan_counts = {
        "rows": 6,
        "derived_plans": 6,
        "source_components": 30,
        "source_component_checks_pre": 30,
        "source_component_checks_post": 30,
        "source_anchor_pins": 11,
        "total_frames": 4380,
    }
    if plan_report.get("counts") != expected_plan_counts or plan_receipt.get("counts") != expected_plan_counts:
        raise ReadbackError("PLAN_ONLY_COUNTS_MISMATCH")
    plan_boundary = plan_report.get("execution_boundary", {})
    if plan_boundary.get("mode") != "PLAN_ONLY" or plan_boundary.get("visual_fixture_consumption") != "NOT_PROVEN_NO_FRAMES_COMPOSED":
        raise ReadbackError("PLAN_ONLY_BOUNDARY_MISMATCH")
    for key in ("godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_generated", "mux_invoked", "media_created", "renderer_invoked", "dispatch_invoked"):
        if plan_boundary.get(key) is not False:
            raise ReadbackError(f"PLAN_ONLY_FORBIDDEN_BOUNDARY_FLAG:{key}")
    if plan_receipt.get("execution_boundary") != plan_boundary:
        raise ReadbackError("PLAN_ONLY_RECEIPT_BOUNDARY_CROSS_LINK_MISMATCH")
    if plan_receipt.get("e6_accepted") != "0/18" or plan_receipt.get("g4") != "BLOCKED" or plan_receipt.get("g5") != "NOT_AUTHORIZED":
        raise ReadbackError("PLAN_ONLY_GOVERNANCE_STATE_MISMATCH")

    if visual_report_file["bytes"] != visual_receipt.get("report", {}).get("bytes") or visual_receipt.get("report", {}).get("path") != "REPORT_V1.json":
        raise ReadbackError("VISUAL_RECEIPT_REPORT_METADATA_MISMATCH")
    if visual_report.get("status") != "PASS_6_ROW_18_FRAME_IN_MEMORY_QIMAGE_FIXTURE_CONSUMPTION_TEST_ONLY" or visual_receipt.get("status") != visual_report.get("status"):
        raise ReadbackError("VISUAL_READBACK_STATUS_NOT_PASS")
    if visual_report.get("run_id") != VISUAL_RUN_ID or visual_receipt.get("run_id") != VISUAL_RUN_ID:
        raise ReadbackError("VISUAL_READBACK_RUN_ID_MISMATCH")
    source_plan = visual_report.get("source_plan_run", {})
    if source_plan != {
        "run_id": PLAN_RUN_ID,
        "report_sha256": PLAN_REPORT_SHA256,
        "receipt_sha256": PLAN_RECEIPT_SHA256,
    }:
        raise ReadbackError("VISUAL_TO_PLAN_EVIDENCE_CROSS_LINK_MISMATCH")
    if visual_receipt.get("report", {}).get("sha256") != VISUAL_REPORT_SHA256:
        raise ReadbackError("VISUAL_RECEIPT_REPORT_CROSS_LINK_MISMATCH")
    if visual_receipt.get("source_plan_run_id") != PLAN_RUN_ID or visual_receipt.get("source_plan_report_sha256") != PLAN_REPORT_SHA256 or visual_receipt.get("source_plan_receipt_sha256") != PLAN_RECEIPT_SHA256:
        raise ReadbackError("VISUAL_RECEIPT_PLAN_CROSS_LINK_MISMATCH")
    expected_visual_counts = {
        "drill_rows": 6,
        "qimage_frames_composed_in_memory": 18,
        "source_components_rehashed_pre": 30,
        "source_components_rehashed_post": 30,
        "source_anchor_pins_pre": 11,
        "source_anchor_pins_post": 11,
        "native_mp4_sources": 6,
    }
    if visual_report.get("counts") != expected_visual_counts or visual_receipt.get("counts") != expected_visual_counts:
        raise ReadbackError("VISUAL_READBACK_COUNTS_MISMATCH")
    visual_boundary = visual_report.get("execution_boundary", {})
    if visual_boundary.get("ffmpeg_decode_invocations") != 6 or visual_boundary.get("ffmpeg_encode_invocations") != 0:
        raise ReadbackError("VISUAL_READBACK_FFMPEG_BOUNDARY_MISMATCH")
    for key in ("ffprobe_invocations", "godot_invocations"):
        if visual_boundary.get(key) != 0:
            raise ReadbackError(f"VISUAL_READBACK_FORBIDDEN_TOOL_COUNT:{key}")
    for key in ("audio_generation", "wav_reads", "mux", "png_written", "mp4_written", "wav_written", "media_files_created", "renderer_dispatch", "batch_id_consumed", "e6_accepted"):
        if visual_boundary.get(key) is not False and visual_boundary.get(key) != 0:
            raise ReadbackError(f"VISUAL_READBACK_FORBIDDEN_FLAG:{key}")
    if visual_receipt.get("execution_boundary") != visual_boundary:
        raise ReadbackError("VISUAL_RECEIPT_BOUNDARY_CROSS_LINK_MISMATCH")
    if visual_boundary.get("g4") != "BLOCKED" or visual_boundary.get("g5") != "NOT_AUTHORIZED" or visual_boundary.get("release_authority") != "NONE":
        raise ReadbackError("VISUAL_READBACK_GOVERNANCE_MISMATCH")
    if visual_receipt.get("e6_accepted") != "0/18" or visual_receipt.get("g4") != "BLOCKED" or visual_receipt.get("g5") != "NOT_AUTHORIZED" or visual_receipt.get("release_authority") != "NONE":
        raise ReadbackError("VISUAL_RECEIPT_GOVERNANCE_MISMATCH")

    source_components = visual_report.get("source_components_pre", [])
    source_components_post = visual_report.get("source_components_post", [])
    if len(source_components) != 30 or len(source_components_post) != 30:
        raise ReadbackError("VISUAL_SOURCE_COMPONENT_LIST_NOT_30")
    identity = lambda item: (item.get("row_id"), item.get("role"), item.get("path"), item.get("bytes"), item.get("sha256"))
    if [identity(x) for x in source_components] != [identity(x) for x in source_components_post]:
        raise ReadbackError("VISUAL_COMPONENT_PRE_POST_IDENTITY_DIFFERS")
    plan_components = plan_report.get("source_summary", {}).get("source_components_pre", [])
    plan_components_post = plan_report.get("source_summary", {}).get("source_components_post", [])
    if [identity(x) for x in plan_components] != [identity(x) for x in source_components] or [identity(x) for x in plan_components_post] != [identity(x) for x in source_components_post]:
        raise ReadbackError("PLAN_VISUAL_SOURCE_COMPONENT_CROSS_LINK_MISMATCH")
    expected_role_counts = {
        "E4C_RECEIPT": 6,
        "NATIVE_GAMEPLAY_MP4": 6,
        "FAMILY_MUSIC_WAV_A": 6,
        "FAMILY_MUSIC_WAV_B": 6,
        "FAMILY_MUSIC_WAV_C": 6,
    }
    role_counts: dict[str, int] = {}
    component_keys: set[tuple[str, str]] = set()
    component_paths: set[str] = set()
    for item in source_components:
        row_id, role = item.get("row_id"), item.get("role")
        if row_id not in EXPECTED_ROWS or role not in expected_role_counts:
            raise ReadbackError(f"UNKNOWN_SOURCE_COMPONENT:{row_id}:{role}")
        key = (str(row_id), str(role))
        path_key = str(item.get("path", "")).casefold()
        if key in component_keys or not path_key or path_key in component_paths:
            raise ReadbackError(f"DUPLICATE_SOURCE_COMPONENT:{key}:{path_key}")
        component_keys.add(key)
        component_paths.add(path_key)
        role_counts[str(role)] = role_counts.get(str(role), 0) + 1
    if role_counts != expected_role_counts or len(component_keys) != 30:
        raise ReadbackError(f"SOURCE_COMPONENT_ROLE_COUNTS_INVALID:{role_counts}")

    plan_paths = plan_report.get("written_plans", [])
    if len(plan_paths) != 6:
        raise ReadbackError("PLAN_WRITTEN_PLAN_COUNT_INVALID")
    plan_rows = set()
    for item in plan_paths:
        raw_path = item.get("path")
        if not isinstance(raw_path, str) or Path(raw_path).name != raw_path:
            raise ReadbackError("PLAN_PATH_NOT_BASENAME")
        path = plan_dir / raw_path
        reject_reparse(path)
        if path.stat().st_size != item.get("bytes") or sha256_file(path) != item.get("sha256"):
            raise ReadbackError(f"PLAN_WRAPPER_HASH_MISMATCH:{raw_path}")
        verify_sidecar(path, str(item.get("sha256")))
        wrapper = read_json(path)
        row_id = wrapper.get("row_id")
        if row_id not in EXPECTED_ROWS or row_id in plan_rows or wrapper.get("media_created") is not False or wrapper.get("status") != "PLAN_ONLY_TEST_ONLY_NOT_RENDERED":
            raise ReadbackError(f"PLAN_WRAPPER_BOUNDARY_OR_ROW_INVALID:{raw_path}")
        plan_rows.add(row_id)
    if tuple(sorted(plan_rows)) != EXPECTED_ROWS:
        raise ReadbackError("PLAN_WRAPPER_ROW_SET_INVALID")

    visual_rows = visual_report.get("rows", [])
    if len(visual_rows) != 6:
        raise ReadbackError("VISUAL_ROW_COUNT_INVALID")
    row_ids = set()
    for row in visual_rows:
        row_id = row.get("row_id")
        if row_id not in EXPECTED_ROWS or row_id in row_ids:
            raise ReadbackError(f"VISUAL_ROW_ID_INVALID:{row_id}")
        if row.get("fixture_visual_consumption") != "PASS_PRE_ROLL_TITLE_GAME_TITLE_SUBTITLE_CTA_END_CTA_NATIVE_PASSTHROUGH":
            raise ReadbackError(f"VISUAL_FIXTURE_CONSUMPTION_FLAG_INVALID:{row_id}")
        samples = row.get("samples", [])
        if [sample.get("phase") for sample in samples] != ["PRE_ROLL", "GAME", "END_CTA"]:
            raise ReadbackError(f"VISUAL_SAMPLE_PHASES_INVALID:{row_id}")
        if any(sample.get("image_dimensions") != [720, 1280] for sample in samples):
            raise ReadbackError(f"VISUAL_SAMPLE_DIMENSIONS_INVALID:{row_id}")
        row_ids.add(row_id)
    if tuple(sorted(row_ids)) != EXPECTED_ROWS:
        raise ReadbackError("VISUAL_ROW_SET_INVALID")

    evidence = {
        "plan_report": plan_report_file,
        "plan_receipt": plan_receipt_file,
        "visual_report": visual_report_file,
        "visual_receipt": visual_receipt_file,
    }
    return plan_report, visual_report, plan_receipt, visual_receipt, source_components


def inspect_pcm_wav(path: Path, duration_seconds: int, expected_bytes: int, expected_sha256: str) -> dict[str, Any]:
    reject_reparse(path)
    actual_bytes = path.stat().st_size
    if actual_bytes != expected_bytes:
        raise ReadbackError(f"WAV_SIZE_MISMATCH:{path}:{actual_bytes}:{expected_bytes}")
    actual_sha = sha256_file(path)
    if actual_sha != expected_sha256:
        raise ReadbackError(f"WAV_SHA256_MISMATCH:{path}:{actual_sha}")
    try:
        with wave.open(str(path), "rb") as audio:
            params = audio.getparams()
            expected_frames = duration_seconds * 44100
            if params.nchannels != 2 or params.sampwidth != 2 or params.framerate != 44100 or params.nframes != expected_frames or params.comptype != "NONE":
                raise ReadbackError(f"WAV_PCM_CONTRACT_MISMATCH:{path}:{params}")
            total_samples = 0
            sum_squares = 0
            peak_int = 0
            remaining = params.nframes
            while remaining:
                frame_count = min(65536, remaining)
                payload = audio.readframes(frame_count)
                if not payload:
                    raise ReadbackError(f"WAV_EARLY_EOF:{path}")
                if len(payload) % 2:
                    raise ReadbackError(f"WAV_ODD_PCM_BYTE_COUNT:{path}")
                samples = array.array("h")
                samples.frombytes(payload)
                if sys.byteorder != "little":
                    samples.byteswap()
                if not samples:
                    raise ReadbackError(f"WAV_EMPTY_PCM:{path}")
                chunk_peak = max(abs(value) for value in samples)
                if chunk_peak > peak_int:
                    peak_int = chunk_peak
                sum_squares += sum(value * value for value in samples)
                total_samples += len(samples)
                remaining -= frame_count
            if audio.readframes(1):
                raise ReadbackError(f"WAV_TRAILING_FRAME_DATA:{path}")
    except (wave.Error, EOFError) as exc:
        raise ReadbackError(f"WAV_DECODE_HEADER_ERROR:{path}:{exc}") from exc
    if total_samples != expected_frames * 2:
        raise ReadbackError(f"WAV_SAMPLE_COUNT_MISMATCH:{path}:{total_samples}")
    peak = peak_int / 32768.0
    rms = math.sqrt(sum_squares / max(1, total_samples)) / 32768.0
    if peak <= 0.01 or rms <= 0.002 or peak >= 0.999:
        raise ReadbackError(f"WAV_LEVEL_OUTSIDE_E4C_FAMILY_MUSIC_BOUNDS:{path}:peak={peak:.9f}:rms={rms:.9f}")
    return {
        "bytes": actual_bytes,
        "sha256": actual_sha,
        "channels": 2,
        "sample_width_bytes": 2,
        "sample_rate_hz": 44100,
        "frames_per_channel": expected_frames,
        "duration_seconds": duration_seconds,
        "peak": round(peak, 9),
        "rms": round(rms, 9),
        "pcm_format": "PCM_S16LE_STEREO_44100HZ",
    }


def validate_abc_invariants(row_id: str, variants: Mapping[str, Mapping[str, Any]]) -> None:
    if set(variants) != {"A", "B", "C"}:
        raise ReadbackError(f"WAV_VARIANTS_NOT_ABC:{row_id}")
    a, b, c = variants["A"], variants["B"], variants["C"]
    if a.get("seed") != b.get("seed") or a.get("sha256") != b.get("sha256"):
        raise ReadbackError(f"WAV_A_B_REPEAT_IDENTITY_MISMATCH:{row_id}")
    if c.get("seed") == a.get("seed") or c.get("sha256") == a.get("sha256"):
        raise ReadbackError(f"WAV_C_CHANGED_SEED_OR_CONTENT_NOT_DISTINCT:{row_id}")
    paths = [str(x.get("path", "")).casefold() for x in (a, b, c)]
    if any(not value for value in paths) or len(set(paths)) != 3:
        raise ReadbackError(f"WAV_VARIANT_PATHS_NOT_DISTINCT:{row_id}")


def load_adapter_and_pins(root: Path) -> tuple[Any, list[dict[str, Any]]]:
    adapter_path = resolve_project_file(root, ADAPTER_REL)
    if adapter_path.stat().st_size != ADAPTER_BYTES or sha256_file(adapter_path) != ADAPTER_SHA256:
        raise ReadbackError("DRILL_PLAN_ADAPTER_PIN_MISMATCH")
    spec = importlib.util.spec_from_file_location("c11e_drill_adapter_audio_readback_pinned", adapter_path)
    if spec is None or spec.loader is None:
        raise ReadbackError("ADAPTER_IMPORT_SPEC_FAILED")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    pins = module.verify_all_pins(root)
    if len(pins) != 11 or any(pin.get("status") != "PASS" for pin in pins):
        raise ReadbackError(f"AUTHORITY_SOURCE_PINS_NOT_11_PASS:{len(pins)}")
    return module, pins


def canonical_project_path_key(path: Path) -> str:
    """Return a Windows checkout path identity independent of relative/absolute spelling."""
    return ntpath.normcase(ntpath.normpath(str(path))).casefold()


def resolve_wav_plan_component_binding(
    root: Path,
    row_id: str,
    variant: str,
    bound: Mapping[str, Any],
    component: Mapping[str, Any],
) -> Path:
    """Match repo-relative source bindings to absolute report paths by resolved identity.

    PLAN_ONLY/source bindings use POSIX repository-relative paths. The adapter's
    source component inventory is emitted with ``str(Path)`` and therefore stores
    the absolute active-checkout path on Windows. The two strings need not be
    equal; both must resolve safely to the same file within the one active checkout.
    Bytes and SHA-256 remain exact comparisons.
    """
    if not isinstance(bound, Mapping) or not isinstance(component, Mapping):
        raise ReadbackError(f"WAV_BINDING_OR_COMPONENT_MALFORMED:{row_id}:{variant}")
    bound_raw = bound.get("path")
    component_raw = component.get("path")
    if not isinstance(bound_raw, str) or not bound_raw or not isinstance(component_raw, str) or not component_raw:
        raise ReadbackError(f"WAV_PLAN_BINDING_COMPONENT_MISMATCH:{row_id}:{variant}:path")
    bound_path = resolve_project_file(root, bound_raw)
    component_path = resolve_project_file(root, component_raw)
    if canonical_project_path_key(bound_path) != canonical_project_path_key(component_path):
        raise ReadbackError(f"WAV_PLAN_BINDING_COMPONENT_MISMATCH:{row_id}:{variant}:path")
    for field in ("bytes", "sha256"):
        if bound.get(field) != component.get(field):
            raise ReadbackError(f"WAV_PLAN_BINDING_COMPONENT_MISMATCH:{row_id}:{variant}:{field}")
    return bound_path


def verify_wav_sources(root: Path, visual_components: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    bindings_path = resolve_project_file(root, SOURCE_BINDINGS_REL)
    if bindings_path.stat().st_size != SOURCE_BINDINGS_BYTES or sha256_file(bindings_path) != SOURCE_BINDINGS_SHA256:
        raise ReadbackError("DRILL_SOURCE_BINDINGS_PIN_MISMATCH")
    bindings = read_json(bindings_path)
    if bindings.get("schema") != "C11E-E6-SMOKE18-DRILL-SOURCE-BINDINGS-V1":
        raise ReadbackError("DRILL_SOURCE_BINDINGS_SCHEMA_MISMATCH")
    if bindings.get("aggregate", {}).get("row_count") != 6 or bindings.get("aggregate", {}).get("total_source_components") != 30:
        raise ReadbackError("DRILL_SOURCE_BINDINGS_AGGREGATE_MISMATCH")
    binding_rows = {row.get("row_id"): row for row in bindings.get("rows", [])}
    if tuple(sorted(binding_rows)) != EXPECTED_ROWS:
        raise ReadbackError("DRILL_SOURCE_BINDINGS_ROW_SET_MISMATCH")

    component_map: dict[tuple[str, str], dict[str, Any]] = {}
    for item in visual_components:
        key = (str(item.get("row_id")), str(item.get("role")))
        component_map[key] = item

    row_output: list[dict[str, Any]] = []
    wav_checks: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for row_id in EXPECTED_ROWS:
        binding_row = binding_rows[row_id]
        duration = int(binding_row.get("timebase", {}).get("duration_seconds", 0))
        if duration not in (23, 27) or binding_row.get("timebase", {}).get("fps") != 30:
            raise ReadbackError(f"DRILL_TIMEBASE_BINDING_MISMATCH:{row_id}")
        music = binding_row.get("family_music_wav", {})
        normalized_variants: dict[str, dict[str, Any]] = {}
        row_metrics: dict[str, Any] = {}
        for role, variant in EXPECTED_WAV_ROLES.items():
            bound = music.get(variant)
            component = component_map.get((row_id, role))
            if not isinstance(bound, dict) or component is None:
                raise ReadbackError(f"WAV_BINDING_OR_COMPONENT_MISSING:{row_id}:{variant}")
            wav_path = resolve_wav_plan_component_binding(root, row_id, variant, bound, component)
            key = canonical_project_path_key(wav_path)
            if key in seen_paths:
                raise ReadbackError(f"DUPLICATE_WAV_SOURCE_PATH:{bound['path']}")
            seen_paths.add(key)
            metrics = inspect_pcm_wav(wav_path, duration, int(bound["bytes"]), str(bound["sha256"]))
            normalized_variants[variant] = {**bound, "path": str(bound["path"])}
            row_metrics[variant] = metrics
            wav_checks.append({"row_id": row_id, "variant": variant, "path": str(bound["path"]), **metrics})
        validate_abc_invariants(row_id, normalized_variants)
        row_output.append({
            "row_id": row_id,
            "duration_seconds": duration,
            "A_B_same_seed_and_sha256": True,
            "C_changed_seed_and_sha256": True,
            "variants": row_metrics,
        })
    if len(wav_checks) != 18 or len(seen_paths) != 18:
        raise ReadbackError("EXPECTED_18_DISTINCT_WAV_SOURCES")
    return row_output, wav_checks


def rehash_components(root: Path, components: list[dict[str, Any]]) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in components:
        path = resolve_project_file(root, str(item.get("path", "")))
        key = str(path).casefold()
        if key in seen:
            raise ReadbackError(f"DUPLICATE_COMPONENT_PATH:{path}")
        seen.add(key)
        actual_bytes = path.stat().st_size
        actual_sha = sha256_file(path)
        if actual_bytes != item.get("bytes") or actual_sha != item.get("sha256"):
            raise ReadbackError(f"SOURCE_COMPONENT_HASH_MISMATCH:{item.get('row_id')}:{item.get('role')}")
        checks.append({
            "row_id": item.get("row_id"),
            "role": item.get("role"),
            "path": item.get("path"),
            "bytes": actual_bytes,
            "sha256": actual_sha,
            "status": "PASS",
        })
    if len(checks) != 30:
        raise ReadbackError("SOURCE_COMPONENT_REHASH_CARDINALITY_NOT_30")
    return checks


def write_exclusive(path: Path, payload: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def run(root: Path) -> dict[str, Any]:
    root = root.resolve(strict=True)
    if sys.version_info[:3] != (3, 13, 14):
        raise ReadbackError(f"PYTHON_VERSION_MISMATCH:{sys.version.split()[0]}")
    if not root.is_dir() or str(root).casefold() != EXPECTED_ACTIVE_ROOT.casefold():
        raise ReadbackError("PROJECT_ROOT_MUST_BE_THE_SINGLE_ACTIVE_CHECKOUT")

    _, pins_before = load_adapter_and_pins(root)
    plan_report, visual_report, plan_receipt, visual_receipt, components = verify_plan_and_visual_evidence(root)
    component_checks_pre = rehash_components(root, components)
    rows, wav_checks = verify_wav_sources(root, components)
    component_checks_post = rehash_components(root, components)
    if [(x["row_id"], x["role"], x["path"], x["bytes"], x["sha256"]) for x in component_checks_pre] != [
        (x["row_id"], x["role"], x["path"], x["bytes"], x["sha256"]) for x in component_checks_post
    ]:
        raise ReadbackError("SOURCE_COMPONENT_IDENTITY_CHANGED_DURING_AUDIO_READBACK")
    _, pins_after = load_adapter_and_pins(root)
    if pins_before != pins_after:
        raise ReadbackError("AUTHORITY_PINS_CHANGED_DURING_AUDIO_READBACK")

    return {
        "schema": "C11E-E6-DRILL-AUDIO-SOURCE-READBACK-TEST-ONLY-V1_2_1",
        "status": "PASS_6_ROW_18_EXISTING_WAV_PCM_SOURCE_READBACK_TEST_ONLY",
        "run_id": "DRILLE6AUDIOREADBACK_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper(),
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "toolchain": {"python": sys.version.split()[0], "audio_parser": "PYTHON_STDLIB_WAVE", "readback_version": "1.2.1", "path_binding": "CANONICAL_RESOLVED_IDENTITY_RELATIVE_BINDING_VS_ABSOLUTE_REPORT_PATH"},
        "source_evidence": {
            "plan_run_id": PLAN_RUN_ID,
            "plan_report_sha256": PLAN_REPORT_SHA256,
            "plan_receipt_sha256": PLAN_RECEIPT_SHA256,
            "visual_run_id": VISUAL_RUN_ID,
            "visual_report_sha256": VISUAL_REPORT_SHA256,
            "visual_receipt_sha256": VISUAL_RECEIPT_SHA256,
            "source_bindings_sha256": SOURCE_BINDINGS_SHA256,
        },
        "counts": {
            "drill_rows": 6,
            "wav_sources": len(wav_checks),
            "source_components_rehashed_pre": len(component_checks_pre),
            "source_components_rehashed_post": len(component_checks_post),
            "source_anchor_pins_pre": len(pins_before),
            "source_anchor_pins_post": len(pins_after),
            "ab_repeat_pairs": 6,
            "c_changed_seed_variants": 6,
        },
        "rows": rows,
        "wav_source_checks": wav_checks,
        "source_component_checks_pre": component_checks_pre,
        "source_component_checks_post": component_checks_post,
        "source_anchor_pins_pre": pins_before,
        "source_anchor_pins_post": pins_after,
        "execution_boundary": {
            "purpose": "PRE_G5_TEST_ONLY_READ_ONLY_EXISTING_DRILL_AUDIO_SOURCE_AUDIT",
            "wav_files_read": 18,
            "audio_generated": False,
            "audio_played": False,
            "ffmpeg_invoked": False,
            "ffprobe_invoked": False,
            "godot_invoked": False,
            "mux_invoked": False,
            "encode_invoked": False,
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
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = run(Path(args.project_root))
        root = Path(args.project_root).resolve(strict=True)
        evidence_root = root / OUTPUT_REL
        cursor = root
        for part in OUTPUT_REL.parts:
            cursor = cursor / part
            if cursor.exists():
                reject_reparse(cursor)
        run_dir = evidence_root / report["run_id"]
        if run_dir.exists():
            raise ReadbackError(f"OUTPUT_RUN_DIRECTORY_COLLISION:{run_dir}")
        report_path = run_dir / "REPORT_V1.json"
        report_bytes = canonical_json_bytes(report)
        report_sha = hashlib.sha256(report_bytes).hexdigest()
        receipt = {
            "schema": "C11E-E6-DRILL-AUDIO-SOURCE-READBACK-RECEIPT-V1_2_1",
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
        receipt_path = run_dir / "RECEIPT_V1.json"
        receipt_bytes = canonical_json_bytes(receipt)
        receipt_sha = hashlib.sha256(receipt_bytes).hexdigest()
        write_exclusive(report_path, report_bytes)
        write_exclusive(Path(str(report_path) + ".sha256"), f"{report_sha}  {report_path.name}\n".encode("ascii"))
        write_exclusive(receipt_path, receipt_bytes)
        write_exclusive(Path(str(receipt_path) + ".sha256"), f"{receipt_sha}  {receipt_path.name}\n".encode("ascii"))
        print("DRILL_E6_AUDIO_SOURCE_READBACK_STATUS=" + report["status"])
        print("DRILL_E6_AUDIO_SOURCE_READBACK_RUN=" + report["run_id"])
        print("DRILL_E6_AUDIO_SOURCE_READBACK_ROWS=6")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_WAV_SOURCES=18")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_COMPONENTS_PRE=30")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_COMPONENTS_POST=30")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_AB_REPEAT_PAIRS=6")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_C_CHANGED_VARIANTS=6")
        print("DRILL_E6_AUDIO_SOURCE_READBACK_REPORT=" + str(report_path))
        print("DRILL_E6_AUDIO_SOURCE_READBACK_REPORT_SHA256=" + report_sha)
        print("DRILL_E6_AUDIO_SOURCE_READBACK_RECEIPT=" + str(receipt_path))
        print("DRILL_E6_AUDIO_SOURCE_READBACK_RECEIPT_SHA256=" + receipt_sha)
        print("FFMPEG=0; FFPROBE=0; GODOT=0; AUDIO_GENERATION=0; AUDIO_PLAYBACK=0; MUX=0; ENCODE=0; MEDIA_FILES=0; DISPATCH=0; E6_ACCEPTED=0/18; G4=BLOCKED; G5=NOT_AUTHORIZED; RELEASE_AUTHORITY=NONE")
        return 0
    except Exception as exc:
        print("DRILL_E6_AUDIO_SOURCE_READBACK_STATUS=BLOCKED")
        print(f"DRILL_E6_AUDIO_SOURCE_READBACK_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
