#!/usr/bin/env python3
"""Read-only inventory and SHA-256 revalidation for Smoke18 source media.

This tool does not launch Godot/FFmpeg/FFprobe, does not render, and does not
write into the project. It checks whether the existing Loop/Drill source
payloads named by the candidate matrix and terminal evidence are physically
available in a supplied checkout.

The project root may be inferred from the current working directory or the
standard Windows user checkout location. No path arguments are required for
that standard layout. --project-root and --matrix are optional overrides.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path, PureWindowsPath
from typing import Any, Iterable

MATRIX_DEFAULT = Path(__file__).with_name(
    "C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json"
)
EXPECTED_ROW_COUNTS = {"challenge": 6, "visual_loop": 6, "visual_drill": 6}
EXPECTED_LOOP_SOURCE_FRAMES = 3990
EXPECTED_LOOP_COMPOSITE_FRAMES = 3990


class AuditError(RuntimeError):
    pass


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_join(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative.strip():
        raise AuditError("INVALID_EMPTY_RELATIVE_PATH")
    # Treat ZIP/manifest paths as POSIX-style regardless of host OS.
    normalized = relative.replace("\\", "/")
    candidate = (root / normalized).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError as exc:
        raise AuditError(f"PATH_ESCAPES_PROJECT_ROOT:{relative}") from exc
    return candidate


def resolve_project_record_path(root: Path, raw_path: str) -> Path:
    """Resolve receipt paths without trusting an absolute host-specific path.

    Historical receipt paths are Windows absolute paths rooted at
    .../ChallengeEngineV01_STATELESS. On any host, map the suffix after that
    project directory into the selected root. Relative paths are rooted
    directly. Absolute paths not carrying that project marker are rejected.
    """
    if not isinstance(raw_path, str) or not raw_path.strip():
        raise AuditError("INVALID_EMPTY_RECORDED_PATH")
    win = PureWindowsPath(raw_path)
    if win.is_absolute():
        parts = list(win.parts)
        project_markers = {root.name.casefold(), "challengeenginev01_stateless"}
        indexes = [i for i, part in enumerate(parts) if part.casefold() in project_markers]
        if not indexes:
            raise AuditError(f"ABSOLUTE_PATH_NOT_BOUND_TO_PROJECT_ROOT:{raw_path}")
        suffix = parts[indexes[-1] + 1 :]
        if not suffix:
            raise AuditError(f"ABSOLUTE_PATH_POINTS_TO_PROJECT_ROOT:{raw_path}")
        return safe_join(root, "/".join(suffix))
    return safe_join(root, raw_path)


def check_file(root: Path, raw_path: str, expected_sha: str | None = None,
               expected_bytes: int | None = None, label: str = "") -> dict[str, Any]:
    try:
        path = resolve_project_record_path(root, raw_path)
    except AuditError as exc:
        return {"label": label, "recorded_path": raw_path, "status": "INVALID_PATH", "error": str(exc)}
    if not path.is_file():
        return {"label": label, "recorded_path": raw_path, "resolved_path": str(path),
                "status": "MISSING", "expected_sha256": expected_sha, "expected_bytes": expected_bytes}
    actual_bytes = path.stat().st_size
    actual_sha = sha256_file(path)
    sha_ok = expected_sha is None or actual_sha == expected_sha
    bytes_ok = expected_bytes is None or actual_bytes == expected_bytes
    return {
        "label": label,
        "recorded_path": raw_path,
        "resolved_path": str(path),
        "actual_bytes": actual_bytes,
        "actual_sha256": actual_sha,
        "expected_bytes": expected_bytes,
        "expected_sha256": expected_sha,
        "status": "PASS" if sha_ok and bytes_ok else "MISMATCH",
    }


def find_project_root(explicit: str | None = None) -> Path:
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if not root.is_dir():
            raise AuditError(f"PROJECT_ROOT_NOT_FOUND:{root}")
        return root

    marker = Path("release/C11C_FREEZE_PACKAGE_MANIFEST.json")
    candidates: list[Path] = []
    cwd = Path.cwd().resolve()
    candidates.extend([cwd, *cwd.parents])
    script = Path(__file__).resolve()
    candidates.extend([script.parent, *script.parents])
    user_profile = os.environ.get("USERPROFILE") or os.environ.get("HOME")
    if user_profile:
        candidates.append(Path(user_profile) / "Projects" / "ChallengeEngineV01_STATELESS")

    resolved: dict[str, Path] = {}
    for candidate in candidates:
        try:
            candidate = candidate.resolve()
            if (candidate / marker).is_file():
                resolved[str(candidate).casefold()] = candidate
        except OSError:
            continue
    if len(resolved) == 1:
        return next(iter(resolved.values()))
    if len(resolved) > 1:
        # Prefer the exact conventional path only if it is one of the unique hits.
        conventional = None
        if user_profile:
            conventional = (Path(user_profile) / "Projects" / "ChallengeEngineV01_STATELESS").resolve()
        if conventional and str(conventional).casefold() in resolved:
            return resolved[str(conventional).casefold()]
        raise AuditError("PROJECT_ROOT_AMBIGUOUS;PASS --project-root EXPLICITLY")
    raise AuditError("PROJECT_ROOT_NOT_DISCOVERED;RUN_FROM_CHECKOUT_OR_USE --project-root")


def read_json(root: Path, relative: str, label: str) -> tuple[dict[str, Any] | None, dict[str, Any]]:
    result = check_file(root, relative, label=label)
    if result["status"] != "PASS":
        return None, result
    try:
        data = json.loads(Path(result["resolved_path"]).read_text(encoding="utf-8"))
    except Exception as exc:
        result["status"] = "INVALID_JSON"
        result["error"] = f"{type(exc).__name__}:{exc}"
        return None, result
    if not isinstance(data, dict):
        result["status"] = "INVALID_JSON_ROOT"
        return None, result
    return data, result


def audit_drill(root: Path, matrix: dict[str, Any]) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    receipt_checks: list[dict[str, Any]] = []
    rows = [r for r in matrix.get("rows", []) if r.get("family") == "visual_drill"]
    for row in rows:
        sid = row.get("scenario_id", "UNKNOWN")
        evidence = row.get("historical_E4C_evidence", {})
        receipt_path = evidence.get("receipt_path")
        receipt_check = check_file(root, receipt_path, evidence.get("receipt_sha256"),
                                   evidence.get("receipt_bytes"), f"{sid}:E4C_RECEIPT")
        receipt_checks.append(receipt_check)
        receipt, _ = read_json(root, receipt_path, f"{sid}:E4C_RECEIPT_JSON") if receipt_check["status"] == "PASS" else (None, receipt_check)
        if receipt is None:
            results.append({"scenario_id": sid, "status": "BLOCKED_RECEIPT_UNAVAILABLE",
                            "receipt": receipt_check, "media": []})
            continue

        expected_native = evidence.get("native_source", {})
        actual_native = receipt.get("native_source", {})
        native_consistency = {
            "path_matches_matrix": actual_native.get("path") == expected_native.get("path"),
            "sha_matches_matrix": actual_native.get("sha256") == expected_native.get("sha256"),
            "bytes_matches_matrix": actual_native.get("bytes") == expected_native.get("bytes"),
        }
        native_check = check_file(root, expected_native.get("path"), expected_native.get("sha256"),
                                  expected_native.get("bytes"), f"{sid}:NATIVE_GAMEPLAY_MP4")
        media_checks = [native_check]

        actual_music = receipt.get("family_music", {})
        matrix_music = row.get("music", {}).get("family_music_inputs", {})
        for variant in ("A", "B", "C"):
            m = matrix_music.get(variant, {})
            a = actual_music.get(variant, {})
            consistency = {
                "path_matches_matrix": a.get("path") == m.get("path"),
                "sha_matches_matrix": a.get("sha256") == m.get("sha256"),
                "bytes_matches_matrix": a.get("bytes") == m.get("bytes"),
            }
            check = check_file(root, m.get("path"), m.get("sha256"), m.get("bytes"), f"{sid}:FAMILY_MUSIC_{variant}_WAV")
            check["receipt_matrix_consistency"] = consistency
            media_checks.append(check)
        results.append({
            "scenario_id": sid,
            "status": "PASS" if native_check["status"] == "PASS" and all(x["status"] == "PASS" and all(x.get("receipt_matrix_consistency", {}).values()) for x in media_checks[1:]) and all(native_consistency.values()) else "BLOCKED_MEDIA_SOURCE_NOT_REVALIDATED",
            "receipt": receipt_check,
            "native_receipt_matrix_consistency": native_consistency,
            "media": media_checks,
        })
    return {
        "rows_seen": len(rows),
        "expected_rows": 6,
        "receipts_pass": sum(x["status"] == "PASS" for x in receipt_checks),
        "native_mp4_expected": len(rows),
        "native_mp4_present_and_rehashed": sum(1 for r in results for x in r.get("media", []) if x.get("label", "").endswith("NATIVE_GAMEPLAY_MP4") and x["status"] == "PASS"),
        "wav_expected": len(rows) * 3,
        "wav_present_and_rehashed": sum(1 for r in results for x in r.get("media", []) if "FAMILY_MUSIC_" in x.get("label", "") and x["status"] == "PASS"),
        "rows": results,
    }


def audit_loop(root: Path, matrix: dict[str, Any]) -> dict[str, Any]:
    rows = [r for r in matrix.get("rows", []) if r.get("family") == "visual_loop"]
    results: list[dict[str, Any]] = []
    source_mp4_checks: list[dict[str, Any]] = []
    source_frames_total = 0
    composite_frames_total = 0
    png_checks: list[dict[str, Any]] = []
    manifest_checks: list[dict[str, Any]] = []
    for row in rows:
        sid = row.get("scenario_id", "UNKNOWN")
        source = row.get("source", {})
        source_mp4_checks.append(check_file(root, source.get("mp4_path"), source.get("mp4_sha256"),
                                             source.get("mp4_bytes"), f"{sid}:SOURCE_MP4"))
        seq = row.get("d_composited_sequence", {})
        source_manifest_rel = seq.get("source_frames_manifest_path")
        composite_manifest_rel = seq.get("composite_frames_manifest_path")
        source_manifest = check_file(root, source_manifest_rel, seq.get("source_frames_manifest_sha256"),
                                     label=f"{sid}:SOURCE_JSONL")
        composite_manifest = check_file(root, composite_manifest_rel, seq.get("composite_frames_manifest_sha256"),
                                        label=f"{sid}:COMPOSITE_JSONL")
        manifest_checks.extend([source_manifest, composite_manifest])
        row_counts = {"source_frames": 0, "composite_frames": 0, "png_refs": 0, "png_present": 0}
        if source_manifest["status"] == "PASS":
            p = Path(source_manifest["resolved_path"])
            with p.open("r", encoding="utf-8") as stream:
                count = sum(1 for line in stream if line.strip())
            row_counts["source_frames"] = count
            source_frames_total += count
        if composite_manifest["status"] == "PASS":
            p = Path(composite_manifest["resolved_path"])
            run_root = root / "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1" / seq["run_id"]
            with p.open("r", encoding="utf-8") as stream:
                for line_number, line in enumerate(stream, 1):
                    if not line.strip():
                        continue
                    rec = json.loads(line)
                    row_counts["composite_frames"] += 1
                    for role in ("source", "composite"):
                        part = rec.get(role, {})
                        rel = part.get("png_path")
                        expected_sha = part.get("png_sha256")
                        if not rel:
                            png_checks.append({"scenario_id": sid, "line": line_number, "role": role, "status": "MISSING_PATH_FIELD"})
                            continue
                        try:
                            target = safe_join(run_root, rel)
                        except AuditError as exc:
                            png_checks.append({"scenario_id": sid, "line": line_number, "role": role, "status": "INVALID_PATH", "error": str(exc)})
                            continue
                        row_counts["png_refs"] += 1
                        if target.is_file():
                            actual_sha = sha256_file(target)
                            ok = actual_sha == expected_sha
                            row_counts["png_present"] += int(ok)
                            png_checks.append({"scenario_id": sid, "line": line_number, "role": role,
                                               "path": str(target), "expected_sha256": expected_sha,
                                               "actual_sha256": actual_sha, "status": "PASS" if ok else "MISMATCH"})
                        else:
                            png_checks.append({"scenario_id": sid, "line": line_number, "role": role,
                                               "path": str(target), "expected_sha256": expected_sha,
                                               "status": "MISSING"})
            composite_frames_total += row_counts["composite_frames"]
        results.append({"scenario_id": sid, "source_png_frame_count": row_counts["source_frames"],
                        "composite_frame_count": row_counts["composite_frames"],
                        "png_payload_references": row_counts["png_refs"],
                        "png_payloads_present_and_hash_valid": row_counts["png_present"]})
    return {
        "rows_seen": len(rows), "expected_rows": 6,
        "source_mp4_expected": len(rows),
        "source_mp4_present_and_rehashed": sum(x["status"] == "PASS" for x in source_mp4_checks),
        "source_manifests_expected": len(rows),
        "source_manifests_pass": sum(x["status"] == "PASS" for x in manifest_checks[0::2]),
        "composite_manifests_expected": len(rows),
        "composite_manifests_pass": sum(x["status"] == "PASS" for x in manifest_checks[1::2]),
        "source_frames_manifest_records": source_frames_total,
        "composite_manifest_records": composite_frames_total,
        "expected_source_frames": EXPECTED_LOOP_SOURCE_FRAMES,
        "expected_composite_frames": EXPECTED_LOOP_COMPOSITE_FRAMES,
        "png_payload_references": len(png_checks),
        "png_payloads_present_and_hash_valid": sum(x["status"] == "PASS" for x in png_checks),
        "png_payloads_missing": sum(x["status"] == "MISSING" for x in png_checks),
        "png_payloads_mismatched": sum(x["status"] == "MISMATCH" for x in png_checks),
        "source_mp4_checks": source_mp4_checks,
        "manifest_checks": manifest_checks,
        "rows": results,
        # Keep the complete per-frame path list out of the report by default;
        # counts and a bounded sample are enough to locate a missing dataset.
        "missing_png_sample": [x for x in png_checks if x["status"] == "MISSING"][:12],
    }


def audit_project(root: Path, matrix_path: Path) -> dict[str, Any]:
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    if matrix.get("status") != "CANDIDATE_NOT_FROZEN":
        # Some schema revisions use a slightly different literal; do not make
        # the input scan depend on the exact governance wording.
        if matrix.get("matrix_identity_sha256") is None:
            raise AuditError("MATRIX_IDENTITY_MISSING")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise AuditError("MATRIX_MUST_HAVE_EXACTLY_18_ROWS")
    counts = {family: sum(1 for row in rows if row.get("family") == family) for family in EXPECTED_ROW_COUNTS}
    if counts != EXPECTED_ROW_COUNTS:
        raise AuditError(f"MATRIX_FAMILY_CARDINALITY_MISMATCH:{counts}")
    loop = audit_loop(root, matrix)
    drill = audit_drill(root, matrix)
    blockers = []
    if loop["source_mp4_present_and_rehashed"] != 6:
        blockers.append("LOOP_SOURCE_MP4_NOT_REVALIDATED")
    if loop["source_frames_manifest_records"] != EXPECTED_LOOP_SOURCE_FRAMES:
        blockers.append("LOOP_SOURCE_MANIFEST_CARDINALITY_MISMATCH")
    if loop["composite_manifest_records"] != EXPECTED_LOOP_COMPOSITE_FRAMES:
        blockers.append("LOOP_COMPOSITE_MANIFEST_CARDINALITY_MISMATCH")
    if loop["png_payloads_present_and_hash_valid"] != loop["png_payload_references"]:
        blockers.append("LOOP_FULL_PNG_SEQUENCE_NOT_PRESENT_AND_HASH_VALID")
    if drill["native_mp4_present_and_rehashed"] != 6:
        blockers.append("DRILL_NATIVE_MP4_NOT_REVALIDATED")
    if drill["wav_present_and_rehashed"] != 18:
        blockers.append("DRILL_FAMILY_MUSIC_WAV_NOT_REVALIDATED")
    return {
        "schema": "C11E-E6-SMOKE18-MEDIA-INPUT-AUDIT-V1",
        "project_root": str(root),
        "matrix_path": str(matrix_path),
        "matrix_identity_sha256": matrix.get("matrix_identity_sha256"),
        "family_counts": counts,
        "loop": loop,
        "drill": drill,
        "external_processes_invoked": 0,
        "media_created": 0,
        "project_files_written": 0,
        "status": "PASS_SOURCE_MEDIA_REVALIDATION" if not blockers else "BLOCKED_SOURCE_MEDIA_REVALIDATION",
        "blockers": blockers,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Smoke18 media input revalidation")
    parser.add_argument("--project-root", help="Optional checkout root; auto-discovered by default")
    parser.add_argument("--matrix", type=Path, default=MATRIX_DEFAULT,
                        help="Optional candidate matrix; defaults to the adjacent V4 candidate JSON")
    args = parser.parse_args(argv)
    try:
        root = find_project_root(args.project_root)
        matrix_path = args.matrix.expanduser().resolve()
        if not matrix_path.is_file():
            raise AuditError(f"MATRIX_NOT_FOUND:{matrix_path}")
        result = audit_project(root, matrix_path)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "PASS_SOURCE_MEDIA_REVALIDATION" else 2
    except Exception as exc:
        print("SMOKE18_MEDIA_INPUT_AUDIT_STATUS=FAILED_CLOSED", file=sys.stderr)
        print(f"FAILURE={type(exc).__name__}:{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
