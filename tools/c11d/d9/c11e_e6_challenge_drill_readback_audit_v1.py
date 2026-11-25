#!/usr/bin/env python3
"""Read-only Challenge/Drill E6 evidence reconciliation; never invokes runtimes/media."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath
from typing import Any

SCHEMA = "C11E-E6-CHALLENGE-DRILL-READBACK-AUDIT-V1"
C11C_SHA = "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"
C11C_BYTES = 796318
D48_SHA = "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"
D48_BYTES = 12996

CHALLENGE_RUN_ID = "E6CHLIVECONTRACT_20261119T081811Z_D0FCF727"
CHALLENGE_PLAN = (
    "artifacts/tests/c11e/e6_challenge_live_consumer_readback_prepare_only/"
    + CHALLENGE_RUN_ID + "/E6_CHALLENGE_LIVE_CONSUMER_READBACK_PLAN_V1.json"
)
CHALLENGE_PLAN_SHA = "e6ee9c9ac850df2a5579c26743c116392ade1ae349fb905a36b55f907dd43e82"
CHALLENGE_RECEIPT = (
    "artifacts/tests/c11e/e6_challenge_live_consumer_readback_prepare_only/"
    + CHALLENGE_RUN_ID + "/E6_CHALLENGE_LIVE_CONSUMER_READBACK_RECEIPT_V1.json"
)
CHALLENGE_RECEIPT_SHA = "b12e3e45e48917b6f4af7aa6b0e54f113473e17825641482f6c39763feab1eb0"

BINDING_RUN_ID = "E6CHEDITORIALBIND_20261119T074340Z_361029B4"
BINDING_ROOT = (
    "artifacts/tests/c11e/e6_challenge_editorial_binding_prepare_only/" + BINDING_RUN_ID
)
BINDING_MANIFEST = BINDING_ROOT + "/E6_CHALLENGE_EDITORIAL_BINDING_MANIFEST_V1.json"
BINDING_MANIFEST_SHA = "1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16a4e6a54e8ff3"
BINDING_RECEIPT = BINDING_ROOT + "/E6_CHALLENGE_EDITORIAL_BINDING_RECEIPT_V1.json"
BINDING_RECEIPT_SHA = "ef0e2b7b6c3efdbb6a715730b783da79c0c13f5ca9df34e00e2ce6cbfcbc6b83"
BINDING_INSTALL_RECEIPT = (
    "artifacts/tests/c11e/e6_challenge_editorial_binding_install/"
    "E6CHEDITORIALBINDINST_20261119T074334Z_D3D46775/INSTALL_RECEIPT_V1.json"
)
BINDING_INSTALL_RECEIPT_SHA = "0fb637e97dcdd18f32e769d22f15a540481034641b7116fb1693eaf2c1e139aa"

CHALLENGE_CONSUMER = "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd"
CHALLENGE_CONSUMER_SHA = "eba81fff4c24ca75033c8f963665df1961136046c41fee0e88681fe55a631203"
CHALLENGE_ADAPTER = "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd"
CHALLENGE_ADAPTER_SHA = "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"

CHALLENGE_ROUTE_DEPENDENCIES = {
    "project.godot": (868, "d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"),
    "Main.tscn": (1086, "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"),
    "core/authoring/ChallengeMigrationAdapter.gd": (8977, "79099cbb5fea9d9c5c519370b1c56d72c8394db14e9adf5b0bb744410e507c13"),
    "core/execution/ChallengeTimelineBuilder.gd": (3721, "35a47ad126a2e11577933a03b251f47732e580693e5c08e45d3b6af047c8c9af"),
    "core/authoring/ChallengeTimeLiine.gd": (1501, "a0276e86ac27389f4abd0d5cd9b998e97a32162de44e2f917d7158255892ce71"),
    "core/authoring/TemporalCore.gd": (851, "f076e9090c3d13be63b7ccda91a5861576a4d32eb673380a95272b3b3fa27966"),
    "core/validation/ChallengeDefinitionValidator.gd": (4906, "d7c1c50f505853ebef376b75ac8ef675a4bab24d6733c96bc14a00db0d3904c4"),
    "core/presentation/PresentationProfile.gd": (8837, "187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24"),
    "core/validation/PresentationProfileValidator.gd": (4517, "486191d276b4dbc62acc1ff43121ddb5eca8a74e0f22e270b5c429694f83ad49"),
}

CHALLENGE_SELECTORS = {
    "CHALLENGE_001": {"gameplay_seed": 193847, "fps": 60, "frames": 540},
    "CHALLENGE_002": {"gameplay_seed": 987654, "fps": 60, "frames": 600},
    "CHALLENGE_004": {"gameplay_seed": 314159, "fps": 60, "frames": 900},
    "CHALLENGE_005": {"gameplay_seed": 998877, "fps": 60, "frames": 420},
    "CHALLENGE_006": {"gameplay_seed": 884422, "fps": 60, "frames": 540},
    "CHALLENGE_007": {"gameplay_seed": 7770001, "fps": 60, "frames": 600},
}
CHALLENGE_VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")

DRILL_DECISION_RECORD = "docs/current/e/C11E_E4C_DRILL_COMPOSITION_OPERATOR_DECISION_RECORD_20261112_V2.json"
DRILL_DECISION_RECORD_SHA = "bceef9a22c27447ccbef5487339c25626e4cb4c5d32509809b832411655914e8"
DRILL_TIMEBASE_PROPOSAL = "definitions/c11d/production/C11E_E4C_DRILL_PRESENTATION_TIMEBASE_PROPOSAL_V1.json"
DRILL_TIMEBASE_PROPOSAL_SHA = "44ab3b0fa09a6f7d42cd8cf2f1122cada6cbffe16a7a6b53c2af5e88d5daddc8"
DRILL_E4C_CLOSEOUT = "docs/current/e/C11E_E4C_DRILL_EXECUTION_PLAN_20261116_V59.md"
DRILL_E4C_CLOSEOUT_SHA = "1426f94371f743ce1d51b871b566607df4a612c2a6511f80be3fd493aa16fcea"
DRILL_SOURCE_PHASE_AUDIT = "docs/current/e/C11E_E4C_DRILL_SOURCE_PHASE_OWNERSHIP_AUDIT_20261110_V2.json"
DRILL_SOURCE_PHASE_AUDIT_SHA = "2a47a8db68c458c237eeceae1d35cef8bceecb9049ce5cf6067ee905190ccddc"
DRILL_HYDRATION_REPORT = (
    "artifacts/tests/c11e/e6_reuse_evidence_hydration_v2/"
    "E6HYDRATE_20261118T073344Z_1A9D7C52/"
    "E6HYDRATE_20261118T073344Z_1A9D7C52_REPORT_V2.json"
)
DRILL_HYDRATION_REPORT_SHA = "11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77"
DRILL_HYDRATION_REPORT_BYTES = 880211

DRILL_ROWS = [
    {
        "scenario_id": "E6-DR-01",
        "path": "artifacts/production/c11e/E4C-TRK-T2-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7",
        "family": "tracking", "tier": 2, "profile": "FLOWING_VECTOR", "frames": 810, "game_frames": 630,
    },
    {
        "scenario_id": "E6-DR-02",
        "path": "artifacts/production/c11e/E4C-PRS-T1-b3abbe94/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7",
        "family": "pursuit", "tier": 1, "profile": "ORGANIC_BLOOM", "frames": 690, "game_frames": 510,
    },
    {
        "scenario_id": "E6-DR-03",
        "path": "artifacts/production/c11e/E4C-SAC-T1-57fdf44b/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606",
        "family": "saccade", "tier": 1, "profile": "CIRCUIT_PULSE", "frames": 690, "game_frames": 510,
    },
    {
        "scenario_id": "E6-DR-04",
        "path": "artifacts/production/c11e/E4C-PSC-T1-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b",
        "family": "peripheral_scan", "tier": 1, "profile": "ORBITAL_RITUAL", "frames": 690, "game_frames": 510,
    },
    {
        "scenario_id": "E6-DR-05",
        "path": "artifacts/production/c11e/E4C-TRK-T5-6239dd21/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61",
        "family": "tracking", "tier": 5, "profile": "FLOWING_VECTOR", "frames": 810, "game_frames": 630,
    },
    {
        "scenario_id": "E6-DR-06",
        "path": "artifacts/production/c11e/E4C-PSC-T5-b342a227/E4C_DRILL_AV_QUALIFICATION_RECEIPT.json",
        "sha256": "5644ffa386c2d1388e7dd657cb566c796a87de93b22c28db84197dbb8ad3a224",
        "family": "peripheral_scan", "tier": 5, "profile": "ORBITAL_RITUAL", "frames": 690, "game_frames": 510,
    },
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_relative_path(root: Path, relative: str) -> Path:
    """Resolve repository-relative paths and reject absolute/traversal paths."""
    normalized = str(relative).replace("\\", "/")
    parts = normalized.split("/")
    if not normalized or normalized.startswith("/") or re.match(r"^[A-Za-z]:", normalized):
        raise ValueError(f"ABSOLUTE_OR_EMPTY_PATH:{relative}")
    if any(p in ("", ".", "..") for p in parts):
        raise ValueError(f"UNSAFE_PATH:{relative}")
    candidate = root.joinpath(*parts).resolve()
    base = root.resolve()
    try:
        candidate.relative_to(base)
    except ValueError as exc:
        raise ValueError(f"PATH_ESCAPES_PROJECT:{relative}") from exc
    return candidate


def project_path_from_receipt(root: Path, value: str) -> Path:
    """Resolve repo-relative or canonical active-checkout Windows paths.

    The canonical Windows prefix is intentional: it also permits deterministic
    fixture validation against a read-only extracted snapshot on non-Windows
    hosts without changing any paths stored in the source receipts.
    """
    raw = str(value)
    value_win = PureWindowsPath(raw)
    canonical_root = PureWindowsPath(r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS")
    if value_win.is_absolute():
        value_text = str(value_win)
        root_text = str(canonical_root).rstrip("\\/")
        if value_text.casefold() == root_text.casefold():
            return root.resolve()
        prefix = root_text + "\\"
        if not value_text.casefold().startswith(prefix.casefold()):
            raise ValueError(f"RECEIPT_PATH_OUTSIDE_CHECKOUT:{raw}")
        rel = value_text[len(prefix):].replace("\\", "/")
        return safe_relative_path(root, rel)
    return safe_relative_path(root, raw)


def require_file(root: Path, rel: str, expected_sha: str | None = None,
                 expected_bytes: int | None = None, label: str = "FILE") -> dict[str, Any]:
    path = safe_relative_path(root, rel)
    if not path.is_file():
        raise FileNotFoundError(f"{label}_MISSING:{rel}")
    size = path.stat().st_size
    digest = sha256_file(path)
    if expected_bytes is not None and size != int(expected_bytes):
        raise ValueError(f"{label}_BYTES_MISMATCH:{rel}:{size}!={expected_bytes}")
    if expected_sha and digest != expected_sha:
        raise ValueError(f"{label}_SHA256_MISMATCH:{rel}:{digest}!={expected_sha}")
    return {"path": rel, "bytes": size, "sha256": digest, "status": "PASS"}


def verify_sidecar(path: Path, expected_sha: str) -> bool:
    side = Path(str(path) + ".sha256")
    if not side.is_file():
        return False
    first = side.read_text(encoding="ascii", errors="replace").strip().split()
    return bool(first) and first[0].lower() == expected_sha.lower()


def read_json(root: Path, rel: str, expected_sha: str | None = None) -> tuple[dict[str, Any], dict[str, Any]]:
    info = require_file(root, rel, expected_sha, label="JSON")
    obj = json.loads(safe_relative_path(root, rel).read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"JSON_ROOT_NOT_OBJECT:{rel}")
    return obj, info


def validate_challenge_plan(plan: dict[str, Any]) -> dict[str, Any]:
    if plan.get("schema") != "C11E-E6-CHALLENGE-LIVE-CONSUMER-READBACK-PLAN-V1":
        raise ValueError("CHALLENGE_PLAN_SCHEMA_MISMATCH")
    counts = plan.get("counts", {})
    if counts.get("selectors") != 6 or counts.get("probes") != 18:
        raise ValueError("CHALLENGE_PLAN_SELECTOR_PROBE_CARDINALITY")
    if counts.get("envelopes_static_compatible") != 18 or counts.get("frame_sample_vectors") != 117:
        raise ValueError("CHALLENGE_PLAN_ENVELOPE_VECTOR_CARDINALITY")
    if counts.get("visible_field_slots") != 27 or counts.get("omitted_zero_window_field_slots") != 27:
        raise ValueError("CHALLENGE_PLAN_FIELD_SLOT_CARDINALITY")
    if plan.get("run_id") != CHALLENGE_RUN_ID:
        raise ValueError("CHALLENGE_PLAN_RUN_ID_MISMATCH")
    if plan.get("engine_invocation") != "NOT_AUTHORIZED":
        raise ValueError("CHALLENGE_PLAN_ENGINE_AUTHORITY_DRIFT")
    expected_pins = plan.get("consumer_source_pins", {})
    if expected_pins.get("consumer_sha256") != CHALLENGE_CONSUMER_SHA:
        raise ValueError("CHALLENGE_CONSUMER_PIN_IN_PLAN_MISMATCH")
    if expected_pins.get("adapter_sha256") != CHALLENGE_ADAPTER_SHA:
        raise ValueError("CHALLENGE_ADAPTER_PIN_IN_PLAN_MISMATCH")
    if expected_pins.get("gdscript_runtime_executed") is not False:
        raise ValueError("CHALLENGE_PLAN_RUNTIME_STATE_DRIFT")

    outputs = plan.get("outputs", [])
    frame_plans = plan.get("runtime_frame_plans", [])
    if len(outputs) != 18 or len(frame_plans) != 18:
        raise ValueError("CHALLENGE_PLAN_ROW_ARRAY_CARDINALITY")
    variants_seen: dict[str, list[str]] = {}
    vector_total = 0
    details = []
    for i, (entry, frames) in enumerate(zip(outputs, frame_plans)):
        selector = entry.get("selector")
        variant = entry.get("variant")
        if selector not in CHALLENGE_SELECTORS or variant not in CHALLENGE_VARIANTS:
            raise ValueError(f"CHALLENGE_SELECTOR_VARIANT_INVALID:{i}")
        if frames.get("selector") != selector or frames.get("variant") != variant:
            raise ValueError(f"CHALLENGE_FRAME_PLAN_IDENTITY_MISMATCH:{i}")
        expected = CHALLENGE_SELECTORS[selector]
        if frames.get("source_fps") != expected["fps"] or frames.get("total_frames") != expected["frames"]:
            raise ValueError(f"CHALLENGE_TIMEBASE_MISMATCH:{selector}:{variant}")
        samples = frames.get("frame_samples", [])
        if len(samples) != entry.get("frame_sample_count"):
            raise ValueError(f"CHALLENGE_FRAME_SAMPLE_COUNT_MISMATCH:{selector}:{variant}")
        for sample in samples:
            if sample.get("expected_mount_count") != 1:
                raise ValueError(f"CHALLENGE_MOUNT_COUNT_EXPECTATION_MISMATCH:{selector}:{variant}")
            if sample.get("expected_reserved_header_footer_bands") != "BLACK":
                raise ValueError(f"CHALLENGE_RESERVED_BAND_EXPECTATION_MISMATCH:{selector}:{variant}")
        vector_total += len(samples)
        variants_seen.setdefault(selector, []).append(variant)
        details.append({
            "selector": selector,
            "variant": variant,
            "source_fps": frames["source_fps"],
            "source_frames": frames["total_frames"],
            "frame_samples": len(samples),
            "bound_envelope_path": entry["bound_envelope_path"],
            "bound_envelope_sha256": entry["bound_envelope_sha256"],
            "status": "STATIC_PLAN_PASS",
        })
    if vector_total != 117:
        raise ValueError(f"CHALLENGE_VECTOR_TOTAL_MISMATCH:{vector_total}")
    for selector in CHALLENGE_SELECTORS:
        if sorted(variants_seen.get(selector, [])) != sorted(CHALLENGE_VARIANTS):
            raise ValueError(f"CHALLENGE_VARIANT_SET_MISMATCH:{selector}")
    return {"rows": details, "vectors": vector_total, "selector_count": len(variants_seen)}


def validate_challenge_envelopes(root: Path, plan: dict[str, Any]) -> list[dict[str, Any]]:
    results = []
    expected_seed = {
        "CHALLENGE_001": 193847, "CHALLENGE_002": 987654, "CHALLENGE_004": 314159,
        "CHALLENGE_005": 998877, "CHALLENGE_006": 884422, "CHALLENGE_007": 7770001,
    }
    for entry in plan["outputs"]:
        rel = entry["bound_envelope_path"]
        expected_sha = entry["bound_envelope_sha256"]
        info = require_file(root, rel, expected_sha, label="CHALLENGE_BOUND_ENVELOPE")
        path = safe_relative_path(root, rel)
        sidecar_ok = verify_sidecar(path, expected_sha)
        if not sidecar_ok:
            raise ValueError(f"CHALLENGE_ENVELOPE_SIDECAR_MISMATCH:{rel}")
        envelope = json.loads(path.read_text(encoding="utf-8"))
        selector = entry["selector"]
        variant = entry["variant"]
        intent = envelope.get("e1_intent", {})
        selection_id = intent.get("request", {}).get("selection", {}).get("variant_id")
        gameplay_seed = intent.get("seed_domains", {}).get("gameplay", {}).get("value")
        music = intent.get("music_contract", {})
        music_seed = music.get("engine_request", {}).get("music_seed")
        if envelope.get("challenge_id") != selector or selection_id != selector:
            raise ValueError(f"CHALLENGE_ENVELOPE_SELECTOR_MISMATCH:{selector}:{variant}")
        if gameplay_seed != expected_seed[selector]:
            raise ValueError(f"CHALLENGE_ENVELOPE_GAMEPLAY_SEED_MISMATCH:{selector}:{variant}")
        expected_music_seed = 840002 if variant == "C_CHANGED_MUSIC_SEED" else 840001
        if music_seed != expected_music_seed:
            raise ValueError(f"CHALLENGE_ENVELOPE_MUSIC_SEED_MISMATCH:{selector}:{variant}")
        if music.get("engine_request", {}).get("tempo_bpm") is not None or music.get("engine_request", {}).get("duration_seconds") is not None:
            raise ValueError(f"CHALLENGE_MUSIC_ENGINE_DEFAULTS_MATERIALIZED:{selector}:{variant}")
        boundary = intent.get("execution_boundary", {})
        if boundary.get("production_execution") is not False or boundary.get("media_created") is not False:
            raise ValueError(f"CHALLENGE_ENVELOPE_BOUNDARY_DRIFT:{selector}:{variant}")
        output = intent.get("output", {})
        if output.get("created") is not False or output.get("overwrite_policy") != "DENY_EXISTING":
            raise ValueError(f"CHALLENGE_ENVELOPE_OUTPUT_BOUNDARY_DRIFT:{selector}:{variant}")
        planned_root = output.get("planned_root")
        if not planned_root:
            raise ValueError(f"CHALLENGE_PLANNED_ROOT_MISSING:{selector}:{variant}")
        planned = safe_relative_path(root, planned_root)
        if planned.exists():
            raise FileExistsError(f"CHALLENGE_PLANNED_ROOT_COLLISION:{planned_root}")
        results.append({**info, "selector": selector, "variant": variant,
                        "gameplay_seed": gameplay_seed, "music_seed_proposal": music_seed,
                        "sidecar": "PASS", "planned_root_absent": True})
    return results


def _get_video_audio_streams(ffprobe: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    streams = ffprobe.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    if len(video) != 1 or len(audio) != 1 or len(streams) != 2:
        raise ValueError("DRILL_FINAL_STREAM_CARDINALITY")
    return video[0], audio[0]


def validate_drill_receipt_core(receipt: dict[str, Any], row: dict[str, Any]) -> dict[str, Any]:
    if receipt.get("schema") != "C11E-E4C-DRILL-SHARED-EXECUTION-RECEIPT-V1":
        raise ValueError(f"DRILL_RECEIPT_SCHEMA:{row['scenario_id']}")
    if receipt.get("status") != "PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION":
        raise ValueError(f"DRILL_RECEIPT_STATUS:{row['scenario_id']}")
    if receipt.get("family") != row["family"] or receipt.get("tier") != row["tier"]:
        raise ValueError(f"DRILL_SELECTOR_IDENTITY:{row['scenario_id']}")
    if receipt.get("family_music_profile") != row["profile"]:
        raise ValueError(f"DRILL_FAMILY_MUSIC_PROFILE:{row['scenario_id']}")
    if receipt.get("gameplay_seed") != 12345:
        raise ValueError(f"DRILL_GAMEPLAY_SEED:{row['scenario_id']}")
    if (receipt.get("music_seed_a"), receipt.get("music_seed_b"), receipt.get("music_seed_c_changed")) != (840001, 840001, 840002):
        raise ValueError(f"DRILL_MUSIC_SEED_DOMAIN:{row['scenario_id']}")
    if receipt.get("family_adapter_preparation_status") != "NOT_CONNECTED_E1":
        raise ValueError(f"DRILL_FAMILY_ADAPTER_BOUNDARY:{row['scenario_id']}")
    if receipt.get("production_dispatch") is not False or receipt.get("production_release") is not False or receipt.get("release_authority") != "NONE":
        raise ValueError(f"DRILL_GOVERNANCE_BOUNDARY:{row['scenario_id']}")
    if receipt.get("c11c_source_mutation") is not False or receipt.get("c11c_frozen_manifest_unchanged") is not True:
        raise ValueError(f"DRILL_C11C_IMMUTABILITY:{row['scenario_id']}")
    if receipt.get("c11c_manifest_sha256") != C11C_SHA:
        raise ValueError(f"DRILL_FROZEN_MANIFEST_PIN:{row['scenario_id']}")
    if receipt.get("source_pin_count") != 91 or receipt.get("source_pins_pre_post_equal") is not True:
        raise ValueError(f"DRILL_SOURCE_PIN_CARDINALITY_OR_EQUALITY:{row['scenario_id']}")
    groups = [receipt.get(k, []) for k in ("source_pins_pre_execution", "source_pins_immediately_pre_renderer", "source_pins_post_execution")]
    if any(len(g) != 91 for g in groups):
        raise ValueError(f"DRILL_SOURCE_PIN_STAGE_COUNT:{row['scenario_id']}")
    canonical = lambda a: [(x.get("path"), x.get("sha256"), x.get("bytes")) for x in a]
    if canonical(groups[0]) != canonical(groups[1]) or canonical(groups[0]) != canonical(groups[2]):
        raise ValueError(f"DRILL_SOURCE_PIN_STAGES_DIVERGED:{row['scenario_id']}")

    timeline = receipt.get("native_timeline", {})
    fps = timeline.get("fps")
    if fps != 30 or timeline.get("total_frames") != row["frames"] or timeline.get("gameplay_frames") != row["game_frames"]:
        raise ValueError(f"DRILL_NATIVE_TIMELINE:{row['scenario_id']}")
    if timeline.get("pre_roll_frames") != 90 or timeline.get("end_cta_frames") != 90:
        raise ValueError(f"DRILL_COUNTDOWN_PHASE_FRAME_COUNT:{row['scenario_id']}")
    duration = row["frames"] / 30.0
    if float(timeline.get("duration_seconds", -1)) != duration:
        raise ValueError(f"DRILL_TIMELINE_DURATION:{row['scenario_id']}")
    comp = receipt.get("d_composition", {})
    expected_counts = {"PRE_ROLL": 90, "GAME": row["game_frames"], "END_CTA": 90}
    if comp.get("phase_counts") != expected_counts or comp.get("frames_expected") != row["frames"] or comp.get("frames_composed") != row["frames"]:
        raise ValueError(f"DRILL_COMPOSITION_PHASE_COUNTS:{row['scenario_id']}")
    for sample in comp.get("sampled_frames", []):
        phase = sample.get("phase")
        frame_index = sample.get("frame_index")
        phase_index = sample.get("phase_index")
        final_index = sample.get("final_presentation_frame_index")
        if phase == "GAME" and final_index != 90 + phase_index:
            raise ValueError(f"DRILL_GAME_TO_PRESENTATION_MAPPING:{row['scenario_id']}")
        if phase in ("PRE_ROLL", "END_CTA") and final_index != frame_index:
            raise ValueError(f"DRILL_NATIVE_PHASE_FRAME_MAPPING:{row['scenario_id']}:{phase}")
    if receipt.get("d_postcomposition") is not True or receipt.get("audio_generated") is not True or receipt.get("ffmpeg_decode_encode_mux") is not True:
        raise ValueError(f"DRILL_HISTORICAL_AV_COMPLETENESS:{row['scenario_id']}")

    music = receipt.get("family_music", {})
    if music.get("same_seed_ab_identical") is not True or music.get("changed_seed_c_distinct") is not True:
        raise ValueError(f"DRILL_MUSIC_REPEATABILITY:{row['scenario_id']}")
    a, b, c = music.get("A", {}), music.get("B", {}), music.get("C", {})
    if not (a.get("sha256") == b.get("sha256") and a.get("seed") == b.get("seed") == 840001 and c.get("seed") == 840002 and c.get("sha256") != a.get("sha256")):
        raise ValueError(f"DRILL_WAV_IDENTITY:{row['scenario_id']}")
    bit = receipt.get("bitstream_isolation", {})
    if bit.get("video_stream_identical") is not True or bit.get("audio_stream_changed") is not True:
        raise ValueError(f"DRILL_AV_BITSTREAM_ISOLATION:{row['scenario_id']}")
    if bit.get("video_stream_sha256_A") != bit.get("video_stream_sha256_C") or bit.get("audio_stream_sha256_A") == bit.get("audio_stream_sha256_C"):
        raise ValueError(f"DRILL_AV_STREAM_HASH_ISOLATION:{row['scenario_id']}")

    final_checks = []
    for final_key in ("final_A", "final_C_changed_music"):
        final = receipt.get(final_key, {})
        if abs(float(final.get("duration_seconds", -1)) - duration) > 1e-6:
            raise ValueError(f"DRILL_FINAL_DURATION:{row['scenario_id']}:{final_key}")
        if abs(float(final.get("av_start_delta_seconds", -999))) > 1e-9:
            raise ValueError(f"DRILL_AV_START_DELTA:{row['scenario_id']}:{final_key}")
        video, audio = _get_video_audio_streams(final.get("ffprobe", {}))
        if (video.get("codec_name") != "h264" or video.get("profile") != "High" or
                video.get("width") != 720 or video.get("height") != 1280 or
                video.get("pix_fmt") != "yuv420p" or video.get("color_range") != "tv" or
                video.get("avg_frame_rate") != "30/1" or str(video.get("nb_frames")) != str(row["frames"])):
            raise ValueError(f"DRILL_VIDEO_METADATA:{row['scenario_id']}:{final_key}")
        if (audio.get("codec_name") != "aac" or audio.get("profile") != "LC" or
                str(audio.get("sample_rate")) != "48000" or audio.get("channels") != 2 or
                audio.get("channel_layout") != "stereo"):
            raise ValueError(f"DRILL_AUDIO_METADATA:{row['scenario_id']}:{final_key}")
        final_checks.append({"artifact": final_key, "duration_seconds": duration,
                             "video_frames": row["frames"], "video": "H264_HIGH_720x1280_YUV420P_TV_30FPS",
                             "audio": "AAC_LC_48KHZ_STEREO", "av_start_delta_seconds": 0.0,
                             "status": "PASS"})
    return {
        "scenario_id": row["scenario_id"], "family": row["family"], "tier": row["tier"],
        "duration_seconds": duration, "fps": 30, "total_frames": row["frames"],
        "phase_frames": expected_counts, "profile": row["profile"],
        "source_pin_count_per_stage": 91, "source_pin_stages_equal": True,
        "music_seed_relation": "A_B_840001_IDENTICAL_C_840002_DISTINCT",
        "video_audio_isolation": "VIDEO_A_C_IDENTICAL_AUDIO_A_C_DISTINCT",
        "final_checks": final_checks, "status": "E4C_REUSE_EVIDENCE_CONTRACT_PASS",
    }


def validate_drill_media_refs(root: Path, receipt: dict[str, Any], row: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    file_checks: list[dict[str, Any]] = []
    log_checks: list[dict[str, Any]] = []
    for variant in ("A", "B", "C"):
        item = receipt["family_music"][variant]
        path = project_path_from_receipt(root, item["path"])
        rel = path.relative_to(root.resolve()).as_posix()
        file_checks.append(require_file(root, rel, item["sha256"], item["bytes"], f"DRILL_WAV_{variant}"))
    for key in ("final_A", "final_C_changed_music", "final_product"):
        item = receipt[key]
        path = project_path_from_receipt(root, item["path"])
        rel = path.relative_to(root.resolve()).as_posix()
        file_checks.append(require_file(root, rel, item["sha256"], item["bytes"], f"DRILL_{key}"))
    item = receipt["native_source"]
    path = project_path_from_receipt(root, item["mp4"])
    rel = path.relative_to(root.resolve()).as_posix()
    file_checks.append(require_file(root, rel, item["mp4_sha256"], item["mp4_bytes"], "DRILL_NATIVE_SOURCE"))
    launcher = receipt["native_launcher_invocation"]
    path = project_path_from_receipt(root, launcher["wrapper_path"])
    rel = path.relative_to(root.resolve()).as_posix()
    file_checks.append(require_file(root, rel, launcher["wrapper_sha256"], label="DRILL_LAUNCHER_WRAPPER"))
    for log_key in ("source_decode_log", "video_encode_log"):
        path = project_path_from_receipt(root, receipt["d_composition"][log_key])
        rel = path.relative_to(root.resolve()).as_posix()
        if not path.is_file():
            raise FileNotFoundError(f"DRILL_LOG_MISSING:{row['scenario_id']}:{log_key}:{rel}")
        log_checks.append({"path": rel, "bytes": path.stat().st_size, "status": "PRESENT"})
    return file_checks, log_checks


def verify_drill_source_pins(root: Path, receipts: list[tuple[dict[str, Any], dict[str, Any]]]) -> tuple[int, list[dict[str, Any]]]:
    unique: dict[str, tuple[str, int, str]] = {}
    for receipt, row in receipts:
        groups = [receipt[k] for k in ("source_pins_pre_execution", "source_pins_immediately_pre_renderer", "source_pins_post_execution")]
        for pin in groups[0]:
            rel = str(pin["path"])
            key = rel.casefold()
            item = (rel, int(pin["bytes"]), str(pin["sha256"]))
            if key in unique and unique[key][1:] != item[1:]:
                raise ValueError(f"DRILL_SHARED_SOURCE_PIN_CONFLICT:{rel}")
            unique[key] = item
    checks = []
    for rel, size, digest in unique.values():
        checks.append(require_file(root, rel, digest, size, "DRILL_SOURCE_PIN"))
    return len(checks), checks


def validate_drill_decision(root: Path) -> dict[str, Any]:
    record, info = read_json(root, DRILL_DECISION_RECORD, DRILL_DECISION_RECORD_SHA)
    proposal_info = require_file(root, DRILL_TIMEBASE_PROPOSAL, DRILL_TIMEBASE_PROPOSAL_SHA, label="DRILL_TIMEBASE_PROPOSAL")
    decisions = {d.get("decision_id"): d for d in record.get("decisions", [])}
    timebase = decisions.get("E4C_DRILL_GAME_TO_FINAL_PRESENTATION_TIMEBASE")
    geometry = decisions.get("E4C_DRILL_SOCIAL_BODY_PIXEL_EXACT_GEOMETRY")
    if not timebase or timebase.get("decision") != "USER_DIRECTED_APPROVE_D_OWNED_V2" or timebase.get("proposal_sha256") != DRILL_TIMEBASE_PROPOSAL_SHA:
        raise ValueError("DRILL_TIMEBASE_DECISION_RECORD_NOT_APPROVED")
    if not geometry or geometry.get("decision") != "USER_DIRECTED_APPROVE_D_OWNED_V2":
        raise ValueError("DRILL_GEOMETRY_DECISION_RECORD_NOT_APPROVED")
    scope = record.get("scope_boundary", {})
    if scope.get("godot_invocation_authorized") is not False or scope.get("production_media_creation_authorized") is not False:
        raise ValueError("DRILL_DECISION_SCOPE_OVERCLAIM")
    # The historical source ownership audit has a stale text field. The exact-hash V2 operator decision record supersedes that field.
    old_audit, old_info = read_json(root, DRILL_SOURCE_PHASE_AUDIT, DRILL_SOURCE_PHASE_AUDIT_SHA)
    if old_audit.get("status") != "PASS_READ_ONLY_SOURCE_AUDIT":
        raise ValueError("DRILL_HISTORICAL_PHASE_AUDIT_STATUS")
    if old_audit.get("payload_to_final_presentation_frame_mapping") != "PROPOSED_SEPARATE_TIMEBASE_DECISION_NOT_APPROVED":
        raise ValueError("DRILL_HISTORICAL_PHASE_AUDIT_EXPECTED_STALE_FIELD_CHANGED")
    return {
        "decision_record": info,
        "timebase_proposal": proposal_info,
        "decision": "USER_DIRECTED_APPROVE_D_OWNED_V2",
        "mapping": "final_presentation_frame_index = pre_roll_frames + game_payload_frame_index",
        "phase_contract": "PRE_ROLL_GLOBAL_90; GAME_LOCAL_510_OR_630; END_CTA_GLOBAL_90; DONE_NO_FRAME",
        "godot_invocation_authorized": False,
        "media_creation_authorized": False,
        "historical_audit": old_info,
        "historical_audit_superseded_field": "PROPOSED_SEPARATE_TIMEBASE_DECISION_NOT_APPROVED",
        "status": "APPROVED_DESIGN_TIMEBASE_ONLY_NOT_RUNTIME_AUTHORITY",
    }


def verify_challenge(root: Path) -> dict[str, Any]:
    plan, plan_info = read_json(root, CHALLENGE_PLAN, CHALLENGE_PLAN_SHA)
    receipt, receipt_info = read_json(root, CHALLENGE_RECEIPT)
    if receipt.get("schema") != "C11E-E6-CHALLENGE-LIVE-CONSUMER-READBACK-RECEIPT-V1":
        raise ValueError("CHALLENGE_READBACK_RECEIPT_SCHEMA")
    if receipt.get("run_id") != CHALLENGE_RUN_ID or receipt.get("plan_sha256") != CHALLENGE_PLAN_SHA:
        raise ValueError("CHALLENGE_READBACK_RECEIPT_LINEAGE")
    if receipt.get("status") != "PASS_STATIC_CONSUMER_CONTRACT_18_ENVELOPES_RUNTIME_READBACK_NOT_PERFORMED":
        raise ValueError("CHALLENGE_READBACK_RECEIPT_STATUS")
    if receipt.get("runtime_editorial_readback") != "NOT_PERFORMED":
        raise ValueError("CHALLENGE_READBACK_RUNTIME_STATE")
    governance = receipt.get("governance", {})
    for key in ("audio_generated", "ffmpeg_invoked", "ffprobe_invoked", "godot_invoked", "media_created", "mux_invoked", "production_dispatch", "matrix_frozen"):
        if governance.get(key) is not False:
            raise ValueError(f"CHALLENGE_READBACK_GOVERNANCE:{key}")
    if governance.get("d4_8") != "BLOCKED" or governance.get("release_authority") != "NONE" or governance.get("e6_accepted") != 0:
        raise ValueError("CHALLENGE_READBACK_AUTHORITY_STATE")
    plan_check = validate_challenge_plan(plan)
    envelope_checks = validate_challenge_envelopes(root, plan)
    source_checks = [require_file(root, CHALLENGE_CONSUMER, CHALLENGE_CONSUMER_SHA, label="CHALLENGE_CONSUMER"),
                     require_file(root, CHALLENGE_ADAPTER, CHALLENGE_ADAPTER_SHA, label="CHALLENGE_ADAPTER")]
    extra_deps = []
    for rel, (size, digest) in CHALLENGE_ROUTE_DEPENDENCIES.items():
        extra_deps.append(require_file(root, rel, digest, size, "CHALLENGE_RUNTIME_ROUTE_DEPENDENCY"))
    binding_checks = [
        require_file(root, BINDING_MANIFEST, BINDING_MANIFEST_SHA, label="CHALLENGE_BINDING_MANIFEST"),
        require_file(root, BINDING_RECEIPT, BINDING_RECEIPT_SHA, label="CHALLENGE_BINDING_RECEIPT"),
        require_file(root, BINDING_INSTALL_RECEIPT, BINDING_INSTALL_RECEIPT_SHA, label="CHALLENGE_BINDING_INSTALL_RECEIPT"),
    ]
    # The old capture route audit explicitly states that a D9-owned six-selector movie-maker orchestration seam is absent.
    orchestrator_candidate = root / "tools" / "c11d" / "d9" / "c11e_e6_challenge_movie_maker_orchestrator_v1.py"
    if orchestrator_candidate.exists():
        raise ValueError("CHALLENGE_ORCHESTRATOR_PATH_COLLISION_REVIEW_REQUIRED")
    return {
        "status": "PASS_STATIC_EVIDENCE_RECONCILED_RUNTIME_HELD",
        "readback_plan": plan_info,
        "readback_receipt": receipt_info,
        "plan_counts": plan["counts"],
        "plan_contract": plan_check,
        "bound_envelope_checks": len(envelope_checks),
        "bound_envelopes": envelope_checks,
        "consumer_and_adapter": source_checks,
        "additional_runtime_route_dependencies": extra_deps,
        "verified_additional_route_dependencies": len(extra_deps),
        "binding_lineage": binding_checks,
        "missing_d9_multi_selector_orchestrator": True,
        "runtime_readback": "NOT_PERFORMED",
        "music_tempo_and_duration": "UNRESOLVED_NULL_NOT_MATERIALIZED",
        "challenge_004_reuse": "CONDITIONAL_ONLY",
        "fresh_av_groups_required": ["CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"],
        "scope_limit": "STATIC_RECONCILIATION_ONLY_NO_GODOT_NO_MEDIA",
    }


def verify_drill_hydration_history(root: Path) -> dict[str, Any]:
    report, info = read_json(root, DRILL_HYDRATION_REPORT, DRILL_HYDRATION_REPORT_SHA)
    if info.get("bytes") != DRILL_HYDRATION_REPORT_BYTES:
        raise ValueError("DRILL_HYDRATION_REPORT_BYTES_MISMATCH")
    path = safe_relative_path(root, DRILL_HYDRATION_REPORT)
    if not verify_sidecar(path, DRILL_HYDRATION_REPORT_SHA):
        raise ValueError("DRILL_HYDRATION_REPORT_SIDECAR_MISMATCH")
    if report.get("schema") != "C11E-E6-REUSE-EVIDENCE-HYDRATION-REPORT-V2":
        raise ValueError("DRILL_HYDRATION_SCHEMA_MISMATCH")
    if report.get("status") != "BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE":
        raise ValueError("DRILL_HYDRATION_HISTORICAL_STATUS_CHANGED")
    counts = report.get("counts", {})
    if counts.get("drill_nested_files") != 1680 or counts.get("drill_receipts") != 6:
        raise ValueError("DRILL_HYDRATION_CARDINALITY_MISMATCH")
    checks = report.get("checks", [])
    failed = [x for x in checks if x.get("status") != "PASS"]
    failures_expected = {
        ("CH004_E4A7_NESTED:$.source_pins.d9_editorial.path",
         "tools/c11d/d9/universal_editorial_model.py",
         "5c575be1942ba0613d66579d14db5cf9d7786e7062dfb001bd7be8a2e9c18ae5",
         "dac95fb698b52f96432a517d8ec3196a397e5e6bd3c025300350dd55ddce3afd"),
        ("CH004_E4A7_NESTED:$.source_pins.e1_service.path",
         "c11c-suite/c11c-producer/c11e_production_service.py",
         "348997e575d985fe153a4f433f089c5f205be5d4d8f3853baf07be917a134951",
         "e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87"),
    }
    actual_failures = {
        (x.get("check"), x.get("path"), x.get("expected_sha256"), x.get("actual_sha256"))
        for x in failed
    }
    if actual_failures != failures_expected or report.get("failed_checks") != 2 or report.get("passed_checks") != 1801 or report.get("check_count") != 1803:
        raise ValueError("DRILL_HYDRATION_FAILURE_SET_CHANGED")
    drill_checks = [x for x in checks if str(x.get("check", "")).startswith("E6-DR-")]
    nested = [x for x in drill_checks if "_NESTED:" in str(x.get("check", ""))]
    receipt_checks = [x for x in drill_checks if str(x.get("check", "")).endswith("_RECEIPT")]
    status_checks = [x for x in drill_checks if str(x.get("check", "")).endswith("_RECEIPT_STATUS")]
    if len(nested) != 1680 or len(receipt_checks) != 6 or len(status_checks) != 6:
        raise ValueError("DRILL_HYDRATION_ROW_CHECK_COUNTS")
    if any(x.get("status") != "PASS" for x in drill_checks):
        raise ValueError("DRILL_HYDRATION_DRILL_CHECK_FAILURE")
    for row in DRILL_ROWS:
        receipt_check = next((x for x in receipt_checks if x.get("check") == row["scenario_id"] + "_RECEIPT"), None)
        if not receipt_check or receipt_check.get("path") != row["path"] or receipt_check.get("actual_sha256") != row["sha256"]:
            raise ValueError(f"DRILL_HYDRATION_RECEIPT_LINK:{row['scenario_id']}")
    return {
        "report": info,
        "sidecar": "PASS",
        "status": report["status"],
        "overall_checks": report["check_count"],
        "overall_passed": report["passed_checks"],
        "overall_failures": 2,
        "drill_receipts": len(receipt_checks),
        "drill_nested_file_checks": len(nested),
        "drill_nested_file_checks_passed": len(nested),
        "drill_nested_files_per_row": {r["scenario_id"]: sum(1 for x in nested if str(x.get("check", "")).startswith(r["scenario_id"] + "_NESTED:")) for r in DRILL_ROWS},
        "unrelated_ch004_historical_source_pin_divergences": [
            {"path": x["path"], "expected_sha256": x["expected_sha256"], "actual_sha256": x["actual_sha256"]}
            for x in failed
        ],
        "interpretation": "ALL_SIX_DRILL_NESTED_EVIDENCE_CHECKS_PASS; TWO_FAILURES_ARE_CH004_ONLY_AND_DO_NOT_RELATE_TO_DRILL",
        "binary_media_rehashed_in_this_run": False,
    }


def verify_drill(root: Path) -> dict[str, Any]:
    decision = validate_drill_decision(root)
    closeout_info = require_file(root, DRILL_E4C_CLOSEOUT, DRILL_E4C_CLOSEOUT_SHA, label="DRILL_E4C_CLOSEOUT")
    hydration = verify_drill_hydration_history(root)
    receipts = []
    rows = []
    for row in DRILL_ROWS:
        receipt, info = read_json(root, row["path"], row["sha256"])
        core = validate_drill_receipt_core(receipt, row)
        receipts.append((receipt, row))
        rows.append({**core, "receipt": info, "receipt_hash_pin": "PASS", "historical_nested_file_checks": 280})
    current_pins_count, current_pin_checks = verify_drill_source_pins(root, receipts)
    if len(rows) != 6:
        raise ValueError("DRILL_E6_ROW_CARDINALITY")
    return {
        "status": "PASS_6_OF_6_E4C_REUSE_EVIDENCE_RECONCILED_RUNTIME_READBACK_NOT_PERFORMED",
        "e4c_closeout": closeout_info,
        "timebase_decision": decision,
        "hydration_history": hydration,
        "rows": rows,
        "receipt_count": len(rows),
        "receipt_hash_pins_passed": len(rows),
        "unique_source_pin_files_verified": current_pins_count,
        "source_pin_file_checks": current_pin_checks,
        "historical_nested_file_checks_passed": hydration["drill_nested_file_checks_passed"],
        "direct_media_files_rehashed_now": 0,
        "phase_order": ["PRE_ROLL", "GAME", "END_CTA", "DONE"],
        "end_cta_owner": "C11C_PRESENTATION_UI_CTA_COMPONENT_IN_HEADER",
        "countdown_contract": "3_SECONDS_PRE_ROLL_AND_3_SECONDS_END_CTA",
        "game_to_final_presentation_mapping": decision["mapping"],
        "runtime_readback": "NOT_PERFORMED",
        "accepted_e4c_evidence_reused": True,
        "e4c_reruns": 0,
        "scope_limit": "HISTORICAL_E4C_A_V_REUSE_RECONCILIATION_ONLY_NO_GODOT_NO_MEDIA",
    }


def verify_protected_authorities(root: Path) -> dict[str, Any]:
    return {
        "c11c_manifest": require_file(root, "release/C11C_FREEZE_PACKAGE_MANIFEST.json", C11C_SHA, C11C_BYTES, "C11C_MANIFEST"),
        "d4_8_policy": require_file(root, "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json", D48_SHA, D48_BYTES, "D4_8_POLICY"),
    }


def build_audit(project_root: Path) -> dict[str, Any]:
    root = project_root.resolve()
    authorities = verify_protected_authorities(root)
    challenge = verify_challenge(root)
    drill = verify_drill(root)
    run_id = "E6CDREADBACK_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8].upper()
    created = datetime.now(timezone.utc).isoformat(timespec="seconds")
    report = {
        "schema": SCHEMA,
        "schema_version": "1.0",
        "run_id": run_id,
        "created_utc": created,
        "project_root": str(project_root),
        "status": "PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD",
        "protected_authorities": authorities,
        "challenge": challenge,
        "drill": drill,
        "governance": {
            "scope": "READ_ONLY_EVIDENCE_RECONCILIATION_AND_RUNTIME_PLAN_INPUT_CHECKS",
            "godot_invoked": False,
            "ffmpeg_invoked": False,
            "ffprobe_invoked": False,
            "audio_generated": False,
            "mux_invoked": False,
            "media_created": False,
            "production_dispatch": False,
            "new_batch_id_consumed": False,
            "renderer": "OFF",
            "d4_8": "BLOCKED_UNCHANGED",
            "smoke18": False,
            "e6_accepted": 0,
            "matrix_frozen": False,
            "release_authority": "NONE",
            "source_mutation": False,
            "git_checks": "SKIPPED",
            "commits": "OPERATOR_MANAGED",
            "source_file_pins": "ENFORCED",
        },
        "runtime_blockers": [
            "CHALLENGE_D9_MULTISELECTOR_ORCHESTRATOR_NOT_INSTALLED_OR_REVIEWED",
            "CHALLENGE_E4A6_BUILDER_IS_CHALLENGE_004_ONLY",
            "CHALLENGE_E4A7_AV_WORKER_IS_CHALLENGE_004_ONLY",
            "CHALLENGE_E3_D3_V5_PIPELINE_IS_CHALLENGE_001_PILOT_ONLY",
            "CHALLENGE_E1_TEMPO_AND_DURATION_REMAIN_NULL",
            "D4_8_V2_BLOCKED_AND_IMMUTABLE_REQUIRES_SEPARATE_GOVERNANCE_SUCCESSOR",
            "SEPARATE_CHALLENGE_AND_DRILL_TEST_ONLY_EXECUTION_APPROVALS_REQUIRED",
        ],
        "next_actions": [
            "Drill: preserve six reconciled E4C A/V rows; do not rerun E4C.",
            "Challenge: implement one D-owned selector-generic runtime readback orchestrator over the existing generic consumer, PREPARE_ONLY until separately authorized.",
            "After source closure, produce separate exact Challenge and Drill runtime scopes; runtime readback is not A/V Smoke18 acceptance.",
            "Freeze Smoke18 only after all 18 row-level A/V, FFprobe, negative-control and human-review predicates pass.",
        ],
    }
    return report


def write_outputs(report: dict[str, Any], output_dir: Path, output_zip: Path | None) -> dict[str, str]:
    output_dir.mkdir(parents=True, exist_ok=False)
    report_path = output_dir / "C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_REPORT_V1.json"
    receipt_path = output_dir / "C11E_E6_CHALLENGE_DRILL_READBACK_AUDIT_RECEIPT_V1.json"
    report_bytes = (json.dumps(report, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    report_path.write_bytes(report_bytes)
    report_sha = sha256_bytes(report_bytes)
    report_sidecar = report_path.with_suffix(report_path.suffix + ".sha256")
    report_sidecar.write_text(f"{report_sha}  {report_path.name}\n", encoding="ascii")
    receipt = {
        "schema": "C11E-E6-CHALLENGE-DRILL-READBACK-AUDIT-RECEIPT-V1",
        "run_id": report["run_id"],
        "status": report["status"],
        "report_path": report_path.name,
        "report_sha256": report_sha,
        "challenge_static_reconciliation": report["challenge"]["status"],
        "challenge_envelopes_verified": report["challenge"]["bound_envelope_checks"],
        "challenge_vectors_verified": report["challenge"]["plan_contract"]["vectors"],
        "challenge_runtime_readback": "NOT_PERFORMED",
        "drill_reuse_reconciliation": report["drill"]["status"],
        "drill_rows_verified": report["drill"]["receipt_count"],
        "drill_source_pin_files_verified": report["drill"]["unique_source_pin_files_verified"],
        "drill_historical_nested_file_checks_passed": report["drill"]["historical_nested_file_checks_passed"],
        "drill_runtime_readback": "NOT_PERFORMED",
        "godot_invoked": False,
        "media_created": False,
        "e6_accepted": 0,
        "release_authority": "NONE",
    }
    receipt_bytes = (json.dumps(receipt, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    receipt_path.write_bytes(receipt_bytes)
    receipt_sha = sha256_bytes(receipt_bytes)
    receipt_path.with_suffix(receipt_path.suffix + ".sha256").write_text(
        f"{receipt_sha}  {receipt_path.name}\n", encoding="ascii")
    summary_path = output_dir / "AUDIT_SUMMARY.txt"
    summary_path.write_text(
        "C11E E6 CHALLENGE + DRILL READBACK AUDIT\n"
        f"RUN_ID={report['run_id']}\n"
        f"STATUS={report['status']}\n"
        f"CHALLENGE_ENVELOPES={receipt['challenge_envelopes_verified']}/18\n"
        f"CHALLENGE_FRAME_VECTORS={receipt['challenge_vectors_verified']}/117\n"
        f"DRILL_REUSE_ROWS={receipt['drill_rows_verified']}/6\n"
        f"DRILL_SOURCE_PIN_FILES={receipt['drill_source_pin_files_verified']}\n"
        f"DRILL_HISTORICAL_NESTED_FILE_CHECKS={receipt['drill_historical_nested_file_checks_passed']}\n"
        "CHALLENGE_RUNTIME=NOT_PERFORMED\nDRILL_RUNTIME=NOT_PERFORMED\n"
        "GODOT=0; FFMPEG=0; FFPROBE=0; AUDIO=0; MUX=0; MEDIA=0\n"
        "E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE\n", encoding="utf-8")
    zip_path = None
    if output_zip:
        output_zip.parent.mkdir(parents=True, exist_ok=True)
        if output_zip.exists():
            raise FileExistsError(f"OUTPUT_ZIP_COLLISION:{output_zip}")
        with zipfile.ZipFile(output_zip, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for path in (report_path, report_sidecar, receipt_path, receipt_path.with_suffix(receipt_path.suffix + ".sha256"), summary_path):
                zf.write(path, arcname=path.name)
        with zipfile.ZipFile(output_zip, "r") as zf:
            bad = zf.testzip()
            if bad:
                raise RuntimeError(f"OUTPUT_ZIP_CRC_FAILURE:{bad}")
        zip_path = str(output_zip)
    return {
        "report": str(report_path), "report_sha256": report_sha,
        "receipt": str(receipt_path), "receipt_sha256": receipt_sha,
        "zip": zip_path or "",
    }


def run_tests(project_root: Path) -> None:
    # Reserved for direct import by the package's unit test suite.
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--output-zip", default="")
    args = parser.parse_args(argv)
    try:
        root = Path(args.project_root)
        output_dir = Path(args.output_dir)
        output_zip = Path(args.output_zip) if args.output_zip else None
        report = build_audit(root)
        outputs = write_outputs(report, output_dir, output_zip)
        print("CHALLENGE_STATIC_RECONCILIATION=PASS/18_ENVELOPES_117_VECTORS")
        print("DRILL_REUSE_RECONCILIATION=PASS/6_OF_6_E4C_RECEIPTS")
        print(f"DRILL_SOURCE_PINS_VERIFIED={report['drill']['unique_source_pin_files_verified']}")
        print(f"DRILL_HISTORICAL_NESTED_FILE_CHECKS_PASS={report['drill']['historical_nested_file_checks_passed']}; CURRENT_BINARY_REHASH=0")
        print("RUNTIME=HELD; GODOT=0; AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; MEDIA=0")
        print("E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE")
        print(f"AUDIT_STATUS={report['status']}")
        print(f"REPORT={outputs['report']}")
        print(f"REPORT_SHA256={outputs['report_sha256']}")
        print(f"RECEIPT={outputs['receipt']}")
        print(f"RECEIPT_SHA256={outputs['receipt_sha256']}")
        if outputs["zip"]:
            print(f"AUDIT_ZIP={outputs['zip']}")
        return 0
    except Exception as exc:
        print(f"CHALLENGE_DRILL_AUDIT_BLOCKED={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
