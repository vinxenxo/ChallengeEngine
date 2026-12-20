#!/usr/bin/env python3
"""Prepare the five remaining H1 Challenge selectors without runtime media.

This batch consumes the approved Smoke18 gameplay/music seeds. It reuses the
already-reviewed R4.2 CH004 canary and does not create a second CH004 R3 output.
ValidateOnly is default. PrepareOnly creates metadata-only H1 envelopes,
launch specifications, launcher derivatives and receipts for the other five.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path, PurePosixPath
from typing import Any

MATRIX_REL = "tools/c11d/e6/fixtures/smoke18_h3/C11DE_H3_CHALLENGE_PREPARE_MATRIX_V1.json"
FACTORY_REL = "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py"


class BatchError(RuntimeError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise BatchError(f"JSON_OBJECT_REQUIRED:{path}")
    return value


def _load_factory(root: Path):
    path = root / PurePosixPath(FACTORY_REL)
    if not path.is_file() or path.is_symlink():
        raise BatchError("H1_R3_FACTORY_MISSING_OR_REPARSE")
    spec = importlib.util.spec_from_file_location("c11de_h3_h1_r3_factory", path)
    if spec is None or spec.loader is None:
        raise BatchError("H1_FACTORY_IMPORT_SPEC_FAILED")
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def run_batch(project_root: Path | str, mode: str = "ValidateOnly") -> dict[str, Any]:
    if mode not in {"ValidateOnly", "PrepareOnly"}:
        raise BatchError("MODE_MUST_BE_VALIDATE_ONLY_OR_PREPARE_ONLY")
    root = Path(project_root).resolve(strict=True)
    matrix = load_json(root / PurePosixPath(MATRIX_REL))
    if matrix.get("schema") != "C11DE-H3-CHALLENGE-PREPARE-MATRIX-V1":
        raise BatchError("MATRIX_SCHEMA_MISMATCH")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        raise BatchError("CHALLENGE_ROW_CARDINALITY_MUST_BE_6")
    factory = _load_factory(root)
    expected_selectors = set(factory.ALLOWED_SELECTORS)
    if {str(row.get("selector")) for row in rows} != expected_selectors:
        raise BatchError("H1_FACTORY_AND_SMOKE18_SELECTOR_SET_MISMATCH")
    outcomes: list[dict[str, Any]] = []
    for row in rows:
        selector = str(row["selector"])
        fixture_rel = str(row["request_path"])
        fixture = root / PurePosixPath(fixture_rel)
        if fixture.is_symlink() or not fixture.is_file():
            raise BatchError(f"CHALLENGE_REQUEST_FIXTURE_MISSING:{selector}")
        request = load_json(fixture)
        if request.get("selection", {}).get("variant_id") != selector:
            raise BatchError(f"CHALLENGE_REQUEST_SELECTOR_MISMATCH:{selector}")
        if request.get("seed") != row.get("gameplay_seed") or request.get("music_seed") != row.get("music_seed"):
            raise BatchError(f"CHALLENGE_REQUEST_SEED_MISMATCH:{selector}")
        validate_code = factory.run(root, fixture, "ValidateOnly", "CLI")
        if validate_code != 0:
            raise BatchError(f"CHALLENGE_VALIDATE_ONLY_FAILED:{selector}:{validate_code}")
        if selector == "CHALLENGE_004":
            outcomes.append({"selector": selector, "status": "VALIDATED_R3_ROUTE;R4_2_CANARY_REUSE_BY_SCOPE_NOT_REHASHED", "prepare_only": "SKIPPED_CH004_CANARY_REUSE"})
            continue
        prepare_status = "NOT_REQUESTED"
        if mode == "PrepareOnly":
            prepare_code = factory.run(root, fixture, "PrepareOnly", "CLI")
            if prepare_code != 0:
                raise BatchError(f"CHALLENGE_PREPARE_ONLY_FAILED:{selector}:{prepare_code}")
            prepare_status = "PASS_PREPARE_ONLY_METADATA"
        outcomes.append({"selector": selector, "status": "PASS_VALIDATE_ONLY", "prepare_only": prepare_status})
    return {
        "schema": "C11DE-H3-CHALLENGE-PREPARE-BATCH-RECEIPT-V1",
        "status": "PASS_VALIDATE_ONLY_6_OF_6" if mode == "ValidateOnly" else "PASS_PREPARE_ONLY_5_OF_5;CH004_R4_2_REUSE_NOT_REHASHED_BY_BATCH",
        "mode": mode,
        "rows": outcomes,
        "counts": {"selectors": 6, "validate_only_pass": 6, "prepare_only_new": 5 if mode == "PrepareOnly" else 0, "ch004_prepare_skipped": 1, "ch004_r4_2_canary_rehashed": False},
        "runtime_invocations": {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0, "dispatch": 0},
        "media_created": False,
        "release_authority": "NONE",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--mode", choices=("ValidateOnly", "PrepareOnly"), default="ValidateOnly")
    parser.add_argument("--receipt", required=True)
    args = parser.parse_args(argv)
    try:
        receipt = run_batch(args.project_root, args.mode)
        target = Path(args.receipt).resolve()
        if target.exists():
            raise BatchError("BATCH_RECEIPT_EXISTS_OVERWRITE_DENIED")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print("H3_CHALLENGE_BATCH=" + receipt["status"])
        print("H3_RUNTIME=0;MEDIA=0;AUDIO=0;MUX=0;RELEASE=NONE")
        print("H3_RECEIPT=" + str(target))
        return 0
    except Exception as exc:
        print(f"H3_CHALLENGE_BATCH_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
