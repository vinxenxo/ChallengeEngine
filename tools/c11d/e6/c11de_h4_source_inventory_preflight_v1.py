#!/usr/bin/env python3
"""Read-only Smoke18 H4 inventory: validates pinned source bytes and presence.

This utility does not decode media, invoke external tools, generate media, or
write inside the project checkout. It writes one JSON receipt only when an
explicit --json-out path is supplied.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path, PureWindowsPath
from typing import Any

MATRIX_REL = Path("docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json")
MATRIX_SHA256 = "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f"
G4_REL = Path("artifacts/tests/c11e/e6_g4_smoke18_visual_v19_control/G4_EXECUTION_MANIFEST_FINAL_V1.json")
G4_SHA256 = "8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6"


class AuditError(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_project_path(root: Path, raw: str) -> Path:
    """Resolve matrix Windows paths or project-relative paths beneath root."""
    if not isinstance(raw, str) or not raw.strip():
        raise AuditError("EMPTY_SOURCE_PATH")
    value = raw.strip().replace("/", "\\")
    marker = "ChallengeEngineV01_STATELESS\\"
    lower = value.lower()
    marker_at = lower.find(marker.lower())
    if marker_at >= 0:
        rel = value[marker_at + len(marker):].replace("\\", os.sep)
    else:
        win = PureWindowsPath(value)
        if win.drive or value.startswith("\\\\"):
            raise AuditError("ABSOLUTE_PATH_OUTSIDE_CHECKOUT:" + raw)
        rel = value.replace("\\", os.sep)
    candidate = (root / rel).resolve(strict=False)
    root_resolved = root.resolve(strict=True)
    try:
        candidate.relative_to(root_resolved)
    except ValueError as exc:
        raise AuditError("PATH_ESCAPES_PROJECT_ROOT:" + raw) from exc
    # Reject symlinks in any existing component, including the final file.
    cursor = root_resolved
    for part in Path(rel).parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise AuditError("SYMLINK_IN_SOURCE_PATH:" + raw)
    return candidate


def inspect_file(root: Path, raw_path: str, expected_sha: str | None,
                 expected_bytes: int | None, category: str,
                 *, hash_required: bool = True) -> dict[str, Any]:
    rec: dict[str, Any] = {
        "category": category,
        "path": raw_path,
        "expected_sha256": expected_sha,
        "expected_bytes": expected_bytes,
        "status": "PENDING",
    }
    try:
        path = safe_project_path(root, raw_path)
        rec["resolved_relative_path"] = str(path.relative_to(root.resolve()))
    except AuditError as exc:
        rec["status"] = "FAIL_PATH_POLICY"
        rec["detail"] = str(exc)
        return rec
    if not path.exists() or not path.is_file():
        rec["status"] = "MISSING"
        return rec
    actual_bytes = path.stat().st_size
    rec["actual_bytes"] = actual_bytes
    if expected_bytes is not None and actual_bytes != expected_bytes:
        rec["status"] = "FAIL_SIZE_MISMATCH"
        return rec
    if hash_required and expected_sha:
        actual_sha = sha256_file(path)
        rec["actual_sha256"] = actual_sha
        if actual_sha.lower() != expected_sha.lower():
            rec["status"] = "FAIL_SHA256_MISMATCH"
            return rec
    rec["status"] = "PASS" if hash_required and expected_sha else "PRESENT_UNHASHED"
    return rec


def row_index(rows: list[dict[str, Any]], family: str) -> dict[str, dict[str, Any]]:
    selected = [r for r in rows if r.get("family") == family]
    result = {str(r.get("scenario_id")): r for r in selected}
    if len(result) != 6:
        raise AuditError("MATRIX_FAMILY_CARDINALITY:" + family + ":" + str(len(result)))
    return result


def load_json(root: Path, rel: Path, expected_sha: str, name: str) -> tuple[dict[str, Any], dict[str, Any]]:
    path = root / rel
    if not path.is_file() or path.is_symlink():
        raise AuditError(name + "_MISSING_OR_SYMLINK")
    actual = sha256_file(path)
    if actual != expected_sha:
        raise AuditError(name + "_SHA256_MISMATCH:" + actual)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise AuditError(name + "_NOT_OBJECT")
    return data, {
        "category": "pinned_manifest",
        "path": rel.as_posix(),
        "expected_sha256": expected_sha,
        "actual_sha256": actual,
        "actual_bytes": path.stat().st_size,
        "status": "PASS",
    }


def loop_audio_assets(row: dict[str, Any]) -> list[dict[str, Any]]:
    evidence = row.get("music", {}).get("asset_identity_evidence", {})
    assets = evidence.get("assets")
    if isinstance(assets, list) and assets:
        return assets
    pairs: list[dict[str, Any]] = []
    for key in ("wav_a", "wav_b"):
        item = evidence.get(key)
        if isinstance(item, dict):
            pairs.append({
                "path": item.get("path"),
                "sha256": item.get("sha256"),
                "bytes": item.get("bytes"),
                "status": "PINNED_READBACK",
            })
    return pairs


def audit(project_root: Path, allow_incomplete: bool) -> dict[str, Any]:
    root = project_root.resolve(strict=True)
    if not root.is_dir():
        raise AuditError("PROJECT_ROOT_NOT_DIRECTORY")
    matrix, matrix_rec = load_json(root, MATRIX_REL, MATRIX_SHA256, "MATRIX_V5")
    g4, g4_rec = load_json(root, G4_REL, G4_SHA256, "G4_FINAL_MANIFEST")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise AuditError("MATRIX_V5_NOT_18_ROWS")
    if not (g4.get("output", {}).get("no_video_file_created") is True):
        raise AuditError("G4_VIDEO_OUTPUT_CONTRACT_DRIFT")
    if not (g4.get("output", {}).get("no_full_sequence_png_persistence") is True):
        raise AuditError("G4_FULL_SEQUENCE_PNG_CONTRACT_DRIFT")

    matrix_ch = row_index(rows, "challenge")
    matrix_loop = row_index(rows, "visual_loop")
    matrix_drill = row_index(rows, "visual_drill")
    challenge_g4 = {x["scenario_id"]: x for x in g4["challenge"]["rows"]}
    loop_g4 = {x["scenario_id"]: x for x in g4["loop"]["rows"]}
    drill_g4 = {x["scenario_id"]: x for x in g4["drill"]["rows"]}
    if any(len(x) != 6 for x in (challenge_g4, loop_g4, drill_g4)):
        raise AuditError("G4_ROW_CARDINALITY_NOT_6_PER_FAMILY")

    records: list[dict[str, Any]] = [matrix_rec, g4_rec]
    png_total = 0
    png_present = 0
    manifest_frame_counts: dict[str, int] = {}

    # Challenge canonical definitions: source assets only; H3 candidate
    # generation remains a separate PrepareOnly gate.
    for scenario_id, row in sorted(matrix_ch.items()):
        g4row = challenge_g4.get(scenario_id)
        if not g4row:
            raise AuditError("G4_CHALLENGE_ROW_MISSING:" + scenario_id)
        for key in ("canonical_definition_path", "canonical_definition_sha256"):
            if g4row.get(key) != row.get(key):
                raise AuditError("CHALLENGE_MATRIX_G4_BINDING_MISMATCH:" + scenario_id + ":" + key)
        records.append(inspect_file(
            root, row["canonical_definition_path"], row["canonical_definition_sha256"],
            row.get("canonical_definition_bytes"), "challenge_canonical_definition"))

    # Loop: six exact LSEQ_DIRECT_CAPTURE source manifests, all referenced
    # source PNG payloads by existence only (the JSONL pins RGB24 hashes, not
    # PNG-container byte hashes), and 12 family WAV assets by full SHA/size.
    for scenario_id, row in sorted(matrix_loop.items()):
        g4row = loop_g4.get(scenario_id)
        if not g4row:
            raise AuditError("G4_LOOP_ROW_MISSING:" + scenario_id)
        source = row.get("source", {})
        manifest_path = source.get("source_frames_manifest_path")
        manifest_sha = source.get("source_frames_manifest_sha256")
        manifest_bytes = source.get("source_frames_manifest_bytes")
        if (manifest_path != g4row.get("source_manifest_path") or
                manifest_sha != g4row.get("source_manifest_sha256")):
            raise AuditError("LOOP_MATRIX_G4_MANIFEST_BINDING_MISMATCH:" + scenario_id)
        manifest_rec = inspect_file(root, manifest_path, manifest_sha, manifest_bytes,
                                    "loop_lseq_source_manifest")
        records.append(manifest_rec)
        if manifest_rec["status"] == "PASS":
            manifest_file = safe_project_path(root, manifest_path)
            count = 0
            try:
                with manifest_file.open("r", encoding="utf-8") as stream:
                    for line_no, line in enumerate(stream, 1):
                        if not line.strip():
                            continue
                        entry = json.loads(line)
                        rel_png = entry.get("source_png_path")
                        if not isinstance(rel_png, str) or not rel_png:
                            raise AuditError("LOOP_SOURCE_FRAME_PATH_MISSING:" + scenario_id)
                        png_path = (manifest_file.parent / rel_png).resolve(strict=False)
                        try:
                            png_path.relative_to(root)
                        except ValueError as exc:
                            raise AuditError("LOOP_SOURCE_PNG_ESCAPES_ROOT:" + scenario_id) from exc
                        # Count source PNG payload presence; do not hash their
                        # container bytes because the pinned record is RGB24.
                        if png_path.is_symlink():
                            raise AuditError("LOOP_SOURCE_PNG_SYMLINK:" + scenario_id)
                        png_total += 1
                        if png_path.is_file():
                            png_present += 1
                        count += 1
            except (OSError, json.JSONDecodeError) as exc:
                raise AuditError("LOOP_JSONL_READ_FAILED:" + scenario_id + ":" + str(exc)) from exc
            expected_frames = int(row.get("timebase", {}).get("source_frames", 0) or row.get("timebase", {}).get("frame_count", 0) or source.get("frame_count", 0))
            if count != int(source.get("frame_count", count)):
                raise AuditError("LOOP_SOURCE_FRAME_COUNT_MISMATCH:" + scenario_id)
            if expected_frames and count != expected_frames:
                raise AuditError("LOOP_MATRIX_FRAME_COUNT_MISMATCH:" + scenario_id)
            manifest_frame_counts[scenario_id] = count
        for asset in loop_audio_assets(row):
            if not isinstance(asset, dict) or not asset.get("path") or not asset.get("sha256"):
                raise AuditError("LOOP_AUDIO_PIN_INCOMPLETE:" + scenario_id)
            records.append(inspect_file(root, asset["path"], asset["sha256"],
                                        asset.get("bytes"), "loop_family_music_wav"))

    # Drill: native E4C input MP4s, E4C qualification receipts, and A/B/C WAVs.
    for scenario_id, row in sorted(matrix_drill.items()):
        g4row = drill_g4.get(scenario_id)
        if not g4row:
            raise AuditError("G4_DRILL_ROW_MISSING:" + scenario_id)
        hist = row.get("historical_E4C_evidence", {})
        native = hist.get("native_source", {})
        if not native:
            raise AuditError("DRILL_NATIVE_SOURCE_PIN_MISSING:" + scenario_id)
        # G4 uses a project-relative path; Matrix V5 uses the absolute path.
        native_matrix_path = safe_project_path(root, native["path"])
        native_g4_path = safe_project_path(root, g4row["native_mp4_path"])
        if native_matrix_path != native_g4_path:
            raise AuditError("DRILL_MATRIX_G4_NATIVE_PATH_MISMATCH:" + scenario_id)
        if (native.get("sha256") != g4row.get("native_mp4_sha256") or
                native.get("bytes") != g4row.get("native_mp4_bytes")):
            raise AuditError("DRILL_MATRIX_G4_NATIVE_PIN_MISMATCH:" + scenario_id)
        records.append(inspect_file(root, native["path"], native["sha256"], native["bytes"],
                                    "drill_native_e4c_mp4"))
        receipt = {
            "path": hist.get("receipt_path"),
            "sha256": hist.get("receipt_sha256"),
            "bytes": hist.get("receipt_bytes"),
        }
        if (receipt["path"] != g4row.get("e4c_receipt_path") or
                receipt["sha256"] != g4row.get("e4c_receipt_sha256")):
            raise AuditError("DRILL_MATRIX_G4_RECEIPT_PIN_MISMATCH:" + scenario_id)
        records.append(inspect_file(root, receipt["path"], receipt["sha256"], receipt["bytes"],
                                    "drill_e4c_qualification_receipt"))
        inputs = row.get("music", {}).get("family_music_inputs", {})
        if set(inputs) != {"A", "B", "C"}:
            raise AuditError("DRILL_FAMILY_MUSIC_VARIANTS_NOT_ABC:" + scenario_id)
        for variant in ("A", "B", "C"):
            item = inputs[variant]
            records.append(inspect_file(root, item["path"], item["sha256"], item["bytes"],
                                        "drill_family_music_" + variant))

    fail_records = [r for r in records if r["status"].startswith("FAIL")]
    missing_records = [r for r in records if r["status"] == "MISSING"]
    passed_records = [r for r in records if r["status"] == "PASS"]
    present_unhashed = [r for r in records if r["status"] == "PRESENT_UNHASHED"]
    if fail_records:
        status = "FAIL_SOURCE_IDENTITY_OR_PATH_POLICY"
    elif missing_records and allow_incomplete:
        status = "PARTIAL_EXPECTED_INCOMPLETE_SNAPSHOT"
    elif missing_records:
        status = "BLOCKED_MISSING_ACTIVE_CHECKOUT_SOURCES"
    else:
        status = "PASS_READ_ONLY_SOURCE_INVENTORY"

    return {
        "schema": "C11DE_H4_SOURCE_INVENTORY_PREFLIGHT_V1",
        "schema_version": 1,
        "status": status,
        "project_root": str(root),
        "mode": "READ_ONLY_NO_EXTERNAL_PROCESSES_NO_MEDIA_DECODE",
        "matrix_v5_sha256": MATRIX_SHA256,
        "g4_manifest_sha256": G4_SHA256,
        "matrix_rows": len(rows),
        "family_rows": {"challenge": 6, "visual_loop": 6, "visual_drill": 6},
        "verified_hash_records": len(passed_records),
        "missing_records": len(missing_records),
        "failed_records": len(fail_records),
        "present_unhashed_records": len(present_unhashed),
        "loop_source_png_present": png_present,
        "loop_source_png_missing": png_total - png_present,
        "loop_source_png_expected": png_total,
        "loop_source_frame_counts": manifest_frame_counts,
        "records": records,
        "runtime_invocations": {
            "godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0,
            "audio_processing": 0, "mux": 0, "video_encode": 0,
            "dispatch": 0,
        },
        "project_writes": 0,
        "output_media_created": 0,
        "note": "Loop source PNGs are checked for presence only; JSONL stores RGB24 hashes, not PNG-container byte hashes. G4 itself created no full-sequence MP4 or PNG persistence.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--json-out", required=True)
    parser.add_argument("--allow-incomplete-source-snapshot", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = audit(Path(args.project_root), args.allow_incomplete_source_snapshot)
        out = Path(args.json_out).expanduser().resolve(strict=False)
        if out.exists():
            raise AuditError("JSON_OUT_ALREADY_EXISTS:" + str(out))
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print("H4_SOURCE_INVENTORY=" + report["status"])
        print("H4_HASH_RECORDS_PASS=" + str(report["verified_hash_records"]))
        print("H4_MISSING_RECORDS=" + str(report["missing_records"]))
        print("H4_LOOP_SOURCE_PNG=" + str(report["loop_source_png_present"]) + "/" + str(report["loop_source_png_expected"]))
        print("H4_LOOP_SOURCE_PNG_MISSING=" + str(report["loop_source_png_missing"]))
        print("H4_RUNTIME_INVOCATIONS=0;PROJECT_WRITES=0;MEDIA_CREATED=0")
        print("H4_JSON_RECEIPT=" + str(out))
        return 0 if report["status"] in ("PASS_READ_ONLY_SOURCE_INVENTORY", "PARTIAL_EXPECTED_INCOMPLETE_SNAPSHOT") else 2
    except (AuditError, OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print("H4_SOURCE_INVENTORY_ERROR=" + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
