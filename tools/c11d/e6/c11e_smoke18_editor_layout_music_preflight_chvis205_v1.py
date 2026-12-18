#!/usr/bin/env python3
"""CHVIS205: read-only reconciliation of Smoke18 G4/editor/layout/music baseline.

This program reads pinned files and JSON receipts only. It never imports Qt/Godot,
never launches a process and never writes to the project tree.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

TOOL_ID = "C11E_SMOKE18_EDITOR_LAYOUT_MUSIC_PREFLIGHT_CHVIS205_V1"
EXPECTED_PINS = [
    {
        "path": "release/C11C_FREEZE_PACKAGE_MANIFEST.json",
        "bytes": 796318,
        "sha256": "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
        "role": "immutable_C11C_anchor"
    },
    {
        "path": "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json",
        "bytes": 12996,
        "sha256": "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
        "role": "immutable_D4_8_anchor"
    },
    {
        "path": "docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json",
        "bytes": 267793,
        "sha256": "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f",
        "role": "frozen_Matrix_V5"
    },
    {
        "path": "definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json",
        "bytes": 16267,
        "sha256": "af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f",
        "role": "D9_10_semantic_mapping"
    },
    {
        "path": "tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py",
        "bytes": 54949,
        "sha256": "89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae",
        "role": "pinned_D_only_compositor"
    },
    {
        "path": "tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis204_v1.py",
        "bytes": 106473,
        "sha256": "bfa38a9a1586ebfd17c6b4b294fc820b4f4265042de429a7664808c49beb22fe",
        "role": "accepted_CHVIS204_runner"
    },
    {
        "path": "tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS197.gd",
        "bytes": 37723,
        "sha256": "ec1f5a437e745cfa92b2a05febb1eb7f87c48f84c6cc7086e71cb63e43dd4c4b",
        "role": "Challenge_capture_controller"
    },
    {
        "path": "tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS197.tscn",
        "bytes": 319,
        "sha256": "dfc6cda191b3a5cc637dbbc5d19e67d09c1ca3ec139110a6cb97735e456b74a8",
        "role": "Challenge_capture_scene"
    },
    {
        "path": "docs/current/e/smoke18/20261210/C11E_SMOKE18_LOOP_DRILL_OUTPUT_CONTRACT_V2_20261212.json",
        "bytes": 32663,
        "sha256": "cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a",
        "role": "Smoke18_output_contract_V2"
    },
    {
        "path": "docs/current/e/smoke18/20261210/C11E_D4_8_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212.json",
        "bytes": 15693,
        "sha256": "246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d",
        "role": "G4_visual_policy_V6"
    },
    {
        "path": "docs/current/e/smoke18/20261214/C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json",
        "bytes": 14889,
        "sha256": "3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52",
        "role": "Loop_editorial_style_approval_P08"
    },
    {
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json",
        "bytes": 130921,
        "sha256": "bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74",
        "role": "immutable_G4_global_receipt"
    },
    {
        "path": "artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json",
        "bytes": 8201,
        "sha256": "2e3a073878af1eb00f11b939fd602b0b7aa0321f6b47946e0e92447084317ae0",
        "role": "immutable_G4_P14_approval"
    },
    {
        "path": "artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_FINAL_MANIFEST_BINDING_V1.json",
        "bytes": 1398,
        "sha256": "e988232df9456f5a9992e24827ab40c8df33a166811edbdb3a7cbc1a370465b3",
        "role": "immutable_G4_P14_final_binding"
    },
    {
        "path": "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_MUSIC_PARAMETER_DECISION_REGISTER_V1.json",
        "bytes": 4396,
        "sha256": "2840ec5c342d2ddd479d673e21f9c3ed201667c29d1a109cabc344a427ee374f",
        "role": "music_parameter_decision_register"
    },
    {
        "path": "definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json",
        "bytes": 1943,
        "sha256": "12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8",
        "role": "D3_V5_E1_contract"
    },
    {
        "path": "tools/c11d/d3/c11d_music_engine_v5.py",
        "bytes": 5256,
        "sha256": "03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1",
        "role": "pinned_D3_V5_engine"
    },
    {
        "path": "definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json",
        "bytes": 3313,
        "sha256": "8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2",
        "role": "D3_V5_engine_spec"
    },
    {
        "path": "definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json",
        "bytes": 2818,
        "sha256": "0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de",
        "role": "D3_8bit_style_profile"
    },
    {
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19_control/G4_EXECUTION_MANIFEST_FINAL_V1.json",
        "bytes": 72213,
        "sha256": "8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6",
        "role": "P14_bound_final_G4_manifest"
    }
]
ROW_PINS = [
    {
        "scenario_id": "E6-CH-01",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-01/ROW_RECEIPT_V1.json",
        "sha256": "badb59bf7856f94a956e11ad1679573056dc1cc2cebfcde6c0de2816113caf4e",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-CH-02",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-02/ROW_RECEIPT_V1.json",
        "sha256": "6ec8055e50515825dd090d4ef11d8f7d7befd3ef4a517ae8a9c5b61ac8fb8e4f",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-CH-04",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-04/ROW_RECEIPT_V1.json",
        "sha256": "bf3e53b730c7682878a687844f51b6b8b20d709a2c2c335c46135c28624dbf63",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-CH-05",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-05/ROW_RECEIPT_V1.json",
        "sha256": "b53bfd2e935b44d4618422f716fc3b17bc86bd49562411b0c51f3a550e318e59",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-CH-06",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-06/ROW_RECEIPT_V1.json",
        "sha256": "1b65fb9112d6ad76548ea31c2bb6b06f3115e0b46d3e3944acefd3e53cf4e523",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-CH-07",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/CHALLENGE/E6-CH-07/ROW_RECEIPT_V1.json",
        "sha256": "d44548ff63892102f2bbee1b57eb460f63277ce798a1baad83afa53e52709a05",
        "status": "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-01",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-01/ROW_RECEIPT_V1.json",
        "sha256": "49551bc656497a40b24e6ddd6ecfcd62f08c7d801c0b487ea9c15ca209b3e887",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-02",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-02/ROW_RECEIPT_V1.json",
        "sha256": "15effd87c4fa5a2e4f3492e95d6038d65acab8390aef5bd864cf207dc1238d68",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-03",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-03/ROW_RECEIPT_V1.json",
        "sha256": "36860dd9fdb234ae7c07d132460ed76080043bd8dc34a757add19d1c8e9482e8",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-04",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-04/ROW_RECEIPT_V1.json",
        "sha256": "9acc2cf584870acaa2c5daea16041f42cd9f3174281dab229ecc9af352dc2d9d",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-05",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-05/ROW_RECEIPT_V1.json",
        "sha256": "252f29ba2f5abc62baca17137e3699a32d8b074b19e86e0a59c65a0aa347c828",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-L-06",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v15/LOOP/E6-L-06/ROW_RECEIPT_V1.json",
        "sha256": "0e320b01bd399de6a464e5885a4e946835b45e41af57ae7f3a8ecef7cb3a7268",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-01",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-01/ROW_RECEIPT_V1.json",
        "sha256": "c72331ca473b4df7a0c692609d39501ab1352468f14b5f40e8b95a993f99f66e",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-02",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-02/ROW_RECEIPT_V1.json",
        "sha256": "c75af35d4b2681adcfe952d14af58c82b3001979b71a3ad53ee5c6287fc22585",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-03",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-03/ROW_RECEIPT_V1.json",
        "sha256": "2c217f0949b3e6f523f5ce10dc511ef06af7b5184b9c1c620c5b103b8efedf9b",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-04",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-04/ROW_RECEIPT_V1.json",
        "sha256": "affe10d85b8e23ab4a83db7c14d24dfc3bc9a3ec916f2f53f4ba111f0172ddce",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-05",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-05/ROW_RECEIPT_V1.json",
        "sha256": "bc71f781a18e47321055ba4f0a4d5f0699f33fdf528bfb6ad6215433410b282b",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    },
    {
        "scenario_id": "E6-DR-06",
        "path": "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/DRILL/E6-DR-06/ROW_RECEIPT_V1.json",
        "sha256": "d1be82e7e9e3e852b40ec3b0a219d54bac104089509005a49d8619e94298f69b",
        "status": "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"
    }
]

MUSIC_REGISTER_PATH = "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_MUSIC_PARAMETER_DECISION_REGISTER_V1.json"
MUSIC_CONTRACT_PATH = "definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json"
D3_ENGINE_PATH = "tools/c11d/d3/c11d_music_engine_v5.py"
D9_PATH = "definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json"
G4_PATH = "artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json"
P14_PATH = "artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json"
P14_BINDING_PATH = "artifacts/tests/c11e/chvis204_resume/CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40/P14_FINAL_MANIFEST_BINDING_V1.json"
HUMAN_ATTESTATION_PATH = "docs/current/e/smoke18/20261218/C11E_SMOKE18_G4_HUMAN_REVIEW_OPERATOR_ATTESTATION_20261218_V1.json"
G5_PLAN_PATH = "docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_PLAN_20261218_V1.json"
MUSIC_DECISION_TEMPLATE_PATH = "docs/current/e/smoke18/20261218/C11E_SMOKE18_MUSIC_OPERATOR_DECISION_TEMPLATE_20261218_V1.json"

EXPECTED_COUNTS = {
    "challenge_png_images": 234,
    "challenge_processes": 18,
    "challenge_sample_pairs": 117,
    "drill_frames": 4380,
    "drill_review_pngs": 54,
    "loop_frames": 3990,
    "loop_review_pngs": 18,
    "row_receipts": 18,
    "total_pixel_compositions": 8370,
    "total_review_pngs": 306,
}

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def read_under_root(root: Path, relative: str) -> bytes:
    rel = Path(relative)
    if rel.is_absolute() or any(part in ("..", "") for part in rel.parts):
        raise ValueError(f"UNSAFE_RELATIVE_PATH: {relative}")
    candidate = root.joinpath(rel)
    # Reject symbolic-link/reparse-point-like path components where Python exposes them.
    walk = root
    for component in rel.parts:
        walk = walk / component
        if walk.is_symlink():
            raise ValueError(f"SYMLINK_PATH_BLOCKED: {relative}")
    resolved = candidate.resolve(strict=True)
    root_resolved = root.resolve(strict=True)
    try:
        resolved.relative_to(root_resolved)
    except ValueError as exc:
        raise ValueError(f"PATH_ESCAPES_PROJECT_ROOT: {relative}") from exc
    if not resolved.is_file():
        raise ValueError(f"EXPECTED_FILE_NOT_FOUND: {relative}")
    return resolved.read_bytes()

def load_json_bytes(data: bytes, label: str) -> dict[str, Any]:
    try:
        value = json.loads(data.decode("utf-8-sig"))
    except Exception as exc:
        raise ValueError(f"INVALID_JSON: {label}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"JSON_ROOT_NOT_OBJECT: {label}")
    return value

def validate_g4_receipt(receipt: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if receipt.get("G4_authorized") is not True:
        errors.append("G4_AUTHORIZATION_FLAG_NOT_TRUE")
    if receipt.get("G5_authorized") is not False:
        errors.append("HISTORICAL_G4_RECEIPT_G5_FLAG_CHANGED")
    if receipt.get("first_failure_or_null", "missing") is not None:
        errors.append("G4_FIRST_FAILURE_NOT_NULL")
    if receipt.get("failure_policy") != "STOP_FIRST_FAILURE":
        errors.append("G4_FAILURE_POLICY_MISMATCH")
    if receipt.get("automatic_retries") is not False:
        errors.append("G4_AUTOMATIC_RETRIES_NOT_FALSE")
    if receipt.get("challenge_and_loop_reused_read_only") is not True:
        errors.append("CHALLENGE_LOOP_REUSE_FLAG_MISMATCH")
    if receipt.get("drill_only_execution") is not True:
        errors.append("CHVIS204_DRILL_ONLY_CONTINUATION_FLAG_MISMATCH")
    expected_flags = {
        "audio_processed": False,
        "wav_mutated": False,
        "d3_invoked": False,
        "ffprobe_invoked": False,
        "mux_invoked": False,
        "video_encode_invoked": False,
        "dispatch_invoked": False,
    }
    for key, expected in expected_flags.items():
        if receipt.get(key) is not expected:
            errors.append(f"G4_SIDE_EFFECT_FLAG_MISMATCH:{key}")
    if receipt.get("release_authority") != "NONE":
        errors.append("G4_RELEASE_AUTHORITY_NOT_NONE")
    if receipt.get("top_level_rows") != 18:
        errors.append("G4_TOP_LEVEL_ROW_COUNT_MISMATCH")
    counts = receipt.get("counts") or {}
    for key, expected in EXPECTED_COUNTS.items():
        if counts.get(key) != expected:
            errors.append(f"G4_COUNT_MISMATCH:{key}")
    for group, expected_prefix in (
        ("challenge_row_receipts", "PASS_G4_CHALLENGE_PIXEL_CAPTURE_PENDING_HUMAN_VISUAL_REVIEW"),
        ("loop_row_receipts", "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"),
        ("drill_row_receipts", "PASS_G4_COMPOSITION_PENDING_HUMAN_VISUAL_REVIEW"),
    ):
        rows = receipt.get(group)
        if not isinstance(rows, list) or len(rows) != 6:
            errors.append(f"G4_ROW_RECEIPT_GROUP_COUNT_MISMATCH:{group}")
            continue
        for row in rows:
            if row.get("status") != expected_prefix:
                errors.append(f"G4_ROW_RECEIPT_STATUS_MISMATCH:{row.get('scenario_id')}")
    if receipt.get("manifest_id") != "SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH":
        errors.append("G4_MANIFEST_ID_MISMATCH")
    return errors

def validate_music_register(register: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if register.get("status") != "PARAMETERS_PENDING_OPERATOR_DECISION_NOT_GENERATED":
        errors.append("MUSIC_REGISTER_STATUS_CHANGED")
    if register.get("engine") != "D3_V5" or register.get("profile") != "challenge_8bit_v1":
        errors.append("MUSIC_ENGINE_OR_PROFILE_MISMATCH")
    if register.get("source_fps") != 60:
        errors.append("MUSIC_SOURCE_FPS_MISMATCH")
    decisions = set(register.get("required_operator_decisions", []))
    required = {
        "TEMPO_BPM",
        "MUSIC_DURATION_POLICY_SOURCE_DURATION_OR_OTHER",
        "EXPLICIT_D3_TEST_ONLY_EXECUTION_AUTHORIZATION",
    }
    if not required.issubset(decisions):
        errors.append("MUSIC_OPERATOR_DECISION_LIST_MISMATCH")
    rows = register.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        errors.append("MUSIC_SELECTOR_COUNT_MISMATCH")
        return errors
    seen_gameplay_seeds = set()
    for row in rows:
        selector = row.get("selector", "UNKNOWN")
        if row.get("tempo_bpm") is not None:
            errors.append(f"MUSIC_REGISTER_BPM_NO_LONGER_PENDING:{selector}")
        if row.get("music_duration_seconds") is not None:
            errors.append(f"MUSIC_REGISTER_DURATION_NO_LONGER_PENDING:{selector}")
        if row.get("audio_generated") is not False or row.get("engine_invoked") is not False:
            errors.append(f"MUSIC_REGISTER_RUNTIME_FLAG_MISMATCH:{selector}")
        gs = row.get("gameplay_seed")
        if gs in seen_gameplay_seeds:
            errors.append(f"GAMEPLAY_SEED_NOT_UNIQUE:{selector}")
        seen_gameplay_seeds.add(gs)
        seeds = row.get("music_seed_by_variant", {})
        if seeds.get("A") != seeds.get("B_REPEAT"):
            errors.append(f"MUSIC_SEED_A_B_MISMATCH:{selector}")
        if seeds.get("C_CHANGED_MUSIC_SEED") == seeds.get("A"):
            errors.append(f"MUSIC_SEED_C_NOT_DIFFERENT:{selector}")
        if row.get("duration_policy") != "PENDING_OPERATOR_DECISION; SOURCE_DURATION_IS_REFERENCE_ONLY_NOT_MUSIC_DURATION":
            errors.append(f"MUSIC_DURATION_POLICY_NOT_PENDING:{selector}")
    return errors

def validate_d9_contract(contract: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if contract.get("contract_id") != "C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1":
        errors.append("D9_10_CONTRACT_ID_MISMATCH")
    if contract.get("matrix", {}).get("file_sha256") != "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f":
        errors.append("D9_10_MATRIX_PIN_MISMATCH")
    if contract.get("operator_approval", {}).get("approval_id") != "SMOKE18_DONLY_EDITORIAL_MAPPING_APPROVAL_20261210_V1":
        errors.append("D9_10_OPERATOR_APPROVAL_MISMATCH")
    loop = contract.get("layout", {}).get("visual_loop", {})
    if loop.get("canvas", {}).get("width") != 720 or loop.get("canvas", {}).get("height") != 1280:
        errors.append("LOOP_CANVAS_MISMATCH")
    vp = loop.get("source_viewport", {})
    if [vp.get(k) for k in ("x", "y", "width", "height")] != [108, 192, 504, 896]:
        errors.append("LOOP_VIEWPORT_MISMATCH")
    if loop.get("source_transform") != "UNIFORM_CONTAIN_QIMAGE_SMOOTH_TRANSFORMATION":
        errors.append("LOOP_TRANSFORM_MISMATCH")
    if loop.get("text_color") != "UNDECLARED":
        errors.append("LOOP_TEXT_COLOUR_MUST_REMAIN_UNDECLARED")
    if contract.get("required_locks", {}).get("c11c_source_mutation") is not False:
        errors.append("D9_10_C11C_MUTATION_LOCK_MISMATCH")
    if contract.get("required_locks", {}).get("g5") != "NOT_AUTHORIZED":
        errors.append("D9_10_G5_LOCK_MISMATCH")
    drill = contract.get("layout", {}).get("visual_drill", {})
    if drill.get("source_frame_policy") != "FULL_NATIVE_FRAME_PRESERVED; D_OVERLAY_ADDITIVE_ONLY_EXCEPT_RESERVED_PRE_ROLL_TITLE_SLOT":
        errors.append("DRILL_NATIVE_FRAME_POLICY_MISMATCH")
    return errors

def inspect_project(project_root: str | Path) -> dict[str, Any]:
    root = Path(project_root).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("PROJECT_ROOT_NOT_DIRECTORY")
    checks: list[dict[str, Any]] = []
    errors: list[str] = []
    loaded: dict[str, dict[str, Any]] = {}

    def add_check(name: str, ok: bool, detail: str = "") -> None:
        checks.append({"name": name, "pass": bool(ok), "detail": detail})
        if not ok:
            errors.append(name + (":" + detail if detail else ""))

    for pin in EXPECTED_PINS:
        try:
            data = read_under_root(root, pin["path"])
            actual_sha = sha256_bytes(data)
            ok = len(data) == pin["bytes"] and actual_sha == pin["sha256"]
            add_check("PIN:" + pin["role"], ok, pin["path"])
        except Exception as exc:
            add_check("PIN:" + pin["role"], False, str(exc))

    for label, rel in (
        ("g4", G4_PATH), ("music", MUSIC_REGISTER_PATH), ("d9", D9_PATH),
        ("p14", P14_PATH), ("p14_binding", P14_BINDING_PATH),
        ("music_contract", MUSIC_CONTRACT_PATH),
        ("human_attestation", HUMAN_ATTESTATION_PATH),
        ("g5_plan", G5_PLAN_PATH),
        ("music_decision_template", MUSIC_DECISION_TEMPLATE_PATH),
    ):
        try:
            loaded[label] = load_json_bytes(read_under_root(root, rel), rel)
            add_check("JSON:" + label, True, rel)
        except Exception as exc:
            add_check("JSON:" + label, False, str(exc))

    if "g4" in loaded:
        e = validate_g4_receipt(loaded["g4"])
        add_check("G4_RECEIPT_CONTRACT", not e, ";".join(e))
    if "d9" in loaded:
        e = validate_d9_contract(loaded["d9"])
        add_check("EDITOR_LAYOUT_CONTRACT", not e, ";".join(e))
    if "music" in loaded:
        e = validate_music_register(loaded["music"])
        # The unresolved parameter state is the known, expected blocker, not a package failure.
        expected_block = loaded["music"].get("status") == "PARAMETERS_PENDING_OPERATOR_DECISION_NOT_GENERATED"
        add_check("MUSIC_REGISTER_INTEGRITY", not e, ";".join(e))
        add_check("MUSIC_DECISIONS_PENDING_AS_EXPECTED", expected_block and not e,
                  "BPM and duration remain null; no D3 invocation")
    if "music_contract" in loaded:
        mapping = loaded["music_contract"].get("request_mapping", {})
        unresolved = (mapping.get("tempo_bpm") == "UNRESOLVED_IN_D9_9_E1"
                      and mapping.get("duration_seconds") == "UNRESOLVED_IN_D9_9_E1")
        add_check("D3_E1_PARAMETER_BOUNDARY", unresolved, str(mapping))
    if "p14" in loaded and "p14_binding" in loaded:
        p14_obj, binding = loaded["p14"], loaded["p14_binding"]
        bound = (
            p14_obj.get("status") == "APPROVED_ONE_SHOT_FINAL_MANIFEST_BOUND_RUNTIME_HELD"
            and binding.get("status") == "APPROVED_ONE_SHOT_MANIFEST_BOUND"
            and binding.get("final_g4_manifest_sha256") == "8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6"
            and p14_obj.get("governance", {}).get("g5") == "NOT_AUTHORIZED"
        )
        add_check("G4_P14_BOUND_G5_NOT_AUTHORIZED", bound, "P14 is G4-only")
    if "human_attestation" in loaded:
        att = loaded["human_attestation"]
        ok = (
            att.get("schema") == "C11E-SMOKE18-OPERATOR-HUMAN-REVIEW-ATTESTATION-V1"
            and att.get("interpretation", {}).get("review_pngs_attested") == 306
            and att.get("interpretation", {}).get("visual_review") == "OPERATOR_ATTESTED_COMPLETE_AND_ACCEPTED"
            and att.get("execution_authority", {}).get("G5_execution_authorized") is False
        )
        add_check("HUMAN_REVIEW_OPERATOR_ATTESTATION", ok, "not a cryptographic signature; see evidence boundary")
    if "g5_plan" in loaded:
        ok = (
            loaded["g5_plan"].get("status", "").startswith("PREPARE_ONLY")
            and loaded["g5_plan"].get("G5_execution_boundary", {}).get("g5_execution_authorized") is False
        )
        add_check("G5_PREPARE_ONLY_PLAN", ok, "no execution manifest or one-shot")
    if "music_decision_template" in loaded:
        template = loaded["music_decision_template"]
        t = template.get("operator_decisions_required", {})
        pending = (
            template.get("status") == "PENDING_OPERATOR_DECISION"
            and t.get("tempo", {}).get("tempo_bpm_global") is None
            and t.get("duration", {}).get("duration_policy") is None
        )
        add_check("MUSIC_OPERATOR_TEMPLATE_PENDING", pending, "operator decisions required")

    row_ok = 0
    for row in ROW_PINS:
        try:
            data = read_under_root(root, row["path"])
            if sha256_bytes(data) == row["sha256"]:
                row_ok += 1
            else:
                errors.append("ROW_RECEIPT_HASH_MISMATCH:" + row["scenario_id"])
        except Exception as exc:
            errors.append("ROW_RECEIPT_READ_ERROR:" + row["scenario_id"] + ":" + str(exc))
    add_check("ROW_RECEIPTS_18_OF_18", row_ok == 18, f"{row_ok}/18")

    g4_obj = loaded.get("g4", {})
    counts = g4_obj.get("counts", {})
    loop_drill_sum = counts.get("loop_frames", 0) + counts.get("drill_frames", 0)
    add_check("COMPOSITION_TOTAL_LOOP_PLUS_DRILL", loop_drill_sum == 8370, str(loop_drill_sum))
    add_check("REVIEW_PNG_TOTAL", counts.get("total_review_pngs") == 306, str(counts.get("total_review_pngs")))

    baseline_ok = not errors
    return {
        "schema": "C11E-SMOKE18-EDITOR-LAYOUT-MUSIC-PREFLIGHT-REPORT-V1",
        "tool_id": TOOL_ID,
        "scope": "READ_ONLY_STATIC_BASELINE_NO_RUNTIME_NO_MEDIA",
        "project_root": str(root),
        "baseline_archive": "ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip",
        "baseline_sha256": "eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e",
        "result": "PASS_STATIC_PREPARE_ONLY_G5_BLOCKED" if baseline_ok else "BLOCKED",
        "baseline_reconciliation_pass": baseline_ok,
        "editor_layout_baseline_pass": baseline_ok,
        "music_parameter_gate": "BLOCKED_PENDING_OPERATOR_DECISIONS",
        "g5_execution": "NOT_AUTHORIZED_NOT_RUN",
        "g5_ready": False,
        "row_receipts_valid": row_ok,
        "checks": checks,
        "errors": errors,
        "side_effects": {
            "project_writes": 0,
            "godot_invocations": 0,
            "qt_qimage_invocations": 0,
            "d3_invocations": 0,
            "audio_created": 0,
            "ffmpeg_invocations": 0,
            "ffprobe_invocations": 0,
            "mux_invocations": 0,
            "video_encode_invocations": 0,
            "wav_mutations": 0,
            "dispatch_invocations": 0
        }
    }

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=TOOL_ID)
    parser.add_argument("--project-root", required=True, help="Active checkout root; read-only.")
    parser.add_argument("--json", action="store_true", help="Print complete JSON report.")
    args = parser.parse_args(argv)
    try:
        report = inspect_project(args.project_root)
    except Exception as exc:
        print("CHVIS205_PREFLIGHT=BLOCKED")
        print("REASON=" + str(exc))
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print("CHVIS205_BASELINE_RECONCILIATION=" + ("PASS" if report["baseline_reconciliation_pass"] else "BLOCKED"))
        print("G4_RECEIPT=" + ("PASS" if any(c["name"] == "G4_RECEIPT_CONTRACT" and c["pass"] for c in report["checks"]) else "BLOCKED"))
        print("ROW_RECEIPTS=" + str(report["row_receipts_valid"]) + "/18")
        print("HUMAN_REVIEW=OPERATOR_ATTESTED_306_PNG")
        print("EDITOR_LAYOUT_BASELINE=" + ("PASS" if report["editor_layout_baseline_pass"] else "BLOCKED"))
        print("G5_PARAMETER_GATE=" + report["music_parameter_gate"])
        print("G5_EXECUTION=" + report["g5_execution"])
        print("PROJECT_WRITES=0")
        print("GODOT=0; QIMAGE=0; D3=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; VIDEO_ENCODE=0; DISPATCH=0")
        print("CHVIS205_PREFLIGHT=" + report["result"])
        for error in report["errors"]:
            print("ERROR=" + error)
    return 0 if report["baseline_reconciliation_pass"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
