#!/usr/bin/env python3
"""Reconcile six-selector Challenge editorial geometry without rendering.

PREPARE_ONLY: validates the completed V1.5.2 contract, live source/layout pins,
all six canonical Challenge definitions and 18 bound envelopes; emits a pixel
layout plan and a six-selector policy proposal. It never starts Godot, QImage,
a renderer, media tools, audio, mux, encode or dispatch.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping, Sequence

ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
CONTRACT_ROOT = Path("artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2/CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A")
CONTRACT_REL = (CONTRACT_ROOT / "CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_V1.json").as_posix()
REPORT_REL = (CONTRACT_ROOT / "REPORT_V1.json").as_posix()
RECEIPT_REL = (CONTRACT_ROOT / "RECEIPT_V1.json").as_posix()
CONTRACT_SHA = "f228aa7d9f484a594143f10c625699d58c1d1cc07eef6ed64a1712edc41e49ff"
REPORT_SHA = "002f67a2b442be7501b27fb2f3aa263d0505b33ae3b042ac78890952ef3fea1d"
RECEIPT_SHA = "498cb4bfcaef05afd01e87a65244ebef8c2a547d23490cef436f23e41bb09419"
CONTRACT_SCHEMA = "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-CONTRACT-V1"
CONTRACT_STATUS = "PASS_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_PREPARE_ONLY_NO_MEDIA_TEST_ONLY"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_pixel_layout_prepare_only_v1")
POLICY_REL = "definitions/c11e/test_only/C11E_E6_CHALLENGE_PIXEL_LAYOUT_POLICY_PROPOSAL_V1.json"

SELECTORS = ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007")
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
CANONICAL = {
    "CHALLENGE_001": (1085, "ec8925fa5b4ab996a791c8cf7f5b139470774720f57880c5b01b2d0aa5b57bea"),
    "CHALLENGE_002": (1218, "db5d70a28c460e986e785c6787447529372ac5ea3b5a7ff0507667decbe2a160"),
    "CHALLENGE_004": (1543, "6a674c02c2d8831a872691954f1cc40e2492193f9b136f60656730a7be686b71"),
    "CHALLENGE_005": (917, "e173736fcbb0e340cd250be1111fa9d38489934d55cc0e0c93835c66f9596e30"),
    "CHALLENGE_006": (1097, "2d7d7397cbb0a2109f300859a5d7c0830ded0553522a5120f61750f5bc0b5694"),
    "CHALLENGE_007": (1388, "269f9588e5a6b7d253e2e944440cc41dc3a9db8967775ffa819edebe729a3a61"),
}

# 24 contractual source pins copied from the installed V1.5.2 helper.
PROTECTED_PINS = (
    ("release/C11C_FREEZE_PACKAGE_MANIFEST.json", 796318, "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953"),
    ("definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json", 12996, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07"),
    ("AGENTS.md", 4181, "3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5"),
    (".continue/rules/CONTINUE.md", 2176, "09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728"),
    ("tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd", 26627, "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"),
    ("tools/c11d/d3/c11d_music_engine_v5.py", 5256, "03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1"),
    ("definitions/c11d/music/C11D_CHALLENGE_8BIT_STYLE_PROFILE_V1.json", 2818, "0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de"),
    ("definitions/c11e/test_only/C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json", 8128, "a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa"),
    ("definitions/c11e/test_only/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json", 151984, "6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7"),
    ("definitions/c11e/music/C11E_E3_2_D3_V5_E1_MUSIC_CONTRACT_V1.json", 1943, "12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8"),
    ("definitions/c11d/music/C11D_MUSIC_ENGINE_V5_SPEC_V1.json", 3313, "8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2"),
    ("tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd", 14167, "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"),
    ("core/presentation/C11CVisualEditorialLayer.gd", 19047, "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d"),
    ("core/presentation/C11CVisualTypography.gd", 2211, "9ee823a28cef721a26f66436b5b168d92f5b9d1597ed6e4e3f518debb0910633"),
    ("tools/prototypes/c11c_common/C11CHeaderAnimatorV2.gd", 9631, "44c4a9a11c334e6e84fcc1413667accac175781787866c3d6b894beeba3ea255"),
    ("core/presentation/UnifiedSocialFrame.gd", 2087, "d80c07103f56a2abfe34be60547285e61b0d03b50a5ed93c3c72d4241f6585ba"),
    ("core/presentation/UnifiedSocialFrame.tscn", 1471, "a89051019ab78bc35757acaa8b46a3b62526432bfa86582f07a66187e80e1b4b"),
    ("core/timeline/VideoTimeline.gd", 384, "0887364e8ca682e729908cef337c5d7877343d9b85e27954312ca1d104450114"),
    ("GeneradorMaestro.gd", 39767, "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82"),
    ("Main.tscn", 1086, "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"),
    ("project.godot", 868, "d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"),
    ("definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json", 4200, "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5"),
    ("docs/current/d/D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md", 2907, "3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461"),
    ("tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v2.py", 55517, "9e14bf0deb065ae94537ce1814c992d28ad61277790d7422e1318bed63108128"),
)
LAYOUT_DEPENDENCIES = (
    ("core/presentation/PresentationProfile.gd", 8837, "187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24"),
    ("assets/fonts/Inter-Bold.otf", 631880, "9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d"),
    ("assets/fonts/NotoSansMono-Regular.ttf", 510612, "6b692c4b6d15ccf59f1c1fe8d11cb8a92f51960f3e9f1f523781755a3af7e29f"),
)

class PrepareError(RuntimeError):
    """Fail-closed error for Challenge pixel/layout PREPARE_ONLY."""


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise PrepareError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    parts = value.split("/")
    path = PurePosixPath(value)
    if path.is_absolute() or PureWindowsPath(value).is_absolute() or any(p in ("", ".", "..") for p in parts):
        raise PrepareError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return path


def resolve_file(root: Path, rel: str) -> Path:
    path = safe_relative(rel)
    candidate = root.joinpath(*path.parts)
    if not candidate.is_file():
        raise PrepareError(f"SOURCE_FILE_MISSING:{rel}")
    cursor = root
    for part in path.parts:
        cursor = cursor / part
        st = cursor.lstat()
        if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
            raise PrepareError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{cursor}")
    return candidate


def verify_file(root: Path, rel: str, expected_sha: str, expected_bytes: int | None = None) -> dict[str, Any]:
    path = resolve_file(root, rel)
    size = path.stat().st_size
    digest = sha256_file(path)
    if expected_bytes is not None and size != expected_bytes:
        raise PrepareError(f"SOURCE_BYTES_MISMATCH:{rel}:{size}:{expected_bytes}")
    if digest != expected_sha:
        raise PrepareError(f"SOURCE_SHA256_MISMATCH:{rel}:{digest}:{expected_sha}")
    return {"path": rel, "bytes": size, "sha256": digest, "status": "PASS"}


def read_json(root: Path, rel: str) -> dict[str, Any]:
    path = resolve_file(root, rel)
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise PrepareError(f"INVALID_JSON:{rel}:{exc}") from exc
    if not isinstance(value, dict):
        raise PrepareError(f"JSON_ROOT_NOT_OBJECT:{rel}")
    return value


def verify_sidecar(root: Path, rel: str, expected_sha: str) -> dict[str, Any]:
    side_rel = rel + ".sha256"
    side = resolve_file(root, side_rel)
    expected_text = f"{expected_sha}  {Path(rel).name}"
    actual_text = side.read_text(encoding="ascii").strip()
    if actual_text != expected_text:
        raise PrepareError(f"SIDECAR_CONTENT_MISMATCH:{side_rel}")
    return {"path": side_rel, "bytes": side.stat().st_size, "sha256": sha256_file(side), "expected_content_sha256": expected_sha, "status": "PASS"}


def verify_json_with_sidecar(root: Path, rel: str, digest: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    content = verify_file(root, rel, digest)
    sidecar = verify_sidecar(root, rel, digest)
    return read_json(root, rel), content, sidecar


def parse_gd_float(source: str, name: str) -> float:
    match = re.search(rf"(?m)^(?:const|var)\s+{re.escape(name)}(?:\s*:\s*[A-Za-z_][A-Za-z0-9_<>]*)?\s*:?=\s*(-?\d+(?:\.\d+)?)", source)
    if not match:
        raise PrepareError(f"GDSCRIPT_CONSTANT_NOT_FOUND:{name}")
    return float(match.group(1))


def parse_gd_vector2(source: str, name: str) -> tuple[float, float]:
    match = re.search(rf"(?m)^const\s+{re.escape(name)}\s*:?=\s*Vector2\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)", source)
    if not match:
        raise PrepareError(f"GDSCRIPT_VECTOR2_CONSTANT_NOT_FOUND:{name}")
    return float(match.group(1)), float(match.group(2))


def parse_gd_string(source: str, name: str) -> str:
    match = re.search(rf'(?m)^const\s+{re.escape(name)}(?:\s*:\s*[A-Za-z_][A-Za-z0-9_<>]*)?\s*:?=\s*"([^"]+)"', source)
    if not match:
        raise PrepareError(f"GDSCRIPT_STRING_CONSTANT_NOT_FOUND:{name}")
    return match.group(1)


def derive_social_regions(canvas: tuple[float, float], header_ratio: float, footer_ratio: float) -> dict[str, dict[str, float]]:
    width, height = canvas
    if width <= 0 or height <= 0 or header_ratio <= 0 or footer_ratio <= 0 or header_ratio + footer_ratio >= 1:
        raise PrepareError("SOCIAL_REGION_INPUTS_INVALID")
    header_h = height * header_ratio
    footer_h = height * footer_ratio
    footer_y = height - footer_h
    return {
        "header": {"x": 0.0, "y": 0.0, "width": width, "height": header_h},
        "body": {"x": 0.0, "y": header_h, "width": width, "height": footer_y - header_h},
        "footer": {"x": 0.0, "y": footer_y, "width": width, "height": footer_h},
    }


def validate_sample_indexes(samples: Sequence[Mapping[str, Any]], total_frames: int) -> None:
    if not isinstance(samples, (list, tuple)) or not isinstance(total_frames, int) or isinstance(total_frames, bool) or total_frames <= 0:
        raise PrepareError("SAMPLE_INDEX_INPUT_INVALID")
    indexes = [sample.get("source_frame") for sample in samples]
    if any(not isinstance(i, int) or isinstance(i, bool) or i < 0 or i >= total_frames for i in indexes):
        raise PrepareError("SAMPLE_FRAME_INDEX_INVALID")
    if len(set(indexes)) != len(indexes):
        raise PrepareError("SAMPLE_FRAME_INDEX_DUPLICATE")


def require_tokens(source: str, tokens: Sequence[str], label: str) -> None:
    missing = [token for token in tokens if token not in source]
    if missing:
        raise PrepareError(f"SOURCE_SEMANTIC_TOKENS_MISSING:{label}:{'|'.join(missing)}")


def verify_layout_sources(root: Path, policy_proposal: Mapping[str, Any]) -> dict[str, Any]:
    checked = [verify_file(root, pin[0], pin[2], pin[1]) for pin in PROTECTED_PINS]
    checked.extend(verify_file(root, pin[0], pin[2], pin[1]) for pin in LAYOUT_DEPENDENCIES)

    layer_path = resolve_file(root, "core/presentation/C11CVisualEditorialLayer.gd")
    layer = layer_path.read_text(encoding="utf-8-sig")
    canvas = parse_gd_vector2(layer, "LOGICAL_CANVAS_SIZE")
    header_h = parse_gd_float(layer, "HEADER_HEIGHT")
    footer_h = parse_gd_float(layer, "FOOTER_HEIGHT")
    content_w = parse_gd_float(layer, "CONTENT_WIDTH")
    content_x = parse_gd_float(layer, "CONTENT_X")
    if re.search(r"(?m)^const\s+HEADER_MAX_WIDTH\s*:?=\s*CONTENT_WIDTH\s*$", layer):
        header_max = content_w
    else:
        header_max = parse_gd_float(layer, "HEADER_MAX_WIDTH")
    header_font = parse_gd_float(layer, "HEADER_FONT_SIZE")
    header_font_min = parse_gd_float(layer, "HEADER_MIN_FONT_SIZE")
    header_text_y = parse_gd_float(layer, "HEADER_TEXT_Y")
    header_text_h = parse_gd_float(layer, "HEADER_TEXT_HEIGHT")
    footer_font = parse_gd_float(layer, "FOOTER_FONT_SIZE")
    footer_font_min = parse_gd_float(layer, "FOOTER_MIN_FONT_SIZE")
    footer_text_y = parse_gd_float(layer, "FOOTER_TEXT_Y")
    footer_text_h = parse_gd_float(layer, "FOOTER_TEXT_HEIGHT")
    header_rule_y = parse_gd_float(layer, "HEADER_SEPARATOR_Y")
    footer_rule_y = parse_gd_float(layer, "FOOTER_SEPARATOR_Y")
    if (canvas, header_h, footer_h, content_w, content_x, header_max) != ((540.0, 960.0), 144.0, 144.0, 468.0, 36.0, 468.0):
        raise PrepareError("C11C_LOGICAL_GEOMETRY_NOT_EXPECTED")
    require_tokens(layer, [
        "Vector2(0.0, HEADER_TEXT_Y)", "Vector2(LOGICAL_CANVAS_SIZE.x, HEADER_TEXT_HEIGHT)",
        "Vector2(0.0, FOOTER_TEXT_Y)", "Vector2(LOGICAL_CANVAS_SIZE.x, FOOTER_TEXT_HEIGHT)",
        "Vector2(CONTENT_WIDTH, 1.0)", "label.clip_text = true",
        "VERTICAL_ALIGNMENT_BOTTOM", "VERTICAL_ALIGNMENT_TOP", "HORIZONTAL_ALIGNMENT_CENTER",
    ], "C11C_VISUAL_LAYER")

    profile_path = resolve_file(root, "core/presentation/PresentationProfile.gd")
    profile = profile_path.read_text(encoding="utf-8-sig")
    profile_id = parse_gd_string(profile, "DEFAULT_ID")
    profile_canvas = parse_gd_vector2(profile, "SOURCE_CANVAS_SIZE")
    master_canvas = parse_gd_vector2(profile, "MASTER_OUTPUT_SIZE")
    header_ratio = parse_gd_float(profile, "header_ratio")
    footer_ratio = parse_gd_float(profile, "footer_ratio")
    require_tokens(profile, ["func get_social_regions()", "header_rect", "body_rect", "footer_rect"], "PRESENTATION_PROFILE")
    if profile_id != "social_default_v1" or profile_canvas != (540.0, 960.0) or master_canvas != (1080.0, 1920.0) or header_ratio != 0.15 or footer_ratio != 0.15:
        raise PrepareError("PRESENTATION_PROFILE_DEFAULTS_MISMATCH")

    unified = resolve_file(root, "core/presentation/UnifiedSocialFrame.gd").read_text(encoding="utf-8-sig")
    require_tokens(unified, ["profile.get_social_regions()", "header_region.position = header.position", "body_region.position = body.position", "footer_region.position = footer.position"], "UNIFIED_SOCIAL_FRAME")
    scene = resolve_file(root, "core/presentation/UnifiedSocialFrame.tscn").read_text(encoding="utf-8-sig")
    require_tokens(scene, ["offset_right = 540.0", "offset_bottom = 960.0", "offset_bottom = 144.0", "offset_top = 144.0", "offset_top = 816.0"], "UNIFIED_SOCIAL_FRAME_SCENE")

    consumer = resolve_file(root, "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd").read_text(encoding="utf-8-sig")
    require_tokens(consumer, [
        '"title": "HEADER"', '"subtitle": "HEADER"', '"player_name": "CHALLENGE_OVERLAY"',
        '"challenge_label": "CHALLENGE_OVERLAY"', '"call_to_action": "FOOTER"', '"language": "METADATA"',
        'var opaque_black := Color(0.0, 0.0, 0.0, 1.0)',
        '_header_text.visible = header_active', '_footer_text.visible = footer_active',
        '_presentation_ui.cta.visible = bool(adapted_model.get("cta_visible", false))',
        'func apply_after_native_bind', 'func _apply_reserved_band_state',
    ], "CHALLENGE_LIVE_EDITORIAL_CONSUMER")

    typography = resolve_file(root, "core/presentation/C11CVisualTypography.gd").read_text(encoding="utf-8-sig")
    require_tokens(typography, ['res://assets/fonts/Inter-Bold.otf', 'res://assets/fonts/NotoSansMono-Regular.ttf'], "C11C_TYPOGRAPHY")
    e4a_policy = read_json(root, "definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json")
    if e4a_policy.get("scope", {}).get("fixture") != "CHALLENGE_004":
        raise PrepareError("E4A_LEGACY_POLICY_SCOPE_CHANGED_OR_UNKNOWN")

    social_regions = derive_social_regions(canvas, header_ratio, footer_ratio)
    if social_regions != {
        "header": {"x": 0.0, "y": 0.0, "width": 540.0, "height": 144.0},
        "body": {"x": 0.0, "y": 144.0, "width": 540.0, "height": 672.0},
        "footer": {"x": 0.0, "y": 816.0, "width": 540.0, "height": 144.0},
    }:
        raise PrepareError("DERIVED_SOCIAL_REGION_GEOMETRY_MISMATCH")
    footer_start = social_regions["footer"]["y"]

    geometry = {
        "coordinate_authority": "LOGICAL_SOURCE_CANVAS_FROM_PRESENTATIONPROFILE_AND_C11C_LAYER",
        "logical_source_canvas": {"width": int(canvas[0]), "height": int(canvas[1]), "units": "GODOT_LOGICAL_COORDINATES"},
        "master_output_canvas": {"width": int(master_canvas[0]), "height": int(master_canvas[1]), "units": "TARGET_OUTPUT_COORDINATES"},
        "nominal_dimension_ratio": {"x": 2.0, "y": 2.0, "runtime_transform_status": "NOT_VERIFIED_DO_NOT_APPLY_AS_PIXEL_TRANSFORM"},
        "profile": {"default_id": profile_id, "header_ratio": header_ratio, "footer_ratio": footer_ratio},
        "regions": {key: {k: int(v) for k, v in rect.items()} for key, rect in social_regions.items()},
        "c11c_editorial_layer": {
            "header_background": {"x": 0, "y": 0, "width": 540, "height": 144},
            "header_label": {"x": 0, "y": header_text_y, "width": 540, "height": header_text_h, "horizontal_alignment": "CENTER", "vertical_alignment": "BOTTOM", "clip_text": True, "font_size_nominal": int(header_font), "font_size_minimum": int(header_font_min), "font_path": "assets/fonts/Inter-Bold.otf"},
            "header_rule": {"x": content_x, "y": header_rule_y, "width": content_w, "height": 1},
            "footer_background": {"x": 0, "y": footer_start, "width": 540, "height": 144},
            "footer_label": {"x": 0, "y": footer_start + footer_text_y, "width": 540, "height": footer_text_h, "horizontal_alignment": "CENTER", "vertical_alignment": "TOP", "clip_text": True, "font_size_nominal": int(footer_font), "font_size_minimum": int(footer_font_min), "font_path": "assets/fonts/NotoSansMono-Regular.ttf", "wrap_max_width": 508},
            "footer_rule": {"x": content_x, "y": footer_start + footer_rule_y, "width": content_w, "height": 1},
            "content_width": content_w, "content_x": content_x, "header_max_width": header_max,
            "fallback_c11c_section_background": "#05070B", "e6_d_reserved_band_background": "#000000", "e6_d_reserved_band_alpha": 1.0,
        },
        "evidence_scope": "SOURCE_RECONCILED_LOGICAL_GEOMETRY_ONLY_NOT_VIEWPORT_PIXELS",
    }
    return {"source_checks": checked, "geometry": geometry, "e4a_legacy_policy_scope": e4a_policy.get("scope"), "source_hashes": {x[0]: x[2] for x in PROTECTED_PINS + LAYOUT_DEPENDENCIES}}


def check_contract(root: Path) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]]:
    contract, c_file, c_side = verify_json_with_sidecar(root, CONTRACT_REL, CONTRACT_SHA)
    report, r_file, r_side = verify_json_with_sidecar(root, REPORT_REL, REPORT_SHA)
    receipt, x_file, x_side = verify_json_with_sidecar(root, RECEIPT_REL, RECEIPT_SHA)
    if contract.get("schema") != CONTRACT_SCHEMA or contract.get("status") != CONTRACT_STATUS or contract.get("run_id") != "CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A":
        raise PrepareError("V152_CONTRACT_SCHEMA_STATUS_RUN_MISMATCH")
    if report.get("run_id") != contract.get("run_id") or receipt.get("run_id") != contract.get("run_id"):
        raise PrepareError("V152_CONTRACT_REPORT_RECEIPT_RUN_MISMATCH")
    if report.get("contract", {}).get("sha256") != CONTRACT_SHA or receipt.get("contract", {}).get("sha256") != CONTRACT_SHA:
        raise PrepareError("V152_CONTRACT_CROSSLINK_MISMATCH")
    if report.get("status") != CONTRACT_STATUS or receipt.get("status") != CONTRACT_STATUS:
        raise PrepareError("V152_REPORT_OR_RECEIPT_STATUS_MISMATCH")
    expected_counts = {
        "challenge_rows": 6, "nested_probe_descriptors": 18, "logical_visual_source_slots": 6,
        "sample_frame_descriptors": 117, "visual_triplet_projection_matches": 6,
        "source_pins_rehashed": 24, "current_bound_envelopes_rehashed": 18,
        "canonical_definitions_rehashed": 6, "prior_g2_logs_rehashed_again": 0, "godot_processes_started": 0,
    }
    for key, value in expected_counts.items():
        if report.get("counts", {}).get(key) != value:
            raise PrepareError(f"V152_REPORT_COUNTS_INVALID:{key}")
    reconciliation = contract.get("source_reconciliation", {})
    expected_reconciliation = {"rows": 6, "nested_probes": 18, "visual_source_slots": 6, "source_lineage_content_files": 36, "source_lineage_sidecar_checks": 36, "g2_runtime_logs_rehashed": 38}
    for key, value in expected_reconciliation.items():
        if reconciliation.get(key) != value:
            raise PrepareError(f"V152_SOURCE_RECONCILIATION_COUNT_INVALID:{key}")
    gov = contract.get("governance", {})
    expected_gov = {"e6_accepted": "0/18", "matrix_v4": "CANDIDATE_NOT_FROZEN", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE", "godot": False, "media_created": False, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0}
    for key, value in expected_gov.items():
        if gov.get(key) != value:
            raise PrepareError(f"V152_CONTRACT_GOVERNANCE_MISMATCH:{key}")
    sampling = contract.get("sampling_contract", {})
    if sampling.get("no_viewport_pixels_generated") is not True or sampling.get("no_pixel_hash_or_human_visual_acceptance_claimed") is not True:
        raise PrepareError("V152_PIXEL_NONEXECUTION_BOUNDARY_MISMATCH")
    consumer = contract.get("consumer_source_contract", {})
    if consumer.get("execution_cardinality") != "18_INDEPENDENT_PROBE_DESCRIPTORS; ONE_ENVELOPE_PER_FUTURE_CONSUMER_INSTANCE; NO_MULTISELECTOR_MOVIE_ORCHESTRATOR_ASSERTED":
        raise PrepareError("V152_ONE_ENVELOPE_CARDINALITY_CHANGED")
    if consumer.get("future_godot_readback_requires_separate_one_shot_authorization") is not True:
        raise PrepareError("V152_SEPARATE_AUTHORIZATION_REQUIREMENT_MISSING")

    rows = contract.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        raise PrepareError("V152_ROW_COUNT_NOT_SIX")
    plan_rows: list[dict[str, Any]] = []
    envelope_checks: list[dict[str, Any]] = []
    canonical_checks: list[dict[str, Any]] = []
    total_samples = 0
    target_seen: list[str] = []
    for expected_selector, row in zip(SELECTORS, rows):
        if row.get("selector") != expected_selector or row.get("row_id") != f"E6-CH-{expected_selector[-3:]}" or row.get("visual_triplet_projection_matches") is not True:
            raise PrepareError(f"V152_ROW_IDENTITY_OR_PROJECTION_MISMATCH:{expected_selector}")
        canonical = row.get("canonical_definition", {})
        expected_bytes, expected_sha = CANONICAL[expected_selector]
        if canonical.get("path") != f"challenges/{expected_selector}.json" or canonical.get("sha256") != expected_sha or canonical.get("bytes") != expected_bytes:
            raise PrepareError(f"V152_CANONICAL_BINDING_MISMATCH:{expected_selector}")
        cfg = read_json(root, canonical["path"])
        canonical_checks.append(verify_file(root, canonical["path"], expected_sha, expected_bytes))
        pres = cfg.get("presentation", {})
        if pres.get("profile", "social_default_v1") != "social_default_v1" or pres.get("profile_overrides", {}) not in ({}, None):
            raise PrepareError(f"CHALLENGE_PRESENTATION_PROFILE_OVERRIDE_NOT_ALLOWED:{expected_selector}")
        probes = row.get("nested_consumer_probes")
        if not isinstance(probes, list) or len(probes) != 3 or tuple(p.get("variant") for p in probes) != VARIANTS:
            raise PrepareError(f"V152_PROBE_TRIPLET_INVALID:{expected_selector}")
        plan_probes: list[dict[str, Any]] = []
        row_total = 0
        for probe in probes:
            target = probe.get("target_id")
            if target != f"{row['row_id']}::{probe.get('variant')}" or target in target_seen:
                raise PrepareError(f"V152_PROBE_TARGET_INVALID_OR_DUPLICATE:{target}")
            target_seen.append(target)
            env_meta = probe.get("e6_bound_envelope", {})
            env_rel, env_sha = env_meta.get("path"), env_meta.get("sha256")
            if not isinstance(env_rel, str) or not isinstance(env_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", env_sha):
                raise PrepareError(f"V152_ENVELOPE_IDENTITY_INVALID:{target}")
            env_record = verify_file(root, env_rel, env_sha, env_meta.get("bytes"))
            side_record = verify_sidecar(root, env_rel, env_sha)
            envelope_checks.extend([env_record, side_record])
            env = read_json(root, env_rel)
            tb = probe.get("timebase", {})
            if env.get("schema") != "C11E-CHALLENGE-LIVE-EDITORIAL-ENVELOPE-V1" or env.get("status") != "PREPARED_E1_NOT_DISPATCHED" or env.get("challenge_id") != expected_selector:
                raise PrepareError(f"V152_BOUND_ENVELOPE_SCHEMA_OR_SELECTOR_MISMATCH:{target}")
            if env.get("source_timebase", {}).get("fps") != tb.get("fps") or env.get("source_timebase", {}).get("total_frames") != tb.get("total_frames") or env.get("source_timebase", {}).get("kind") != "SOURCE_FRAME_INDEX":
                raise PrepareError(f"V152_ENVELOPE_TIMEBASE_MISMATCH:{target}")
            if env.get("policy_sha256") != "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5" or env.get("layout_contract_sha256") != "3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461":
                raise PrepareError(f"V152_ENVELOPE_POLICY_LAYOUT_PIN_MISMATCH:{target}")
            fields = env.get("fields", [])
            by_name = {f.get("field"): f for f in fields if isinstance(f, dict)}
            if set(by_name) != {"title", "subtitle", "player_name", "challenge_label", "call_to_action", "language"}:
                raise PrepareError(f"V152_ENVELOPE_FIELD_SET_INVALID:{target}")
            for protected_field in ("player_name", "challenge_label"):
                if by_name[protected_field].get("disposition") not in ("BLOCKED_GEOMETRY_UNRESOLVED", "OMITTED_EMPTY"):
                    raise PrepareError(f"UNRESOLVED_CHALLENGE_FIELD_MUST_NOT_BE_DRAWN:{target}:{protected_field}")
            if by_name["language"].get("disposition") not in ("METADATA_ONLY", "OMITTED_EMPTY"):
                raise PrepareError(f"LANGUAGE_MUST_REMAIN_METADATA_ONLY:{target}")
            sample_contract = probe.get("sampling_contract", {})
            samples = sample_contract.get("samples")
            if not isinstance(samples, list) or len(samples) != probe.get("sample_frame_count"):
                raise PrepareError(f"V152_SAMPLE_DESCRIPTOR_COUNT_INVALID:{target}")
            try:
                validate_sample_indexes(samples, tb.get("total_frames", 0))
            except PrepareError as exc:
                raise PrepareError(f"V152_SAMPLE_FRAME_INDEX_INVALID:{target}:{exc}") from exc
            row_total += len(samples)
            plan_probes.append({
                "target_id": target,
                "variant": probe.get("variant"),
                "gameplay_seed": probe.get("gameplay_seed"),
                "music_seed_metadata_only": probe.get("music_seed_metadata_only"),
                "envelope": {"path": env_rel, "sha256": env_sha, "bytes": env_meta.get("bytes")},
                "canonical_definition": {"path": canonical["path"], "sha256": expected_sha, "bytes": expected_bytes},
                "timebase": tb,
                "phase_ranges": probe.get("phase_ranges"),
                "sample_frame_descriptors": samples,
                "sample_frame_count": len(samples),
                "visual_projection_sha256": probe.get("visual_projection", {}).get("sha256"),
                "layout_policy_disposition": "DRAFT_PROPOSAL_NOT_AUTHORIZED",
            })
        if len({p["visual_projection_sha256"] for p in plan_probes}) != 1:
            raise PrepareError(f"V152_TRIPLET_PROJECTION_HASH_NOT_EQUAL:{expected_selector}")
        total_samples += row_total
        plan_rows.append({
            "row_id": row["row_id"], "selector": expected_selector,
            "matrix_row_identity_sha256": row.get("matrix_row_identity_sha256"),
            "reuse_disposition": row.get("reuse_disposition"),
            "canonical_definition": {"path": canonical["path"], "sha256": expected_sha, "bytes": expected_bytes},
            "source_timebase": row.get("source_timebase"),
            "visual_source_slot": row.get("visual_source_slot"),
            "triplet_visual_projection_sha256": row.get("triplet_visual_projection_sha256"),
            "visual_triplet_projection_matches": True,
            "probe_descriptors": plan_probes,
        })
    if len(target_seen) != 18 or total_samples != 117 or len(envelope_checks) != 36 or len(canonical_checks) != 6:
        raise PrepareError(f"V152_INPUT_CARDINALITY_MISMATCH:probes={len(target_seen)};samples={total_samples};env_records={len(envelope_checks)};canonical={len(canonical_checks)}")
    return contract, plan_rows, c_file, [c_file, c_side, r_file, r_side, x_file, x_side, *envelope_checks, *canonical_checks]


def build_policy_proposal(geometry: Mapping[str, Any], contract_sha: str) -> dict[str, Any]:
    return {
        "schema": "C11E-E6-CHALLENGE-SIX-SELECTOR-PIXEL-LAYOUT-POLICY-PROPOSAL-V1",
        "schema_version": "1.0",
        "status": "DRAFT_NOT_APPROVED_NOT_EXECUTABLE",
        "created_date": "2026-12-02",
        "scope": {"content_type": "CHALLENGE", "selectors": list(SELECTORS), "smoke18_family": "E6-CHALLENGE-6-ROWS", "variants": list(VARIANTS)},
        "basis": {
            "v152_contract_sha256": contract_sha,
            "geometry_source": "live_rehashed_C11CVisualEditorialLayer_and_PresentationProfile",
            "legacy_e4a_policy_path": "definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json",
            "legacy_e4a_policy_scope": "CHALLENGE_004_ONLY_NOT_A_SIX_SELECTOR_APPROVAL",
        },
        "field_policy_proposal": [
            {"field": "title", "region": "HEADER", "phase_windows": ["HOOK"], "disposition": "ALLOW_ONLY_WHEN_E6_ENVELOPE_READY_AND_HOOK_WINDOW_NONEMPTY"},
            {"field": "subtitle", "region": "HEADER", "phase_windows": ["HOOK"], "disposition": "ALLOW_ONLY_WHEN_E6_ENVELOPE_READY_AND_HOOK_WINDOW_NONEMPTY"},
            {"field": "call_to_action", "region": "FOOTER", "phase_windows": ["CTA"], "disposition": "ALLOW_ONLY_WHEN_E6_ENVELOPE_READY_AND_CTA_WINDOW_NONEMPTY"},
            {"field": "player_name", "region": "CHALLENGE_OVERLAY", "phase_windows": ["HOOK", "GAME"], "disposition": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN"},
            {"field": "challenge_label", "region": "CHALLENGE_OVERLAY", "phase_windows": ["HOOK", "GAME"], "disposition": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN"},
            {"field": "language", "region": "METADATA", "phase_windows": [], "disposition": "METADATA_ONLY_NOT_DRAWN"},
        ],
        "layout_geometry_proposal": geometry,
        "runtime_capture": {
            "backend": "UNKNOWN_NOT_PROVEN",
            "godot_headless_viewport_capture": "NOT_PROVEN",
            "pixel_format_stride_identity": "NOT_MEASURED",
            "pixel_capture": "NOT_EXECUTED",
            "human_visual_acceptance": "PENDING",
            "separate_exact_one_shot_authorization_required": True,
        },
        "authorization": {"operator_approval": "NOT_YET_GRANTED_FOR_THIS_POLICY_HASH", "runtime_authorized": False, "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"},
    }


def write_exclusive(path: Path, value: Mapping[str, Any]) -> tuple[int, str, str]:
    data = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False).encode("utf-8") + b"\n"
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    digest = sha256_bytes(data)
    side_data = f"{digest}  {path.name}\n".encode("ascii")
    side_path = Path(str(path) + ".sha256")
    side_fd = os.open(side_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(side_fd, "wb") as stream:
        stream.write(side_data)
        stream.flush()
        os.fsync(stream.fileno())
    return len(data), digest, sha256_bytes(side_data)


def run(project_root: str) -> dict[str, Any]:
    root = Path(project_root).resolve(strict=True)
    if os.name == "nt" and str(root).casefold() != ACTIVE_ROOT.casefold():
        raise PrepareError("ACTIVE_CHECKOUT_ROOT_MISMATCH")
    contract, plan_rows, contract_record, input_records = check_contract(root)
    # Check and derive actual source geometry only after contract integrity passed.
    policy_seed = build_policy_proposal({}, CONTRACT_SHA)
    layout = verify_layout_sources(root, policy_seed)
    policy = build_policy_proposal(layout["geometry"], CONTRACT_SHA)
    policy_path = resolve_file(root, POLICY_REL)
    policy_bytes = policy_path.read_bytes()
    if json.loads(policy_bytes.decode("utf-8-sig")) != policy:
        raise PrepareError("INSTALLED_POLICY_PROPOSAL_CONTENT_MISMATCH")
    policy_identity = {"path": POLICY_REL, "bytes": len(policy_bytes), "sha256": sha256_bytes(policy_bytes), "status": "PASS_DRAFT_ONLY"}

    run_stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_id = f"CHPIXELLAYOUTPREP_{run_stamp}_{uuid.uuid4().hex[:8].upper()}"
    out_root = root / OUTPUT_REL
    cursor = root
    for part in OUTPUT_REL.parts:
        cursor = cursor / part
        if cursor.exists() or cursor.is_symlink():
            st = cursor.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
                raise PrepareError(f"OUTPUT_REPARSE_POINT_FORBIDDEN:{cursor}")
        else:
            cursor.mkdir()
    marker = out_root / "PREPARE_ONLY_CONSUMPTION_MARKER_V1.json"
    marker_bytes = json.dumps({"schema": "C11E-CHALLENGE-PIXEL-LAYOUT-PREPARE-ONLY-MARKER-V1", "run_id": run_id, "status": "STARTED_ONCE_PREPARE_ONLY", "created_utc": datetime.now(timezone.utc).isoformat(), "godot": 0, "pixels": 0, "media": 0}, sort_keys=True, indent=2).encode("utf-8") + b"\n"
    try:
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise PrepareError("PREPARE_ONLY_ALREADY_CONSUMED_MARKER_EXISTS_NO_REPEAT") from exc
    with os.fdopen(fd, "wb") as stream:
        stream.write(marker_bytes); stream.flush(); os.fsync(stream.fileno())

    run_dir = out_root / run_id
    run_dir.mkdir(exist_ok=False)
    plan = {
        "schema": "C11E-E6-CHALLENGE-PIXEL-LAYOUT-PREPARE-ONLY-PLAN-V1",
        "status": "PASS_PREPARE_ONLY_GEOMETRY_RECONCILED_NOT_RENDERED_TEST_ONLY",
        "run_id": run_id,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "upstream_contract": {"path": CONTRACT_REL, "sha256": CONTRACT_SHA, "run_id": contract["run_id"]},
        "policy_proposal": policy_identity,
        "layout_geometry": layout["geometry"],
        "rows": plan_rows,
        "counts": {
            "rows": 6, "probe_descriptors": 18, "source_slots": 6,
            "sample_frame_descriptors": 117,
            "envelope_content_files_rehashed": 18, "envelope_sidecars_checked": 18,
            "envelope_lineage_total_checks": 36,
            "canonical_definitions_rehashed": 6,
            "protected_pins_rehashed": 24,
            "additional_layout_dependencies_rehashed": 3,
            "layout_source_files_rehashed": 27,
        },
        "future_runtime_contract": {
            "consumer_instances": 18, "one_envelope_per_instance": True, "max_concurrency": 1,
            "pixel_backend": "UNKNOWN_NOT_PROVEN", "godot_headless_capture": "NOT_PROVEN",
            "runtime_argv": "NOT_DEFINED_NOT_AUTHORIZED", "exact_godot_path_version_sha": "REQUIRED_IN_FUTURE_SUCCESSOR_MANIFEST",
            "separate_hash_bound_operator_approval_required": True,
        },
        "field_dispositions": {
            "title": "HEADER_HOOK_ONLY", "subtitle": "HEADER_HOOK_ONLY", "call_to_action": "FOOTER_CTA_ONLY",
            "player_name": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN", "challenge_label": "BLOCKED_GEOMETRY_UNRESOLVED_NOT_DRAWN", "language": "METADATA_ONLY_NOT_DRAWN",
        },
        "execution_boundary": {"godot": 0, "qimage": 0, "renderer": 0, "ffmpeg": 0, "ffprobe": 0, "audio": 0, "mux": 0, "encode": 0, "media_files": 0, "batch_id": 0, "dispatch": 0, "pixel_capture": 0, "human_visual_acceptance": False},
    }
    report = {
        "schema": "C11E-E6-CHALLENGE-PIXEL-LAYOUT-PREPARE-ONLY-REPORT-V1",
        "status": plan["status"], "run_id": run_id,
        "plan": None, "policy_proposal": policy_identity,
        "counts": plan["counts"],
        "source_evidence": {
            "protected_pins": layout["source_checks"][:24],
            "additional_layout_dependencies": layout["source_checks"][24:],
            "canonical_definitions": [x for x in input_records if x.get("path", "").startswith("challenges/")],
            "bound_envelopes": [
                {"path": probe["envelope"]["path"], "bytes": probe["envelope"]["bytes"],
                 "sha256": probe["envelope"]["sha256"], "status": "PASS"}
                for row in plan_rows for probe in row["probe_descriptors"]
            ],
        },
        "interpretation": {"logical_layout_reconciled": True, "actual_viewport_pixels": False, "field_legibility": "NOT_MEASURED", "player_name_geometry": "BLOCKED", "challenge_label_geometry": "BLOCKED", "native_cta_owner_frame_total": None},
        "governance": {"e6_accepted": "0/18", "matrix_v4": "CANDIDATE_NOT_FROZEN", "g3b": "NOT_COMPLETE", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"},
        "execution_boundary": plan["execution_boundary"],
    }
    plan_path = run_dir / "CHALLENGE_PIXEL_LAYOUT_PLAN_V1.json"
    report_path = run_dir / "REPORT_V1.json"
    receipt_path = run_dir / "RECEIPT_V1.json"
    plan_bytes, plan_sha, plan_side_sha = write_exclusive(plan_path, plan)
    report["plan"] = {"path": plan_path.name, "bytes": plan_bytes, "sha256": plan_sha, "sidecar_sha256": plan_side_sha}
    report_bytes, report_sha, report_side_sha = write_exclusive(report_path, report)
    receipt = {
        "schema": "C11E-E6-CHALLENGE-PIXEL-LAYOUT-PREPARE-ONLY-RECEIPT-V1",
        "status": plan["status"], "run_id": run_id,
        "plan": report["plan"], "report": {"path": report_path.name, "bytes": report_bytes, "sha256": report_sha, "sidecar_sha256": report_side_sha},
        "upstream_contract_sha256": CONTRACT_SHA, "policy_proposal_sha256": policy_identity["sha256"],
        "counts": plan["counts"], "execution_boundary": plan["execution_boundary"],
        "marker": {"path": marker.relative_to(root).as_posix(), "sha256": sha256_bytes(marker_bytes), "status": "CREATED_FOR_PREPARE_ONLY_SINGLE_RUN; NOT_RUNTIME_AUTHORIZATION"},
        "governance": {"e6_accepted": "0/18", "g4": "BLOCKED", "g5": "NOT_AUTHORIZED", "release_authority": "NONE"},
    }
    receipt_bytes, receipt_sha, receipt_side_sha = write_exclusive(receipt_path, receipt)
    # Recheck every direct input after output creation; do not repair any input.
    post_checks = [verify_file(root, pin[0], pin[2], pin[1]) for pin in PROTECTED_PINS]
    post_checks.extend(verify_file(root, pin[0], pin[2], pin[1]) for pin in LAYOUT_DEPENDENCIES)
    policy_post = verify_file(root, POLICY_REL, policy_identity["sha256"], policy_identity["bytes"])
    for record in input_records:
        path_value = record.get("path", "")
        if path_value.endswith(".sha256"):
            verify_sidecar(root, path_value[:-7], record["expected_content_sha256"])
        else:
            verify_file(root, path_value, record["sha256"], record.get("bytes"))
    print("CHALLENGE_PIXEL_LAYOUT_PREPARE_ONLY_STATUS=" + plan["status"])
    print("CHALLENGE_PIXEL_LAYOUT_PREPARE_ONLY_RUN=" + run_id)
    print("CHALLENGE_PIXEL_LAYOUT_ROWS=6; PROBES=18; SOURCE_SLOTS=6; SAMPLE_FRAMES=117")
    print("CHALLENGE_PIXEL_LAYOUT_ENVELOPES_REHASHED=18/18; ENVELOPE_SIDECARS=18/18; LINEAGE_CHECKS=36")
    print("CHALLENGE_PIXEL_LAYOUT_CANONICAL_CONFIGS=6/6; PROTECTED_PINS=24/24; ADDITIONAL_LAYOUT_DEPENDENCIES=3/3; LAYOUT_SOURCE_FILES=27/27")
    print("CHALLENGE_PIXEL_LAYOUT_GEOMETRY=RECONCILED_LOGICAL_540x960; MASTER_1080x1920_TRANSFORM=NOT_RUNTIME_VERIFIED")
    print("CHALLENGE_PIXEL_LAYOUT_POLICY=DRAFT_NOT_APPROVED")
    print("CHALLENGE_PIXEL_LAYOUT_PIXEL_CAPTURE=0; GODOT=0; QIMAGE=0; RENDERER=0; MEDIA=0; AUDIO=0; MUX=0; ENCODE=0; DISPATCH=0")
    print("CHALLENGE_PIXEL_LAYOUT_PLAN=" + str(plan_path))
    print("CHALLENGE_PIXEL_LAYOUT_PLAN_SHA256=" + plan_sha)
    print("CHALLENGE_PIXEL_LAYOUT_REPORT=" + str(report_path))
    print("CHALLENGE_PIXEL_LAYOUT_REPORT_SHA256=" + report_sha)
    print("CHALLENGE_PIXEL_LAYOUT_RECEIPT=" + str(receipt_path))
    print("CHALLENGE_PIXEL_LAYOUT_RECEIPT_SHA256=" + receipt_sha)
    print("CHALLENGE_PIXEL_LAYOUT_POLICY_POST_REHASH=PASS")
    print("CHALLENGE_PIXEL_LAYOUT_POST_REHASH=PASS")
    return receipt


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Challenge six-selector pixel/layout PREPARE_ONLY geometry reconciliation")
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args(argv)
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        run(args.project_root)
        return 0
    except Exception as exc:
        print("CHALLENGE_PIXEL_LAYOUT_PREPARE_ONLY_STATUS=BLOCKED")
        print(f"CHALLENGE_PIXEL_LAYOUT_PREPARE_ONLY_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
