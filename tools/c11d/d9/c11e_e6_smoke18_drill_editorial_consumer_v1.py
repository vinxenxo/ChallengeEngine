#!/usr/bin/env python3
"""C11-E E6 Smoke18 Drill editorial PLAN_ONLY adapter V1.

This module prepares six receipt-backed E6 editorial plans from historical
E4C inputs. It never decodes frames, starts subprocesses, invokes Godot or
FFmpeg/FFprobe, generates audio, muxes, dispatches, or writes media.

A later visual/audio execution implementation requires a distinct contract,
G4 approval and separately authorized G5 execution. This module intentionally
has no render or execute mode.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping

SCHEMA = "C11E-E6-SMOKE18-DRILL-EDITORIAL-PLAN-ONLY-RECEIPT-V1"
ADAPTER_VERSION = "1.0.0"

V3_LEDGER_REL = "docs/current/e/smoke18/20261130/SMOKE18_ROW_RECONCILIATION_AUDIT_ONLY_20261130_V3.json"
SOURCE_BINDINGS_REL = "docs/current/e/smoke18/20261130/C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json"
FIXTURE_REL = "definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json"
MATRIX_REL = "definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json"
E4C_CONSUMER_REL = "tools/c11d/d9/c11e_e4c_drill_visual_composition_consumer.py"
E4C_EXECUTION_REL = "tools/c11d/d9/c11e_e4c_drill_execution.py"
E4C_REQUALIFIER_REL = "tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py"

PINNED_FILES: dict[str, tuple[int, str]] = {
    "release/C11C_FREEZE_PACKAGE_MANIFEST.json": (
        796318, "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
    ),
    "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json": (
        12996, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
    ),
    "AGENTS.md": (
        4181, "3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5"
    ),
    ".continue/rules/CONTINUE.md": (
        2176, "09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728"
    ),
    E4C_CONSUMER_REL: (
        79200, "d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8"
    ),
    E4C_EXECUTION_REL: (
        53851, "b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe"
    ),
    E4C_REQUALIFIER_REL: (
        39252, "91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb"
    ),
    FIXTURE_REL: (
        8128, "a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa"
    ),
    MATRIX_REL: (
        151984, "6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7"
    ),
    V3_LEDGER_REL: (
        191408, "ecad8349a82d754e5a7fe47aba19900da8e95c1395f7730e416ab1ad7fc8cdb9"
    ),
    SOURCE_BINDINGS_REL: (
        24209, "915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe"
    ),
}

FIXTURE_ID = "E6_EDITORIAL_DRILL_V1"
EXPECTED_COPY = {
    "title": "E6 · DRILL EN PRUEBA",
    "subtitle": "CONTROL DE SERIES EN PRUEBA",
    "call_to_action": "INICIAR SERIE",
}
EXPECTED_ROOT_IDENTITY = "ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa"
EXPECTED_ROW_IDS = tuple(f"E6-DR-{n:02d}" for n in range(1, 7))
EXPECTED_PROFILES = {
    "tracking": "FLOWING_VECTOR",
    "pursuit": "ORGANIC_BLOOM",
    "saccade": "CIRCUIT_PULSE",
    "peripheral_scan": "ORBITAL_RITUAL",
}
OUTPUT_REL = Path("artifacts/tests/c11e/e6_drill_editorial_consumer_v1")


class AdapterError(RuntimeError):
    """Fail-closed error for E6 Drill plan-only preparation."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): canonical(value[key]) for key in sorted(value, key=lambda item: str(item))}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    return value


def canonical_sha256(value: Any) -> str:
    payload = json.dumps(canonical(value), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return sha256_bytes(payload.encode("utf-8"))


def _safe_repo_path(project_root: Path, relative: str) -> Path:
    """Resolve an untrusted POSIX repository path without traversal or symlinks."""
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise AdapterError(f"invalid repository-relative path: {relative!r}")
    pure = PurePosixPath(relative)
    if pure.is_absolute() or any(part in ("", ".", "..") for part in pure.parts):
        raise AdapterError(f"unsafe repository-relative path: {relative!r}")
    root = project_root.resolve(strict=True)
    candidate = root.joinpath(*pure.parts)
    try:
        candidate.resolve(strict=False).relative_to(root)
    except ValueError as exc:
        raise AdapterError(f"repository path escapes project root: {relative}") from exc
    current = root
    for part in pure.parts:
        current = current / part
        if current.exists() and current.is_symlink():
            raise AdapterError(f"reparse/symlink source rejected: {current}")
    return candidate


def _relative_from_ledger_path(raw: str, project_root: Path) -> str:
    """Normalize a ledger path (POSIX relative or exact checkout absolute) to POSIX relative."""
    if not isinstance(raw, str) or not raw:
        raise AdapterError("ledger source path is empty")
    root_text = str(project_root.resolve())
    win_raw = PureWindowsPath(raw)
    win_root = PureWindowsPath(root_text)
    if win_raw.is_absolute():
        try:
            rel = win_raw.relative_to(win_root)
        except ValueError:
            # Windows paths compare case-insensitively in the target runtime; make
            # that property explicit rather than accepting an arbitrary root.
            raw_norm = str(win_raw).replace("/", "\\").casefold()
            root_norm = str(win_root).replace("/", "\\").rstrip("\\").casefold() + "\\"
            if not raw_norm.startswith(root_norm):
                raise AdapterError(f"absolute ledger path is outside active checkout: {raw}")
            rel_text = str(win_raw)[len(str(win_root).rstrip("\\")) + 1 :]
            rel = PureWindowsPath(rel_text)
        return PurePosixPath(*rel.parts).as_posix()
    posix = PurePosixPath(raw.replace("\\", "/"))
    if posix.is_absolute() or any(part in ("", ".", "..") for part in posix.parts):
        raise AdapterError(f"unsafe relative ledger path: {raw}")
    return posix.as_posix()


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise AdapterError(f"cannot read JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise AdapterError(f"JSON root must be an object: {path}")
    return value


def verify_pinned_file(project_root: Path, relative: str, expected_bytes: int, expected_sha: str) -> dict[str, Any]:
    path = _safe_repo_path(project_root, relative)
    if not path.is_file():
        raise AdapterError(f"pinned source missing: {relative}")
    actual_bytes = path.stat().st_size
    actual_sha = sha256_file(path)
    if actual_bytes != expected_bytes or actual_sha != expected_sha:
        raise AdapterError(
            f"source pin mismatch {relative}: {actual_bytes}/{actual_sha} != {expected_bytes}/{expected_sha}"
        )
    return {"path": relative, "bytes": actual_bytes, "sha256": actual_sha, "status": "PASS"}


def verify_all_pins(project_root: Path) -> list[dict[str, Any]]:
    return [verify_pinned_file(project_root, rel, size, digest) for rel, (size, digest) in PINNED_FILES.items()]


def verify_matrix_identity(matrix: Mapping[str, Any]) -> tuple[str, dict[str, str]]:
    supplied_root = matrix.get("matrix_identity_sha256")
    unsigned = dict(matrix)
    unsigned.pop("matrix_identity_sha256", None)
    actual_root = canonical_sha256(unsigned)
    if supplied_root != EXPECTED_ROOT_IDENTITY or actual_root != supplied_root:
        raise AdapterError("Matrix V4 root identity mismatch; candidate remains unfrozen")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise AdapterError("Matrix V4 must contain exactly 18 top-level candidate rows")
    row_hashes: dict[str, str] = {}
    for row in rows:
        scenario_id = row.get("scenario_id")
        row_digest = row.get("row_identity_sha256")
        unsigned_row = dict(row)
        unsigned_row.pop("row_identity_sha256", None)
        computed = canonical_sha256(unsigned_row)
        if not scenario_id or row_digest != computed or scenario_id in row_hashes:
            raise AdapterError(f"Matrix V4 row identity failed: {scenario_id!r}")
        row_hashes[str(scenario_id)] = computed
    return actual_root, row_hashes


def _verify_fixture(fixture: Mapping[str, Any]) -> dict[str, Any]:
    if fixture.get("fixture_id") is None:
        raise AdapterError("fixture_id missing")
    family = fixture.get("family_fixtures", {}).get("visual_drill", {})
    if family.get("fixture_id") != FIXTURE_ID:
        raise AdapterError("unexpected Drill editorial fixture identity")
    observed = {key: family.get(key) for key in EXPECTED_COPY}
    if observed != EXPECTED_COPY:
        raise AdapterError("Drill fixture strings differ from the approved TEST_ONLY contract")
    if fixture.get("status") != "OPERATOR_SCOPE_APPROVED_TEST_ONLY_COPY_CANDIDATES_PREPARE_ONLY":
        raise AdapterError("Drill fixture is not in the exact TEST_ONLY prepare-only state")
    if fixture.get("execution_boundary", {}).get("release_authority") != "NONE":
        raise AdapterError("fixture governance boundary changed")
    return {"fixture_id": FIXTURE_ID, **EXPECTED_COPY}


def _validate_row_crosslinks(
    project_root: Path,
    ledger: Mapping[str, Any],
    bindings: Mapping[str, Any],
    matrix: Mapping[str, Any],
    matrix_row_hashes: Mapping[str, str],
) -> list[dict[str, Any]]:
    if ledger.get("matrix_v4_candidate", {}).get("file_sha256") != PINNED_FILES[MATRIX_REL][1]:
        raise AdapterError("V3 ledger Matrix V4 candidate pin mismatch")
    if bindings.get("authority", {}).get("source_ledger_sha256") != PINNED_FILES[V3_LEDGER_REL][1]:
        raise AdapterError("source bindings are not bound to the exact V3 ledger")
    if bindings.get("authority", {}).get("matrix_v4_candidate_sha256") != PINNED_FILES[MATRIX_REL][1]:
        raise AdapterError("source bindings are not bound to the exact Matrix V4 candidate")
    if bindings.get("authority", {}).get("matrix_v4_root_identity_sha256") != EXPECTED_ROOT_IDENTITY:
        raise AdapterError("source bindings Matrix V4 root identity mismatch")
    if bindings.get("aggregate", {}).get("row_count") != 6 or bindings.get("aggregate", {}).get("total_source_components") != 30:
        raise AdapterError("source binding aggregate must be exactly 6 rows / 30 components")

    ledger_rows = {row.get("row_id"): row for row in ledger.get("rows", []) if row.get("family") == "DRILL"}
    binding_rows = {row.get("row_id"): row for row in bindings.get("rows", [])}
    matrix_rows = {row.get("scenario_id"): row for row in matrix.get("rows", [])}
    if tuple(sorted(ledger_rows)) != tuple(sorted(EXPECTED_ROW_IDS)):
        raise AdapterError("V3 ledger does not contain exactly the six E6 Drill rows")
    if tuple(sorted(binding_rows)) != tuple(sorted(EXPECTED_ROW_IDS)):
        raise AdapterError("source bindings do not contain exactly the six E6 Drill rows")
    rows: list[dict[str, Any]] = []
    for row_id in EXPECTED_ROW_IDS:
        source_row = ledger_rows[row_id]
        binding_row = binding_rows[row_id]
        matrix_row = matrix_rows.get(row_id)
        if matrix_row is None:
            raise AdapterError(f"Matrix V4 row missing: {row_id}")
        if source_row.get("status") != "REUSE" or source_row.get("family") != "DRILL":
            raise AdapterError(f"V3 row is not a Drill reuse candidate: {row_id}")
        if source_row.get("reuse_scope") != "REUSE_NATIVE_GAMEPLAY_MP4_AND_FAMILY_MUSIC_WAV_COMPONENTS_ONLY; NOT_FINAL_E6_MP4":
            raise AdapterError(f"V3 row reuse scope changed: {row_id}")
        selector = str(source_row.get("selector", ""))
        if "/" not in selector:
            raise AdapterError(f"V3 selector is not family/tier form: {row_id}")
        family_id, variant_id = selector.split("/", 1)
        if binding_row.get("selector") != family_id or matrix_row.get("selector") != selector:
            raise AdapterError(f"selector mismatch across V3/bindings/Matrix for {row_id}")
        if matrix_row.get("family_id") != family_id or matrix_row.get("tier") != int(variant_id.replace("tier-", "")):
            raise AdapterError(f"Matrix V4 selector fields disagree for {row_id}")
        tier = int(source_row.get("tier"))
        if int(binding_row.get("tier")) != tier or int(matrix_row.get("tier")) != tier:
            raise AdapterError(f"tier mismatch across V3/bindings/Matrix for {row_id}")
        row_identity = source_row.get("identity", {}).get("row_identity_sha256_v4_candidate")
        if not row_identity or binding_row.get("matrix_v4_candidate_row_identity_sha256") != row_identity:
            raise AdapterError(f"V4 candidate row identity mismatch: {row_id}")
        if matrix_row.get("row_identity_sha256") != row_identity or matrix_row_hashes.get(row_id) != row_identity:
            raise AdapterError(f"Matrix V4 row hash mismatch against V3: {row_id}")
        if binding_row.get("gameplay_seed") != source_row.get("gameplay_seed"):
            raise AdapterError(f"gameplay seed mismatch: {row_id}")
        if binding_row.get("music_profile_id") != source_row.get("music", {}).get("profile_id"):
            raise AdapterError(f"music profile mismatch: {row_id}")
        if binding_row.get("music_profile_id") != EXPECTED_PROFILES.get(family_id):
            raise AdapterError(f"C11-C family music profile identity mismatch: {row_id}")
        if binding_row.get("timebase") != {
            "fps": source_row["timebase"]["fps"],
            "duration_seconds": source_row["timebase"]["duration_seconds"],
            "total_frames": source_row["timebase"]["frames"],
            "phase_frames": source_row["timebase"]["phase_frames"],
        }:
            raise AdapterError(f"timebase mismatch: {row_id}")
        if binding_row.get("execution_authority") != "NONE":
            raise AdapterError(f"source binding execution authority changed: {row_id}")

        v3_mp4 = source_row["native_source_mp4"]
        bound_mp4 = binding_row["native_gameplay_mp4"]
        if _relative_from_ledger_path(v3_mp4["path"], project_root) != bound_mp4["path"]:
            raise AdapterError(f"native MP4 path mismatch: {row_id}")
        if (v3_mp4["bytes"], v3_mp4["sha256"]) != (bound_mp4["bytes"], bound_mp4["sha256"]):
            raise AdapterError(f"native MP4 identity mismatch: {row_id}")
        if v3_mp4.get("ffprobe", {}).get("streams", [{}])[0].get("nb_frames") != str(source_row["timebase"]["frames"]):
            raise AdapterError(f"native MP4 frame count does not match row timebase: {row_id}")

        receipt = source_row["E4C_receipt"]
        bound_receipt = binding_row["E4C_receipt"]
        if _relative_from_ledger_path(receipt["path"], project_root) != bound_receipt["path"]:
            raise AdapterError(f"E4C receipt path mismatch: {row_id}")
        if (receipt["bytes"], receipt["sha256"]) != (bound_receipt["bytes"], bound_receipt["sha256"]):
            raise AdapterError(f"E4C receipt identity mismatch: {row_id}")
        if receipt.get("source_pin_count") != 91 or receipt.get("source_pins_pre_post_equal") is not True:
            raise AdapterError(f"E4C receipt source-pin qualification changed: {row_id}")

        expected_music = source_row.get("family_music_inputs", {})
        bound_music = binding_row.get("family_music_wav", {})
        if set(expected_music) != {"A", "B", "C"} or set(bound_music) != {"A", "B", "C"}:
            raise AdapterError(f"row must carry exact A/B/C WAV variants: {row_id}")
        for variant in ("A", "B", "C"):
            v3_item, binding_item = expected_music[variant], bound_music[variant]
            if _relative_from_ledger_path(v3_item["path"], project_root) != binding_item["path"]:
                raise AdapterError(f"WAV {variant} path mismatch: {row_id}")
            if (v3_item["bytes"], v3_item["sha256"], v3_item["seed"]) != (
                binding_item["bytes"], binding_item["sha256"], binding_item["seed"]
            ):
                raise AdapterError(f"WAV {variant} identity/seed mismatch: {row_id}/{variant}")
        if bound_music["A"]["sha256"] != bound_music["B"]["sha256"] or bound_music["C"]["sha256"] == bound_music["A"]["sha256"]:
            raise AdapterError(f"A/B repeat equality or C seed isolation failed: {row_id}")
        if source_row.get("music", {}).get("music_seed_A_B") != bound_music["A"]["seed"] or source_row.get("music", {}).get("music_seed_C") != bound_music["C"]["seed"]:
            raise AdapterError(f"music seed domains mismatch: {row_id}")
        if binding_row.get("reusable_scope") != "NATIVE_GAMEPLAY_MP4_AND_FAMILY_MUSIC_WAV_A_B_C_ONLY; NOT_E6_FINAL_OUTPUT":
            raise AdapterError(f"binding reusable scope changed: {row_id}")
        rows.append({"row_id": row_id, "ledger_row": source_row, "binding_row": binding_row})
    return rows


def _verify_component(path: Path, expected_bytes: int, expected_sha: str, role: str, row_id: str) -> dict[str, Any]:
    if not path.is_file():
        raise AdapterError(f"required source component missing: {row_id}/{role}/{path}")
    actual_bytes = path.stat().st_size
    actual_sha = sha256_file(path)
    if actual_bytes != expected_bytes or actual_sha != expected_sha:
        raise AdapterError(f"component pin mismatch: {row_id}/{role}")
    return {"row_id": row_id, "role": role, "path": str(path), "bytes": actual_bytes, "sha256": actual_sha, "status": "PASS"}


def verify_30_components(project_root: Path, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for item in rows:
        row_id = item["row_id"]
        ledger = item["ledger_row"]
        binding = item["binding_row"]
        receipt_rel = binding["E4C_receipt"]["path"]
        receipt_path = _safe_repo_path(project_root, receipt_rel)
        component_specs = [(receipt_path, binding["E4C_receipt"]["bytes"], binding["E4C_receipt"]["sha256"], "E4C_RECEIPT")]
        mp4 = binding["native_gameplay_mp4"]
        component_specs.append((_safe_repo_path(project_root, mp4["path"]), mp4["bytes"], mp4["sha256"], "NATIVE_GAMEPLAY_MP4"))
        for variant in ("A", "B", "C"):
            wav = binding["family_music_wav"][variant]
            component_specs.append((_safe_repo_path(project_root, wav["path"]), wav["bytes"], wav["sha256"], f"FAMILY_MUSIC_WAV_{variant}"))
        for component_path, expected_bytes, expected_sha, role in component_specs:
            path_key = component_path.resolve(strict=True).as_posix().casefold()
            if path_key in seen_paths:
                raise AdapterError(f"native source component path is duplicated: {row_id}/{role}")
            seen_paths.add(path_key)
            checks.append(_verify_component(component_path, expected_bytes, expected_sha, role, row_id))
    if len(checks) != 30 or len(seen_paths) != 30:
        raise AdapterError(f"expected exactly 30 unique source component checks, got {len(checks)}/{len(seen_paths)}")
    return checks


def _verify_historical_pair(project_root: Path, row: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], Path, Path]:
    binding = row["binding_row"]
    receipt_rel = binding["E4C_receipt"]["path"]
    receipt_path = _safe_repo_path(project_root, receipt_rel)
    receipt = _read_json(receipt_path)
    if receipt.get("schema") != "C11E-E4C-DRILL-SHARED-EXECUTION-RECEIPT-V1" or receipt.get("status") != "PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION":
        raise AdapterError(f"historical E4C receipt schema/status mismatch: {row['row_id']}")
    root = receipt_path.parent.resolve(strict=True)
    intent_path = root / "e1_intent.json"
    if not intent_path.is_file() or intent_path.is_symlink():
        raise AdapterError(f"historical E1 intent is missing or linked: {row['row_id']}")
    intent = _read_json(intent_path)
    if intent.get("schema") != "C11-E-PRODUCTION-INTENT-V1" or intent.get("schema_version") != "1.3" or intent.get("status") != "PREPARED_E1_NOT_DISPATCHED" or intent.get("request_origin") != "CLI":
        raise AdapterError(f"historical E1 intent schema/status/origin mismatch: {row['row_id']}")
    selector = row["ledger_row"]["selector"].split("/", 1)
    selection = intent.get("request", {}).get("selection", {})
    if selection.get("family_id") != selector[0] or selection.get("variant_id") != selector[1]:
        raise AdapterError(f"historical E1 selector mismatch: {row['row_id']}")
    if intent.get("seed_domains", {}).get("gameplay", {}).get("value") != row["ledger_row"]["gameplay_seed"]:
        raise AdapterError(f"historical E1 gameplay seed mismatch: {row['row_id']}")
    music_seed = intent.get("seed_domains", {}).get("music", {}).get("value")
    if music_seed != row["binding_row"]["family_music_wav"]["A"]["seed"]:
        raise AdapterError(f"historical E1 music seed mismatch: {row['row_id']}")
    if receipt.get("gameplay_seed") != row["ledger_row"]["gameplay_seed"] or receipt.get("tier") != row["ledger_row"]["tier"]:
        raise AdapterError(f"historical receipt seed/tier mismatch: {row['row_id']}")
    if receipt.get("family") != selector[0]:
        raise AdapterError(f"historical receipt family mismatch: {row['row_id']}")
    return intent, receipt, root, intent_path


def build_e6_derived_plan(
    base_plan: Mapping[str, Any],
    fixture: Mapping[str, Any],
    row_id: str,
    matrix_root_identity_sha256: str,
    matrix_row_identity_sha256: str,
    v3_ledger_sha256: str,
    source_bindings_sha256: str,
    e1_intent_sha256: str,
    e4c_receipt_sha256: str,
    native_mp4_sha256: str,
    consumer_module: Any,
) -> dict[str, Any]:
    """Deep-copy the accepted E4C plan and bind E6 test-only copy/provenance."""
    plan = copy.deepcopy(dict(base_plan))
    base_plan_sha = str(base_plan.get("plan_sha256", ""))
    original_fields = copy.deepcopy(plan.get("text", {}).get("visible_fields", {}))
    if not base_plan_sha or base_plan_sha != consumer_module._json_sha({k: v for k, v in base_plan.items() if k != "plan_sha256"}):
        raise AdapterError("base E4C plan self-hash is invalid")
    fixture_fields = {key: fixture[key] for key in EXPECTED_COPY}
    plan["text"]["raw_editorial_preserved"] = False
    plan["text"]["visible_fields"] = fixture_fields
    plan["text"]["phase_visibility"] = {
        "PRE_ROLL": True, "GAME": True, "END_CTA": False, "DONE": False
    }
    plan["text"]["field_phase_visibility"] = {
        "title": ["PRE_ROLL", "GAME"],
        "subtitle": ["GAME"],
        "call_to_action": ["GAME"],
    }
    plan["e6_overlay_binding"] = {
        "schema": "C11E-E6-DRILL-EDITORIAL-PLAN-BINDING-V1",
        "mode": "PLAN_ONLY_TEST_ONLY_NOT_RENDERED",
        "row_id": row_id,
        "fixture_id": FIXTURE_ID,
        "fixture_sha256": PINNED_FILES[FIXTURE_REL][1],
        "matrix_v4_candidate_sha256": PINNED_FILES[MATRIX_REL][1],
        "matrix_v4_root_identity_sha256": matrix_root_identity_sha256,
        "matrix_v4_candidate_row_identity_sha256": matrix_row_identity_sha256,
        "v3_ledger_sha256": v3_ledger_sha256,
        "source_bindings_sha256": source_bindings_sha256,
        "base_e4c_plan_sha256": base_plan_sha,
        "e1_intent_sha256": e1_intent_sha256,
        "e4c_receipt_sha256": e4c_receipt_sha256,
        "native_gameplay_mp4_sha256": native_mp4_sha256,
        "historical_e4c_visible_fields_provenance": original_fields,
        "fixture_copy_status": "BOUND_IN_DERIVED_PLAN_ONLY_VISUAL_CONSUMPTION_NOT_PROVEN",
        "native_end_cta_authority": "C11C_NATIVE_FULL_FRAME_PASSTHROUGH",
    }
    plan.pop("plan_sha256", None)
    plan["plan_sha256"] = consumer_module._json_sha(plan)
    consumer_module.validate_plan(plan)
    return plan


def _load_consumer(project_root: Path):
    path = _safe_repo_path(project_root, E4C_CONSUMER_REL)
    spec = importlib.util.spec_from_file_location("c11e_e4c_drill_visual_composition_consumer_e6_pinned", path)
    if spec is None or spec.loader is None:
        raise AdapterError("cannot load the pinned E4C visual consumer")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    try:
        spec.loader.exec_module(module)
    except Exception as exc:
        raise AdapterError(f"cannot import pinned E4C consumer (PySide6/runtime deps required): {exc}") from exc
    return module


def prepare_six_plans(project_root: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Validate all source links and build six derived plans; no media/process API is reachable."""
    root = project_root.resolve(strict=True)
    if not root.is_dir():
        raise AdapterError(f"project root is not a directory: {root}")
    pin_results = verify_all_pins(root)
    ledger = _read_json(_safe_repo_path(root, V3_LEDGER_REL))
    bindings = _read_json(_safe_repo_path(root, SOURCE_BINDINGS_REL))
    fixture_doc = _read_json(_safe_repo_path(root, FIXTURE_REL))
    matrix = _read_json(_safe_repo_path(root, MATRIX_REL))
    fixture = _verify_fixture(fixture_doc)
    matrix_root, matrix_row_hashes = verify_matrix_identity(matrix)
    rows = _validate_row_crosslinks(root, ledger, bindings, matrix, matrix_row_hashes)
    pre_components = verify_30_components(root, rows)
    consumer = _load_consumer(root)
    plans: list[dict[str, Any]] = []
    source_rows: list[dict[str, Any]] = []
    intent_file_hashes_before: dict[str, str] = {}
    intent_file_paths: dict[str, Path] = {}
    for row in rows:
        intent, receipt, receipt_root, intent_path = _verify_historical_pair(root, row)
        intent_file_paths[row["row_id"]] = intent_path
        intent_file_hashes_before[row["row_id"]] = sha256_file(intent_path)
        # This is the only E4C plan builder admitted by this adapter: historical
        # receipt-backed source only. Never call build_composition_plan() or the
        # full E4C request executor.
        base_plan = consumer.build_composition_plan_for_existing_media(
            intent, root, receipt, receipt_root
        )
        plan = build_e6_derived_plan(
            base_plan=base_plan,
            fixture=fixture,
            row_id=row["row_id"],
            matrix_root_identity_sha256=matrix_root,
            matrix_row_identity_sha256=row["ledger_row"]["identity"]["row_identity_sha256_v4_candidate"],
            v3_ledger_sha256=PINNED_FILES[V3_LEDGER_REL][1],
            source_bindings_sha256=PINNED_FILES[SOURCE_BINDINGS_REL][1],
            e1_intent_sha256=intent["intent_sha256"],
            e4c_receipt_sha256=row["binding_row"]["E4C_receipt"]["sha256"],
            native_mp4_sha256=row["binding_row"]["native_gameplay_mp4"]["sha256"],
            consumer_module=consumer,
        )
        timebase = row["ledger_row"]["timebase"]
        plans.append({
            "row_id": row["row_id"],
            "selector": row["ledger_row"]["selector"],
            "duration_seconds": timebase["duration_seconds"],
            "fps": timebase["fps"],
            "total_frames": timebase["frames"],
            "phase_frames": timebase["phase_frames"],
            "gameplay_seed": row["ledger_row"]["gameplay_seed"],
            "music_profile_id": row["ledger_row"]["music"]["profile_id"],
            "plan": plan,
        })
        source_rows.append({
            "row_id": row["row_id"],
            "intent_sha256": intent["intent_sha256"],
            "intent_file_sha256": intent_file_hashes_before[row["row_id"]],
            "receipt_sha256": row["binding_row"]["E4C_receipt"]["sha256"],
            "receipt_root": str(receipt_root),
            "native_gameplay_mp4_sha256": row["binding_row"]["native_gameplay_mp4"]["sha256"],
            "music_wav_sha256": {key: row["binding_row"]["family_music_wav"][key]["sha256"] for key in ("A", "B", "C")},
        })
    post_components = verify_30_components(root, rows)
    intent_file_hashes_after = {
        row_id: sha256_file(path) for row_id, path in intent_file_paths.items()
    }
    if intent_file_hashes_before != intent_file_hashes_after:
        raise AdapterError("one or more historical E1 intent files changed during PLAN_ONLY preparation")
    pin_results_after = verify_all_pins(root)
    if pin_results != pin_results_after:
        raise AdapterError("one or more pinned source/authority files changed during PLAN_ONLY preparation")
    if [(x["path"], x["bytes"], x["sha256"]) for x in pre_components] != [(x["path"], x["bytes"], x["sha256"]) for x in post_components]:
        raise AdapterError("one or more source components changed during PLAN_ONLY preparation")
    if len(plans) != 6 or sum(row["total_frames"] for row in plans) != 4380:
        raise AdapterError("six-row plan cardinality or aggregate frame count mismatch")
    summary = {
        "source_anchor_pins_pre": pin_results,
        "source_anchor_pins_post": pin_results_after,
        "historical_intent_file_hashes_pre": intent_file_hashes_before,
        "historical_intent_file_hashes_post": intent_file_hashes_after,
        "matrix_v4_root_identity_sha256": matrix_root,
        "matrix_v4_rows_recomputed": len(matrix_row_hashes),
        "drill_rows": source_rows,
        "source_components_pre": pre_components,
        "source_components_post": post_components,
        "source_component_checks": {"pre": len(pre_components), "post": len(post_components), "unique_component_count": 30, "status": "PASS_30_OF_30_PRE_AND_POST_IDENTICAL"},
        "plans": plans,
    }
    return plans, summary


def _atomic_create_json(path: Path, value: Mapping[str, Any]) -> tuple[int, str]:
    """Create a unique evidence file without an overwrite window."""
    payload = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("xb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    except FileExistsError as exc:
        raise AdapterError(f"refusing to overwrite evidence file: {path}") from exc
    return len(payload), sha256_bytes(payload)


def run_plan_only(project_root: Path, evidence_root: Path) -> dict[str, Any]:
    root = project_root.resolve(strict=True)
    target_root = evidence_root.resolve(strict=False)
    allowed_root = (root / OUTPUT_REL).resolve(strict=False)
    try:
        target_root.relative_to(allowed_root)
    except ValueError as exc:
        raise AdapterError(f"evidence_root must stay under {allowed_root}") from exc
    if target_root == allowed_root:
        # One run directory per invocation; do not write directly into the root.
        pass
    plans, summary = prepare_six_plans(root)
    run_id = "DRILLE6PLAN_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    run_dir = target_root / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    written: list[dict[str, Any]] = []
    try:
        for item in plans:
            name = item["row_id"].replace("-", "_") + "_E6_DERIVED_PLAN_V1.json"
            plan_doc = {
                "schema": "C11E-E6-DRILL-DERIVED-COMPOSITION-PLAN-WRAPPER-V1",
                "status": "PLAN_ONLY_TEST_ONLY_NOT_RENDERED",
                "row_id": item["row_id"],
                "selector": item["selector"],
                "duration_seconds": item["duration_seconds"],
                "fps": item["fps"],
                "total_frames": item["total_frames"],
                "phase_frames": item["phase_frames"],
                "gameplay_seed": item["gameplay_seed"],
                "music_profile_id": item["music_profile_id"],
                "composition_plan": item["plan"],
                "media_created": False,
                "renderer_input_emitted": False,
                "dispatch_invoked": False,
                "release_authority": "NONE",
            }
            count, digest = _atomic_create_json(run_dir / name, plan_doc)
            sidecar = (digest + "  " + name + "\n").encode("ascii")
            with (run_dir / (name + ".sha256")).open("xb") as stream:
                stream.write(sidecar)
                stream.flush()
                os.fsync(stream.fileno())
            written.append({"path": name, "bytes": count, "sha256": digest, "status": "PASS"})
        report = {
            "schema": "C11E-E6-DRILL-PLAN-ONLY-REPORT-V1",
            "status": "PASS_SIX_DERIVED_PLANS_PREPARED_TEST_ONLY_NOT_RENDERED",
            "run_id": run_id,
            "adapter_version": ADAPTER_VERSION,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "rows": [{key: value for key, value in item.items() if key != "plan"} | {"plan_sha256": item["plan"]["plan_sha256"]} for item in plans],
            "source_summary": {key: value for key, value in summary.items() if key not in ("plans",)},
            "written_plans": written,
            "counts": {"rows": len(plans), "derived_plans": len(written), "source_components": 30, "source_component_checks_pre": 30, "source_component_checks_post": 30, "source_anchor_pins": len(summary["source_anchor_pins_pre"]), "total_frames": 4380},
            "execution_boundary": {
                "mode": "PLAN_ONLY",
                "fixture_bound_in_derived_plan": True,
                "visual_fixture_consumption": "NOT_PROVEN_NO_FRAMES_COMPOSED",
                "godot_invoked": False,
                "ffmpeg_invoked": False,
                "ffprobe_invoked": False,
                "audio_generated": False,
                "mux_invoked": False,
                "media_created": False,
                "renderer_invoked": False,
                "dispatch_invoked": False,
                "batch_id_consumed": False,
                "e6_accepted": False,
                "release_authority": "NONE",
            },
        }
        report_bytes, report_sha = _atomic_create_json(run_dir / "REPORT_V1.json", report)
        receipt = {
            "schema": SCHEMA,
            "status": report["status"],
            "run_id": run_id,
            "report": {"path": "REPORT_V1.json", "bytes": report_bytes, "sha256": report_sha},
            "counts": report["counts"],
            "execution_boundary": report["execution_boundary"],
            "source_snapshot_sha256": "ea2ee4ccf56ddb420a78de16c66fa8d648d5157f7cec21418ff5bd29c32bef83",
            "matrix_v4_state": "CANDIDATE_NOT_FROZEN",
            "e6_accepted": "0/18",
            "g4": "BLOCKED",
            "g5": "NOT_AUTHORIZED",
        }
        receipt_bytes, receipt_sha = _atomic_create_json(run_dir / "RECEIPT_V1.json", receipt)
        for name, digest in (("REPORT_V1.json", report_sha), ("RECEIPT_V1.json", receipt_sha)):
            data = (digest + "  " + name + "\n").encode("ascii")
            with (run_dir / (name + ".sha256")).open("xb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
        return {"run_id": run_id, "run_dir": str(run_dir), "report_sha256": report_sha, "receipt_sha256": receipt_sha, "status": report["status"], "counts": report["counts"]}
    except Exception:
        # Evidence runs are append-only; preserve any partial result for diagnosis.
        raise


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--mode", choices=("plan-only",), default="plan-only")
    parser.add_argument("--evidence-root", required=True, help="directory below artifacts/tests/c11e/e6_drill_editorial_consumer_v1")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = run_plan_only(Path(args.project_root), Path(args.evidence_root))
    except Exception as exc:
        print(f"DRILL_E6_PLAN_ONLY_STATUS=BLOCKED")
        print(f"DRILL_E6_PLAN_ONLY_ERROR={type(exc).__name__}:{exc}")
        return 2
    print("DRILL_E6_PLAN_ONLY_STATUS=" + result["status"])
    print("DRILL_E6_PLAN_ONLY_RUN=" + result["run_id"])
    print("DRILL_E6_PLAN_ONLY_REPORT_SHA256=" + result["report_sha256"])
    print("DRILL_E6_PLAN_ONLY_RECEIPT_SHA256=" + result["receipt_sha256"])
    for key, value in sorted(result["counts"].items()):
        print(f"DRILL_E6_PLAN_ONLY_{key.upper()}={value}")
    print("GODOT=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; MEDIA=0; DISPATCH=0; BATCH_ID=0; RELEASE_AUTHORITY=NONE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
