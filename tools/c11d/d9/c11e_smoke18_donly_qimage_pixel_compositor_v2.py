"""Smoke18 V2 D-only QImage pixel compositor candidate.

This module is a preparation deliverable. Importing it performs no Qt work.
The compose_* functions are deliberately inert until an independently
approved G4 manifest invokes them. They write no files and launch no process.

Inputs are the already validated D9.10 semantic request objects. Their exact
per-row request_sha256 values are pinned by Output Contract V2; this module
does not reconstruct or substitute the standalone V2 request bundle.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
from functools import lru_cache
from pathlib import Path
from typing import Any, Mapping

MATRIX_REL = "docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json"
OUTPUT_CONTRACT_REL = "docs/current/e/smoke18/20261210/C11E_SMOKE18_LOOP_DRILL_OUTPUT_CONTRACT_V2_20261212.json"
POLICY_REL = "docs/current/e/smoke18/20261210/C11E_D4_8_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212.json"
D910_CONTRACT_REL = "definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json"
P08_REL = "docs/current/e/smoke18/20261214/C11E_SMOKE18_P08_LOOP_TEXT_STYLE_APPROVAL_V1.json"
E4C_REL = "tools/c11d/d9/c11e_e4c_drill_visual_composition_consumer.py"

MATRIX_FILE_SHA256 = "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f"
MATRIX_INTERNAL_SHA256 = "7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9"
OUTPUT_CONTRACT_SHA256 = "cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a"
POLICY_V6_SHA256 = "246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d"
D910_CONTRACT_SHA256 = "af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f"
P08_RECORD_SHA256 = "3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52"
E4C_SOURCE_SHA256 = "d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8"

OUTPUT_SCHEMA = "C11E-SMOKE18-D9.10-D-ONLY-COMPOSITION-BINDING-V1"
OUTPUT_STATUS = "PREPARATION_ONLY_D_ONLY_COMPOSITION_BINDING_NOT_RENDERER_INPUT"
RGBA8888 = "RGBA8888"

# Exact 12-row map taken from Output Contract V2 and Matrix V5.
EXPECTED_ROWS: dict[str, dict[str, Any]] = {
    "E6-L-01": {"family": "visual_loops", "family_id": "c11c_fractal_bloom_v1", "selector": "radial_bloom", "row_identity_sha256": "0c631b95f2aef28367c22b40da784b29d00be8f2087797ea62dfe69c70124c00", "request_sha256": "fa5888743bd2c235f5994cc1ee5eeba5e2a3a5dc738db983d697cc57a786fb35", "frame_count": 660, "fps": 30, "source_manifest_sha256": "d297a88ef6c597d0a9e669f45758749706843925c7666c7398354445a27bb1de"},
    "E6-L-02": {"family": "visual_loops", "family_id": "c11c_geometric_waves_v1", "selector": "harmonic_membrane", "row_identity_sha256": "a8d01ba56734e47706bc436353017e4f19263f0da926c26d2829e6ccbf793e7b", "request_sha256": "93f715704378a4c81cbc72c488948f5587be39e3970392f5539c60c97bb7eea2", "frame_count": 690, "fps": 30, "source_manifest_sha256": "975e937d9c7d0135dc57c128a185b4ff71b1746d21cae1e2b1db179c4afbc29f"},
    "E6-L-03": {"family": "visual_loops", "family_id": "c11c_invisible_forces_v1", "selector": "dipole_field", "row_identity_sha256": "74836c02f7e492ce3644a485a05d0eea5c6e828ff7ccd0d37b308938245901db", "request_sha256": "cb6dd7a657edecbb63129a5c3591202f1508bf9945fb74d2dd47ac97159b063f", "frame_count": 660, "fps": 30, "source_manifest_sha256": "f3df2393debd56db156770f25ffaa98c6f0556d65d98d2c176f7b6a897ca39eb"},
    "E6-L-04": {"family": "visual_loops", "family_id": "c11c_living_particles_v1", "selector": "swarm", "row_identity_sha256": "15c0e1a17c92d43e81a7299b1c8e1f8e29b85d25028f03c77b5b6c4335bfa111", "request_sha256": "8f128f8c251f4395c6c8ab691ce9ad46384d9d6027755f6338e58f4eaaeaecb9", "frame_count": 600, "fps": 30, "source_manifest_sha256": "61f29ac1dc4ad6ee21ca9b4cf49a16f5fcf6830d9ae229243f71ac6e3a0ab43b"},
    "E6-L-05": {"family": "visual_loops", "family_id": "c11c_sacred_symmetry_v1", "selector": "astrolabe", "row_identity_sha256": "d8dddcdcf2aafb5786ec44ab5d72a49d8c7cb1ab6b6196a6fc939518c1c58c56", "request_sha256": "2871fdcea2070f7fd50017ed8c94b1a932aadf856484e8b74abf4686b76c8313", "frame_count": 690, "fps": 30, "source_manifest_sha256": "562c30d1ad543915b2dbafe44e729ddfbc7dce84940f039922278ae186041541"},
    "E6-L-06": {"family": "visual_loops", "family_id": "c11c_geometric_waves_v1", "selector": "interference_plane", "row_identity_sha256": "394b20625713e48ab57663c7a54c68df83a4bc695dcd7eefee03947688e02828", "request_sha256": "200a05979e24bb36fe012395a98df439d80b51ded005ef3696454a33c6e9f076", "frame_count": 690, "fps": 30, "source_manifest_sha256": "2de87a4409800c13b4c9015422c325fb1636eb36c780b2e58136e595ffbb628f"},
    "E6-DR-01": {"family": "visual_drills", "family_id": "tracking", "selector": "tier-2", "row_identity_sha256": "7084a18676f3f4e727783fd3b0ed7f40fb4449772bf0e11412cd081efc02049c", "request_sha256": "b3dbd436416a9942ca75747cdce22071206685a0572efd7d1c96e36a0b5ff272", "frame_count": 810, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 630, "END_CTA": 90}, "native_mp4_sha256": "f171860769f109f8512035e24a30f1f6d02f36dc9982f984fa10a4a18eb2c311", "native_mp4_path": "artifacts/production/c11e/E4C-TRK-T2-6239dd21/native_source/tracking/VisualDrill_tracking_seed_12345_T2_constant_S100/VisualDrill_tracking_seed_12345_T2_constant_S100.mp4", "native_mp4_bytes": 1186767, "e4c_receipt_sha256": "f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7"},
    "E6-DR-02": {"family": "visual_drills", "family_id": "pursuit", "selector": "tier-1", "row_identity_sha256": "73c7d6722867786f3485620ecef8f416cdd3bd473fcc04810415a6ad706601d9", "request_sha256": "1352b6b97f1e95fd551f5b953e52e21cfc29dd94f2804f85c597fa91ea612f5f", "frame_count": 690, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 510, "END_CTA": 90}, "native_mp4_sha256": "8e3cd26e7e3655667c31aa48087c1cef16e91a18f5ffac3da229499874faa649", "native_mp4_path": "artifacts/production/c11e/E4C-PRS-T1-b3abbe94/native_source/pursuit/VisualDrill_pursuit_seed_12345_T1_constant_S075/VisualDrill_pursuit_seed_12345_T1_constant_S075.mp4", "native_mp4_bytes": 1303237, "e4c_receipt_sha256": "57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7"},
    "E6-DR-03": {"family": "visual_drills", "family_id": "saccade", "selector": "tier-1", "row_identity_sha256": "2ad58f18eef9af2f54e7c5a76d83b524e8223212908ab519b983bc39b2444be5", "request_sha256": "26c774ea4087f359cbf82307dfbb5822870b17fb38ec91bece890d34cf6dc8cf", "frame_count": 690, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 510, "END_CTA": 90}, "native_mp4_sha256": "1851497e408a823786875b65bb0220fd22b0bcc169ec24d804da1d74caa0a2c8", "native_mp4_path": "artifacts/production/c11e/E4C-SAC-T1-57fdf44b/native_source/saccade/VisualDrill_saccade_seed_12345_T1_constant_S075/VisualDrill_saccade_seed_12345_T1_constant_S075.mp4", "native_mp4_bytes": 567777, "e4c_receipt_sha256": "930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606"},
    "E6-DR-04": {"family": "visual_drills", "family_id": "peripheral_scan", "selector": "tier-1", "row_identity_sha256": "acb2b47a7ef903ab39455694b31bece4e34cfb362607eae14022a8a2b2281926", "request_sha256": "efa7a4e31c5a3fb2ebd061d4a5af290b74da0a6341c44946a4b55490f354fb87", "frame_count": 690, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 510, "END_CTA": 90}, "native_mp4_sha256": "5d24f15cfb85f0a1359b402d13a18a5d9afbbf023497abd66afc32bb434b8d24", "native_mp4_path": "artifacts/production/c11e/E4C-PSC-T1-b342a227/native_source/peripheral_scan/VisualDrill_peripheral_scan_seed_12345_T1_constant_S075/VisualDrill_peripheral_scan_seed_12345_T1_constant_S075.mp4", "native_mp4_bytes": 597310, "e4c_receipt_sha256": "eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b"},
    "E6-DR-05": {"family": "visual_drills", "family_id": "tracking", "selector": "tier-5", "row_identity_sha256": "25e80303a5d48a75023d82628765069de730dfb694318962037bdb15a96595f9", "request_sha256": "96c9854371524471eb6ed0daaf7a8340bb01fa94fc2e8d57a1274f2d8c10be7e", "frame_count": 810, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 630, "END_CTA": 90}, "native_mp4_sha256": "d6b14b31f26156ed0f513f58f34e3752b6d460da63bb0da1600fb8e8f302f738", "native_mp4_path": "artifacts/production/c11e/E4C-TRK-T5-6239dd21/native_source/tracking/VisualDrill_tracking_seed_12345_T5_constant_S150/VisualDrill_tracking_seed_12345_T5_constant_S150.mp4", "native_mp4_bytes": 1294684, "e4c_receipt_sha256": "6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61"},
    "E6-DR-06": {"family": "visual_drills", "family_id": "peripheral_scan", "selector": "tier-5", "row_identity_sha256": "8b968df6c93b70e3a35551ab048d7b6f8714286f7f98282478d8cda3096b39ae", "request_sha256": "abc6a70af074aea91d40e64e96e5909f83353fc5df86791d2d54bd88a864e371", "frame_count": 690, "fps": 30, "phase_frames": {"PRE_ROLL": 90, "GAME": 510, "END_CTA": 90}, "native_mp4_sha256": "9510e16b369c72881e78fb5c77314e88cdf134cfc5aa532e0c87b6e8875d2bf9", "native_mp4_path": "artifacts/production/c11e/E4C-PSC-T5-b342a227/native_source/peripheral_scan/VisualDrill_peripheral_scan_seed_12345_T5_constant_S150/VisualDrill_peripheral_scan_seed_12345_T5_constant_S150.mp4", "native_mp4_bytes": 602821, "e4c_receipt_sha256": "5644ffa386c2d1388e7dd657cb566c796a87de93b22c28db84197dbb8ad3a224"},
}

class Smoke18QImageCompositorError(ValueError):
    """Fail-closed error for any request, provenance, style or pixel mismatch."""


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonical(value[k]) for k in sorted(value, key=lambda x: str(x))}
    if isinstance(value, (list, tuple)):
        return [_canonical(x) for x in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha_file(path: Path) -> str:
    if not path.is_file():
        raise Smoke18QImageCompositorError(f"required pinned source is missing: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise Smoke18QImageCompositorError(f"cannot read JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise Smoke18QImageCompositorError(f"expected JSON object: {path}")
    return value


def verify_baseline_sources(project_root: Path | str) -> dict[str, str]:
    """Verify all immutable contracts and P08 source pins without reading media."""
    root = Path(project_root).resolve()
    required = {
        MATRIX_REL: MATRIX_FILE_SHA256,
        OUTPUT_CONTRACT_REL: OUTPUT_CONTRACT_SHA256,
        POLICY_REL: POLICY_V6_SHA256,
        D910_CONTRACT_REL: D910_CONTRACT_SHA256,
        P08_REL: P08_RECORD_SHA256,
        E4C_REL: E4C_SOURCE_SHA256,
    }
    actual: dict[str, str] = {}
    for rel, expected in required.items():
        digest = _sha_file(root / rel)
        if digest != expected:
            raise Smoke18QImageCompositorError(f"protected contract/source pin mismatch: {rel}")
        actual[rel] = digest
    p08 = _read_json(root / P08_REL)
    p08_digest = p08.get("record_sha256")
    if p08.get("schema") != "C11E-SMOKE18-P08-LOOP-TEXT-STYLE-APPROVAL-V1":
        raise Smoke18QImageCompositorError("P08 approval record schema mismatch")
    without_hash = {k: v for k, v in p08.items() if k != "record_sha256"}
    if p08_digest != sha256_json(without_hash):
        raise Smoke18QImageCompositorError("P08 approval record self-hash mismatch")
    if p08.get("approval", {}).get("authority") != "EXPLICIT_OPERATOR_APPROVAL_IN_CONVERSATION":
        raise Smoke18QImageCompositorError("P08 operator approval provenance is missing")
    for pin in p08.get("source_pins", []):
        rel = pin.get("path")
        if not isinstance(rel, str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
            raise Smoke18QImageCompositorError("unsafe P08 source pin")
        source = root / rel
        if source.stat().st_size != pin.get("bytes") or _sha_file(source) != pin.get("sha256"):
            raise Smoke18QImageCompositorError(f"P08 source pin mismatch: {rel}")
        actual[rel] = str(pin["sha256"])
    return actual


def validate_binding_request(request: Mapping[str, Any], scenario_id: str) -> dict[str, Any]:
    """Validate one semantic D9.10 request against its exact Output Contract V2 row pin."""
    if not isinstance(request, Mapping):
        raise Smoke18QImageCompositorError("D9.10 request must be a mapping")
    expected = EXPECTED_ROWS.get(scenario_id)
    if expected is None:
        raise Smoke18QImageCompositorError(f"scenario is outside Smoke18 Loop/Drill scope: {scenario_id}")
    if request.get("schema") != OUTPUT_SCHEMA or request.get("status") != OUTPUT_STATUS:
        raise Smoke18QImageCompositorError("D9.10 request schema/status mismatch")
    digestable = {k: v for k, v in request.items() if k != "request_sha256"}
    actual_hash = sha256_json(digestable)
    if request.get("request_sha256") != actual_hash or actual_hash != expected["request_sha256"]:
        raise Smoke18QImageCompositorError("D9.10 request self-hash differs from exact Output Contract V2 row pin")
    identity = request.get("identity", {})
    if (identity.get("matrix_file_sha256") != MATRIX_FILE_SHA256
            or identity.get("matrix_internal_identity_sha256") != MATRIX_INTERNAL_SHA256
            or identity.get("scenario_id") != scenario_id
            or identity.get("row_identity_sha256") != expected["row_identity_sha256"]):
        raise Smoke18QImageCompositorError("Matrix V5 row identity mismatch")
    content_identity = request.get("content_identity", {})
    if content_identity.get("content_type") != expected["family"]:
        raise Smoke18QImageCompositorError("D9.10 content family does not match the pinned row")
    if content_identity.get("family_id") != expected.get("family_id"):
        raise Smoke18QImageCompositorError("D9.10 C11C family identity does not match the pinned Matrix V5 row")
    if expected["family"] == "visual_loops" and content_identity.get("subtype_id") != expected.get("selector"):
        raise Smoke18QImageCompositorError("D9.10 Loop selector does not match the pinned Matrix V5 row")
    if expected["family"] == "visual_drills":
        if content_identity.get("variant_id") != expected.get("selector") or content_identity.get("difficulty_tier") != int(expected["selector"].split("-")[-1]):
            raise Smoke18QImageCompositorError("D9.10 Drill tier does not match the pinned Matrix V5 row")
    timebase = request.get("timebase", {})
    if timebase.get("fps") != expected["fps"] or timebase.get("total_frames") != expected["frame_count"]:
        raise Smoke18QImageCompositorError("D9.10 timebase/frame count differs from Output Contract V2")
    if timebase.get("interval_convention") != "ZERO_BASED_HALF_OPEN":
        raise Smoke18QImageCompositorError("D9.10 frame-window convention must remain zero-based half-open")
    provenance = request.get("editorial", {}).get("canonical_provenance", {})
    visible = request.get("editorial", {}).get("visible_elements", [])
    if not isinstance(visible, list):
        raise Smoke18QImageCompositorError("D9.10 visible_elements must be a list")
    indexed: dict[str, Mapping[str, Any]] = {}
    for item in visible:
        if not isinstance(item, Mapping):
            raise Smoke18QImageCompositorError("malformed D9.10 visible element")
        field = item.get("field_id")
        if field not in ("title", "subtitle", "call_to_action") or field in indexed:
            raise Smoke18QImageCompositorError("duplicate or unknown editorial field")
        text_value = item.get("text_value")
        if not isinstance(text_value, str) or not text_value.strip() or text_value.strip().casefold() == "unknown":
            raise Smoke18QImageCompositorError("suppressed/empty editorial field was placed in visible_elements")
        if item.get("text_sha256") != sha256_json(text_value):
            raise Smoke18QImageCompositorError(f"canonical editorial hash mismatch: {field}")
        if provenance.get(field, {}).get("value") != text_value or provenance.get(field, {}).get("sha256_utf8") != item.get("text_sha256"):
            raise Smoke18QImageCompositorError(f"canonical provenance changed: {field}")
        if item.get("truncation") is not False or item.get("ellipsis") is not False:
            raise Smoke18QImageCompositorError(f"truncation/ellipsis is not permitted: {field}")
        indexed[str(field)] = item
    required_visible = {"title", "subtitle", "call_to_action"}
    if set(indexed) != required_visible:
        raise Smoke18QImageCompositorError("Smoke18 family row requires title, subtitle and CTA values")
    if request.get("editorial", {}).get("language", {}).get("visibility") != "METADATA_ONLY":
        raise Smoke18QImageCompositorError("language must remain metadata-only")
    music = request.get("music_identity_metadata", {})
    if music.get("processing_in_this_call") is not False:
        raise Smoke18QImageCompositorError("existing family music must remain untouched by the visual compositor")
    execution = request.get("execution_boundary", {})
    for key in ("renderer_input_emitted", "renderer_dispatch_invoked", "renderer_activation", "qimage_invoked", "pixel_read_or_draw", "godot_invoked", "ffmpeg_invoked", "ffprobe_invoked", "audio_decode_or_generation", "mux_invoked", "dispatch_invoked", "media_output_created", "c11c_source_mutation"):
        if execution.get(key) is not False:
            raise Smoke18QImageCompositorError(f"semantic request must retain its no-execution boundary: {key}")
    if execution.get("g4") != "BLOCKED" or execution.get("g5") != "NOT_AUTHORIZED" or execution.get("release_authority") != "NONE":
        raise Smoke18QImageCompositorError("semantic request execution authority boundary was weakened")
    source = request.get("source_binding", {})
    if expected["family"] == "visual_loops":
        if source.get("branch") != "LSEQ_DIRECT_CAPTURE" or source.get("canonical_D_input") != "source_frames":
            raise Smoke18QImageCompositorError("Loop must use LSEQ source_frames exclusively")
        if source.get("manifest_sha256") != expected["source_manifest_sha256"]:
            raise Smoke18QImageCompositorError("Loop source manifest hash pin mismatch")
        if source.get("frame_count") != expected["frame_count"]:
            raise Smoke18QImageCompositorError("Loop source frame count mismatch")
    else:
        if source.get("source_sha256") != expected["native_mp4_sha256"] or source.get("source_path_relative") != expected["native_mp4_path"] or source.get("source_bytes") != expected["native_mp4_bytes"]:
            raise Smoke18QImageCompositorError("Drill native MP4 path/bytes/SHA pin mismatch")
        if source.get("source_receipt_sha256") != expected["e4c_receipt_sha256"]:
            raise Smoke18QImageCompositorError("Drill E4C source receipt SHA pin mismatch")
        if source.get("matrix_v5_crosswalk_identity") != expected["row_identity_sha256"]:
            raise Smoke18QImageCompositorError("Drill Matrix V5 crosswalk identity mismatch")
        if source.get("source_kind") != "EXISTING_NATIVE_GAMEPLAY_MP4_REFERENCE":
            raise Smoke18QImageCompositorError("Drill must consume the established native gameplay MP4 identity")
        if source.get("source_receipt_sha256") is None:
            raise Smoke18QImageCompositorError("Drill E4C source receipt SHA is missing")
        phases = timebase.get("phase_frames", {})
        if phases != expected["phase_frames"]:
            raise Smoke18QImageCompositorError("Drill PRE_ROLL/GAME/END_CTA phase counts mismatch")
    return {"scenario_id": scenario_id, "request_sha256": actual_hash, "row_identity_sha256": expected["row_identity_sha256"], "visible_fields": sorted(indexed), "frame_count": expected["frame_count"], "fps": expected["fps"], "family": expected["family"]}



def require_g4_one_shot_authorization(authorization: Mapping[str, Any] | None, scenario_id: str) -> dict[str, Any]:
    """Require a separate exact-manifest one-shot G4 authorization before any Qt/pixel operation."""
    if not isinstance(authorization, Mapping):
        raise Smoke18QImageCompositorError("G4_ONE_SHOT_AUTHORIZATION_REQUIRED_BEFORE_QIMAGE")
    expected = EXPECTED_ROWS.get(scenario_id)
    if expected is None:
        raise Smoke18QImageCompositorError("G4 authorization scenario is outside Smoke18")
    required = {
        "schema": "C11E-SMOKE18-G4-ONE-SHOT-AUTHORIZATION-V1",
        "status": "APPROVED_ONE_SHOT_BY_OPERATOR",
        "scope": "SMOKE18_G4_VISUAL_ONLY",
        "matrix_file_sha256": MATRIX_FILE_SHA256,
        "matrix_internal_identity_sha256": MATRIX_INTERNAL_SHA256,
        "policy_v6_sha256": POLICY_V6_SHA256,
        "output_contract_v2_sha256": OUTPUT_CONTRACT_SHA256,
        "one_shot": True,
        "stop_first_failure": True,
        "automatic_retries": False,
    }
    for key, value in required.items():
        if authorization.get(key) != value:
            raise Smoke18QImageCompositorError(f"G4 authorization binding mismatch: {key}")
    manifest_sha = authorization.get("g4_manifest_sha256")
    approval_id = authorization.get("operator_approval_id")
    run_id = authorization.get("run_id")
    authorized_rows = authorization.get("authorized_scenarios")
    if not isinstance(manifest_sha, str) or len(manifest_sha) != 64 or any(c not in "0123456789abcdef" for c in manifest_sha):
        raise Smoke18QImageCompositorError("G4 authorization lacks an exact 64-character manifest SHA-256")
    if not isinstance(approval_id, str) or not approval_id.strip() or not isinstance(run_id, str) or not run_id.strip():
        raise Smoke18QImageCompositorError("G4 authorization operator approval/run ID is missing")
    if not isinstance(authorized_rows, list) or set(authorized_rows) != set(EXPECTED_ROWS):
        raise Smoke18QImageCompositorError("G4 authorization must bind the exact 18 Smoke18 scenarios")
    # The authorization is supplied by the approved one-shot manifest/approval handoff;
    # it is never inferred from the user's broad preparation approval.
    return {"g4_manifest_sha256": manifest_sha, "operator_approval_id": approval_id, "run_id": run_id}

def phase_for_drill_frame(scenario_id: str, global_frame_index: int) -> dict[str, Any]:
    """Pure half-open Matrix V5 phase mapper; no image or media work."""
    expected = EXPECTED_ROWS.get(scenario_id)
    if expected is None or expected.get("family") != "visual_drills":
        raise Smoke18QImageCompositorError("phase mapper only accepts a pinned Drill row")
    if isinstance(global_frame_index, bool) or not isinstance(global_frame_index, int):
        raise Smoke18QImageCompositorError("global_frame_index must be an integer")
    if global_frame_index < 0 or global_frame_index >= expected["frame_count"]:
        raise Smoke18QImageCompositorError("Drill global frame index is out of range")
    phases = expected["phase_frames"]
    pre = phases["PRE_ROLL"]
    game = phases["GAME"]
    if global_frame_index < pre:
        return {"phase": "PRE_ROLL", "phase_frame_index": global_frame_index, "global_frame_index": global_frame_index}
    if global_frame_index < pre + game:
        return {"phase": "GAME", "phase_frame_index": global_frame_index - pre, "global_frame_index": global_frame_index}
    return {"phase": "END_CTA", "phase_frame_index": global_frame_index - pre - game, "global_frame_index": global_frame_index}


def _require_qt_and_e4c(project_root: Path):
    """Lazy-load pinned Qt/E4C helpers only inside an explicitly invoked compose call."""
    e4c_path = project_root / E4C_REL
    if _sha_file(e4c_path) != E4C_SOURCE_SHA256:
        raise Smoke18QImageCompositorError("pinned E4C helper source drifted")
    tools_dir = str(project_root / "tools" / "c11d" / "d9")
    if tools_dir not in sys.path:
        sys.path.insert(0, tools_dir)
    try:
        e4c = importlib.import_module("c11e_e4c_drill_visual_composition_consumer")
        from PySide6.QtCore import QPointF, QRect, QSize, Qt
        from PySide6.QtGui import QColor, QFontMetricsF, QImage, QPainter, QPainterPath, QPen
    except Exception as exc:
        raise Smoke18QImageCompositorError(f"target PySide6/E4C helpers are unavailable: {exc}") from exc
    e4c._ensure_qt_app()
    return e4c, QPointF, QRect, QSize, Qt, QColor, QFontMetricsF, QImage, QPainter, QPainterPath, QPen


def _qimage_rgb_bytes(image: Any, QImage: Any) -> bytes:
    normalized = image.convertToFormat(QImage.Format.Format_RGB888)
    if normalized.isNull() or normalized.width() != 720 or normalized.height() != 1280:
        raise Smoke18QImageCompositorError("source frame must normalize to 720x1280 RGB888")
    stride = int(normalized.bytesPerLine())
    row_bytes = 720 * 3
    ptr = normalized.constBits()
    ptr.setsize(int(normalized.sizeInBytes()))
    raw = bytes(ptr)
    return b"".join(raw[y * stride:y * stride + row_bytes] for y in range(1280))


def _qimage_rgba_bytes(image: Any, QImage: Any) -> bytes:
    normalized = image.convertToFormat(QImage.Format.Format_RGBA8888)
    if normalized.isNull() or normalized.width() != 720 or normalized.height() != 1280:
        raise Smoke18QImageCompositorError("output frame must be 720x1280 RGBA8888")
    stride = int(normalized.bytesPerLine())
    row_bytes = 720 * 4
    ptr = normalized.constBits()
    ptr.setsize(int(normalized.sizeInBytes()))
    raw = bytes(ptr)
    return b"".join(raw[y * stride:y * stride + row_bytes] for y in range(1280))


def _alpha_is_opaque(image: Any, QImage: Any) -> bool:
    rgba = image.convertToFormat(QImage.Format.Format_RGBA8888)
    stride = int(rgba.bytesPerLine())
    ptr = rgba.constBits()
    ptr.setsize(int(rgba.sizeInBytes()))
    raw = memoryview(ptr)
    for y in range(1280):
        row = raw[y * stride:y * stride + 720 * 4]
        if any(row[x] != 255 for x in range(3, len(row), 4)):
            return False
    return True


def _draw_text_in_slot(painter: Any, root: Path, text_value: str, slot: Mapping[str, Any], color_hex: str,
                       font_relative: str, font_size: int, line_height: int, max_lines: int,
                       outline_alpha: float, field: str, e4c: Any, QPointF: Any, QColor: Any,
                       QFontMetricsF: Any, QPainterPath: Any, QPen: Any) -> dict[str, Any]:
    font = e4c._font(root, font_relative, font_size)
    supported = e4c._font_codepoints(root / font_relative)
    missing = sorted({ord(ch) for ch in text_value if not ch.isspace()} - supported)
    if missing:
        raise Smoke18QImageCompositorError(f"pinned font has missing glyphs for {field}: {missing[:8]}")
    x, y, width, height = (int(slot[k]) for k in ("x", "y", "width", "height"))
    lines = e4c._wrap_text(text_value, font, width, max_lines, field)
    metrics = QFontMetricsF(font)
    total_height = len(lines) * line_height
    if total_height > height:
        raise Smoke18QImageCompositorError(f"{field} lines exceed approved slot height")
    align = str(slot.get("vertical_alignment", "CENTER"))
    if align == "TOP":
        top = float(y)
    elif align == "BOTTOM":
        top = float(y + height - total_height)
    elif align == "CENTER":
        top = float(y) + (float(height) - float(total_height)) / 2.0
    else:
        raise Smoke18QImageCompositorError(f"unsupported vertical alignment for {field}: {align}")
    painter.setFont(font)
    color = QColor(color_hex)
    line_records = []
    for line_index, line in enumerate(lines):
        advance = float(metrics.horizontalAdvance(line))
        text_x = float(x) + (float(width) - advance) / 2.0
        baseline = top + line_index * line_height + float(metrics.ascent())
        bounds = metrics.tightBoundingRect(line)
        left = text_x + float(bounds.left())
        glyph_top = baseline + float(bounds.top())
        right = left + float(bounds.width())
        glyph_bottom = glyph_top + float(bounds.height())
        if left < x or right > x + width or glyph_top < y or glyph_bottom > y + height:
            raise Smoke18QImageCompositorError(f"{field} glyph bounds exceed approved text slot")
        path = QPainterPath()
        path.addText(QPointF(text_x, baseline), font, line)
        if outline_alpha > 0:
            outline = QColor(0, 0, 0, int(round(outline_alpha * 255.0)))
            painter.strokePath(path, QPen(outline, 1.0))
        painter.fillPath(path, color)
        line_records.append({"text": line, "glyph_bounds": [round(left, 3), round(glyph_top, 3), round(right, 3), round(glyph_bottom, 3)], "baseline": round(baseline, 3)})
    return {"field": field, "font_path": font_relative, "font_size_px": font_size, "line_height_px": line_height,
            "color_hex": color_hex, "outline_alpha": outline_alpha, "line_count": len(lines), "lines": line_records}


def _assert_unchanged_outside_rectangles(source: Any, output: Any, rectangles: list[Mapping[str, int]], QImage: Any) -> bool:
    """Exact RGB identity outside the union of approved D-owned rectangles."""
    src = source.convertToFormat(QImage.Format.Format_RGB888)
    dst = output.convertToFormat(QImage.Format.Format_RGB888)
    if src.isNull() or dst.isNull() or src.size() != dst.size():
        return False
    src_stride, dst_stride = int(src.bytesPerLine()), int(dst.bytesPerLine())
    src_ptr, dst_ptr = src.constBits(), dst.constBits()
    src_ptr.setsize(int(src.sizeInBytes())); dst_ptr.setsize(int(dst.sizeInBytes()))
    src_raw, dst_raw = bytes(src_ptr), bytes(dst_ptr)
    for y in range(1280):
        excluded = sorted((int(r["x"]), int(r["x"]) + int(r["width"])) for r in rectangles if int(r["y"]) <= y < int(r["y"]) + int(r["height"]))
        cursor = 0
        for x0, x1 in excluded:
            if x0 > cursor:
                a = y * src_stride + cursor * 3; b = y * dst_stride + cursor * 3
                if src_raw[a:a + (x0 - cursor) * 3] != dst_raw[b:b + (x0 - cursor) * 3]:
                    return False
            cursor = max(cursor, x1)
        if cursor < 720:
            a = y * src_stride + cursor * 3; b = y * dst_stride + cursor * 3
            if src_raw[a:a + (720 - cursor) * 3] != dst_raw[b:b + (720 - cursor) * 3]:
                return False
    return True


def compose_loop_frame(source_frame: Any, request: Mapping[str, Any], scenario_id: str,
                       project_root: Path | str, g4_authorization: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Compose one LSEQ source_frames PNG into an in-memory RGBA8888 Loop frame.

    This is not a CLI or a media writer. The caller must be the exact separately
    authorized G4 runner. No file is written by this function.
    """
    require_g4_one_shot_authorization(g4_authorization, scenario_id)
    from_root = Path(project_root).resolve()
    validate_binding_request(request, scenario_id)
    verify_baseline_sources(from_root)
    e4c, QPointF, QRect, QSize, Qt, QColor, QFontMetricsF, QImage, QPainter, QPainterPath, QPen = _require_qt_and_e4c(from_root)
    if EXPECTED_ROWS[scenario_id]["family"] != "visual_loops":
        raise Smoke18QImageCompositorError("Loop compositor received a non-Loop request")
    if not isinstance(source_frame, QImage) or source_frame.isNull() or (source_frame.width(), source_frame.height()) != (720, 1280):
        raise Smoke18QImageCompositorError("Loop source frame must be a non-null 720x1280 QImage")
    if not _alpha_is_opaque(source_frame, QImage):
        raise Smoke18QImageCompositorError("LSEQ source frame must remain fully opaque RGBA8")
    source_before = _qimage_rgb_bytes(source_frame, QImage)
    source_sha = sha256_bytes(source_before)
    p08 = _read_json(from_root / P08_REL)
    style_row = next((r for r in p08.get("rows", []) if r.get("scenario_id") == scenario_id), None)
    if not isinstance(style_row, Mapping):
        raise Smoke18QImageCompositorError("P08 does not contain this Loop row")
    visible = {item["field_id"]: item["text_value"] for item in request["editorial"]["visible_elements"]}
    if set(visible) != {"title", "subtitle", "call_to_action"}:
        raise Smoke18QImageCompositorError("Loop D-only request must supply exactly title/subtitle/CTA")
    layout = request.get("family_layout", {})
    if layout.get("canvas") != {"x": 0, "y": 0, "width": 720, "height": 1280, "aspect_ratio": "9:16"}:
        raise Smoke18QImageCompositorError("Loop canvas contract mismatch")
    if layout.get("source_viewport") != {"x": 108, "y": 192, "width": 504, "height": 896}:
        raise Smoke18QImageCompositorError("Loop source viewport contract mismatch")
    if layout.get("source_transform") != "UNIFORM_CONTAIN_QIMAGE_SMOOTH_TRANSFORMATION" or layout.get("crop") is not False or layout.get("stretch") is not False:
        raise Smoke18QImageCompositorError("Loop source transform contract mismatch")
    slots = layout.get("text_slots", {})
    p08_slots = p08["layout_authority"]["text_slots"]
    if slots != p08_slots:
        raise Smoke18QImageCompositorError("Loop text slots differ from approved D9.10/P08 geometry")
    canvas = QImage(720, 1280, QImage.Format.Format_RGBA8888)
    if canvas.isNull():
        raise Smoke18QImageCompositorError("Qt could not allocate RGBA8888 Loop canvas")
    canvas.fill(QColor(0, 0, 0, 255))
    source_rgb = source_frame.convertToFormat(QImage.Format.Format_RGB888)
    scaled = source_rgb.scaled(QSize(504, 896), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
    if scaled.isNull() or (scaled.width(), scaled.height()) != (504, 896):
        raise Smoke18QImageCompositorError("QImage SmoothTransformation did not produce exact 504x896 contain viewport")
    painter = QPainter(canvas)
    if not painter.isActive():
        raise Smoke18QImageCompositorError("Qt could not activate the Loop QPainter")
    try:
        painter.drawImage(108, 192, scaled)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
        font_map = {
            "title": ("assets/fonts/Inter-Bold.otf", 15, 19, 4, 0.72),
            "subtitle": ("assets/fonts/Inter-Bold.otf", 15, 19, 4, 0.72),
            "call_to_action": ("assets/fonts/NotoSansMono-Regular.ttf", 15, 22, 3, 0.78),
        }
        rendered = {}
        for field in ("title", "subtitle", "call_to_action"):
            relative, size, line_height, max_lines, outline = font_map[field]
            color_key = "call_to_action_hex" if field == "call_to_action" else "title_hex"
            slot = dict(slots[field])
            slot["vertical_alignment"] = "TOP" if field == "call_to_action" else "CENTER"
            rendered[field] = _draw_text_in_slot(
                painter, from_root, visible[field], slot, style_row["roles"][color_key],
                relative, size, line_height, max_lines, outline, field, e4c,
                QPointF, QColor, QFontMetricsF, QPainterPath, QPen,
            )
    finally:
        painter.end()
    if _qimage_rgb_bytes(source_frame, QImage) != source_before:
        raise Smoke18QImageCompositorError("Loop compositor mutated the LSEQ source QImage")
    output_rgba = canvas.convertToFormat(QImage.Format.Format_RGBA8888)
    rgba_bytes = _qimage_rgba_bytes(output_rgba, QImage)
    if len(rgba_bytes) != 720 * 1280 * 4:
        raise Smoke18QImageCompositorError("Loop normalized RGBA8888 output byte cardinality mismatch")
    return {
        "image": output_rgba,
        "scenario_id": scenario_id,
        "frame_format": RGBA8888,
        "source_rgb24_sha256": source_sha,
        "composed_rgba8888_sha256": sha256_bytes(rgba_bytes),
        "source_unchanged": True,
        "source_branch": "LSEQ_DIRECT_CAPTURE/source_frames",
        "resampler": "QImage_SmoothTransformation",
        "geometry": {"canvas": [720, 1280], "viewport": {"x": 108, "y": 192, "width": 504, "height": 896}, "crop": False, "stretch": False},
        "editorial_render": rendered,
        "colorimetry": "UNDECLARED_NO_TRANSFORM",
        "review_clearance": "PENDING_AUTHORIZED_G4_HUMAN_REVIEW",
    }


def _draw_drill_title_in_rect(source_text: str, rect: Mapping[str, int], painter: Any,
                              root: Path, e4c: Any, QPointF: Any, QFontMetricsF: Any) -> dict[str, Any]:
    font = e4c._font(root, e4c.INTER_FONT_REL, 22)
    supported = e4c._font_codepoints(root / e4c.INTER_FONT_REL)
    missing = sorted({ord(ch) for ch in source_text if not ch.isspace()} - supported)
    if missing:
        raise Smoke18QImageCompositorError(f"Drill family-title font lacks glyphs: {missing[:8]}")
    x, y, width, height = (int(rect[k]) for k in ("x", "y", "width", "height"))
    lines = e4c._wrap_text(source_text, font, width, 3, "family_title")
    metrics = QFontMetricsF(font)
    line_height = 29
    total_height = len(lines) * line_height
    if total_height > height:
        raise Smoke18QImageCompositorError("Drill title exceeds the R6 reserved native title mask")
    top = float(y) + (float(height) - float(total_height)) / 2.0
    painter.setFont(font)
    rendered = []
    for index, line in enumerate(lines):
        advance = float(metrics.horizontalAdvance(line))
        left = float(x) + (float(width) - advance) / 2.0
        baseline = top + index * line_height + float(metrics.ascent())
        bounds = metrics.tightBoundingRect(line)
        glyph_left = left + float(bounds.left())
        glyph_top = baseline + float(bounds.top())
        if glyph_left < x or glyph_left + float(bounds.width()) > x + width or glyph_top < y or glyph_top + float(bounds.height()) > y + height:
            raise Smoke18QImageCompositorError("Drill title glyph bounds exceed reserved mask")
        painter.setPen(e4c.QColor(*[235, 215, 161]))
        painter.drawText(QPointF(left, baseline), line)
        rendered.append({"text": line, "baseline": round(baseline, 3)})
    return {"font": "Inter-Bold", "font_size_px": 22, "line_height_px": line_height, "color_rgb": [235, 215, 161], "line_rows": rendered}


def compose_drill_frame(source_frame: Any, request: Mapping[str, Any], scenario_id: str,
                        global_frame_index: int, project_root: Path | str,
                        g4_authorization: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Compose one decoded native Drill frame; source acquisition is the G4 runner's job.

    The native GAME frame remains the base QImage. Only D text rectangles are
    changed. PRE_ROLL may replace only the 352x102 R6 title mask. END_CTA is
    exact full-frame passthrough. No audio or media operation occurs here.
    """
    require_g4_one_shot_authorization(g4_authorization, scenario_id)
    root = Path(project_root).resolve()
    validate_binding_request(request, scenario_id)
    verify_baseline_sources(root)
    if EXPECTED_ROWS[scenario_id]["family"] != "visual_drills":
        raise Smoke18QImageCompositorError("Drill compositor received a non-Drill request")
    phase = phase_for_drill_frame(scenario_id, global_frame_index)
    e4c, QPointF, QRect, QSize, Qt, QColor, QFontMetricsF, QImage, QPainter, QPainterPath, QPen = _require_qt_and_e4c(root)
    if not isinstance(source_frame, QImage) or source_frame.isNull() or (source_frame.width(), source_frame.height()) != (720, 1280):
        raise Smoke18QImageCompositorError("Drill decoded source frame must be a non-null 720x1280 QImage")
    source_rgb = source_frame.convertToFormat(QImage.Format.Format_RGB888)
    source_before = _qimage_rgb_bytes(source_rgb, QImage)
    source_sha = sha256_bytes(source_before)
    text_by_field = {item["field_id"]: item["text_value"] for item in request["editorial"]["visible_elements"]}
    layout = request.get("family_layout", {})
    if layout.get("source_frame_policy") != "FULL_NATIVE_FRAME_PRESERVED; D_OVERLAY_ADDITIVE_ONLY_EXCEPT_RESERVED_PRE_ROLL_TITLE_SLOT":
        raise Smoke18QImageCompositorError("Drill full-native-frame policy mismatch")
    output = source_rgb.copy()
    phase_name = phase["phase"]
    rendered: dict[str, Any] = {}
    changed_rectangles: list[dict[str, int]] = []
    if phase_name == "END_CTA":
        out = output.convertToFormat(QImage.Format.Format_RGBA8888)
        if _qimage_rgb_bytes(out, QImage) != source_before:
            raise Smoke18QImageCompositorError("Drill END_CTA must be exact native full-frame passthrough")
        result_bytes = _qimage_rgba_bytes(out, QImage)
        return {"image": out, "scenario_id": scenario_id, "frame_index": global_frame_index, **phase,
                "frame_format": RGBA8888, "source_rgb24_sha256": source_sha,
                "composed_rgba8888_sha256": sha256_bytes(result_bytes),
                "native_full_frame_identity": True, "d_editorial_visible": False,
                "review_clearance": "NATIVE_END_CTA_PASSTHROUGH"}
    painter = QPainter(output)
    if not painter.isActive():
        raise Smoke18QImageCompositorError("Qt could not activate the Drill QPainter")
    try:
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing, True)
        if phase_name == "PRE_ROLL":
            if "title" not in text_by_field:
                raise Smoke18QImageCompositorError("Drill PRE_ROLL requires the pinned D family title")
            mask = layout.get("pre_roll_title_reserved_mask", {})
            if mask != {"x": 184, "y": 64, "width": 352, "height": 102}:
                raise Smoke18QImageCompositorError("Drill PRE_ROLL reserved title mask differs from Output Contract V2")
            painter.end()
            output = e4c._clear_native_title(source_rgb, e4c.FAMILY_TITLE_STYLE)
            painter = QPainter(output)
            if not painter.isActive():
                raise Smoke18QImageCompositorError("Qt could not activate on the Drill PRE_ROLL title replacement image")
            rendered["title"] = _draw_drill_title_in_rect(text_by_field["title"], mask, painter, root, e4c, QPointF, QFontMetricsF)
            changed_rectangles.append(dict(mask))
        elif phase_name == "GAME":
            # Native source is retained in-place; the three D fields are strictly additive.
            title_slot = layout.get("game_title", {})
            if (title_slot.get("x"), title_slot.get("y"), title_slot.get("width"), title_slot.get("height")) != (36, 63, 648, 104):
                raise Smoke18QImageCompositorError("Drill GAME title slot differs from R6/Output Contract V2")
            rendered["title"] = e4c._draw_family_title(painter, root, text_by_field["title"], e4c.FAMILY_TITLE_STYLE)
            changed_rectangles.append({k: int(title_slot[k]) for k in ("x", "y", "width", "height")})
            family_id = str(request.get("source_binding", {}).get("family_id") or request.get("content_identity", {}).get("family_id") or "")
            if not family_id:
                family_id = str(request.get("content_identity", {}).get("family_selector", "")).split("/", 1)[0]
            if not family_id:
                raise Smoke18QImageCompositorError("Drill family identifier is missing for native palette resolution")
            palette = e4c._resolve_native_palette_style(source_rgb, root, family_id)
            subtitle_slot = dict(layout.get("game_subtitle", {})); subtitle_slot["max_lines"] = 1; subtitle_slot["alignment"] = "CENTER"; subtitle_slot["vertical_alignment"] = "BOTTOM"
            subtitle_style = dict(e4c.EDITORIAL_ROLE_STYLE_CONTRACT["roles"]["subtitle"])
            rendered["subtitle"] = e4c._draw_editorial_role_text(painter, root, text_by_field["subtitle"], subtitle_slot, subtitle_style, palette["header_secondary_rgb"], "subtitle")
            changed_rectangles.append({k: int(subtitle_slot[k]) for k in ("x", "y", "width", "height")})
            cta_slot = dict(layout.get("game_call_to_action", {})); cta_slot["max_lines"] = 3; cta_slot["alignment"] = "CENTER"; cta_slot["vertical_alignment"] = "TOP"
            cta_style = {**e4c.GAME_CTA_STYLE, "source_role": "C11C_FOOTER", "vertical_alignment": "TOP"}
            rendered["call_to_action"] = e4c._draw_editorial_role_text(painter, root, text_by_field["call_to_action"], cta_slot, cta_style, palette["footer_data_rgb"], "call_to_action")
            changed_rectangles.append({k: int(cta_slot[k]) for k in ("x", "y", "width", "height")})
        else:
            raise Smoke18QImageCompositorError(f"unsupported Drill phase: {phase_name}")
    finally:
        if painter.isActive():
            painter.end()
    if _qimage_rgb_bytes(source_frame, QImage) != source_before:
        raise Smoke18QImageCompositorError("Drill compositor mutated the native source QImage")
    if not _assert_unchanged_outside_rectangles(source_rgb, output, changed_rectangles, QImage):
        raise Smoke18QImageCompositorError("Drill compositor changed native pixels outside the approved D-owned rectangles")
    if phase_name == "PRE_ROLL":
        body_before = source_rgb.copy(0, 192, 720, 896)
        body_after = output.copy(0, 192, 720, 896)
        footer_before = source_rgb.copy(0, 1088, 720, 192)
        footer_after = output.copy(0, 1088, 720, 192)
        if _qimage_rgb_bytes(body_before, QImage) != _qimage_rgb_bytes(body_after, QImage) or _qimage_rgb_bytes(footer_before, QImage) != _qimage_rgb_bytes(footer_after, QImage):
            raise Smoke18QImageCompositorError("Drill PRE_ROLL changed native body or footer outside reserved title area")
    elif phase_name == "GAME":
        body_before = source_rgb.copy(0, 192, 720, 896)
        body_after = output.copy(0, 192, 720, 896)
        if _qimage_rgb_bytes(body_before, QImage) != _qimage_rgb_bytes(body_after, QImage):
            raise Smoke18QImageCompositorError("Drill GAME changed the native 720x896 body")
    out = output.convertToFormat(QImage.Format.Format_RGBA8888)
    rgba_bytes = _qimage_rgba_bytes(out, QImage)
    return {
        "image": out,
        "scenario_id": scenario_id,
        "frame_index": global_frame_index,
        **phase,
        "frame_format": RGBA8888,
        "source_rgb24_sha256": source_sha,
        "composed_rgba8888_sha256": sha256_bytes(rgba_bytes),
        "source_unchanged": True,
        "native_full_frame_retained": True,
        "native_body_pixel_identity": True,
        "native_pixels_unchanged_outside_D_rectangles": True,
        "d_editorial_render": rendered,
        "d_overlay_rectangles": changed_rectangles,
        "review_clearance": "PENDING_AUTHORIZED_G4_HUMAN_REVIEW; NOT_AN_AUTO_ACCEPTANCE",
    }


__all__ = [
    "EXPECTED_ROWS", "Smoke18QImageCompositorError", "canonical_json", "sha256_json",
    "verify_baseline_sources", "validate_binding_request", "require_g4_one_shot_authorization", "phase_for_drill_frame",
    "compose_loop_frame", "compose_drill_frame",
]
