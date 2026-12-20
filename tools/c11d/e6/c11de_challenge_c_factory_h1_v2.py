#!/usr/bin/env python3
"""Prepare the smallest D/E-to-C Challenge factory bridge (H1 V2).

The bridge seals a canonical E1 request and Challenge envelope, then derives a
short-lived PowerShell copy of the exact frozen C Challenge launcher. The copy
adds only the D envelope argument and the 60->30 fps delivery conversion; the
original C launcher and C11-C freeze sources remain unchanged.

This module has ValidateOnly and PrepareOnly modes only. It never launches a
process, creates media, invokes Godot/FFmpeg/FFprobe, D3, audio or mux.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
import shutil
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[3]
SCHEMA = "C11DE-CHALLENGE-C-FACTORY-H1-V2"
ALLOWED_SELECTORS = (
    "CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004",
    "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007",
)
EXPECTED_PINS = {
    "release/C11C_FREEZE_PACKAGE_MANIFEST.json": "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
    "tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1": "c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5",
    "GeneradorMaestro.gd": "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82",
    "Main.tscn": "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7",
    "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd": "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc",
    "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd": "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846",
    "core/presentation/C11CVisualEditorialLayer.gd": "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d",
    "c11c-suite/c11c-producer/c11e_production_service.py": "e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87",
    "definitions/c11d/production/C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json": "764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5",
    "docs/current/d/D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md": "3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461",
}
CHALLENGE_SOURCE = "tools/c11d/d9/c11e_e4a6_challenge_live_editorial_envelope.py"
CHALLENGE_BUILDER_SHA = "5d17a5a1db21ae7bd89c0599233ae58d8a86eb89142415d8a211664e0d5c2a41"
LAUNCHER_REL = "tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1"
LAUNCHER_SOURCE_SHA = EXPECTED_PINS[LAUNCHER_REL]
OUTPUT_BASE = "artifacts/tests/c11e/c11de_challenge_factory_h1_v2"
RUNTIME_AUTH_SCHEMA = "C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V1"


class H1Error(RuntimeError):
    pass


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    path.write_bytes(payload)
    path.with_suffix(path.suffix + ".sha256").write_text(f"{sha256_bytes(payload)}  {path.name}\n", encoding="ascii")


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise H1Error(f"MODULE_LOAD_FAILED:{path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _verify_pins(root: Path) -> dict[str, str]:
    actual: dict[str, str] = {}
    for rel, expected in EXPECTED_PINS.items():
        path = root / PurePosixPath(rel)
        if not path.is_file():
            raise H1Error(f"PINNED_SOURCE_MISSING:{rel}")
        got = sha256_file(path)
        if got != expected:
            raise H1Error(f"PINNED_SOURCE_SHA_MISMATCH:{rel}:{got}:{expected}")
        actual[rel] = got
    builder = root / CHALLENGE_SOURCE
    if not builder.is_file():
        raise H1Error(f"PINNED_SOURCE_MISSING:{CHALLENGE_SOURCE}")
    builder_sha = sha256_file(builder)
    if builder_sha != CHALLENGE_BUILDER_SHA:
        raise H1Error(f"CHALLENGE_ENVELOPE_BUILDER_SHA_MISMATCH:{builder_sha}:{CHALLENGE_BUILDER_SHA}")
    actual[CHALLENGE_SOURCE] = builder_sha
    return actual


def _load_e1_service(root: Path):
    return _load_module("c11de_h1_v2_e1_service", root / "c11c-suite/c11c-producer/c11e_production_service.py")


def _load_envelope_builder(root: Path):
    return _load_module("c11de_h1_v2_envelope_builder", root / CHALLENGE_SOURCE)


def _replace_once(source: str, old: str, new: str, label: str) -> str:
    count = source.count(old)
    if count != 1:
        raise H1Error(f"C_LAUNCHER_ANCHOR_CARDINALITY:{label}:{count}")
    return source.replace(old, new, 1)


def _ps_single_quote(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def derive_c_launcher(root: Path) -> tuple[bytes, dict[str, Any]]:
    """Produce a byte-preserving C launcher derivative with six anchored changes."""
    source_path = root / LAUNCHER_REL
    if sha256_file(source_path) != LAUNCHER_SOURCE_SHA:
        raise H1Error("C_LAUNCHER_PREIMAGE_MISMATCH")
    raw = source_path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    if "\r\n" not in text or "\n" in text.replace("\r\n", ""):
        raise H1Error("C_LAUNCHER_LINE_ENDINGS_NOT_CANONICAL_CRLF")

    changes: list[dict[str, str]] = []
    def rep(old: str, new: str, label: str) -> None:
        nonlocal text
        text = _replace_once(text, old, new, label)
        changes.append({"anchor": label, "before_sha256": sha256_bytes(old.encode("utf-8")), "after_sha256": sha256_bytes(new.encode("utf-8"))})

    crlf = "\r\n"
    rep(
        "    [string]$OutputRoot='',\r\n    [switch]$NoSound,",
        "    [string]$OutputRoot='',\r\n    [Parameter(Mandatory=$true)][string]$C11EEditorialEnvelope,\r\n    [Parameter(Mandatory=$true)][string]$C11ERuntimeAuthorizationFile,\r\n    [switch]$NoSound,",
        "PARAMETER_BLOCK",
    )

    project_root_literal = _ps_single_quote(str(root.resolve()))
    project_anchor = "$ProjectRoot=(Resolve-Path (Join-Path $PSScriptRoot '..\\..\\..')).Path\r\n"
    validation_block = (
        f"$ProjectRoot={project_root_literal}\r\n"
        "$C11EEditorialEnvelope=[IO.Path]::GetFullPath($C11EEditorialEnvelope)\r\n"
        "$C11ERuntimeAuthorizationFile=[IO.Path]::GetFullPath($C11ERuntimeAuthorizationFile)\r\n"
        "$projectPrefix=$ProjectRoot.TrimEnd('\\')+'\\'\r\n"
        "foreach($boundPath in @($C11EEditorialEnvelope,$C11ERuntimeAuthorizationFile)){if(-not $boundPath.StartsWith($projectPrefix,[StringComparison]::OrdinalIgnoreCase)){throw 'C11DE_H1_BOUND_PATH_OUTSIDE_PROJECT'}}\r\n"
        "if(-not(Test-Path -LiteralPath $C11EEditorialEnvelope -PathType Leaf)){throw 'C11DE_H1_ENVELOPE_MISSING'}\r\n"
        "if(-not(Test-Path -LiteralPath $C11ERuntimeAuthorizationFile -PathType Leaf)){throw 'C11DE_H1_RUNTIME_HELD_NO_AUTHORIZATION_FILE'}\r\n"
        "$pinRows=@(@{Path='release\\C11C_FREEZE_PACKAGE_MANIFEST.json';Sha='e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953'},@{Path='tools\\prototypes\\c11c_bulk\\run_c11c_challenge_production.ps1';Sha='c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5'},@{Path='GeneradorMaestro.gd';Sha='d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82'},@{Path='Main.tscn';Sha='5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7'},@{Path='tools\\c11d\\d9\\C11EChallengeLiveEditorialConsumer.gd';Sha='c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc'},@{Path='tools\\c11d\\d9\\c11e_challenge_editorial_presentation_adapter.gd';Sha='d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846'},@{Path='core\\presentation\\C11CVisualEditorialLayer.gd';Sha='f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d'},@{Path='definitions\\c11d\\production\\C11E_E4A_CHALLENGE_EDITORIAL_PRESENTATION_POLICY_APPROVAL_V1.json';Sha='764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5'},@{Path='docs\\current\\d\\D1.5_PLATFORM_LAYOUT_TEMPLATE_CONTRACT.md';Sha='3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461'})\r\n"
        "foreach($pin in $pinRows){$pinPath=Join-Path $ProjectRoot $pin.Path;if(-not(Test-Path -LiteralPath $pinPath -PathType Leaf)){throw ('C11DE_H1_PIN_MISSING:'+ $pin.Path)};$actual=(Get-FileHash -LiteralPath $pinPath -Algorithm SHA256).Hash.ToLowerInvariant();if($actual -ne $pin.Sha){throw ('C11DE_H1_PIN_MISMATCH:'+ $pin.Path)}}\r\n"
        "$envelopeSha=(Get-FileHash -LiteralPath $C11EEditorialEnvelope -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "$sidecarText=(Get-Content -LiteralPath ($C11EEditorialEnvelope+'.sha256') -Raw).Trim()\r\n"
        "if($sidecarText -notmatch ('^'+[regex]::Escape($envelopeSha)+'\\s+')){throw 'C11DE_H1_ENVELOPE_SIDECAR_MISMATCH'}\r\n"
        "$envelope=Get-Content -LiteralPath $C11EEditorialEnvelope -Raw | ConvertFrom-Json\r\n"
        "$authorizationSha=(Get-FileHash -LiteralPath $C11ERuntimeAuthorizationFile -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "$authorizationSidecar=(Get-Content -LiteralPath ($C11ERuntimeAuthorizationFile+'.sha256') -Raw).Trim()\r\n"
        "if($authorizationSidecar -ne ($authorizationSha+'  '+[IO.Path]::GetFileName($C11ERuntimeAuthorizationFile))){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SIDECAR_MISMATCH'}\r\n"
        "$authorization=Get-Content -LiteralPath $C11ERuntimeAuthorizationFile -Raw | ConvertFrom-Json\r\n"
        "if($authorization.schema -ne 'C11DE-CHALLENGE-RUNTIME-AUTHORIZATION-V1' -or $authorization.approval_status -ne 'APPROVED_BY_OPERATOR'){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_NOT_APPROVED'}\r\n"
        "if($authorization.request_id -ne $envelope.request_id -or $authorization.envelope_sha256 -ne $envelopeSha -or $authorization.challenge_id -ne $ChallengeId -or [int]$authorization.gameplay_seed -ne $Seed -or [int]$envelope.e1_intent.seed_domains.gameplay.value -ne $Seed -or [int]$authorization.music_seed -ne [int]$envelope.e1_intent.seed_domains.music.value -or $authorization.e1_intent_sha256 -ne $envelope.e1_intent.intent_sha256 -or $authorization.delivery_profile -ne $envelope.e1_intent.delivery.resolved_profile_id){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_IDENTITY_MISMATCH'}\r\n"
        "$derivedSha=(Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash.ToLowerInvariant()\r\n"
        "if($authorization.derived_launcher_sha256 -ne $derivedSha -or $authorization.source_launcher_sha256 -ne 'c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5'){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SOURCE_IDENTITY_MISMATCH'}\r\n"
        "if($authorization.project_root -ne $ProjectRoot -or $authorization.delivery_profile -ne $DeliveryProfile -or $authorization.output_root -ne $OutputRoot -or @($authorization.runtime_scopes).Count -ne 3 -or @($authorization.runtime_scopes | Where-Object {$_ -in @('GODOT_MOVIE_MAKER','FFMPEG_FINAL_VIDEO','FFPROBE_FINAL_QC')}).Count -ne 3){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_SCOPE_INVALID'}\r\n"
        "$expectedReviewRoot=('artifacts/tests/c11de_challenge_factory_h1_v2_runtime/'+[string]$envelope.request_id)\r\n"
        "if($DeliveryProfile -ne 'REVIEW_720' -or $OutputRoot.Replace('\\','/') -ne $expectedReviewRoot){throw 'C11DE_H1_REVIEW_OUTPUT_ROOT_OR_PROFILE_INVALID'}\r\n"
        "if($envelope.challenge_id -ne $ChallengeId -or $envelope.status -ne 'PREPARED_E1_NOT_DISPATCHED' -or $envelope.e1_intent.request.mode -ne 'REVIEW'){throw 'C11DE_H1_ENVELOPE_SELECTOR_MISMATCH'}\r\n"
        "if($envelope.e1_intent.delivery.audio_enabled -ne $false){throw 'C11DE_H1_AUDIO_IN_ENVELOPE_DISABLED'}\r\n"
        "if([int]$envelope.source_timebase.fps -ne 60 -or [int]$envelope.source_timebase.total_frames -ne [int]$authorization.source_frames){throw 'C11DE_H1_ENVELOPE_SOURCE_TIMEBASE_MISMATCH'}\r\n"
        "if(-not $NoSound){throw 'C11DE_H1_REVIEW_ROUTE_REQUIRES_NOSOUND'}\r\n"
        "Write-Host 'C11DE_H1_DERIVED_C_LAUNCHER=PINNED; EDITORIAL_ENVELOPE=BOUND; RUNTIME_AUTHORIZATION=PASS'\r\n"
    )
    rep(project_anchor, validation_block, "PROJECT_ROOT_AND_RUNTIME_AUTHORIZATION")

    rep(
        "$total=$frames/[double]$fps\r\n",
        "$total=$frames/[double]$fps\r\n$deliveryFps=30\r\nif($fps -ne 60 -or ($frames % 2) -ne 0){throw 'C11DE_H1_SOURCE_MUST_BE_60FPS_WITH_EVEN_FRAME_COUNT'}\r\n$deliveryFrames=[int]($frames/2)\r\nif($deliveryFrames -le 0){throw 'C11DE_H1_DELIVERY_FRAME_COUNT_INVALID'}\r\nif([int]$authorization.source_fps -ne $fps -or [int]$authorization.source_frames -ne $frames -or [int]$authorization.delivery_fps -ne $deliveryFps -or [int]$authorization.delivery_frames -ne $deliveryFrames){throw 'C11DE_H1_RUNTIME_AUTHORIZATION_TIMEBASE_MISMATCH'}\r\nif($Force -or $ExportGif -or $KeepAvi){throw 'C11DE_H1_UNEXPECTED_OPTIONAL_OUTPUT_OR_FORCE'}\r\n",
        "SOURCE_TO_DELIVERY_TIMEBASE",
    )
    rep("$gop=[int]($fps*3)", "$gop=[int]($deliveryFps*3)", "DELIVERY_GOP")
    rep(
        "        ('--config={0}' -f $request)\r\n    )",
        "        ('--config={0}' -f $request),\r\n        ('--c11e-editorial-envelope={0}' -f $C11EEditorialEnvelope)\r\n    )",
        "GODOT_ENVELOPE_ARGUMENT",
    )
    rep(
        """        '-vf',(\"scale={0}:{1}:flags=lanczos\" -f $width,$height),\r\n        '-c:v','libx264','-preset','fast','-crf','18','-profile:v','high','-pix_fmt','yuv420p',""",
        """        '-vf',(\"select=not(mod(n\\,2)),setpts=N/($deliveryFps*TB),scale={0}:{1}:flags=lanczos\" -f $width,$height),\r\n        '-r',([string]$deliveryFps),\r\n        '-c:v','libx264','-preset','fast','-crf','18','-profile:v','high','-pix_fmt','yuv420p','-color_range','tv',""",
        "EXACT_EVEN_FRAME_DECIMATION_DELIVERY_FPS_AND_TV_RANGE",
    )
    rep(
        "    if([string]$v.r_frame_rate -ne (\"{0}/1\" -f $fps)){throw \"Final FPS mismatch: $($v.r_frame_rate); expected ${fps}/1\"}\r\n    if([int]$v.nb_read_frames -ne $frames){throw \"Final frame mismatch: $($v.nb_read_frames); expected $frames\"}",
        "    if([string]$v.r_frame_rate -ne (\"{0}/1\" -f $deliveryFps)){throw \"Final FPS mismatch: $($v.r_frame_rate); expected ${deliveryFps}/1\"}\r\n    if([int]$v.nb_read_frames -ne $deliveryFrames){throw \"Final frame mismatch: $($v.nb_read_frames); expected $deliveryFrames\"}",
        "FINAL_VIDEO_FPS_AND_FRAME_QC",
    )
    old_audio_block = (
        "    if($hasAudio){\r\n"
        "        $a=@($streams|Where-Object{$_.codec_type -eq 'audio'})|Select-Object -First 1\r\n"
        "        if($null -eq $a){throw \"Final audio stream missing although C7 audio was requested. Diagnostic stage retained: $stage\"}\r\n"
        "        if([string]$a.codec_name -ne 'aac'){throw \"Final audio codec mismatch: $($a.codec_name)\"}\r\n"
        "        if([string]$a.sample_rate -ne '48000' -or [int]$a.channels -ne 2){throw \"Final audio format mismatch: $($a.sample_rate) Hz / $($a.channels) channels; expected 48000 / 2\"}\r\n"
        "        if([math]::Abs([double]$v.duration-[double]$a.duration) -gt 0.05){throw \"A/V duration mismatch exceeds 50 ms: video=$($v.duration) audio=$($a.duration)\"}\r\n"
        "    }"
    )
    new_audio_block = (
        "    if($hasAudio){\r\n"
        "        $a=@($streams|Where-Object{$_.codec_type -eq 'audio'})|Select-Object -First 1\r\n"
        "        if($null -eq $a){throw \"Final audio stream missing although C7 audio was requested. Diagnostic stage retained: $stage\"}\r\n"
        "        if([string]$a.codec_name -ne 'aac'){throw \"Final audio codec mismatch: $($a.codec_name)\"}\r\n"
        "        if([string]$a.sample_rate -ne '48000' -or [int]$a.channels -ne 2){throw \"Final audio format mismatch: $($a.sample_rate) Hz / $($a.channels) channels; expected 48000 / 2\"}\r\n"
        "        if([math]::Abs([double]$v.duration-[double]$a.duration) -gt 0.05){throw \"A/V duration mismatch exceeds 50 ms: video=$($v.duration) audio=$($a.duration)\"}\r\n"
        "    }else{\r\n"
        "        $unexpectedAudio=@($streams|Where-Object{$_.codec_type -eq 'audio'})\r\n"
        "        if($unexpectedAudio.Count -ne 0){throw 'Silent review MP4 contains an unexpected audio stream.'}\r\n"
        "    }"
    )
    rep(old_audio_block, new_audio_block, "SILENT_MP4_ZERO_AUDIO_ASSERTION")
    rep(
        "    if([string]$v.pix_fmt -notin @('yuv420p','yuvj420p')){throw \"Final pixel format is not YUV420-compatible: $($v.pix_fmt)\"}",
        "    if([string]$v.pix_fmt -ne 'yuv420p'){throw \"Final pixel format is not yuv420p: $($v.pix_fmt)\"}\r\n    if([string]$v.color_range -ne 'tv'){throw \"Final color range is not tv: $($v.color_range)\"}",
        "FINAL_PIXEL_AND_COLOR_RANGE_QC",
    )
    rep(
        """        delivery_scale_filter=(\"scale={0}:{1}:flags=lanczos\" -f $width,$height)\r\n        physical_resolution""",
        """        delivery_scale_filter=(\"scale={0}:{1}:flags=lanczos\" -f $width,$height)\r\n        delivery_frame_selection_filter='select=not(mod(n\\,2)),setpts=N/(30*TB)'\r\n        source_to_delivery_frame_mapping='source_index=2*output_index'\r\n        color_range='tv'\r\n        physical_resolution""",
        "PRODUCTION_MANIFEST_FRAME_MAPPING",
    )
    rep("        fps=$fps\r\n        duration_seconds=$total\r\n        frames=$frames",
        "        fps=$deliveryFps\r\n        source_fps=$fps\r\n        duration_seconds=$total\r\n        frames=$deliveryFrames\r\n        source_frames=$frames",
        "PRODUCTION_MANIFEST_DELIVERY_TIMEBASE",
    )

    output = ("\ufeff" if bom else "") + text
    output_bytes = output.encode("utf-8")
    return output_bytes, {
        "source_launcher_path": LAUNCHER_REL,
        "source_launcher_sha256": LAUNCHER_SOURCE_SHA,
        "derived_launcher_sha256": sha256_bytes(output_bytes),
        "transform_id": "C11C_CHALLENGE_LAUNCHER_TEMPORARY_DERIVATION_H1_V2",
        "temporary_derivative_only": True,
        "original_c_launcher_modified": False,
        "persistent_second_runner": False,
        "changes": changes,
        "source_fps": 60,
        "delivery_fps": 30,
        "source_to_output_frame_mapping": "source_index=2*output_index",
        "ffmpeg_filter_contract": "select=not(mod(n\\,2)),setpts=N/(30*TB),scale=<width>:<height>:flags=lanczos",
        "audio_contract": "C11C -NoSound; FFmpeg -map 0:v:0 -an; final ffprobe requires zero audio streams",
        "runtime_execution": "NOT_INVOKED_PREPARE_ONLY",
    }


def _build_runtime_authorization_template(root: Path, intent: Mapping[str, Any], envelope_sha: str,
                                           derived_sha: str) -> dict[str, Any]:
    request = intent["request"]
    selector = str(request["selection"]["variant_id"])
    return {
        "schema": RUNTIME_AUTH_SCHEMA,
        "approval_status": "NOT_APPROVED",
        "request_id": str(request["request_id"]),
        "challenge_id": selector,
        "gameplay_seed": int(intent["seed_domains"]["gameplay"]["value"]),
        "music_seed": int(intent["seed_domains"]["music"]["value"]),
        "delivery_profile": str(intent["delivery"]["resolved_profile_id"]),
        "output_root": f"artifacts/tests/c11de_challenge_factory_h1_v2_runtime/{str(intent['request']['request_id'])}",
        "source_fps": int(intent["source_identity"].get("challenge_video_fps", 60)) if isinstance(intent.get("source_identity"), Mapping) else 60,
        "source_frames": 0,
        "delivery_fps": 30,
        "delivery_frames": 0,
        "e1_intent_sha256": str(intent["intent_sha256"]),
        "envelope_sha256": envelope_sha,
        "derived_launcher_sha256": derived_sha,
        "source_launcher_sha256": LAUNCHER_SOURCE_SHA,
        "project_root": str(root.resolve()),
        "runtime_scopes": ["GODOT_MOVIE_MAKER", "FFMPEG_FINAL_VIDEO", "FFPROBE_FINAL_QC"],
        "approval_note": "NOT_APPROVED_TEMPLATE_ONLY; replace only after a separate operator authorization for this exact request, envelope and derived launcher.",
    }


def prepare(root: Path, request_path: Path, origin: str = "TEST") -> dict[str, Any]:
    root = root.resolve()
    request_path = request_path.resolve()
    try:
        request_path.relative_to(root)
    except ValueError as exc:
        raise H1Error("REQUEST_PATH_OUTSIDE_PROJECT_ROOT") from exc
    try:
        raw = json.loads(request_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise H1Error(f"REQUEST_JSON_INVALID:{exc}") from exc
    if not isinstance(raw, Mapping):
        raise H1Error("REQUEST_MUST_BE_JSON_OBJECT")

    pins = _verify_pins(root)
    service = _load_e1_service(root)
    try:
        prepared = service.prepare_c11e_production_intent(raw, root, request_origin=origin)
    except service.C11EProductionServiceError as exc:
        raise H1Error(f"E1_REQUEST_REJECTED:{exc}") from exc
    intent = prepared.get("intent")
    if not isinstance(intent, Mapping):
        raise H1Error("E1_INTENT_MISSING")
    try:
        validation = service.validate_c11e_production_intent(intent, root)
    except service.C11EProductionServiceError as exc:
        raise H1Error(f"E1_INTENT_VALIDATION_REJECTED:{exc}") from exc
    if validation.get("status") != "PASS_E1_PREPARATION_ONLY":
        raise H1Error("E1_INTENT_VALIDATION_FAILED")
    request = intent.get("request", {})
    selection = request.get("selection", {})
    challenge_id = str(selection.get("variant_id", ""))
    if request.get("content_type") != "challenges" or challenge_id not in ALLOWED_SELECTORS:
        raise H1Error(f"UNSUPPORTED_CHALLENGE_SELECTOR:{challenge_id}")
    if str(request.get("mode", "")).upper() != "REVIEW":
        raise H1Error("H1_RUNTIME_PREPARATION_REQUIRES_REVIEW_MODE")
    if intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise H1Error("E1_BOUNDARY_NOT_PREPARE_ONLY")
    if intent.get("delivery", {}).get("audio_enabled") is not False:
        raise H1Error("H1_REVIEW_ROUTE_REQUIRES_AUDIO_DISABLED")
    delivery_profile = str(intent.get("delivery", {}).get("resolved_profile_id", ""))
    if delivery_profile != "REVIEW_720":
        raise H1Error(f"H1_DELIVERY_PROFILE_NOT_SUPPORTED:{delivery_profile}")
    seed = intent.get("seed_domains", {}).get("gameplay", {}).get("value")
    music_seed = intent.get("seed_domains", {}).get("music", {}).get("value")
    if type(seed) is not int or seed < 1 or seed > 2147483646:
        raise H1Error("GAMEPLAY_SEED_INVALID")
    if type(music_seed) is not int or music_seed < 0 or music_seed > 2147483647:
        raise H1Error("MUSIC_SEED_INVALID")
    e1_output_root = str(intent.get("output", {}).get("planned_root", ""))
    request_id = str(request.get("request_id", ""))
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", request_id):
        raise H1Error("REQUEST_ID_NOT_PATH_SAFE")
    if e1_output_root != f"artifacts/production/c11e/{request_id}":
        raise H1Error("E1_OUTPUT_ROOT_MISMATCH")
    review_output_root = f"artifacts/tests/c11de_challenge_factory_h1_v2_runtime/{request_id}"
    product_root = root / PurePosixPath(review_output_root)
    if product_root.exists():
        raise H1Error("REVIEW_OUTPUT_ROOT_ALREADY_EXISTS")

    builder = _load_envelope_builder(root)
    try:
        envelope = builder.build_envelope(root, intent)
    except builder.EnvelopeError as exc:
        raise H1Error(f"CHALLENGE_ENVELOPE_REJECTED:{exc}") from exc
    if envelope.get("challenge_id") != challenge_id:
        raise H1Error("ENVELOPE_CHALLENGE_ID_MISMATCH")
    timebase = envelope.get("source_timebase", {})
    if timebase.get("fps") != 60:
        raise H1Error("CHALLENGE_SOURCE_TIMEBASE_MUST_BE_60FPS")
    source_frames = timebase.get("total_frames")
    if type(source_frames) is not int or source_frames <= 0 or source_frames % 2:
        raise H1Error("CHALLENGE_SOURCE_FRAME_COUNT_MUST_BE_POSITIVE_AND_EVEN")
    delivery_frames = source_frames // 2
    for phase in envelope.get("source_phase_ranges", []):
        if int(phase.get("start_frame", -1)) % 2 or int(phase.get("end_frame", -1)) % 2:
            raise H1Error(f"CHALLENGE_PHASE_BOUNDARY_NOT_EVEN:{phase.get('phase')}")

    envelope_bytes = (json.dumps(envelope, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    envelope_sha = sha256_bytes(envelope_bytes)
    envelope_sidecar = f"{envelope_sha}  D_EDITORIAL_ENVELOPE_V1.json\n".encode("ascii")
    derived_bytes, derivation = derive_c_launcher(root)
    derived_sha = sha256_bytes(derived_bytes)
    template = _build_runtime_authorization_template(root, intent, envelope_sha, derived_sha)
    template["source_fps"] = int(timebase["fps"])
    template["source_frames"] = source_frames
    template["delivery_frames"] = delivery_frames

    output_relative = f"{OUTPUT_BASE}/{request_id}"
    output_dir = root / PurePosixPath(output_relative)
    if output_dir.exists():
        raise H1Error(f"PREPARE_OUTPUT_ALREADY_EXISTS:{output_relative}")
    derived_relative = f"{output_relative}/C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1"
    envelope_relative = f"{output_relative}/D_EDITORIAL_ENVELOPE_V1.json"
    authorization_relative = f"artifacts/authorizations/c11de_challenge_h1_v2/{request_id}.json"
    launch_spec = {
        "schema": f"{SCHEMA}-LAUNCH-SPEC",
        "status": "PREPARED_NOT_DISPATCHED",
        "request_id": request_id,
        "challenge_id": challenge_id,
        "gameplay_seed": seed,
        "music_seed": music_seed,
        "delivery_profile": delivery_profile,
        "audio_enabled": False,
        "source": {"fps": 60, "frames": source_frames, "resolution": "540x960", "movie_writer": "C11C_GODOT_MOVIE_MAKER"},
        "delivery": {"fps": 30, "frames": delivery_frames, "resolution": "720x1280", "codec": "h264", "profile": "high", "pixel_format": "yuv420p", "color_range": "tv", "audio_streams": 0},
        "frame_mapping": "source_index=2*output_index",
        "ffmpeg_filter_contract": derivation["ffmpeg_filter_contract"],
        "c_launcher": {"path": LAUNCHER_REL, "sha256": LAUNCHER_SOURCE_SHA, "derived_script_path": derived_relative, "derived_script_sha256": derived_sha, "derivation": derivation},
        "godot_scene": "Main.tscn",
        "godot_args_contract": ["--write-movie", "--fixed-fps 60", "--quit-after <source_frames>", "--config=<C launcher effective config>", "--c11e-editorial-envelope=<bound envelope>"],
        "runner_parameters": ["-ChallengeId", challenge_id, "-Seed", str(seed), "-DeliveryProfile", delivery_profile, "-OutputRoot", review_output_root, "-NoSound", "-C11EEditorialEnvelope", str(root / PurePosixPath(envelope_relative)), "-C11ERuntimeAuthorizationFile", str(root / PurePosixPath(authorization_relative))],
        "runtime_authorization_required": True,
        "runtime_authorization_template": f"{output_relative}/RUNTIME_AUTHORIZATION_TEMPLATE_V1.json",
        "runtime_authorization_file": authorization_relative,
        "e1_planned_output_root": e1_output_root,
        "review_runtime_output_root": review_output_root,
        "envelope_path": envelope_relative,
        "envelope_sha256": envelope_sha,
        "e1_intent_sha256": str(intent["intent_sha256"]),
        "execution_boundary": {"godot_invoked": False, "ffmpeg_invoked": False, "ffprobe_invoked": False, "d3_invoked": False, "audio_generated": False, "mux_invoked": False, "media_created": False, "release_authority": "NONE"},
    }
    launcher_diff = {
        "schema": f"{SCHEMA}-C-LAUNCHER-DIFF",
        "source_path": LAUNCHER_REL,
        "source_sha256": LAUNCHER_SOURCE_SHA,
        "derived_sha256": derived_sha,
        "derived_path": derived_relative,
        "changes": derivation["changes"],
        "original_c_launcher_modified": False,
        "original_c_freeze_manifest_modified": False,
        "temporary_derivative_only": True,
    }
    return {
        "pins": pins,
        "intent": dict(intent),
        "envelope": envelope,
        "envelope_bytes": envelope_bytes,
        "envelope_sidecar_bytes": envelope_sidecar,
        "launch_spec": launch_spec,
        "launch_spec_bytes": (json.dumps(launch_spec, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "derived_launcher_bytes": derived_bytes,
        "launcher_diff": launcher_diff,
        "launcher_diff_bytes": (json.dumps(launcher_diff, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "authorization_template": template,
        "authorization_template_bytes": (json.dumps(template, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "output_relative": output_relative,
        "derived_relative": derived_relative,
        "envelope_relative": envelope_relative,
        "authorization_relative": authorization_relative,
        "source_frames": source_frames,
        "delivery_frames": delivery_frames,
        "challenge_id": challenge_id,
        "request_id": request_id,
    }


def _install_outputs(root: Path, prepared: Mapping[str, Any]) -> dict[str, Any]:
    out_dir = root / PurePosixPath(str(prepared["output_relative"]))
    payloads = {
        "E1_INTENT_V1.json": (json.dumps(prepared["intent"], ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8"),
        "D_EDITORIAL_ENVELOPE_V1.json": prepared["envelope_bytes"],
        "C_FACTORY_LAUNCH_SPEC_V1.json": prepared["launch_spec_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1": prepared["derived_launcher_bytes"],
        "C11C_CHALLENGE_LAUNCHER_DIFF_V1.json": prepared["launcher_diff_bytes"],
        "RUNTIME_AUTHORIZATION_TEMPLATE_V1.json": prepared["authorization_template_bytes"],
    }
    entries: list[dict[str, Any]] = []
    expected_files: dict[str, bytes] = {}
    for name, payload in payloads.items():
        expected_files[name] = payload
        expected_files[name + ".sha256"] = f"{sha256_bytes(payload)}  {name}\n".encode("ascii")
        entries.append({"path": (PurePosixPath(str(prepared["output_relative"])) / name).as_posix(), "bytes": len(payload), "sha256": sha256_bytes(payload)})
    receipt = {
        "schema": f"{SCHEMA}-PREPARE-RECEIPT",
        "status": "PASS_PREPARE_ONLY_RUNTIME_HELD",
        "request_id": prepared["request_id"],
        "challenge_id": prepared["challenge_id"],
        "source_frames": prepared["source_frames"],
        "delivery_frames": prepared["delivery_frames"],
        "metadata_files": 14,
        "payload_entries": entries,
        "runtime_invocations": {"godot": 0, "ffmpeg": 0, "ffprobe": 0, "d3": 0, "audio": 0, "mux": 0},
        "media_created": False,
        "original_c_launcher_modified": False,
        "c11c_freeze_manifest_modified": False,
        "generadormaestro_modified": False,
        "release_authority": "NONE",
    }
    receipt_bytes = (json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    expected_files["PREPARE_RECEIPT_V1.json"] = receipt_bytes
    expected_files["PREPARE_RECEIPT_V1.json.sha256"] = f"{sha256_bytes(receipt_bytes)}  PREPARE_RECEIPT_V1.json\n".encode("ascii")

    if out_dir.exists():
        if not out_dir.is_dir():
            raise H1Error("PREPARE_OUTPUT_NOT_DIRECTORY")
        actual_names = {x.name for x in out_dir.iterdir() if x.is_file()}
        if actual_names != set(expected_files) or any((out_dir / n).read_bytes() != b for n, b in expected_files.items()):
            raise H1Error("PREPARE_ONLY_EXISTING_OUTPUT_NOT_IDENTICAL")
        return {"directory": str(out_dir), "files_written_or_identical": 14, "identical": True, "receipt": receipt}

    out_dir.parent.mkdir(parents=True, exist_ok=True)
    temp_dir = Path(tempfile.mkdtemp(prefix="." + out_dir.name + ".tmp_", dir=str(out_dir.parent)))
    try:
        for name, payload in expected_files.items():
            (temp_dir / name).write_bytes(payload)
        if {x.name for x in temp_dir.iterdir() if x.is_file()} != set(expected_files):
            raise H1Error("PREPARE_ONLY_TEMP_MEMBER_SET_MISMATCH")
        for name, payload in expected_files.items():
            if (temp_dir / name).read_bytes() != payload:
                raise H1Error(f"PREPARE_ONLY_TEMP_POSTWRITE_MISMATCH:{name}")
        temp_dir.rename(out_dir)
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise
    return {"directory": str(out_dir), "files_written_or_identical": 14, "identical": False, "receipt": receipt}


def run(root: Path, request_path: Path, mode: str, origin: str) -> int:
    prepared = prepare(root, request_path, origin)
    out_dir = root / PurePosixPath(str(prepared["output_relative"]))
    if mode == "ValidateOnly":
        if out_dir.exists():
            raise H1Error("PREPARE_OUTPUT_ALREADY_EXISTS_VALIDATE_ONLY")
        print("C11DE_H1_V2_E1=PASS")
        print(f"C11DE_H1_V2_SELECTOR={prepared['challenge_id']}")
        print(f"C11DE_H1_V2_FRAMES={prepared['source_frames']}->30FPS/{prepared['delivery_frames']}")
        print("C11DE_H1_V2_C_LAUNCHER_DERIVATION=PASS_11_ANCHORED_CHANGES")
        print("C11DE_H1_V2_RUNTIME_AUTHORIZATION=REQUIRED_NOT_CREATED")
        print("C11DE_H1_V2_MEDIA_OUTPUTS=0; RUNTIME_INVOCATIONS=0; WRITES=0")
        return 0
    if mode != "PrepareOnly":
        raise H1Error(f"UNSUPPORTED_MODE:{mode}")
    result = _install_outputs(root.resolve(), prepared)
    print("C11DE_H1_V2_PREPARE_ONLY=PASS_METADATA_ONLY")
    print(f"C11DE_H1_V2_METADATA_FILES={result['files_written_or_identical']}")
    print(f"C11DE_H1_V2_PREPARE_DIRECTORY={result['directory']}")
    print(f"C11DE_H1_V2_SOURCE_TO_DELIVERY={prepared['source_frames']}->{prepared['delivery_frames']}")
    print("C11DE_H1_V2_RUNTIME=HELD_NO_AUTHORIZATION_FILE")
    print("C11DE_H1_V2_MEDIA_OUTPUTS=0; GODOT=0; FFMPEG=0; FFPROBE=0; D3=0; AUDIO=0; MUX=0")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C11DE H1 V2 — E1/editorial handoff into a temporary C launcher derivative; preparation only.")
    parser.add_argument("--project-root", type=Path, default=ROOT)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--origin", choices=("GUI", "CLI", "TEST"), default="TEST")
    parser.add_argument("--mode", choices=("ValidateOnly", "PrepareOnly"), default="ValidateOnly")
    args = parser.parse_args(argv)
    try:
        return run(args.project_root.resolve(), args.request, args.mode, args.origin)
    except Exception as exc:
        print(f"C11DE_H1_V2_ERROR={type(exc).__name__}:{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
