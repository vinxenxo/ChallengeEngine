#!/usr/bin/env python3
"""C11-E E6 G3: six sequential no-media D9/E1 CLI plan/readbacks, plus Drill evidence linkage.

This runner executes planning/readback only through the existing CLI interfaces.
It does not invoke Godot, FFmpeg, FFprobe, audio generation, mux, renderer, or dispatch.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PACKAGE_ID = "C11E_E6_G3_CLI_PLAN_READBACK_V1_2_20261127"
EXPECTED_G3_TEST_COUNT = 34
EXPECTED_PROJECT_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
C11C_MANIFEST_SHA256 = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
D48_POLICY_SHA256 = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"

# These are the exact active source identities observed in the 2026-11-27 checkout snapshot.
# They are enforced as stop-on-drift references; no automatic pin refresh is permitted.
SOURCE_PINS = {
    "c11c-suite/c11c-producer/c11e_production_cli.py": "3e530e535accc31455207d1e8e3253140c95b390348b4ee252ec8b5ee140869a",
    "tools/c11d/d9/universal_producer_cli.py": "c648a3722299b4700a9b74d1cabc6cac1fa48ad6275497ae8073bc07f442bb54",
    "c11c-suite/c11c-producer/c11e_production_service.py": "e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87",
    "tools/c11d/d9/universal_producer.py": "9ad2adbf54946f2225ae2ed36b88abfc5717387f2ff03bbed684aa8bd32d87d1",
    "tools/c11d/d9/universal_editorial_model.py": "dac95fb698b52f96432a517d8ec3196a397e5e6bd3c025300350dd55ddce3afd",
    "tools/c11d/d9/editorial_render_bridge.py": "fe9d40052b0f4ff6f1c862c010ae7b3b13070b6ce935be6d62f9dcaec63a644a",
    "tools/c11d/d9/d_render_adapter.py": "222742677cd498368429a3ec0dcdd922c44197bb5ada3638081138fb77c31bf1",
    "tools/c11d/d9/c11e_e4b_loop_family_stage_contract.py": "bfbfa0cc108f00b78003e5480c86af1ee5ca63772d24a7792f8cdb6953b6af5d",
    "c11c-suite/c11c-producer/producer_schema.json": "564f11fb4fee9221910dc373550650172eda4f106d6dc25532cc43cb8e6314a0",
    "release/C11C_FREEZE_PACKAGE_MANIFEST.json": C11C_MANIFEST_SHA256,
    "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json": D48_POLICY_SHA256,
}

G0_RECEIPT = (
    "artifacts/tests/c11e/e6_g0_a3_active_lineage_reconciliation/"
    "G0A3_20261127T164951Z_CE264929/"
    "C11E_E6_G0_A3_ACTIVE_LINEAGE_RECONCILIATION_RECEIPT_V4_1_2.json"
)
G0_RECEIPT_SHA256 = "a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4"
G1_LSEQ_RECEIPT = (
    "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/"
    "LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF/receipt.json"
)
G1_LSEQ_SHA256 = "054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f"
G1_LSEQ_REPORT = (
    "artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/"
    "LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF/report.json"
)
G1_LSEQ_REPORT_SHA256 = "6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6"
G2_CHALLENGE_RECEIPT = (
    "artifacts/tests/c11e/e6_challenge_runtime_readback/"
    "E6CHALLENGERB_20261126T162227Z_8A803EE5/"
    "C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json"
)
G2_CHALLENGE_SHA256 = "cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94"
G2_CHALLENGE_REPORT = (
    "artifacts/tests/c11e/e6_challenge_runtime_readback/"
    "E6CHALLENGERB_20261126T162227Z_8A803EE5/"
    "C11E_E6_CHALLENGE_RUNTIME_READBACK_REPORT_V1.json"
)
G2_CHALLENGE_REPORT_SHA256 = "010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5"
DRILL_READBACK_RECEIPT = (
    "artifacts/tests/c11e/e6_challenge_drill_readback_audit/"
    "E6CDREADBACK_20261125T191800Z_FCEBD2BB/result/"
    "C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_RECEIPT_V1.json"
)
DRILL_READBACK_REPORT = (
    "artifacts/tests/c11e/e6_challenge_drill_readback_audit/"
    "E6CDREADBACK_20261125T191800Z_FCEBD2BB/result/"
    "C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_REPORT_V1.json"
)
DRILL_READBACK_RECEIPT_SHA256 = "04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867"
DRILL_READBACK_REPORT_SHA256 = "024bd018965cbc81daae8189164a90883972de94b5d2afbb039539a42816db9b"
DRILL_PREP_ROOT = (
    "artifacts/tests/c11e/e6_challenge_drill_next_gate_prepare/"
    "E6CDPREP_20261126T161402Z_32543F44"
)
DRILL_PREP_RECEIPT_NAME = "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_RECEIPT_V1.json"
DRILL_PREP_REPORT_NAME = "C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_REPORT_V1.json"
DRILL_MATRIX_NAME = "E6_DRILL_REUSE_QUALIFICATION_MATRIX_DRAFT_V1.json"
DRILL_PREP_RECEIPT_SHA256 = "dd018de3ba314f273ea53aa5b69a5665769852acafa5770d4c10d13b65c771ad"
DRILL_MATRIX_SHA256 = "dc3401a341f468c6ebf5929a71bff884437212ee7bc0cde0d162408c4ffe3810"
HYDRATION_REPORT = (
    "artifacts/tests/c11e/e6_reuse_evidence_hydration_v2/"
    "E6HYDRATE_20261118T073344Z_1A9D7C52/"
    "E6HYDRATE_20261118T073344Z_1A9D7C52_REPORT_V2.json"
)
HYDRATION_REPORT_SHA256 = "11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77"

FAMILIES = {
    "challenge": {
        "content_type": "challenges", "family_id": "key", "selector_key": "variant_id",
        "selector": "CHALLENGE_001", "mode": "REVIEW", "seed": 193847, "music_seed": 840001,
        "evidence_row": "E6-C-01", "profile_id": "social_default_v1",
    },
    "loop": {
        "content_type": "visual_loops", "family_id": "c11c_fractal_bloom_v1", "selector_key": "subtype_id",
        "selector": "radial_bloom", "mode": "PRODUCTION", "seed": 100006, "music_seed": 500006,
        "evidence_row": "E6-L-01", "profile_id": "social_default_v1",
    },
    "drill": {
        "content_type": "visual_drills", "family_id": "tracking", "selector_key": "variant_id",
        "selector": "tier-2", "mode": "PRODUCTION", "seed": 12345, "music_seed": 840001,
        "evidence_row": "E6-DR-01", "profile_id": "social_default_v1",
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def validate_delivery_provenance(package_zip_sha256: str, launcher_sha256: str) -> dict[str, str]:
    import re
    for label, digest in (("PACKAGE_ZIP", package_zip_sha256), ("LAUNCHER", launcher_sha256)):
        if not re.fullmatch(r"[0-9a-f]{64}", digest or ""):
            raise RuntimeError(f"G3_DELIVERY_PROVENANCE_INVALID:{label}")
    return {"package_zip_sha256": package_zip_sha256, "launcher_sha256": launcher_sha256}


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = canonical_json_bytes(value)
    with path.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def assert_hash(path: Path, expected: str, label: str) -> dict[str, Any]:
    if not path.is_file():
        raise RuntimeError(f"FILE_MISSING:{label}:{path}")
    if has_reparse_component(path):
        raise RuntimeError(f"REPARSE_COMPONENT_REJECTED:{label}:{path}")
    actual = sha256_file(path)
    if actual != expected:
        raise RuntimeError(f"SHA256_MISMATCH:{label}:expected={expected}:actual={actual}")
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": actual, "status": "PASS"}


def assert_sidecar(path: Path, expected_sha: str, label: str) -> dict[str, Any]:
    sidecar = Path(str(path) + ".sha256")
    if not sidecar.is_file():
        raise RuntimeError(f"SIDECAR_MISSING:{label}:{sidecar}")
    if has_reparse_component(sidecar):
        raise RuntimeError(f"SIDECAR_REPARSE_COMPONENT_REJECTED:{label}:{sidecar}")
    expected_line = f"{expected_sha}  {path.name}"
    actual_line = sidecar.read_text(encoding="ascii").strip()
    if actual_line != expected_line:
        raise RuntimeError(f"SIDECAR_MISMATCH:{label}:{actual_line}")
    return assert_hash(path, expected_sha, label)


def load_pinned_json(root: Path, rel: str, expected: str, label: str, sidecar: bool = True) -> tuple[dict[str, Any], dict[str, Any]]:
    path = root / Path(rel)
    identity = assert_sidecar(path, expected, label) if sidecar else assert_hash(path, expected, label)
    return read_json(path), identity


def has_reparse_component(path: Path) -> bool:
    """Reject symlinks/junctions/reparse points in every existing path component."""
    absolute = Path(os.path.abspath(path))
    chain = list(reversed([absolute, *absolute.parents]))
    for item in chain:
        try:
            info = item.lstat()
        except FileNotFoundError:
            return True
        except OSError:
            return True
        if item.is_symlink():
            return True
        attributes = getattr(info, "st_file_attributes", 0)
        if attributes & 0x400:  # FILE_ATTRIBUTE_REPARSE_POINT
            return True
    return False


def ensure_external_temp(root: Path, run_id: str) -> Path:
    # On Windows, reject a redirected LOCALAPPDATA before creating anything below it.
    if os.name == "nt":
        local_app_data_value = os.environ.get("LOCALAPPDATA")
        if not local_app_data_value:
            raise RuntimeError("LOCALAPPDATA_MISSING")
        local_app_data = Path(os.path.abspath(local_app_data_value))
        if has_reparse_component(local_app_data):
            raise RuntimeError("LOCALAPPDATA_REPARSE_POINT_REJECTED")
        temp_base = local_app_data / "Temp"
    else:
        # Non-Windows is used only for isolated integration rehearsal, never live acceptance.
        temp_base = Path(tempfile.gettempdir())
    if temp_base.exists():
        if has_reparse_component(temp_base):
            raise RuntimeError("TEMP_ROOT_REPARSE_POINT_REJECTED")
    else:
        temp_base.mkdir(parents=False, exist_ok=False)
        if has_reparse_component(temp_base):
            raise RuntimeError("TEMP_ROOT_REPARSE_POINT_REJECTED_AFTER_CREATE")
    temp_base = temp_base.resolve(strict=True)
    root_resolved = root.resolve(strict=True)
    if temp_base == root_resolved or root_resolved in temp_base.parents:
        raise RuntimeError("TEMP_ROOT_INSIDE_CHECKOUT")
    stage = temp_base / ("G3CLI_" + run_id)
    if stage.exists():
        raise RuntimeError(f"TEMP_STAGE_COLLISION:{stage}")
    stage.mkdir()
    if has_reparse_component(stage):
        raise RuntimeError("TEMP_STAGE_REPARSE_POINT_REJECTED")
    return stage


def verify_g0(root: Path) -> dict[str, Any]:
    receipt, pin = load_pinned_json(root, G0_RECEIPT, G0_RECEIPT_SHA256, "G0_A3_RECEIPT")
    if receipt.get("status") != "PASS_CURRENT_ACTIVE_LINEAGE_REHASHED":
        raise RuntimeError("G0_A3_NOT_CLOSED_PASS")
    checks = receipt.get("check_counts", {})
    if checks.get("total") != 94 or checks.get("passed") != 94 or checks.get("blocked") != 0:
        raise RuntimeError("G0_A3_CHECK_COUNTS_MISMATCH")
    if len(receipt.get("fixed_source_pins", [])) != 14 or len(receipt.get("active_source_lineage", [])) != 25:
        raise RuntimeError("G0_A3_PIN_OR_LINEAGE_CARDINALITY_MISMATCH")
    if receipt.get("governance", {}).get("e6_accepted") != 0:
        raise RuntimeError("G0_A3_E6_ACCEPTANCE_NOT_ZERO")
    if receipt.get("governance", {}).get("release_authority") != "NONE":
        raise RuntimeError("G0_A3_RELEASE_AUTHORITY_NOT_NONE")
    if receipt.get("scope") != "READ_ONLY_G0_A3_ACTIVE_LINEAGE_REHASH_ONLY":
        raise RuntimeError("G0_A3_SCOPE_MISMATCH")
    if str(receipt.get("project_root", "")).rstrip("\\").lower() != EXPECTED_PROJECT_ROOT.rstrip("\\").lower():
        raise RuntimeError("G0_A3_PROJECT_ROOT_MISMATCH")
    gov = receipt.get("governance", {})
    if gov.get("source_files_modified") is not False or gov.get("historical_receipts_modified") is not False:
        raise RuntimeError("G0_A3_READ_ONLY_GOVERNANCE_MISMATCH")
    if any(gov.get(k) is True for k in ("godot_invoked", "qimage_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_generated", "mux_invoked", "media_created", "production_dispatch", "renderer_invoked")):
        raise RuntimeError("G0_A3_SIDE_EFFECT_GOVERNANCE_MISMATCH")
    return {"receipt": pin, "run_id": receipt.get("run_id"), "status": receipt.get("status"), "checks": checks}


def resolve_project_relative_file(root: Path, relative_path: str, label: str) -> Path:
    if not isinstance(relative_path, str) or not relative_path or "\\" in relative_path or ":" in relative_path or relative_path.startswith("/"):
        raise RuntimeError(f"NONCANONICAL_RELATIVE_EVIDENCE_PATH:{label}:{relative_path}")
    parts = relative_path.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise RuntimeError(f"NONCANONICAL_RELATIVE_EVIDENCE_PATH:{label}:{relative_path}")
    target = root.joinpath(*parts)
    if has_reparse_component(target):
        raise RuntimeError(f"EVIDENCE_REPARSE_COMPONENT_REJECTED:{label}:{target}")
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise RuntimeError(f"EVIDENCE_PATH_ESCAPES_PROJECT:{label}:{relative_path}") from exc
    return target


def validate_hydration_v2_state(hydration: dict[str, Any]) -> dict[str, Any]:
    """Keep the two known CH004 historical divergences blocked and non-waived."""
    if hydration.get("schema") != "C11E-E6-REUSE-EVIDENCE-HYDRATION-REPORT-V2":
        raise RuntimeError("HYDRATION_V2_SCHEMA_MISMATCH")
    if hydration.get("status") != "BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE":
        raise RuntimeError("HYDRATION_V2_STATUS_MISMATCH")
    if (hydration.get("check_count"), hydration.get("passed_checks"), hydration.get("failed_checks")) != (1803, 1801, 2):
        raise RuntimeError("HYDRATION_V2_HISTORICAL_COUNTS_MISMATCH")
    if hydration.get("failure_categories", {}).get("historical_source_pin_divergence") != 2:
        raise RuntimeError("HYDRATION_V2_CH004_DIVERGENCE_COUNT_MISMATCH")
    divergences = [c for c in hydration.get("checks", []) if c.get("status") == "HISTORICAL_SOURCE_PIN_DIVERGENCE"]
    if len(divergences) != 2 or any(c.get("disposition") != "REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER" for c in divergences):
        raise RuntimeError("HYDRATION_V2_NO_AUTO_WAIVER_GUARD_MISMATCH")
    expected = {
        "tools/c11d/d9/universal_editorial_model.py": ("5c575be1942ba0613d66579d14db5cf9d7786e7062dfb001bd7be8a2e9c18ae5", SOURCE_PINS["tools/c11d/d9/universal_editorial_model.py"]),
        "c11c-suite/c11c-producer/c11e_production_service.py": ("348997e575d985fe153a4f433f089c5f205be5d4d8f3853baf07be917a134951", SOURCE_PINS["c11c-suite/c11c-producer/c11e_production_service.py"]),
    }
    seen = set()
    for divergence in divergences:
        path = divergence.get("path")
        if path not in expected or path in seen:
            raise RuntimeError("HYDRATION_V2_DIVERGENCE_SCOPE_MISMATCH")
        seen.add(path)
        old_hash, active_hash = expected[path]
        if divergence.get("expected_sha256") != old_hash or divergence.get("actual_sha256") != active_hash:
            raise RuntimeError("HYDRATION_V2_DIVERGENCE_HASH_DOMAIN_MISMATCH")
    if seen != set(expected):
        raise RuntimeError("HYDRATION_V2_DIVERGENCE_SET_MISMATCH")
    return {"overall_hydration_status": hydration["status"], "total": 1803, "passed": 1801, "historical_divergences": 2, "no_auto_waiver": True}


def verify_reused_evidence(root: Path) -> dict[str, Any]:
    g1, g1_pin = load_pinned_json(root, G1_LSEQ_RECEIPT, G1_LSEQ_SHA256, "G1_LSEQ_RECEIPT")
    g1_report_pin = assert_hash(root / Path(G1_LSEQ_REPORT), G1_LSEQ_REPORT_SHA256, "G1_LSEQ_REPORT")
    if g1.get("report_sha256") != G1_LSEQ_REPORT_SHA256 or g1.get("report_bytes") != g1_report_pin["bytes"]:
        raise RuntimeError("G1_LSEQ_REPORT_LINK_MISMATCH")
    g1_report = read_json(root / Path(G1_LSEQ_REPORT))
    report_selectors = [x.get("selector_id") for x in g1_report.get("completed_selectors", [])]
    if g1_report.get("run_id") != g1.get("run_id") or g1_report.get("status") != g1.get("status") or len(report_selectors) != 6 or set(report_selectors) != set(g1.get("selector_ids", [])) or g1_report.get("source_png_frames") != 3990 or g1_report.get("qimage_compositions") != 3990:
        raise RuntimeError("G1_LSEQ_REPORT_IDENTITY_OR_COUNTS_MISMATCH")
    if g1.get("status") != "PASS_SIX_LOOP_FULL_TIMEBASE_SOURCE_AND_QIMAGE_PNG_SEQUENCES_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW":
        raise RuntimeError("G1_LSEQ_STATUS_MISMATCH")
    if g1.get("selector_count") != 6 or g1.get("source_png_frames") != 3990 or g1.get("qimage_compositions") != 3990:
        raise RuntimeError("G1_LSEQ_CARDINALITY_MISMATCH")
    if g1.get("full_duration_mp4_created") or g1.get("audio_generated") or g1.get("release_authority") != "NONE":
        raise RuntimeError("G1_LSEQ_GOVERNANCE_MISMATCH")

    g2, g2_pin = load_pinned_json(root, G2_CHALLENGE_RECEIPT, G2_CHALLENGE_SHA256, "G2_CHALLENGE_RECEIPT")
    g2_report_pin = assert_sidecar(root / Path(G2_CHALLENGE_REPORT), G2_CHALLENGE_REPORT_SHA256, "G2_CHALLENGE_REPORT")
    if g2.get("report_path") != Path(G2_CHALLENGE_REPORT).name or g2.get("report_sha256") != G2_CHALLENGE_REPORT_SHA256:
        raise RuntimeError("G2_CHALLENGE_REPORT_LINK_MISMATCH")
    g2_report = read_json(root / Path(G2_CHALLENGE_REPORT))
    if g2_report.get("status") != "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY" or g2_report.get("run_id") != g2.get("run_id"):
        raise RuntimeError("G2_CHALLENGE_REPORT_STATUS_OR_IDENTITY_MISMATCH")
    if g2_report.get("e6_accepted") != 0 or g2_report.get("release_authority") != "NONE":
        raise RuntimeError("G2_CHALLENGE_REPORT_GOVERNANCE_MISMATCH")
    if any(g2_report.get(k) is True for k in ("audio_generated", "ffmpeg_invoked", "ffprobe_invoked", "mux_invoked", "production_dispatch", "renderer_input_emitted", "media_outputs_created", "new_batch_id_consumed")):
        raise RuntimeError("G2_CHALLENGE_REPORT_SIDE_EFFECT_MISMATCH")
    if g2.get("status") != "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY" or g2.get("processes_completed") != 18:
        raise RuntimeError("G2_CHALLENGE_STATUS_OR_CARDINALITY_MISMATCH")
    if g2.get("e6_accepted") != 0 or g2.get("release_authority") != "NONE":
        raise RuntimeError("G2_CHALLENGE_GOVERNANCE_MISMATCH")

    drill_rb, drill_rb_pin = load_pinned_json(root, DRILL_READBACK_RECEIPT, DRILL_READBACK_RECEIPT_SHA256, "DRILL_READBACK_RECEIPT")
    drill_rb_report, drill_rb_report_pin = load_pinned_json(root, DRILL_READBACK_REPORT, DRILL_READBACK_REPORT_SHA256, "DRILL_READBACK_REPORT")
    if drill_rb.get("status") != "PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD":
        raise RuntimeError("DRILL_READBACK_STATUS_MISMATCH")
    if drill_rb.get("e6_accepted") != 0 or drill_rb.get("release_authority") != "NONE":
        raise RuntimeError("DRILL_READBACK_GOVERNANCE_MISMATCH")
    if drill_rb.get("report_path") != Path(DRILL_READBACK_REPORT).name or drill_rb.get("report_sha256") != DRILL_READBACK_REPORT_SHA256:
        raise RuntimeError("DRILL_READBACK_REPORT_LINK_MISMATCH")
    if (drill_rb.get("drill_rows_verified"), drill_rb.get("drill_source_pin_files_verified"), drill_rb.get("drill_historical_nested_file_checks_passed")) != (6, 91, 1680):
        raise RuntimeError("DRILL_READBACK_COUNTS_MISMATCH")
    if drill_rb.get("drill_runtime_readback") != "NOT_PERFORMED" or drill_rb.get("godot_invoked") or drill_rb.get("media_created"):
        raise RuntimeError("DRILL_READBACK_SCOPE_MISMATCH")

    prep_root = root / Path(DRILL_PREP_ROOT)
    prep_receipt, prep_receipt_pin = load_pinned_json(root, f"{DRILL_PREP_ROOT}/{DRILL_PREP_RECEIPT_NAME}", DRILL_PREP_RECEIPT_SHA256, "DRILL_PREP_RECEIPT")
    prep_report_path = prep_root / DRILL_PREP_REPORT_NAME
    if not prep_report_path.is_file():
        raise RuntimeError("DRILL_PREP_REPORT_MISSING")
    if has_reparse_component(prep_report_path):
        raise RuntimeError("DRILL_PREP_REPORT_REPARSE_COMPONENT_REJECTED")
    prep_report_hash = sha256_file(prep_report_path)
    if prep_receipt.get("report_path") != DRILL_PREP_REPORT_NAME:
        raise RuntimeError("DRILL_PREP_REPORT_PATH_LINK_MISMATCH")
    if prep_receipt.get("report_sha256") != prep_report_hash:
        raise RuntimeError("DRILL_PREP_REPORT_SHA256_LINK_MISMATCH")
    prep_report_identity = assert_sidecar(prep_report_path, prep_report_hash, "DRILL_PREP_REPORT")
    prep_report = read_json(prep_report_path)
    if prep_receipt.get("drill_matrix_sha256") != DRILL_MATRIX_SHA256:
        raise RuntimeError("DRILL_PREP_MATRIX_LINK_MISMATCH")
    if prep_receipt.get("status") != "PASS_CHALLENGE_STATIC_READBACK_PLAN_AND_DRILL_REUSE_QUALIFICATION_DRAFT_RUNTIME_NOT_AUTHORIZED":
        raise RuntimeError("DRILL_PREP_STATUS_MISMATCH")
    if prep_receipt.get("e6_accepted") != 0 or prep_receipt.get("media_created") or prep_receipt.get("godot_invoked"):
        raise RuntimeError("DRILL_PREP_GOVERNANCE_MISMATCH")

    matrix, matrix_pin = load_pinned_json(root, f"{DRILL_PREP_ROOT}/{DRILL_MATRIX_NAME}", DRILL_MATRIX_SHA256, "DRILL_REUSE_MATRIX")
    if matrix.get("schema") != "C11E-E6-DRILL-REUSE-QUALIFICATION-MATRIX-DRAFT-V1":
        raise RuntimeError("DRILL_MATRIX_SCHEMA_MISMATCH")
    if matrix.get("status") != "PASS_SIX_E4C_REUSE_CANDIDATES_NOT_E6_ACCEPTED" or matrix.get("matrix_frozen") is not False or matrix.get("e6_accepted") != 0:
        raise RuntimeError("DRILL_MATRIX_GOVERNANCE_MISMATCH")
    if matrix.get("historical_nested_file_checks", {}).get("total") != 1680 or matrix.get("historical_nested_file_checks", {}).get("passed") != 1680 or matrix.get("historical_nested_file_checks", {}).get("current_media_rehash") != 0:
        raise RuntimeError("DRILL_MATRIX_NESTED_CHECK_COUNTS_MISMATCH")
    if matrix.get("source_pins", {}).get("unique_files") != 91 or matrix.get("source_pins", {}).get("pre_mid_post_consistent") is not True:
        raise RuntimeError("DRILL_MATRIX_SOURCE_PIN_COUNTS_MISMATCH")
    rows = matrix.get("rows", [])
    if len(rows) != 6 or {r.get("scenario_id") for r in rows} != {f"E6-DR-{i:02d}" for i in range(1, 7)}:
        raise RuntimeError("DRILL_MATRIX_ROW_SET_MISMATCH")

    drill_rows = []
    for row in rows:
        er = row.get("E4C_receipt", {})
        receipt_path = resolve_project_relative_file(root, er.get("path", ""), f"E4C_RECEIPT:{row.get('scenario_id')}")
        if not receipt_path.is_file():
            raise RuntimeError(f"DRILL_E4C_RECEIPT_MISSING:{row.get('scenario_id')}:{er.get('path')}")
        # Only the small E4C JSON receipt is rehashed. No media or nested source files are read/rehash-captured.
        actual_bytes = receipt_path.stat().st_size
        actual_sha = sha256_file(receipt_path)
        if actual_bytes != er.get("bytes") or actual_sha != er.get("sha256"):
            raise RuntimeError(f"DRILL_E4C_RECEIPT_PIN_MISMATCH:{row.get('scenario_id')}")
        e4c = read_json(receipt_path)
        if e4c.get("status") != "PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION":
            raise RuntimeError(f"DRILL_E4C_STATUS_MISMATCH:{row.get('scenario_id')}")
        if e4c.get("family") != row.get("family") or e4c.get("tier") != row.get("tier"):
            raise RuntimeError(f"DRILL_E4C_SELECTOR_IDENTITY_MISMATCH:{row.get('scenario_id')}")
        if row.get("source_pins", {}).get("unique_files") != 91 or row.get("source_pins", {}).get("historical_nested_checks_passed") != 280 or row.get("source_pins", {}).get("pre_mid_post_equal") is not True:
            raise RuntimeError(f"DRILL_ROW_SOURCE_RECONCILIATION_MISMATCH:{row.get('scenario_id')}")
        if row.get("media_rehash_current_run") != "NOT_PERFORMED_REUSED_HISTORIC_HYDRATION_1680_PASS":
            raise RuntimeError(f"DRILL_ROW_MEDIA_REHASH_POLICY_MISMATCH:{row.get('scenario_id')}")
        if row.get("e6_disposition") != "REUSE_CANDIDATE_READY_FOR_FROZEN_SMOKE18_MATRIX_NOT_E6_ACCEPTED":
            raise RuntimeError(f"DRILL_ROW_E6_DISPOSITION_MISMATCH:{row.get('scenario_id')}")
        if row.get("visual_audio_review") != "E4C_OPERATOR_APPROVED_REUSED_NOT_REPEATED":
            raise RuntimeError(f"DRILL_ROW_HUMAN_REVIEW_REUSE_MISMATCH:{row.get('scenario_id')}")
        drill_rows.append({
            "scenario_id": row["scenario_id"], "family": row["family"], "tier": row["tier"],
            "profile": row["profile"], "e4c_receipt_path": er["path"], "e4c_receipt_bytes": actual_bytes,
            "e4c_receipt_sha256": actual_sha, "historical_source_pin_files": 91,
            "historical_nested_checks": 280, "media_rehash_this_run": False,
            "reuse_disposition": row["e6_disposition"], "operator_review": row["visual_audio_review"],
        })

    hydration, hydration_pin = load_pinned_json(root, HYDRATION_REPORT, HYDRATION_REPORT_SHA256, "HYDRATION_V2_REPORT")
    hydration_state = validate_hydration_v2_state(hydration)

    return {
        "g1_lseq": {"receipt": g1_pin, "report": g1_report_pin, "run_id": g1.get("run_id"), "selector_count": g1.get("selector_count"), "source_png_frames": g1.get("source_png_frames"), "qimage_compositions": g1.get("qimage_compositions"), "operator_visual_review": "PASS_6_OF_6_RECORDED_IN_CURRENT_AUTHORITY"},
        "g2_challenge": {"receipt": g2_pin, "report": g2_report_pin, "run_id": g2.get("run_id"), "status": g2.get("status"), "nested_probes": 18, "authorization_consumed": True},
        "drill_readback": {"receipt": drill_rb_pin, "report": drill_rb_report_pin, "run_id": drill_rb.get("run_id"), "rows": 6, "unique_source_pin_files": 91, "historical_nested_checks": 1680},
        "drill_prepare": {"receipt": prep_receipt_pin, "report": prep_report_identity, "matrix": matrix_pin, "run_id": prep_receipt.get("run_id")},
        "drill_reuse_rows": drill_rows,
        "hydration_v2": {"report": hydration_pin, **hydration_state},
        "scope_note": "Only historical receipt JSON files were rehashed; no E4C media or its 91-file source tree was rehashed.",
    }


def verify_source_pins(root: Path) -> dict[str, Any]:
    pins = []
    for rel, expected in SOURCE_PINS.items():
        path = root / Path(rel)
        pins.append(assert_hash(path, expected, f"SOURCE:{rel}"))
    return {"status": "PASS", "count": len(pins), "pins": pins}


def make_request(family: str, run_id: str) -> dict[str, Any]:
    spec = FAMILIES[family]
    selector = {"content_type": spec["content_type"], "family_id": spec["family_id"]}
    selector[spec["selector_key"]] = spec["selector"]
    request_id = f"G3CLI_{run_id}_{family.upper()}"
    return {
        "schema": "C11-D-D9.9-UNIVERSAL-PRODUCER-REQUEST-V1",
        "schema_version": "1.0",
        "request_id": request_id,
        "mode": spec["mode"],
        "selection": selector,
        "seed": spec["seed"],
        "music_seed": spec["music_seed"],
        "delivery_profile_id": "REVIEW_720",
        "presentation_profile_id": spec["profile_id"],
        "variation_index": 0,
        "audio_enabled": True,
        "personalization_enabled": False,
        "editorial_profile": {},
        "production_override": {},
        "provenance": {"source_revision": "G3_NO_MEDIA_PLAN_READBACK_V1", "request_origin": "CLI"},
    }


def run_process(argv: list[str], cwd: Path, timeout_seconds: int) -> dict[str, Any]:
    # Separate streams; no shell; one child at a time; actual exit code is authoritative.
    try:
        cp = subprocess.run(
            argv, cwd=str(cwd), shell=False, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout_seconds, check=False,
        )
        return {"exit_code": cp.returncode, "stdout": cp.stdout, "stderr": cp.stderr, "argv": argv, "timeout_seconds": timeout_seconds, "timed_out": False}
    except subprocess.TimeoutExpired as exc:
        def _decode(value: Any) -> str:
            if value is None:
                return ""
            if isinstance(value, bytes):
                return value.decode("utf-8", errors="replace")
            return str(value)
        return {"exit_code": 124, "stdout": _decode(exc.stdout), "stderr": _decode(exc.stderr), "argv": argv, "timeout_seconds": timeout_seconds, "timed_out": True}


def _all_values_with_key(obj: Any, key_suffix: str) -> list[Any]:
    found: list[Any] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == key_suffix:
                found.append(v)
            found.extend(_all_values_with_key(v, key_suffix))
    elif isinstance(obj, list):
        for v in obj:
            found.extend(_all_values_with_key(v, key_suffix))
    return found


def _require_false_paths(obj: dict[str, Any], keys: tuple[str, ...], label: str) -> None:
    for key in keys:
        vals = _all_values_with_key(obj, key)
        if any(v is not False and v is not None for v in vals):
            raise RuntimeError(f"SIDE_EFFECT_FLAG_NOT_FALSE:{label}:{key}")


def _require_no_identity_values(obj: dict[str, Any], keys: tuple[str, ...], label: str) -> None:
    for key in keys:
        vals = _all_values_with_key(obj, key)
        if any(value not in (None, False, "", 0) for value in vals):
            raise RuntimeError(f"UNEXPECTED_IDENTITY_VALUE:{label}:{key}")


def validate_cli_pair(family: str, request: dict[str, Any], d9: dict[str, Any], e1: dict[str, Any], planned_root: Path) -> dict[str, Any]:
    spec = FAMILIES[family]
    request_id = request["request_id"]
    if d9.get("status") != "PLANNED":
        raise RuntimeError(f"D9_STATUS_NOT_PLANNED:{family}:{d9.get('status')}")
    if e1.get("status") != "PASS_E1_PREPARATION_ONLY":
        raise RuntimeError(f"E1_STATUS_NOT_PREPARE_ONLY:{family}:{e1.get('status')}")
    intent = e1.get("intent", {})
    validation = e1.get("validation", {})
    if validation.get("valid") is not True or validation.get("status") != "PASS_E1_PREPARATION_ONLY" or validation.get("media_created") is not False or validation.get("renderer") is not False:
        raise RuntimeError(f"E1_VALIDATION_FAILED:{family}")
    if intent.get("request_origin") != "CLI":
        raise RuntimeError(f"E1_ORIGIN_NOT_CLI:{family}:{intent.get('request_origin')}")
    if intent.get("request", {}).get("request_id") != request_id or d9.get("canonical_request", {}).get("request_id") != request_id:
        raise RuntimeError(f"REQUEST_ID_MISMATCH:{family}")
    identity = intent.get("identity", {})
    for field in ("request_hash", "editorial_hash", "plan_hash"):
        if not identity.get(field) or identity.get(field) != d9.get(field):
            raise RuntimeError(f"D9_E1_IDENTITY_DIVERGENCE:{family}:{field}")
    canonical = d9.get("canonical_request", {})
    e1_request = intent.get("request", {})
    d9_plan = d9.get("plan", {})
    expected_mode = spec["mode"]
    if request.get("mode") != expected_mode or canonical.get("mode") != expected_mode or e1_request.get("mode") != expected_mode or d9_plan.get("mode") != expected_mode:
        raise RuntimeError(f"MODE_BINDING_MISMATCH:{family}")
    expected_selection = {
        "content_type": spec["content_type"],
        "family_id": spec["family_id"],
        spec["selector_key"]: spec["selector"],
    }
    actual_sel = canonical.get("selection", {})
    for field, value in expected_selection.items():
        if actual_sel.get(field) != value:
            raise RuntimeError(f"CANONICAL_SELECTOR_MISMATCH:{family}:{field}:{actual_sel.get(field)}")
    if d9.get("plan", {}).get("selection", {}).get("family_id") != spec["family_id"]:
        raise RuntimeError(f"PLAN_FAMILY_MISMATCH:{family}")
    if canonical.get("seed") != spec["seed"] or canonical.get("music_seed") != spec["music_seed"] or spec["seed"] == spec["music_seed"]:
        raise RuntimeError(f"SEED_DOMAIN_MISMATCH:{family}")
    if canonical.get("personalization_enabled") is not False or canonical.get("audio_enabled") is not True:
        raise RuntimeError(f"REQUEST_GOVERNANCE_MISMATCH:{family}")
    if canonical.get("delivery_profile_id") != "REVIEW_720" or canonical.get("presentation_profile_id") != spec["profile_id"]:
        raise RuntimeError(f"DELIVERY_OR_PRESENTATION_PROFILE_MISMATCH:{family}")
    expected_editorial = {"title", "subtitle", "call_to_action", "language"}
    if family == "challenge":
        expected_editorial |= {"player_name", "challenge_label"}
    editorial = intent.get("editorial", {})
    if set(editorial) != expected_editorial or any(v != "UNKNOWN" for v in editorial.values()):
        raise RuntimeError(f"EDITORIAL_UNKNOWN_BLANK_SEMANTICS_MISMATCH:{family}")
    if intent.get("seed_domains", {}).get("independent_domains") is not True or intent.get("seed_domains", {}).get("cross_domain_sharing") != "FORBIDDEN":
        raise RuntimeError(f"SEED_DOMAIN_GOVERNANCE_MISMATCH:{family}")
    if intent.get("seed_domains", {}).get("gameplay", {}).get("value") != spec["seed"] or intent.get("seed_domains", {}).get("music", {}).get("value") != spec["music_seed"]:
        raise RuntimeError(f"E1_SEED_DOMAIN_VALUE_MISMATCH:{family}")
    if intent.get("family_adapter", {}).get("status") != "NOT_CONNECTED_E1" or intent.get("family_adapter", {}).get("renderer_input_emitted") is not False:
        raise RuntimeError(f"E1_ADAPTER_FAIL_CLOSED_CONTRACT_MISMATCH:{family}")
    boundary = intent.get("execution_boundary", {})
    expected_boundary = {
        "d4_8": "BLOCKED", "dispatch_authorized": False, "media_created": False,
        "production_execution": False, "release_authority": "NONE", "renderer_activation": False,
        "renderer_dispatch_invoked": False, "renderer_input_emitted": False,
    }
    if boundary != expected_boundary:
        raise RuntimeError(f"E1_EXECUTION_BOUNDARY_MISMATCH:{family}")
    if d9.get("renderer") is not False or d9.get("execution") is not False or d9.get("release_authority") != "NONE":
        raise RuntimeError(f"D9_EXECUTION_BOUNDARY_MISMATCH:{family}")
    forbidden_true_flags = (
        "renderer_activation", "production_execution", "renderer_dispatch_invoked", "renderer_input_emitted",
        "media_output_created", "media_created", "audio_created", "audio_generated", "engine_invoked",
        "ffmpeg_mux_invoked", "godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "qimage_invoked",
        "launcher_invoked", "dispatch_authorized", "dispatch_invoked", "production_dispatch", "mux_invoked",
        "batch_id_reserved", "batch_id_created", "new_batch_id_consumed", "production_root_created",
    )
    _require_false_paths(d9, forbidden_true_flags, f"D9:{family}")
    _require_false_paths(e1, forbidden_true_flags, f"E1:{family}")
    for label, payload in (("REQUEST", request), ("D9", d9), ("E1", e1)):
        _require_no_identity_values(payload, ("batch_id", "reserved_batch_id", "batch_id_value"), f"{label}:{family}")
    if planned_root.exists():
        raise RuntimeError(f"PLANNED_PRODUCTION_ROOT_WAS_CREATED:{family}:{planned_root}")

    music = intent.get("music_contract", {})
    if music.get("music_seed") != spec["music_seed"] or music.get("music_seed_field") != "request.music_seed":
        raise RuntimeError(f"MUSIC_CONTRACT_SEED_MISMATCH:{family}")
    if music.get("audio_created") is not False or music.get("engine_invoked") is not False or music.get("ffmpeg_mux_invoked") is not False or music.get("dispatch_authorized") is not False:
        raise RuntimeError(f"MUSIC_SIDE_EFFECT_FLAG_MISMATCH:{family}")

    bridge_hash = d9.get("bridge_planning_record", {}).get("record_hash")
    envelope_hash = d9.get("d_only_adapter_envelope", {}).get("envelope_hash")
    if not bridge_hash or not envelope_hash:
        raise RuntimeError(f"D9_BRIDGE_OR_ENVELOPE_MISSING:{family}")
    if family in ("loop", "drill"):
        d9_prep = intent.get("d9_boundary_preparation", {})
        if d9_prep.get("bridge_planning_record", {}).get("record_hash") != bridge_hash:
            raise RuntimeError(f"E1_D9_BRIDGE_RECORD_HASH_MISMATCH:{family}")
        if d9_prep.get("d_only_adapter_envelope", {}).get("envelope_hash") != envelope_hash:
            raise RuntimeError(f"E1_D9_ENVELOPE_HASH_MISMATCH:{family}")

    family_facts: dict[str, Any] = {}
    if family == "challenge":
        if music.get("route") != "D3_V5_CHALLENGE_8BIT_PLANNING_BINDING_ONLY" or music.get("style_profile", {}).get("profile_id") != "challenge_8bit_v1":
            raise RuntimeError("CHALLENGE_NATIVE_MUSIC_PLANNING_ROUTE_MISMATCH")
        consumed = intent.get("editorial_field_consumption", {})
        if any(v.get("consumer_status") != "NOT_CONSUMED_E1" for v in consumed.values()):
            raise RuntimeError("CHALLENGE_EDITORIAL_FIELDS_WERE_NOT_LEFT_UNCONSUMED_E1")
        family_facts = {"family_route": music.get("route"), "music_profile": music.get("style_profile", {}).get("profile_id"), "fields": "UNKNOWN; E2 target; personalization disabled"}
    elif family == "loop":
        d9_prep = intent["d9_boundary_preparation"]
        stage = d9_prep.get("loop_family_stage_contract", {})
        if stage.get("status") != "FAMILY_BOUND_PREPARATION_NOT_DISPATCHABLE":
            raise RuntimeError("LOOP_FAMILY_STAGE_STATUS_MISMATCH")
        identity2 = stage.get("content_identity", {})
        if identity2.get("family_id") != "c11c_fractal_bloom_v1" or identity2.get("grammar_id") != "radial_bloom":
            raise RuntimeError("LOOP_FAMILY_GRAMMAR_BINDING_MISMATCH")
        composition = stage.get("composition", {})
        canvas = composition.get("canvas", {})
        if (canvas.get("width"), canvas.get("height"), composition.get("delivery_fps"), composition.get("delivery_profile_id")) != (720, 1280, 30, "REVIEW_720"):
            raise RuntimeError("LOOP_COMPOSITION_PROFILE_MISMATCH")
        if composition.get("frame_order") != "IDENTITY_NO_RESAMPLING" or composition.get("source_frame_transform", {}).get("temporal_resampling") is not False:
            raise RuntimeError("LOOP_IDENTITY_TIMEBASE_CONTRACT_MISMATCH")
        if stage.get("family_visual_stage", {}).get("frozen_c11c_music_profile_id") != "ORGANIC_BLOOM" or stage.get("family_visual_stage", {}).get("launcher_execution") is not False or stage.get("family_visual_stage", {}).get("audio_switch") != "-NoSound":
            raise RuntimeError("LOOP_C11C_FAMILY_MUSIC_OR_NO_SOUND_BOUNDARY_MISMATCH")
        editorial_fields = stage.get("editorial", {}).get("fields", [])
        if len(editorial_fields) != 3 or any(x.get("value") != "UNKNOWN" or x.get("visible") is not False or x.get("visibility_window") is not None or x.get("empty_or_unknown_rule") != "SUPPRESS_FIELD_NO_WINDOW" for x in editorial_fields):
            raise RuntimeError("LOOP_EDITORIAL_UNKNOWN_SUPPRESSION_MISMATCH")
        audio = stage.get("audio_delivery_envelope", {})
        if any(audio.get(k) is not False for k in ("audio_asset_selected", "audio_generated", "audio_payload_materialized", "d3_v5_invoked", "mux_invoked", "pcm_samples_emitted")):
            raise RuntimeError("LOOP_AUDIO_DELIVERY_OUT_OF_SCOPE_MISMATCH")
        family_facts = {"family_id": identity2.get("family_id"), "grammar_id": identity2.get("grammar_id"), "layout": "720x1280@30; identity/no resampling", "native_music_profile": "ORGANIC_BLOOM", "editorial": "UNKNOWN suppressed; no visibility window", "audio": "not selected/generated/materialized"}
    else:
        d9_prep = intent["d9_boundary_preparation"]
        stage = d9_prep.get("drill_family_stage_contract", {})
        if stage.get("status") != "DRILL_FAMILY_BOUND_PREPARATION_NOT_DISPATCHABLE":
            raise RuntimeError("DRILL_FAMILY_STAGE_STATUS_MISMATCH")
        music_route = stage.get("native_family_music", {})
        if music_route.get("route") != "PRESERVE_EXISTING_C11C_FAMILY_MUSIC_V4" or music_route.get("profile_id") != "FLOWING_VECTOR" or music_route.get("request_music_seed_field") != "request.music_seed":
            raise RuntimeError("DRILL_NATIVE_C11C_MUSIC_ROUTE_MISMATCH")
        phase = stage.get("phase_and_end_cta_contract", {})
        if phase.get("status") != "SOURCE_BOUND_NATIVE_PHASES_PRESERVED_NO_VISUAL_CONSUMPTION":
            raise RuntimeError("DRILL_PHASE_END_CTA_CONTRACT_MISMATCH")
        if phase.get("end_cta_precedence", {}).get("native_cta_header_authoritative") is not True or phase.get("end_cta_precedence", {}).get("d_adapter_may_override_native_cta") is not False:
            raise RuntimeError("DRILL_NATIVE_END_CTA_PRECEDENCE_MISMATCH")
        visual = stage.get("family_visual_stage", {})
        if visual.get("launcher_execution") is not False or visual.get("audio_switch") != "-NoSound" or visual.get("music_seed_passed_to_visual_launcher") is not False:
            raise RuntimeError("DRILL_VISUAL_STAGE_SIDE_EFFECT_BOUNDARY_MISMATCH")
        family_facts = {"family_id": "tracking", "variant": "tier-2", "native_music_route": music_route.get("route"), "music_profile": music_route.get("profile_id"), "phase_contract": phase.get("status"), "native_end_cta_authoritative": True, "launcher": "not invoked"}

    return {
        "family": family, "request_id": request_id,
        "request_hash": identity["request_hash"], "editorial_hash": identity["editorial_hash"],
        "plan_hash": identity["plan_hash"], "intent_hash": identity.get("intent_hash"),
        "d9_bridge_record_hash": bridge_hash, "d9_adapter_envelope_hash": envelope_hash,
        "gameplay_seed": spec["seed"], "music_seed": spec["music_seed"],
        "request_origin": "CLI", "e1_status": e1["status"], "d9_status": d9["status"],
        "family_contract": family_facts, "planned_production_root_created": False,
    }


def run_tests(root: Path, stage: Path) -> dict[str, Any]:
    test_file = root / "tests/c11e/test_g3_cli_plan_readback_v1.py"
    if not test_file.is_file():
        raise RuntimeError("G3_TEST_FILE_MISSING")
    results = {}
    commands = {
        "direct": [sys.executable, "-B", str(test_file)],
        "discover": [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(test_file.parent), "-p", test_file.name, "-v"],
    }
    for key, argv in commands.items():
        cp = run_process(argv, root, 120)
        (stage / f"selftest_{key}.stdout.txt").write_text(cp["stdout"], encoding="utf-8")
        (stage / f"selftest_{key}.stderr.txt").write_text(cp["stderr"], encoding="utf-8")
        if cp["exit_code"] != 0:
            reason = "TIMEOUT" if cp.get("timed_out") else "EXIT"
            raise RuntimeError(f"G3_SELF_TEST_{key.upper()}_FAILED:{reason}:{cp['exit_code']}")
        output = cp["stdout"] + "\n" + cp["stderr"]
        if "OK" not in output or "Ran " not in output:
            raise RuntimeError(f"G3_SELF_TEST_{key.upper()}_SUMMARY_MISSING")
        results[key] = {"exit_code": cp["exit_code"], "summary": next((line.strip() for line in output.splitlines() if line.strip().startswith("Ran ")), "Ran tests (summary parsed)"), "status": "PASS"}
    return results



def run_cli_pairs(root: Path, run_id: str, stage: Path, run_root: Path) -> list[dict[str, Any]]:
    """Execute one D9 plan plus one E1 PREPARE_ONLY readback per family, sequentially."""
    e1_cli = root / "c11c-suite/c11c-producer/c11e_production_cli.py"
    d9_cli = root / "tools/c11d/d9/universal_producer_cli.py"
    family_results = []
    for family in ("challenge", "loop", "drill"):
        request = make_request(family, run_id)
        request_path = stage / f"{family}.request.json"
        d9_path = stage / f"{family}.d9.json"
        e1_path = stage / f"{family}.e1.json"
        write_json(request_path, request)
        planned_root = root / "artifacts/production/c11e" / request["request_id"]
        production_parent = root / "artifacts/production/c11e"
        nearest_existing = production_parent
        while not nearest_existing.exists() and nearest_existing != root:
            nearest_existing = nearest_existing.parent
        if has_reparse_component(nearest_existing):
            raise RuntimeError(f"PRODUCTION_PARENT_REPARSE_REJECTED:{family}:{nearest_existing}")
        if planned_root.exists():
            raise RuntimeError(f"PLANNED_PRODUCTION_ROOT_COLLISION:{family}:{planned_root}")
        # The argv list intentionally contains only plan/readback flags; no execution mode is passed.
        d9_argv = [sys.executable, "-B", str(d9_cli), "--request", str(request_path), "--output", str(d9_path)]
        d9_run = run_process(d9_argv, root, 180)
        (stage / f"{family}.d9.stdout.txt").write_text(d9_run["stdout"], encoding="utf-8")
        (stage / f"{family}.d9.stderr.txt").write_text(d9_run["stderr"], encoding="utf-8")
        if d9_run["exit_code"] != 0 or not d9_path.is_file():
            reason = "TIMEOUT" if d9_run.get("timed_out") else "EXIT_OR_MISSING_RESULT"
            raise RuntimeError(f"D9_CLI_FAILED:{family}:{reason}:exit={d9_run['exit_code']}:stderr={d9_run['stderr'][-2000:]}")
        d9 = read_json(d9_path)
        e1_argv = [sys.executable, "-B", str(e1_cli), "--request", str(request_path), "--origin", "CLI", "--output", str(e1_path)]
        e1_run = run_process(e1_argv, root, 180)
        (stage / f"{family}.e1.stdout.txt").write_text(e1_run["stdout"], encoding="utf-8")
        (stage / f"{family}.e1.stderr.txt").write_text(e1_run["stderr"], encoding="utf-8")
        if e1_run["exit_code"] != 0 or not e1_path.is_file():
            reason = "TIMEOUT" if e1_run.get("timed_out") else "EXIT_OR_MISSING_RESULT"
            raise RuntimeError(f"E1_CLI_FAILED:{family}:{reason}:exit={e1_run['exit_code']}:stderr={e1_run['stderr'][-2000:]}")
        e1 = read_json(e1_path)
        readback = validate_cli_pair(family, request, d9, e1, planned_root)
        if planned_root.exists():
            raise RuntimeError(f"PRODUCTION_ROOT_CREATED_AFTER_PLAN:{family}:{planned_root}")
        evidence_dir = run_root / "families" / family
        evidence_dir.mkdir(parents=True, exist_ok=False)
        for src, dst_name in (
            (request_path, "request.json"), (d9_path, "d9_result.json"), (e1_path, "e1_result.json"),
            (stage / f"{family}.d9.stdout.txt", "d9.stdout.txt"), (stage / f"{family}.d9.stderr.txt", "d9.stderr.txt"),
            (stage / f"{family}.e1.stdout.txt", "e1.stdout.txt"), (stage / f"{family}.e1.stderr.txt", "e1.stderr.txt"),
        ):
            shutil.copyfile(src, evidence_dir / dst_name)
        family_results.append(readback)
    return family_results

def verify_g3_not_previously_run(root: Path) -> dict[str, Any]:
    base = root / "artifacts/tests/c11e/g3_cli_plan_readbacks"
    if not base.exists():
        return {"available": True, "prior_receipts": 0, "lock": False}
    if has_reparse_component(base):
        raise RuntimeError("G3_EVIDENCE_PARENT_REPARSE_REJECTED")
    lock_path = base / "G3_CLI_PLAN_READBACK.ONE_SHOT.lock"
    if lock_path.exists():
        raise RuntimeError("G3_ONE_SHOT_LOCK_ALREADY_EXISTS_REVIEW_REQUIRED")
    prior_run_entries = list(base.glob("G3CLI_*"))
    if prior_run_entries:
        raise RuntimeError(f"G3_PRIOR_RUN_DIRECTORY_EXISTS_REVIEW_REQUIRED:{len(prior_run_entries)}")
    prior_receipts = list(base.glob("G3CLI_*/C11E_E6_G3_CLI_PLAN_READBACK_RECEIPT_V1.json"))
    if prior_receipts:
        raise RuntimeError(f"G3_PRIOR_RUN_EVIDENCE_EXISTS_REVIEW_REQUIRED:{len(prior_receipts)}")
    return {"available": True, "prior_receipts": 0, "prior_run_directories": 0, "lock": False}


def acquire_one_shot_lock(base: Path, run_id: str) -> Path:
    if not base.is_dir() or has_reparse_component(base):
        raise RuntimeError("G3_ONE_SHOT_BASE_MISSING_OR_REPARSE")
    lock_path = base / "G3_CLI_PLAN_READBACK.ONE_SHOT.lock"
    if lock_path.exists():
        raise RuntimeError("G3_ONE_SHOT_LOCK_ALREADY_EXISTS_REVIEW_REQUIRED")
    prior_run_entries = list(base.glob("G3CLI_*"))
    if prior_run_entries:
        raise RuntimeError(f"G3_PRIOR_RUN_DIRECTORY_EXISTS_REVIEW_REQUIRED:{len(prior_run_entries)}")
    prior_receipts = list(base.glob("G3CLI_*/C11E_E6_G3_CLI_PLAN_READBACK_RECEIPT_V1.json"))
    if prior_receipts:
        raise RuntimeError(f"G3_PRIOR_RUN_EVIDENCE_EXISTS_REVIEW_REQUIRED:{len(prior_receipts)}")
    lock_data = f"{run_id}\n{datetime.now(timezone.utc).isoformat()}\n".encode("ascii")
    lock_fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        os.write(lock_fd, lock_data)
        os.fsync(lock_fd)
    finally:
        os.close(lock_fd)
    return lock_path


def atomic_write_receipt(run_root: Path, receipt: dict[str, Any]) -> tuple[Path, str]:
    out = run_root / "C11E_E6_G3_CLI_PLAN_READBACK_RECEIPT_V1.json"
    data = canonical_json_bytes(receipt)
    tmp = out.with_suffix(out.suffix + ".tmp")
    with tmp.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, out)
    digest = sha256_file(out)
    sidecar = Path(str(out) + ".sha256")
    sidecar_tmp = sidecar.with_suffix(sidecar.suffix + ".tmp")
    with sidecar_tmp.open("xb") as f:
        f.write(f"{digest}  {out.name}\n".encode("ascii"))
        f.flush()
        os.fsync(f.fileno())
    os.replace(sidecar_tmp, sidecar)
    if sidecar.read_text(encoding="ascii").strip() != f"{digest}  {out.name}":
        raise RuntimeError("G3_RECEIPT_SIDECAR_POSTIMAGE_MISMATCH")
    return out, digest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C11-E G3 no-media CLI plan/readback runner")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--preflight-only", action="store_true", help="Read-only verify G0, reuse evidence and live source pins; execute no CLI processes.")
    parser.add_argument("--package-zip-sha256", default="", help="Pinned delivery ZIP SHA-256, required for the one-shot G3 run.")
    parser.add_argument("--launcher-sha256", default="", help="Pinned one-shot launcher SHA-256, required for the one-shot G3 run.")
    args = parser.parse_args(argv)
    raw_root = Path(os.path.abspath(args.project_root))
    if has_reparse_component(raw_root):
        raise SystemExit("ACTIVE_CHECKOUT_REPARSE_COMPONENT_REJECTED")
    root = raw_root.resolve(strict=True)
    if root != Path(EXPECTED_PROJECT_ROOT):
        # On Windows the Path comparison is exact; the supported checkout path is fixed by project governance.
        if os.name != "nt" or str(root).lower() != EXPECTED_PROJECT_ROOT.lower():
            raise SystemExit("ACTIVE_CHECKOUT_PATH_MISMATCH")
    if sys.version_info[:3] != (3, 13, 14):
        raise SystemExit(f"PYTHON_3_13_14_REQUIRED: actual={sys.version.split()[0]}")
    if args.preflight_only:
        try:
            source = verify_source_pins(root)
            reused = verify_reused_evidence(root)
            g0 = verify_g0(root)
            one_shot = verify_g3_not_previously_run(root)
            print("G3_PREFLIGHT=PASS/READ_ONLY")
            print("G3_ONE_SHOT_AVAILABLE=TRUE; PRIOR_RUNS=0")
            print("G0_A3=PASS/ACTIVE_CHECKOUT")
            print("G1_LSEQ=PASS/REUSED_NO_RERUN")
            print("G2_CHALLENGE=PASS/REUSED_NO_RERUN")
            print("DRILL_REUSE=PASS/6_ROWS/91_SOURCE_PINS/1680_HISTORICAL_CHECKS")
            print(f"ACTIVE_SOURCE_PINS=PASS/{source['count']}")
            print(f"HYDRATION_V2=BLOCKED_1801_OF_1803; CH004_NO_AUTO_WAIVER={reused['hydration_v2']['no_auto_waiver']}")
            print("CLI_PROCESSES=0; MEDIA_REHASH=0; MEDIA_CREATED=FALSE")
            print("E6_ACCEPTED=0/18; RELEASE_AUTHORITY=NONE")
            return 0
        except Exception as exc:
            print(f"G3_PREFLIGHT=BLOCKED:{type(exc).__name__}:{exc}")
            return 2

    try:
        delivery_provenance = validate_delivery_provenance(args.package_zip_sha256, args.launcher_sha256)
    except Exception as exc:
        raise SystemExit(str(exc))

    base = root / "artifacts/tests/c11e/g3_cli_plan_readbacks"
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    evidence_parent = root / "artifacts/tests/c11e"
    if not evidence_parent.is_dir() or has_reparse_component(evidence_parent):
        raise SystemExit(f"G3_EVIDENCE_PARENT_MISSING_OR_REPARSE:{evidence_parent}")
    if base.exists() and has_reparse_component(base):
        raise SystemExit("G3_EVIDENCE_PARENT_REPARSE_REJECTED")
    run_root = base / ("G3CLI_" + run_id)
    if run_root.exists():
        raise SystemExit("G3_RUN_ROOT_COLLISION")

    receipt: dict[str, Any] = {
        "schema": "C11E-E6-G3-CLI-PLAN-READBACK-RECEIPT-V1",
        "schema_version": "1.0",
        "package_id": PACKAGE_ID,
        "run_id": "G3CLI_" + run_id,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "BLOCKED_PREFLIGHT",
        "scope": "READ_ONLY_DRILL_REUSE_LINKAGE_AND_THREE_FAMILY_CLI_PLAN_READBACK_NO_MEDIA",
        "python": {"version": sys.version.split()[0], "executable": str(Path(sys.executable).resolve())},
        "tool_identity": {
            "runner_path": str(Path(__file__).resolve()), "runner_sha256": sha256_file(Path(__file__).resolve()),
            "test_path": str(root / "tests/c11e/test_g3_cli_plan_readback_v1.py"),
            "test_sha256": sha256_file(root / "tests/c11e/test_g3_cli_plan_readback_v1.py") if (root / "tests/c11e/test_g3_cli_plan_readback_v1.py").is_file() else None,
            "package_id": PACKAGE_ID,
        },
        "delivery_provenance": delivery_provenance,
        "governance": {"e6_accepted": 0, "matrix_frozen": False, "d4_8": "BLOCKED", "e1": "PREPARE_ONLY", "d9_10": "PREPARE_ONLY", "renderer": "OFF", "dispatch": False, "media_created": False, "release_authority": "NONE", "git_checks": "SKIPPED", "commits": "OPERATOR_MANAGED"},
        "side_effects": {"godot_invoked": False, "ffmpeg_invoked": False, "ffprobe_invoked": False, "audio_generated": False, "mux_invoked": False, "renderer_invoked": False, "dispatch_invoked": False, "media_created": False},
        "g0_g1_g2_and_drill_evidence": None,
        "source_pins_before": None,
        "self_tests": None,
        "family_readbacks": [],
        "source_pins_after": None,
        "planned_production_roots_created": [],
        "errors": [],
    }
    stage = None
    try:
        # All historical receipt and source checks happen before a CLI process is started.
        source_before = verify_source_pins(root)
        reused = verify_reused_evidence(root)
        g0 = verify_g0(root)
        receipt["g0_g1_g2_and_drill_evidence"] = {"g0": g0, "reuse": reused}
        receipt["source_pins_before"] = source_before
        base.mkdir(parents=True, exist_ok=True)
        if has_reparse_component(base):
            raise RuntimeError("G3_EVIDENCE_PARENT_REPARSE_REJECTED_AFTER_CREATE")
        verify_g3_not_previously_run(root)
        lock_path = acquire_one_shot_lock(base, run_id)
        receipt["one_shot_lock"] = str(lock_path)
        stage = ensure_external_temp(root, run_id)
        run_root.mkdir(parents=True, exist_ok=False)
        test_results = run_tests(root, stage)
        receipt["self_tests"] = test_results
        self_test_root = run_root / "self_tests"
        self_test_root.mkdir(parents=True, exist_ok=False)
        for test_log in stage.glob("selftest_*.txt"):
            shutil.copyfile(test_log, self_test_root / test_log.name)

        family_results = run_cli_pairs(root, run_id, stage, run_root)
        source_after = verify_source_pins(root)
        before = {x["path"]: x["sha256"] for x in source_before["pins"]}
        after = {x["path"]: x["sha256"] for x in source_after["pins"]}
        if before != after:
            raise RuntimeError("SOURCE_PINS_CHANGED_DURING_G3_READBACK")
        receipt["source_pins_after"] = source_after
        receipt["family_readbacks"] = family_results
        receipt["status"] = "PASS_G3_DRILL_REUSE_LINKED_AND_THREE_FAMILY_CLI_PLAN_READBACKS"
        receipt["next_gate"] = "G3_MATRIX_FREEZE_REVIEW_THEN_G4_SMOKE18_AUTHORITY_PREPARATION"
        receipt["interpretation"] = "All three CLI routes passed plan/readback only. This is not Smoke18 execution or E6 row acceptance. Drill E4C outputs remain reuse candidates, not E6 accepted rows."
        receipt["run_root"] = str(run_root)
        # Persist evidence indices, source pins and receipt as immutable new files.
        write_json(run_root / "G3_DRILL_REUSE_LINKAGE.json", reused["drill_reuse_rows"])
        write_json(run_root / "G3_SOURCE_PINS.json", {"before": source_before, "after": source_after})
        write_json(run_root / "G3_REUSED_EVIDENCE_LINKS.json", reused)
        log_lines = [
            "G3_CLI_PLAN_READBACK=PASS", "DRILL_REUSE_LINKAGE=PASS/6_ROWS/91_SOURCE_PINS/1680_HISTORICAL_CHECKS",
            "G3_FAMILY_READBACKS=PASS/CHALLENGE,LOOP,DRILL", "CLI_PROCESSES=6/SEQUENTIAL",
            "PRODUCTION_ROOTS_CREATED=0", "MEDIA_REHASH=0", "RENDERER=OFF", "DISPATCH=OFF", "MEDIA=OFF",
            "E6_ACCEPTED=0/18", "RELEASE_AUTHORITY=NONE",
        ]
        (run_root / "G3_CLI_PLAN_READBACK.log").write_text("\n".join(log_lines) + "\n", encoding="utf-8")
        receipt_path, receipt_sha = atomic_write_receipt(run_root, receipt)
        print(f"G3_DRILL_REUSE_LINKAGE=PASS/6_ROWS/91_FILES/1680_CHECKS")
        print(f"G3_CLI_SELF_TESTS=PASS/DIRECT_AND_DISCOVERY")
        print("G3_CLI_READBACK=PASS/CHALLENGE,LOOP,DRILL")
        print("G3_CLI_PROCESSES=6/SEQUENTIAL; TIMEOUT=180S_EACH; SHELL=FALSE")
        print("G3_SOURCE_PINS=PASS/BEFORE_AFTER_STABLE")
        print("PRODUCTION_ROOTS_CREATED=0; MEDIA_REHASH=0; MEDIA_CREATED=FALSE")
        print(f"G3_STATUS={receipt['status']}")
        print(f"G3_DELIVERY_PACKAGE_SHA256={delivery_provenance['package_zip_sha256']}")
        print(f"G3_DELIVERY_LAUNCHER_SHA256={delivery_provenance['launcher_sha256']}")
        print(f"RECEIPT={receipt_path}")
        print(f"RECEIPT_SHA256={receipt_sha}")
        print(f"RUN_ROOT={run_root}")
        print("NEXT_GATE=G3_MATRIX_FREEZE_REVIEW_THEN_G4_SMOKE18_AUTHORITY_PREPARATION")
        shutil.rmtree(stage)
        print("TEMP_STAGE_CLEANUP=PASS")
        return 0
    except Exception as exc:
        receipt["status"] = "BLOCKED_OR_FATAL_G3_NO_MEDIA"
        receipt["errors"].append(f"{type(exc).__name__}: {exc}")
        receipt["failure_temp_stage"] = str(stage) if stage else None
        receipt["run_root"] = str(run_root) if run_root.exists() else None
        if run_root.exists():
            try:
                atomic_write_receipt(run_root, receipt)
            except Exception:
                pass
            (run_root / "G3_FATAL.log").write_text(receipt["errors"][-1] + "\n", encoding="utf-8")
        print(f"G3_STATUS=BLOCKED_OR_FATAL_G3_NO_MEDIA")
        print(f"G3_ERROR={type(exc).__name__}: {exc}")
        print(f"PRESERVE_TEMP_STAGE={stage}")
        print(f"PRESERVE_RUN_ROOT={run_root if run_root.exists() else 'NOT_CREATED'}")
        print("DO_NOT_RETRY_OR_RERUN_WITHOUT_REVIEW=TRUE")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
