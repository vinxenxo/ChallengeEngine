#!/usr/bin/env python3
"""C11DE H1 V2 R4.3 — six-selector Challenge C-launcher hardening, PREPARE_ONLY.

This candidate consumes the five already-accepted H3 metadata preparations and
creates only the missing CH004 E1/envelope metadata in memory. It derives six
R4.3 bounded launchers from the existing C launcher. It never invokes a process,
creates media, or creates runtime authorization. Every generated launcher is
blocked until a separate Smoke18 policy-resolution record and exact SHA-bound
runtime authorization exist.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[3]
ACTIVE_PROJECT_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
MATRIX_REL = "tools/c11d/e6/fixtures/smoke18_h3/C11DE_H3_CHALLENGE_PREPARE_MATRIX_V1.json"
H1_R3_REL = "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py"
H1_R3_SHA = "2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c"
H1_R42_REL = "tools/c11d/e6/c11de_challenge_c_factory_h1_v2_r4_2.py"
H1_R42_SHA = "9a9f34dd5a5707fb71a2b0654796d24898bb90abd4a48548a5d26b65179c1069"
CHVIS210_POLICY_REL = "definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json"
CHVIS210_POLICY_SHA = "21b7bf7c619454f13db092475b4f79ce7bbd57382f8d1c9986e9e1f9a22e051b"
CHVIS210_GAPS_REL = "definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS210_V1.json"
CHVIS210_GAPS_SHA = "106781ed223b93200a813628129d2a9d1f9fbad87cdb73382cb8f5a5380789ab"
D4_8_REL = "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json"
D4_8_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
C11C_FREEZE_REL = "release/C11C_FREEZE_PACKAGE_MANIFEST.json"
C11C_FREEZE_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
OUTPUT_BASE = "artifacts/tests/c11de_challenge_factory_h1_v2_r4_3"
RUNTIME_OUTPUT_BASE = "artifacts/tests/c11de_challenge_factory_h1_v2_r4_3_runtime"
AUTH_BASE = "artifacts/authorizations/c11de_challenge_h1_v2_r4_3"
POLICY_APPROVAL_REL = "artifacts/authorizations/c11de_smoke18_d9_visual_policy/CHVIS210_APPROVAL_V1.json"
D9_ONE_SHOT_MANIFEST_REL = "artifacts/tests/c11e/e6_d9_silent_video_materialization/SMOKE18_D9_ONE_SHOT_MANIFEST_V1.json"
D9_ONE_SHOT_APPROVAL_REL = "artifacts/authorizations/c11de_smoke18_d9_visual_policy/D9_ONE_SHOT_APPROVAL_V1.json"
AUTH_SCHEMA = "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V3"
POLICY_APPROVAL_SCHEMA = "C11E-SMOKE18-D9-VISUAL-POLICY-APPROVAL-V1"
D9_ONE_SHOT_MANIFEST_SCHEMA = "C11E-SMOKE18-D9-ONE-SHOT-MANIFEST-V1"
D9_ONE_SHOT_APPROVAL_SCHEMA = "C11E-SMOKE18-D9-ONE-SHOT-APPROVAL-V1"
MATRIX_V5_SHA = "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f"
EXPECTED_SMOKE18_ROW_IDS = [
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
    "E6-L-01", "E6-L-02", "E6-L-03", "E6-L-04", "E6-L-05", "E6-L-06",
    "E6-DR-01", "E6-DR-02", "E6-DR-03", "E6-DR-04", "E6-DR-05", "E6-DR-06",
]
EXPECTED_SELECTORS = [
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
    "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
]
FORBIDDEN = {"d3": 0, "audio": 0, "mux": 0, "dispatch": 0, "production": 0}

class R43Error(RuntimeError):
    pass

def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def pretty_json(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")

def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise R43Error(f"JSON_OBJECT_REQUIRED:{path}")
    return value

def safe_file(root: Path, relative: str) -> Path:
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or not relative:
        raise R43Error(f"UNSAFE_RELATIVE_PATH:{relative}")
    p = root.joinpath(*rel.parts)
    if p.is_symlink() or not p.is_file():
        raise R43Error(f"SOURCE_FILE_MISSING_OR_REPARSE:{relative}")
    try:
        p.resolve(strict=True).relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise R43Error(f"SOURCE_ESCAPES_ROOT:{relative}") from exc
    return p

def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise R43Error(f"MODULE_LOAD_FAILED:{path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

def verify_pin(root: Path, relative: str, expected: str) -> dict[str, Any]:
    if len(expected) != 64:
        raise R43Error(f"EXPECTED_SHA256_LENGTH_INVALID:{relative}:{len(expected)}")
    p = safe_file(root, relative)
    actual = sha256_file(p)
    if actual != expected:
        raise R43Error(f"SOURCE_PIN_MISMATCH:{relative}:{actual}:{expected}")
    return {"path": relative, "bytes": p.stat().st_size, "sha256": actual}


def expected_r3_launcher_bytes(root: Path, base_module: Any) -> bytes:
    generated = base_module.derive_c_launcher(root)[0]
    local_literal = base_module._ps_single_quote(str(root.resolve()))
    active_literal = base_module._ps_single_quote(ACTIVE_PROJECT_ROOT)
    text = generated.decode("utf-8-sig")
    if text.count(local_literal) != 1:
        raise R43Error("R3_LAUNCHER_PROJECT_ROOT_LITERAL_CARDINALITY_INVALID")
    text = text.replace(local_literal, active_literal, 1)
    return ("\ufeff" + text if generated.startswith(b"\xef\xbb\xbf") else text).encode("utf-8")

def _get_h3_directory(root: Path, request_id: str) -> Path:
    return root / "artifacts" / "tests" / "c11e" / "c11de_challenge_factory_h1_v2" / request_id

def _verify_h3_prepare(root: Path, row: Mapping[str, Any], base_module: Any) -> dict[str, Any]:
    request_id = str(row["request_id"])
    directory = _get_h3_directory(root, request_id)
    if not directory.is_dir() or directory.is_symlink():
        raise R43Error(f"ACCEPTED_H3_PREPARE_DIRECTORY_MISSING:{request_id}")
    receipt_path = directory / "PREPARE_RECEIPT_V1.json"
    receipt_sha_path = directory / "PREPARE_RECEIPT_V1.json.sha256"
    if not receipt_path.is_file() or not receipt_sha_path.is_file():
        raise R43Error(f"ACCEPTED_H3_PREPARE_RECEIPT_MISSING:{request_id}")
    receipt = read_json(receipt_path)
    receipt_sha = sha256_file(receipt_path)
    sidecar = receipt_sha_path.read_text(encoding="ascii").strip()
    if sidecar != f"{receipt_sha}  PREPARE_RECEIPT_V1.json":
        raise R43Error(f"H3_PREPARE_RECEIPT_SIDECAR_MISMATCH:{request_id}")
    if receipt.get("status") != "PASS_PREPARE_ONLY_RUNTIME_HELD" or receipt.get("request_id") != request_id:
        raise R43Error(f"H3_PREPARE_RECEIPT_STATUS_OR_IDENTITY_MISMATCH:{request_id}")
    if receipt.get("challenge_id") != row.get("selector"):
        raise R43Error(f"H3_PREPARE_RECEIPT_SELECTOR_MISMATCH:{request_id}")
    for member in receipt.get("payload_entries", []):
        p = root / PurePosixPath(str(member["path"]))
        if p.is_symlink() or not p.is_file() or p.stat().st_size != int(member["bytes"]) or sha256_file(p) != member["sha256"]:
            raise R43Error(f"H3_PREPARE_PAYLOAD_MISMATCH:{request_id}:{member.get('path')}")
    e1_path = directory / "E1_INTENT_V1.json"
    envelope_path = directory / "D_EDITORIAL_ENVELOPE_V1.json"
    spec_path = directory / "C_FACTORY_LAUNCH_SPEC_V1.json"
    derived_path = directory / "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1"
    for p in (e1_path, envelope_path, spec_path, derived_path):
        if not p.is_file() or p.is_symlink():
            raise R43Error(f"H3_PREPARE_REQUIRED_MEMBER_MISSING:{request_id}:{p.name}")
    intent = read_json(e1_path)
    envelope = read_json(envelope_path)
    launch_spec = read_json(spec_path)
    e1_sha = sha256_file(e1_path)
    env_sha = sha256_file(envelope_path)
    for member_path, member_sha, member_name in (
        (e1_path, e1_sha, "E1_INTENT_V1.json"),
        (envelope_path, env_sha, "D_EDITORIAL_ENVELOPE_V1.json"),
        (spec_path, sha256_file(spec_path), "C_FACTORY_LAUNCH_SPEC_V1.json"),
        (derived_path, sha256_file(derived_path), "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1"),
    ):
        sidecar_path = member_path.with_name(member_path.name + ".sha256")
        if not sidecar_path.is_file() or sidecar_path.read_text(encoding="ascii").strip() != f"{member_sha}  {member_name}":
            raise R43Error(f"H3_PREPARE_MEMBER_SIDECAR_MISMATCH:{request_id}:{member_name}")
    r3_bytes = derived_path.read_bytes()
    expected_r3 = expected_r3_launcher_bytes(root, base_module)
    if r3_bytes != expected_r3:
        raise R43Error(f"H3_DERIVED_C_LAUNCHER_NOT_CURRENT_R3:{request_id}")
    if launch_spec.get("request_id") != request_id or launch_spec.get("challenge_id") != row.get("selector"):
        raise R43Error(f"H3_LAUNCH_SPEC_IDENTITY_MISMATCH:{request_id}")
    if launch_spec.get("e1_intent_sha256") != intent.get("intent_sha256") or launch_spec.get("envelope_sha256") != env_sha:
        raise R43Error(f"H3_LAUNCH_SPEC_HASH_BINDING_MISMATCH:{request_id}")
    return {
        "request_id": request_id, "selector": row["selector"],
        "intent": intent, "intent_bytes": e1_path.read_bytes(), "intent_sha256": e1_sha,
        "envelope": envelope, "envelope_bytes": envelope_path.read_bytes(), "envelope_sha256": env_sha,
        "r3_launcher_bytes": r3_bytes, "h3_receipt_sha256": receipt_sha,
        "source": "REUSED_ACCEPTED_H3_PREPARE_ONLY_NO_RERUN",
        "h3_directory": directory,
    }

def _prepare_missing_ch004_in_memory(root: Path, row: Mapping[str, Any], base_module: Any) -> dict[str, Any]:
    fixture_path = safe_file(root, str(row["request_path"]))
    if sha256_file(fixture_path) != row["request_sha256"]:
        raise R43Error("CH004_REQUEST_FIXTURE_SHA_MISMATCH")
    # The H3 batch intentionally skipped CH004 because the R4.2 canary exists.
    # Build the Smoke18-specific E1/envelope in memory; do not write H3/R4.2 outputs.
    prepared = base_module.prepare(root, fixture_path, "TEST")
    if prepared["request_id"] != row["request_id"] or prepared["challenge_id"] != row["selector"]:
        raise R43Error("CH004_SMOKE18_REQUEST_IDENTITY_MISMATCH")
    intent_bytes = pretty_json(prepared["intent"])
    env_bytes = prepared["envelope_bytes"]
    return {
        "request_id": prepared["request_id"], "selector": row["selector"],
        "intent": prepared["intent"], "intent_bytes": intent_bytes,
        "intent_sha256": sha256_bytes(intent_bytes),
        "envelope": prepared["envelope"], "envelope_bytes": env_bytes,
        "envelope_sha256": sha256_bytes(env_bytes),
        "r3_launcher_bytes": expected_r3_launcher_bytes(root, base_module),
        "h3_receipt_sha256": None,
        "source": "CH004_SMOKE18_H3_PREPARE_IN_MEMORY_CANARY_NOT_REEXECUTED",
        "h3_directory": None,
    }

def _validate_row_timebase(row: Mapping[str, Any], envelope: Mapping[str, Any]) -> dict[str, Any]:
    tb = envelope.get("source_timebase", {})
    fps = tb.get("fps")
    total = tb.get("total_frames")
    expected_source = int(row["source_frames"])
    expected_delivery = int(row["delivery_frames"])
    if fps != 60 or total != expected_source or total % 2:
        raise R43Error(f"CHALLENGE_SOURCE_TIMEBASE_INVALID:{row['selector']}")
    if expected_delivery * 2 != expected_source:
        raise R43Error(f"CHALLENGE_DELIVERY_FRAME_CARDINALITY_INVALID:{row['selector']}")
    phases = envelope.get("source_phase_ranges")
    if not isinstance(phases, list) or not phases:
        raise R43Error(f"CHALLENGE_PHASE_RANGES_MISSING:{row['selector']}")
    cursor = 0
    phase_audit: list[dict[str, Any]] = []
    for phase in phases:
        start = phase.get("start_frame")
        end = phase.get("end_frame")
        if type(start) is not int or type(end) is not int or start != cursor or end < start or end > total:
            raise R43Error(f"CHALLENGE_PHASE_RANGE_INVALID:{row['selector']}:{phase.get('phase')}")
        if start % 2 or end % 2:
            raise R43Error(f"CHALLENGE_PHASE_BOUNDARY_ODD:{row['selector']}:{phase.get('phase')}")
        phase_audit.append({
            "phase": phase.get("phase"), "source_start_frame": start, "source_end_frame": end,
            "delivery_start_frame": start // 2, "delivery_end_frame": end // 2,
            "source_frames": end - start, "delivery_frames": (end - start) // 2,
            "zero_duration": start == end,
        })
        cursor = end
    if cursor != total:
        raise R43Error(f"CHALLENGE_PHASE_RANGES_DO_NOT_COVER_SOURCE:{row['selector']}")
    if sum(x["delivery_frames"] for x in phase_audit) != expected_delivery:
        raise R43Error(f"CHALLENGE_PHASE_DELIVERY_SUM_MISMATCH:{row['selector']}")
    return {
        "source_fps": 60, "delivery_fps": 30,
        "source_frames": total, "delivery_frames": expected_delivery,
        "candidate_mapping": "source_index=2*output_index",
        "mapping_status": "PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_POLICY_ADOPTED",
        "phase_boundary_audit": phase_audit,
    }

def _transform_r42_launcher(r42_bytes: bytes, request_id: str, policy_sha: str,
                            auth_policy_relative: str = POLICY_APPROVAL_REL) -> tuple[bytes, str]:
    bom = r42_bytes.startswith(b"\xef\xbb\xbf")
    text = r42_bytes.decode("utf-8-sig")
    if "\r\n" not in text or "\n" in text.replace("\r\n", ""):
        raise R43Error("R4_2_DERIVED_LAUNCHER_LINE_ENDINGS_INVALID")
    before = text
    text = text.replace("R4_2", "R4_3")
    text = text.replace("r4_2", "r4_3")
    text = text.replace("AUTHORIZE_C11DE_H1_V2_R4_3_CH004_CANARY_ONLY", "AUTHORIZE_C11DE_H1_V2_R4_3_SMOKE18_CHALLENGE_SELECTOR_ONLY")
    if "CH004_CANARY_ONLY" in text:
        raise R43Error("R4_3_CH004_ONLY_APPROVAL_TOKEN_REMAINS")
    if "artifacts/tests/c11de_challenge_factory_h1_v2_r4_3_runtime/" not in text:
        raise R43Error("R4_3_RUNTIME_OUTPUT_ROOT_NOT_REBOUND")
    # The runtime authorization must carry a second, separately approved policy
    # record. A missing or draft policy record blocks before process helpers start.
    insertion_anchor = "$script:FFProbeExecutablePath=$expectedToolchain.ffprobe.path\r\n"
    policy_guard = (
        "$expectedVisualPolicyApprovalRelativePath=" + "'" + auth_policy_relative.replace("'", "''") + "'\r\n"
        "if($authorization.visual_policy_approval_relative_path -ne $expectedVisualPolicyApprovalRelativePath){throw 'C11DE_H1_R4_3_VISUAL_POLICY_PATH_MISMATCH'}\r\n"
        "$visualPolicyCandidateRelativePath='" + CHVIS210_POLICY_REL + "'\r\n"
        "$visualPolicyCandidatePath=Join-Path $ProjectRoot ($visualPolicyCandidateRelativePath.Replace('/',[string][char]92))\r\n"
        "if(-not(Test-Path -LiteralPath $visualPolicyCandidatePath -PathType Leaf)){throw 'C11DE_H1_R4_3_VISUAL_POLICY_CANDIDATE_MISSING'}\r\n"
        "$visualPolicyCandidateSha=(Get-FileHash -LiteralPath $visualPolicyCandidatePath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($visualPolicyCandidateSha -ne '" + policy_sha + "'){throw 'C11DE_H1_R4_3_VISUAL_POLICY_CANDIDATE_SHA_MISMATCH'}\r\n"
        "$d4_8PolicyPath=Join-Path $ProjectRoot '" + D4_8_REL + "'\r\n"
        "if(-not(Test-Path -LiteralPath $d4_8PolicyPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D4_8_POLICY_MISSING'}\r\n"
        "$d4_8PolicySha=(Get-FileHash -LiteralPath $d4_8PolicyPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($d4_8PolicySha -ne '" + D4_8_SHA + "'){throw 'C11DE_H1_R4_3_D4_8_POLICY_SHA_MISMATCH'}\r\n"
        "$visualPolicyApprovalPath=Join-Path $ProjectRoot ($expectedVisualPolicyApprovalRelativePath.Replace('/',[string][char]92))\r\n"
        "if(-not(Test-Path -LiteralPath $visualPolicyApprovalPath -PathType Leaf)){throw 'C11DE_H1_R4_3_SMOKE18_VISUAL_POLICY_APPROVAL_MISSING'}\r\n"
        "$visualPolicyApprovalSha=(Get-FileHash -LiteralPath $visualPolicyApprovalPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($authorization.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha){throw 'C11DE_H1_R4_3_VISUAL_POLICY_APPROVAL_SHA_MISMATCH'}\r\n"
        "$visualPolicyApproval=Get-Content -LiteralPath $visualPolicyApprovalPath -Raw | ConvertFrom-Json\r\n"
        "if($visualPolicyApproval.schema -ne '" + POLICY_APPROVAL_SCHEMA + "' -or $visualPolicyApproval.approval_status -ne 'APPROVED_BY_OPERATOR_AND_GOVERNANCE' -or $visualPolicyApproval.execution_authorized -ne $true){throw 'C11DE_H1_R4_3_VISUAL_POLICY_NOT_APPROVED'}\r\n"
        "if($visualPolicyApproval.policy_candidate_sha256 -ne $visualPolicyCandidateSha -or $visualPolicyApproval.d4_8_policy_sha256 -ne $d4_8PolicySha){throw 'C11DE_H1_R4_3_VISUAL_POLICY_AUTHORITY_PIN_MISMATCH'}\r\n"
        "if($visualPolicyApproval.challenge_timebase_mapping_status -ne 'APPROVED_FOR_ALL_SIX_SELECTORS' -or $visualPolicyApproval.challenge_frame_mapping -ne 'source_index=2*output_index'){throw 'C11DE_H1_R4_3_CHALLENGE_TIMEBASE_POLICY_NOT_ADOPTED'}\r\n"
        "if($visualPolicyApproval.smoke18_scope -ne 'SMOKE18_D9_VISUAL_ONLY' -or $visualPolicyApproval.g5_execution_authorized -ne $false -or $visualPolicyApproval.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_POLICY_SCOPE_INVALID'}\r\n"
        "if($visualPolicyApproval.audio_enabled -ne $false -or $visualPolicyApproval.d3_enabled -ne $false -or $visualPolicyApproval.mux_enabled -ne $false){throw 'C11DE_H1_R4_3_FORBIDDEN_AUDIO_SCOPE'}\r\n"
        "$expectedD9ManifestRelativePath='" + D9_ONE_SHOT_MANIFEST_REL + "'\r\n"
        "if($authorization.d9_one_shot_manifest_relative_path -ne $expectedD9ManifestRelativePath){throw 'C11DE_H1_R4_3_D9_MANIFEST_PATH_MISMATCH'}\r\n"
        "$d9ManifestPath=Join-Path $ProjectRoot ($expectedD9ManifestRelativePath.Replace('/',[string][char]92))\r\n"
        "if(-not(Test-Path -LiteralPath $d9ManifestPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D9_FULL_SMOKE18_MANIFEST_MISSING'}\r\n"
        "$d9ManifestSha=(Get-FileHash -LiteralPath $d9ManifestPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($authorization.d9_one_shot_manifest_sha256 -ne $d9ManifestSha){throw 'C11DE_H1_R4_3_D9_MANIFEST_SHA_MISMATCH'}\r\n"
        "$d9Manifest=Get-Content -LiteralPath $d9ManifestPath -Raw | ConvertFrom-Json\r\n"
        "if($d9Manifest.schema -ne '" + D9_ONE_SHOT_MANIFEST_SCHEMA + "' -or $d9Manifest.manifest_status -ne 'FINAL_APPROVED' -or $d9Manifest.scope -ne 'SMOKE18_D9_VISUAL_ONLY'){throw 'C11DE_H1_R4_3_D9_MANIFEST_NOT_FINAL_APPROVED'}\r\n"
        "$expectedSmoke18Rows=@('" + "','".join(EXPECTED_SMOKE18_ROW_IDS) + "')\r\n"
        "if(@($d9Manifest.row_ids).Count -ne 18 -or (@($d9Manifest.row_ids | Sort-Object) -join '|') -ne (@($expectedSmoke18Rows | Sort-Object) -join '|')){throw 'C11DE_H1_R4_3_D9_MANIFEST_ROW_SET_MISMATCH'}\r\n"
        "if(@($d9Manifest.rows).Count -ne 18 -or (@($d9Manifest.rows | ForEach-Object {$_.row_id} | Sort-Object) -join '|') -ne (@($expectedSmoke18Rows | Sort-Object) -join '|')){throw 'C11DE_H1_R4_3_D9_MANIFEST_ROW_OBJECT_SET_MISMATCH'}\r\n"
        "$d9ChallengeRow=@($d9Manifest.rows | Where-Object {$_.row_id -eq $ChallengeId})\r\n"
        "if($d9ChallengeRow.Count -ne 1 -or $d9ChallengeRow[0].family -ne 'challenge' -or $d9ChallengeRow[0].request_id -ne $authorization.request_id){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_IDENTITY_MISMATCH'}\r\n"
        "if($d9ChallengeRow[0].e1_intent_sha256 -ne $authorization.e1_intent_sha256 -or $d9ChallengeRow[0].e1_intent_file_sha256 -ne $authorization.e1_intent_file_sha256 -or $d9ChallengeRow[0].envelope_sha256 -ne $authorization.envelope_sha256 -or $d9ChallengeRow[0].derived_launcher_sha256 -ne $authorization.derived_launcher_sha256){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_HASH_BINDING_MISMATCH'}\r\n"
        "if([int]$d9ChallengeRow[0].source_fps -ne 60 -or [int]$d9ChallengeRow[0].source_frames -ne [int]$authorization.source_frames -or [int]$d9ChallengeRow[0].delivery_fps -ne 30 -or [int]$d9ChallengeRow[0].delivery_frames -ne [int]$authorization.delivery_frames){throw 'C11DE_H1_R4_3_D9_CHALLENGE_ROW_TIMEBASE_MISMATCH'}\r\n"
        "if($d9Manifest.matrix_v5_sha256 -ne '" + MATRIX_V5_SHA + "' -or $d9Manifest.visual_policy_candidate_sha256 -ne $visualPolicyCandidateSha -or $d9Manifest.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha -or $d9Manifest.d4_8_policy_sha256 -ne $d4_8PolicySha -or $d9Manifest.challenge_timebase_mapping_status -ne 'APPROVED_FOR_ALL_SIX_SELECTORS' -or $d9Manifest.challenge_frame_mapping -ne 'source_index=2*output_index'){throw 'C11DE_H1_R4_3_D9_MANIFEST_GOVERNANCE_BINDING_MISMATCH'}\r\n"
        "if($d9Manifest.execution_authorized -ne $true -or $d9Manifest.g5_execution_authorized -ne $false -or $d9Manifest.audio_enabled -ne $false -or $d9Manifest.d3_enabled -ne $false -or $d9Manifest.mux_enabled -ne $false -or $d9Manifest.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_D9_MANIFEST_SCOPE_INVALID'}\r\n"
        "$expectedD9OneShotApprovalRelativePath='" + D9_ONE_SHOT_APPROVAL_REL + "'\r\n"
        "if($authorization.d9_one_shot_approval_relative_path -ne $expectedD9OneShotApprovalRelativePath){throw 'C11DE_H1_R4_3_D9_APPROVAL_PATH_MISMATCH'}\r\n"
        "$d9OneShotApprovalPath=Join-Path $ProjectRoot ($expectedD9OneShotApprovalRelativePath.Replace('/',[string][char]92))\r\n"
        "if(-not(Test-Path -LiteralPath $d9OneShotApprovalPath -PathType Leaf)){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_MISSING'}\r\n"
        "$d9OneShotApprovalSha=(Get-FileHash -LiteralPath $d9OneShotApprovalPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($authorization.d9_one_shot_approval_file_sha256 -ne $d9OneShotApprovalSha){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_SHA_MISMATCH'}\r\n"
        "$d9OneShotApproval=Get-Content -LiteralPath $d9OneShotApprovalPath -Raw | ConvertFrom-Json\r\n"
        "if($d9OneShotApproval.schema -ne '" + D9_ONE_SHOT_APPROVAL_SCHEMA + "' -or $d9OneShotApproval.approval_status -ne 'APPROVED_BY_OPERATOR' -or $d9OneShotApproval.runtime_authorized -ne $true){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_NOT_APPROVED'}\r\n"
        "if($d9OneShotApproval.one_shot_manifest_sha256 -ne $d9ManifestSha -or $d9OneShotApproval.visual_policy_approval_file_sha256 -ne $visualPolicyApprovalSha -or $d9OneShotApproval.scope -ne 'SMOKE18_D9_VISUAL_ONLY' -or $d9OneShotApproval.g5_execution_authorized -ne $false -or $d9OneShotApproval.release_authority -ne 'NONE'){throw 'C11DE_H1_R4_3_D9_ONE_SHOT_APPROVAL_BINDING_OR_SCOPE_INVALID'}\r\n"
    )
    if text.count(insertion_anchor) != 1:
        raise R43Error("R4_3_POLICY_GUARD_INSERTION_ANCHOR_CARDINALITY")
    text = text.replace(insertion_anchor, insertion_anchor + policy_guard, 1)
    # Bind the policy approval file hash into the human-readable operator token.
    old_replace = "$expectedApprovalText=$expectedApprovalText.Replace('__DERIVED_SHA256__',$derivedSha)\r\n"
    new_replace = (
        "$expectedApprovalText=$expectedApprovalText.Replace('__DERIVED_SHA256__',$derivedSha)" 
        ".Replace('__POLICY_APPROVAL_SHA256__',[string]$authorization.visual_policy_approval_file_sha256)" 
        ".Replace('__D9_ONE_SHOT_MANIFEST_SHA256__',[string]$authorization.d9_one_shot_manifest_sha256)" 
        ".Replace('__D9_ONE_SHOT_APPROVAL_SHA256__',[string]$authorization.d9_one_shot_approval_file_sha256)\r\n"
    )
    if text.count(old_replace) != 1:
        raise R43Error("R4_3_APPROVAL_TEXT_BINDING_ANCHOR_CARDINALITY")
    text = text.replace(old_replace, new_replace, 1)
    # Add a policy approval hash placeholder at the end of the exact R4.2 token.
    token_old = "AUTHORIZE_C11DE_H1_V2_R4_3_SMOKE18_CHALLENGE_SELECTOR_ONLY"
    token_new = (token_old + "|POLICY_APPROVAL_SHA256=__POLICY_APPROVAL_SHA256__"
                 + "|D9_ONE_SHOT_MANIFEST_SHA256=__D9_ONE_SHOT_MANIFEST_SHA256__"
                 + "|D9_ONE_SHOT_APPROVAL_SHA256=__D9_ONE_SHOT_APPROVAL_SHA256__")
    if text.count(token_old) < 1:
        raise R43Error("R4_3_APPROVAL_TOKEN_ANCHOR_MISSING")
    text = text.replace(token_old, token_new)
    # R4.3 uses the explicit V3 authorization schema/file names.
    text = text.replace("C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V2", "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V3")
    text = text.replace("RUNTIME_AUTHORIZATION_V2.json", "RUNTIME_AUTHORIZATION_V3.json")
    text = text.replace("C11DE_H1_R4_2_", "C11DE_H1_R4_3_")
    output = ("\ufeff" if bom else "") + text
    if output == before:
        raise R43Error("R4_3_LAUNCHER_TRANSFORM_NOOP")
    return output.encode("utf-8"), sha256_bytes(output.encode("utf-8"))

def _build_row(root: Path, row: Mapping[str, Any], base_module: Any, r42_module: Any) -> dict[str, Any]:
    selector = str(row["selector"])
    if selector == "CHALLENGE_004":
        source = _prepare_missing_ch004_in_memory(root, row, base_module)
    else:
        source = _verify_h3_prepare(root, row, base_module)
    # E1 service and editorial consumer are validated against the exact existing
    # source pins; no GUI, CLI, Godot or renderer is invoked.
    validation = base_module._load_e1_service(root).validate_c11e_production_intent(source["intent"], root)
    if validation.get("status") != "PASS_E1_PREPARATION_ONLY":
        raise R43Error(f"E1_INTENT_VALIDATION_FAILED:{selector}")
    intent = source["intent"]
    request = intent.get("request", {})
    if request.get("content_type") != "challenges" or request.get("selection", {}).get("variant_id") != selector:
        raise R43Error(f"E1_CHALLENGE_SELECTOR_MISMATCH:{selector}")
    if int(intent["seed_domains"]["gameplay"]["value"]) != int(row["gameplay_seed"]):
        raise R43Error(f"E1_GAMEPLAY_SEED_MISMATCH:{selector}")
    if int(intent["seed_domains"]["music"]["value"]) != int(row["music_seed"]):
        raise R43Error(f"E1_MUSIC_SEED_MISMATCH:{selector}")
    timebase = _validate_row_timebase(row, source["envelope"])
    request_id = source["request_id"]
    output_relative = f"{OUTPUT_BASE}/{request_id}"
    runtime_root = f"{RUNTIME_OUTPUT_BASE}/{request_id}"
    e1_relative = f"{output_relative}/E1_INTENT_V1.json"
    envelope_relative = f"{output_relative}/D_EDITORIAL_ENVELOPE_V1.json"
    auth_relative = f"{AUTH_BASE}/{request_id}.json"
    e1_file_sha = sha256_bytes(source["intent_bytes"])
    envelope_sha = sha256_bytes(source["envelope_bytes"])
    derived_r42, derivation, phrase_record = r42_module.harden_c_launcher(
        source["r3_launcher_bytes"], root, request_id,
        str(intent["intent_sha256"]), e1_file_sha, envelope_sha,
        e1_relative, int(row["gameplay_seed"]), int(row["music_seed"]),
    )
    derived_r43, derived_sha = _transform_r42_launcher(derived_r42, request_id, CHVIS210_POLICY_SHA)
    derivation = dict(derivation)
    derivation.update({
        "transform_id": "C11C_CHALLENGE_LAUNCHER_TEMPORARY_DERIVATION_H1_V2_R4_3_SIX_SELECTOR_POLICY_GATED",
        "derived_launcher_sha256": derived_sha,
        "source_to_output_frame_mapping": "source_index=2*output_index",
        "timebase_mapping_status": "PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_POLICY_ADOPTED",
        "visual_policy_candidate_sha256": CHVIS210_POLICY_SHA,
        "visual_policy_approval_required_before_runtime": True,
    })
    approval_text = phrase_record["approval_text"].replace(
        "AUTHORIZE_C11DE_H1_V2_R4_2_CH004_CANARY_ONLY",
        "AUTHORIZE_C11DE_H1_V2_R4_3_SMOKE18_CHALLENGE_SELECTOR_ONLY",
    ) + "|POLICY_APPROVAL_SHA256=__POLICY_APPROVAL_SHA256__"
    # The final script phrase uses the V3 authorization schema and policy SHA placeholder.
    auth_template = {
        "schema": "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V3",
        "approval_status": "NOT_APPROVED",
        "approval_text": "",
        "runtime_authorized": False,
        "operator_approved_at_utc": None,
        "required_approval_text": approval_text.replace("AUTHORIZE_C11DE_H1_V2_R4_2_CH004_CANARY_ONLY", "AUTHORIZE_C11DE_H1_V2_R4_3_SMOKE18_CHALLENGE_SELECTOR_ONLY"),
        "request_id": request_id,
        "challenge_id": selector,
        "gameplay_seed": int(row["gameplay_seed"]),
        "music_seed": int(row["music_seed"]),
        "e1_intent_relative_path": e1_relative,
        "delivery_profile": "REVIEW_720",
        "audio_enabled": False,
        "d3_enabled": False,
        "mux_enabled": False,
        "release_authority": "NONE",
        "output_root": runtime_root,
        "source_fps": 60,
        "source_frames": int(row["source_frames"]),
        "delivery_fps": 30,
        "delivery_frames": int(row["delivery_frames"]),
        "e1_intent_sha256": str(intent["intent_sha256"]),
        "e1_intent_file_sha256": e1_file_sha,
        "envelope_sha256": envelope_sha,
        "derived_launcher_sha256": derived_sha,
        "source_launcher_sha256": base_module.LAUNCHER_SOURCE_SHA,
        "project_root": str(root),
        "runtime_scopes": ["GODOT_MOVIE_MAKER", "FFMPEG_FINAL_VIDEO", "FFPROBE_FINAL_QC"],
        "toolchain": r42_module.TOOLCHAIN,
        "timeouts_seconds": r42_module.TIMEOUTS_SECONDS,
        "process_counts": r42_module.PROCESS_COUNTS,
        "forbidden_process_counts": FORBIDDEN,
        "visual_policy_approval_relative_path": POLICY_APPROVAL_REL,
        "visual_policy_approval_file_sha256": None,
        "d9_one_shot_manifest_relative_path": D9_ONE_SHOT_MANIFEST_REL,
        "d9_one_shot_manifest_sha256": None,
        "d9_one_shot_approval_relative_path": D9_ONE_SHOT_APPROVAL_REL,
        "d9_one_shot_approval_file_sha256": None,
        "visual_policy_candidate_sha256": CHVIS210_POLICY_SHA,
        "d4_8_policy_sha256": D4_8_SHA,
        "challenge_frame_mapping": "source_index=2*output_index",
        "challenge_timebase_mapping_status": "NOT_APPROVED_POLICY_CANDIDATE_ONLY",
        "approval_note": "NOT_APPROVED_TEMPLATE_ONLY. Runtime requires both this row-specific SHA-bound authorization and a separately operator+governance-approved CHVIS210 policy approval record. No auth file is created by R4.3 PrepareOnly.",
    }
    launch_spec = {
        "schema": "C11DE-CHALLENGE-C-FACTORY-H1-V2-R4_3-LAUNCH-SPEC",
        "status": "PREPARED_NOT_DISPATCHED_RUNTIME_HELD_POLICY_PENDING",
        "request_id": request_id,
        "challenge_id": selector,
        "gameplay_seed": int(row["gameplay_seed"]),
        "music_seed": int(row["music_seed"]),
        "delivery_profile": "REVIEW_720",
        "audio_enabled": False,
        "source": {"fps": 60, "frames": int(row["source_frames"]), "resolution": "540x960", "movie_writer": "C11C_GODOT_MOVIE_MAKER"},
        "delivery": {"fps": 30, "frames": int(row["delivery_frames"]), "resolution": "720x1280", "codec": "h264", "profile": "high", "pixel_format": "yuv420p", "color_range": "tv", "audio_streams": 0},
        "frame_mapping": "source_index=2*output_index",
        "frame_mapping_status": "PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_POLICY_ADOPTED",
        "phase_boundary_audit": timebase["phase_boundary_audit"],
        "ffmpeg_filter_contract": derivation["ffmpeg_filter_contract"],
        "c_launcher": {"path": base_module.LAUNCHER_REL, "sha256": base_module.LAUNCHER_SOURCE_SHA,
                       "derived_script_path": f"{output_relative}/C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_3.ps1",
                       "derived_script_sha256": derived_sha, "derivation": derivation},
        "godot_scene": "Main.tscn",
        "godot_args_contract": ["--write-movie", "--fixed-fps 60", "--quit-after <source_frames>", "--config=<C launcher effective config>", "--c11e-editorial-envelope=<bound envelope>"],
        "runner_parameters": ["-ChallengeId", selector, "-Seed", str(row["gameplay_seed"]), "-DeliveryProfile", "REVIEW_720", "-OutputRoot", runtime_root, "-NoSound", "-C11EEditorialEnvelope", str(root / PurePosixPath(envelope_relative)), "-C11ERuntimeAuthorizationFile", str(root / PurePosixPath(auth_relative))],
        "runtime_authorization_required": True,
        "runtime_authorization_template": f"{output_relative}/RUNTIME_AUTHORIZATION_TEMPLATE_V3.json",
        "runtime_authorization_file": auth_relative,
        "visual_policy_approval_file": POLICY_APPROVAL_REL,
        "visual_policy_approval_required": True,
        "visual_policy_candidate_sha256": CHVIS210_POLICY_SHA,
        "d4_8_protected_sha256": D4_8_SHA,
        "e1_intent_relative_path": e1_relative,
        "e1_intent_sha256": str(intent["intent_sha256"]),
        "e1_intent_file_sha256": e1_file_sha,
        "envelope_path": envelope_relative,
        "envelope_sha256": envelope_sha,
        "source_preparation": source["source"],
        "phase_mapping_verification": timebase,
        "execution_boundary": {"dispatch_authorized": False, "adapter_invoked": False, "godot_invoked": False, "ffmpeg_invoked": False, "ffprobe_invoked": False, "d3_invoked": False, "audio_generated": False, "mux_invoked": False, "media_created": False, "release_authority": "NONE"},
    }
    derived_path = f"{output_relative}/C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_3.ps1"
    diff = {
        "schema": "C11DE-CHALLENGE-C-FACTORY-H1-V2-R4_3-C-LAUNCHER-DIFF",
        "source_path": base_module.LAUNCHER_REL,
        "source_sha256": base_module.LAUNCHER_SOURCE_SHA,
        "r3_derived_sha256": sha256_bytes(source["r3_launcher_bytes"]),
        "r4_2_intermediate_sha256": sha256_bytes(derived_r42),
        "r4_3_derived_sha256": derived_sha,
        "derived_path": derived_path,
        "original_c_launcher_modified": False,
        "c11c_freeze_manifest_modified": False,
        "generadormaestro_modified": False,
        "main_scene_modified": False,
        "temporary_derivative_only": True,
        "governance_gate": "CHVIS210_POLICY_APPROVAL_AND_EXACT_D9_ONE_SHOT_REQUIRED",
    }
    return {
        "request_id": request_id, "selector": selector,
        "source": source, "timebase": timebase,
        "derived_launcher_bytes": derived_r43, "derived_launcher_sha256": derived_sha,
        "launch_spec": launch_spec, "launch_spec_bytes": pretty_json(launch_spec),
        "authorization_template": auth_template, "authorization_template_bytes": pretty_json(auth_template),
        "diff": diff, "diff_bytes": pretty_json(diff),
        "e1_bytes": source["intent_bytes"], "envelope_bytes": source["envelope_bytes"],
        "e1_sha256": e1_file_sha, "envelope_sha256": envelope_sha,
        "output_relative": output_relative,
    }

def build_matrix(project_root: Path | str) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    matrix = read_json(safe_file(root, MATRIX_REL))
    if matrix.get("schema") != "C11DE-H3-CHALLENGE-PREPARE-MATRIX-V1":
        raise R43Error("H3_MATRIX_SCHEMA_MISMATCH")
    rows = matrix.get("rows")
    if not isinstance(rows, list) or [r.get("selector") for r in rows] != EXPECTED_SELECTORS:
        raise R43Error("H3_MATRIX_SELECTOR_ORDER_OR_CARDINALITY_MISMATCH")
    # Verify only the source and governance files this increment consumes.
    pins = [
        verify_pin(root, H1_R3_REL, H1_R3_SHA),
        verify_pin(root, H1_R42_REL, H1_R42_SHA),
        verify_pin(root, D4_8_REL, D4_8_SHA),
        verify_pin(root, C11C_FREEZE_REL, C11C_FREEZE_SHA),
        verify_pin(root, CHVIS210_POLICY_REL, CHVIS210_POLICY_SHA),
        verify_pin(root, CHVIS210_GAPS_REL, CHVIS210_GAPS_SHA),
    ]
    base_module = load_module("c11de_h1_r3_r43", safe_file(root, H1_R3_REL))
    r42_module = load_module("c11de_h1_r42_r43", safe_file(root, H1_R42_REL))
    # Include the complete H1 R3 dependency pinset, not only the two factory modules.
    base_dependency_pins = base_module._verify_pins(root)
    for relative, actual in sorted(base_dependency_pins.items()):
        pins.append({"path": relative, "bytes": safe_file(root, relative).stat().st_size, "sha256": actual})
    # Collapse repeated dependency entries such as the shared C11-C freeze manifest.
    pins = list({entry["path"]: entry for entry in pins}.values())
    if sha256_file(safe_file(root, H1_R3_REL)) != H1_R3_SHA or sha256_file(safe_file(root, H1_R42_REL)) != H1_R42_SHA:
        raise R43Error("FACTORY_MODULE_PINS_CHANGED_DURING_LOAD")
    plan_rows: list[dict[str, Any]] = []
    for row in rows:
        fixture = safe_file(root, str(row["request_path"]))
        if sha256_file(fixture) != row["request_sha256"]:
            raise R43Error(f"REQUEST_FIXTURE_SHA_MISMATCH:{row['selector']}")
        built = _build_row(root, row, base_module, r42_module)
        plan_rows.append({
            "selector": built["selector"], "request_id": built["request_id"],
            "status": "PASS_METADATA_AND_DERIVED_LAUNCHER_PREPARED_IN_MEMORY",
            "source_preparation": built["source"]["source"],
            "source_frames": built["timebase"]["source_frames"],
            "delivery_frames": built["timebase"]["delivery_frames"],
            "source_phase_count": len(built["timebase"]["phase_boundary_audit"]),
            "odd_phase_boundaries": 0,
            "intent_sha256": built["source"]["intent"].get("intent_sha256"),
            "envelope_sha256": built["envelope_sha256"],
            "derived_launcher_sha256": built["derived_launcher_sha256"],
            "output_relative": built["output_relative"],
            "runtime_authorized": False,
        })
    if len(plan_rows) != 6 or sum(int(r["delivery_frames"]) for r in plan_rows) != 1800:
        raise R43Error("SMOKE18_CHALLENGE_ROW_OR_FRAME_TOTAL_MISMATCH")
    policy = read_json(safe_file(root, CHVIS210_POLICY_REL))
    if policy.get("status") != "DRAFT_PENDING_EXPLICIT_OPERATOR_AND_GOVERNANCE_APPROVAL_NOT_AUTHORIZED":
        raise R43Error("CHVIS210_POLICY_CANDIDATE_STATUS_CHANGED_UNEXPECTEDLY")
    if policy.get("execution_and_authorization", {}).get("execution_authorized") is not False:
        raise R43Error("CHVIS210_POLICY_CANDIDATE_NO_LONGER_FAIL_CLOSED")
    if policy.get("challenge_timebase_mapping_candidate", {}).get("candidate_status") != "HISTORICAL_PRECEDENT_SUPPORTED_NOT_YET_ADOPTED_FOR_ALL_SIX_SELECTORS":
        raise R43Error("CHVIS210_TIMEBASE_MAPPING_CANDIDATE_STATUS_CHANGED_UNEXPECTEDLY")
    return {
        "schema": "C11DE-H1-V2-R4_3-SMOKE18-CHALLENGE-PREPARE-ONLY-MATRIX-V1",
        "status": "PASS_SIX_SELECTOR_RUNTIME_HARDENED_METADATA_CANDIDATE_POLICY_HELD",
        "baseline": {"snapshot_sha256": "3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51"},
        "source_pins": pins,
        "policy": {
            "chvis210_candidate_sha256": CHVIS210_POLICY_SHA,
            "d4_8_v2_sha256": D4_8_SHA,
            "policy_status": policy.get("status"),
            "execution_authorized": False,
            "challenge_timebase_mapping": "source_index=2*output_index",
            "challenge_timebase_mapping_status": "PROPOSAL_ONLY_VERIFIED_ALL_SIX_NOT_ADOPTED",
            "separate_policy_approval_required": True,
            "separate_exact_d9_one_shot_required": True,
            "d9_one_shot_manifest_relative_path": D9_ONE_SHOT_MANIFEST_REL,
            "d9_one_shot_approval_relative_path": D9_ONE_SHOT_APPROVAL_REL,
        },
        "rows": plan_rows,
        "counts": {"selectors": 6, "source_frames": 3600, "delivery_frames": 1800, "phase_boundaries_checked": 48, "phase_boundaries_odd": 0, "new_h3_prepares_repeated": 0, "ch004_metadata_prepares_in_memory": 1},
        "runtime_invocations": {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0, "dispatch": 0},
        "media_created": False,
        "runtime_authorization_files_created": 0,
        "release_authority": "NONE",
    }

def _payloads(built: Mapping[str, Any]) -> dict[str, bytes]:
    payload = {
        "E1_INTENT_V1.json": built["e1_bytes"],
        "D_EDITORIAL_ENVELOPE_V1.json": built["envelope_bytes"],
        "C_FACTORY_LAUNCH_SPEC_V2_R4_3.json": built["launch_spec_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2_R4_3.ps1": built["derived_launcher_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DIFF_V2_R4_3.json": built["diff_bytes"],
        "RUNTIME_AUTHORIZATION_TEMPLATE_V3.json": built["authorization_template_bytes"],
    }
    result: dict[str, bytes] = {}
    for name, data in payload.items():
        result[name] = data
        result[name + ".sha256"] = f"{sha256_bytes(data)}  {name}\n".encode("ascii")
    return result

def prepare_only(project_root: Path | str, output_root: Path | None = None) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    matrix = read_json(safe_file(root, MATRIX_REL))
    rows = matrix["rows"]
    base_module = load_module("c11de_h1_r3_r43_prepare", safe_file(root, H1_R3_REL))
    r42_module = load_module("c11de_h1_r42_r43_prepare", safe_file(root, H1_R42_REL))
    # Validate the complete six-selector matrix and all governance pins before the first write.
    matrix_preflight = build_matrix(root)
    built_rows: list[dict[str, Any]] = []
    for row in rows:
        fixture = safe_file(root, row["request_path"])
        if sha256_file(fixture) != row["request_sha256"]:
            raise R43Error(f"REQUEST_FIXTURE_SHA_MISMATCH:{row['selector']}")
        built_rows.append(_build_row(root, row, base_module, r42_module))
    receipt_rows: list[dict[str, Any]] = []
    for built in built_rows:
        target = root / PurePosixPath(built["output_relative"])
        payloads = _payloads(built)
        entries = []
        for name, data in payloads.items():
            entries.append({"path": (PurePosixPath(built["output_relative"]) / name).as_posix(), "bytes": len(data), "sha256": sha256_bytes(data)})
        if target.exists():
            existing_entries = list(target.iterdir()) if target.is_dir() and not target.is_symlink() else []
            if (not target.is_dir() or target.is_symlink() or
                    any(p.is_symlink() or not p.is_file() for p in existing_entries) or
                    {p.name for p in existing_entries} != set(payloads)):
                raise R43Error(f"R4_3_OUTPUT_COLLISION_NONIDENTICAL:{built['request_id']}")
            for name, data in payloads.items():
                if (target / name).read_bytes() != data:
                    raise R43Error(f"R4_3_OUTPUT_COLLISION_HASH_MISMATCH:{built['request_id']}:{name}")
            identical = True
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            temp = Path(tempfile.mkdtemp(prefix="." + target.name + ".r43tmp_", dir=str(target.parent)))
            try:
                for name, data in payloads.items():
                    (temp / name).write_bytes(data)
                if {p.name for p in temp.iterdir() if p.is_file()} != set(payloads):
                    raise R43Error("R4_3_TEMP_MEMBER_SET_MISMATCH")
                for name, data in payloads.items():
                    if (temp / name).read_bytes() != data:
                        raise R43Error(f"R4_3_TEMP_POSTWRITE_MISMATCH:{name}")
                temp.rename(target)
                identical = False
            except Exception:
                shutil.rmtree(temp, ignore_errors=True)
                raise
        receipt_rows.append({
            "request_id": built["request_id"], "selector": built["selector"],
            "status": "PASS_PREPARE_ONLY_VERIFIED",
            "write_policy": "CREATE_IF_ABSENT_ATOMIC_OR_VERIFY_IDENTICAL",
            "output_relative": built["output_relative"],
            "derived_launcher_sha256": built["derived_launcher_sha256"],
            "payload_entries": entries,
            "source_preparation": built["source"]["source"],
        })
    plan = matrix_preflight
    receipt = {
        "schema": "C11DE-H1-V2-R4_3-SMOKE18-CHALLENGE-PREPARE-ONLY-RECEIPT-V1",
        "status": "PASS_PREPARE_ONLY_6_OF_6_RUNTIME_AND_POLICY_HELD",
        "matrix": plan,
        "rows": receipt_rows,
        "runtime_invocations": {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0, "dispatch": 0},
        "runtime_authorization_files_created": 0,
        "media_created": False,
        "release_authority": "NONE",
    }
    receipt_bytes = pretty_json(receipt)
    evidence_root = root / "artifacts" / "tests" / "c11de_challenge_factory_h1_v2_r4_3" / "R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json"
    if evidence_root.exists():
        if evidence_root.read_bytes() != receipt_bytes:
            raise R43Error("R4_3_MASTER_RECEIPT_EXISTS_NONIDENTICAL")
    else:
        evidence_root.parent.mkdir(parents=True, exist_ok=True)
        evidence_root.write_bytes(receipt_bytes)
    sha_path = evidence_root.with_name(evidence_root.name + ".sha256")
    sha_text = f"{sha256_bytes(receipt_bytes)}  {evidence_root.name}\n"
    if sha_path.exists():
        if sha_path.read_text(encoding="ascii") != sha_text:
            raise R43Error("R4_3_MASTER_RECEIPT_SIDECAR_EXISTS_NONIDENTICAL")
    else:
        sha_path.write_text(sha_text, encoding="ascii")
    return receipt

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-root", type=Path, default=ROOT)
    ap.add_argument("--mode", choices=("ValidateOnly", "PrepareOnly"), default="ValidateOnly")
    args = ap.parse_args(argv)
    try:
        if args.mode == "ValidateOnly":
            result = build_matrix(args.project_root)
            print("H1_R4_3_VALIDATE_ONLY=PASS_6_OF_6_TIMEBASE_AND_DERIVATION_CANDIDATES")
            print("H1_R4_3_SOURCE_PINS=PASS " + str(len(result["source_pins"])) + "/" + str(len(result["source_pins"])))
            print("H1_R4_3_PHASE_BOUNDARIES=PASS_48/48_EVEN;MAPPING=PROPOSAL_ONLY_NOT_ADOPTED")
            print("H1_R4_3_EXISTING_H3_PREPARES=REUSED_5/5_NO_RERUN;CH004=IN_MEMORY_ONLY")
            print("H1_R4_3_RUNTIME_AUTHORIZATION=NOT_CREATED;POLICY_APPROVAL=REQUIRED")
            print("H1_R4_3_RUNTIME=GODOT:0;FFMPEG:0;FFPROBE:0;D3:0;AUDIO:0;MUX:0;DISPATCH:0;MEDIA:0;RELEASE:NONE")
            print("H1_R4_3_MATRIX_SHA256=" + sha256_bytes(pretty_json(result)))
            return 0
        receipt = prepare_only(args.project_root)
        print("H1_R4_3_PREPARE_ONLY=PASS_6_OF_6_RUNTIME_AND_POLICY_HELD")
        print("H1_R4_3_OUTPUTS=" + str(len(receipt["rows"])))
        print("H1_R4_3_SOURCE_PINS=" + str(len(receipt["matrix"]["source_pins"])))
        print("H1_R4_3_PHASE_BOUNDARIES=" + str(receipt["matrix"]["counts"]["phase_boundaries_checked"]))
        print("H1_R4_3_RECEIPT_SHA256=" + sha256_file(Path(args.project_root) / "artifacts/tests/c11de_challenge_factory_h1_v2_r4_3/R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json"))
        print("H1_R4_3_RUNTIME=GODOT:0;FFMPEG:0;FFPROBE:0;D3:0;AUDIO:0;MUX:0;DISPATCH:0;MEDIA:0;RELEASE:NONE")
        return 0
    except Exception as exc:
        print(f"H1_R4_3_ERROR={type(exc).__name__}:{exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
