#!/usr/bin/env python3
"""Build a static Challenge six-selector visual/layout/editorial readback plan.

This helper performs no Godot, renderer, viewport capture, QImage, audio, D3,
FFmpeg/FFprobe, mux, encode, media, dispatch, or release operation. It reads
already accepted source contracts and produces JSON plan/report/receipt only.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, stat, uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Mapping, Sequence

ACTIVE_ROOT = r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS"
CONTRACT_ROOT = Path("artifacts/tests/c11e/e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2/CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A")
CONTRACT_NAME = "CHALLENGE_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_V1.json"
CONTRACT_SHA = "f228aa7d9f484a594143f10c625699d58c1d1cc07eef6ed64a1712edc41e49ff"
CONTRACT_REPORT_SHA = "002f67a2b442be7501b27fb2f3aa263d0505b33ae3b042ac78890952ef3fea1d"
CONTRACT_RECEIPT_SHA = "498cb4bfcaef05afd01e87a65244ebef8c2a547d23490cef436f23e41bb09419"
V174_ROOT = Path("artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2")
V174_MARKER = "PREPARE_ONLY_CONSUMPTION_MARKER_V2.json"
V174_RUN_PREFIX = "CHVISROUTEPREP3_"
OUTPUT_REL = Path("artifacts/tests/c11e/e6_challenge_visual_editorial_pixel_seam_prepare_only_v1")
RUN_PREFIX = "CHVIS180PREP_"
MARKER_NAME = "PREPARE_ONLY_CONSUMPTION_MARKER_V1.json"
POLICY_REL = "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_VISUAL_EDITORIAL_PIXEL_SEAM_POLICY_PROPOSAL_V1.json"
MUSIC_REL = "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_MUSIC_PARAMETER_DECISION_REGISTER_V1.json"
LAYOUT_REL = "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_LAYOUT_MEASUREMENT_REGISTER_V1.json"
EDITORIAL_REL = "definitions/c11e/test_only/c11e_visual_editorial_pixel_seam_v1_8_0/C11E_E6_CHALLENGE_EDITORIAL_PIXEL_ASSERTION_MATRIX_V1.json"
SELECTORS = ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007")
VARIANTS = ("A", "B_REPEAT", "C_CHANGED_MUSIC_SEED")
MUSIC_SEEDS = {"A": 840001, "B_REPEAT": 840001, "C_CHANGED_MUSIC_SEED": 840002}
ROW_REUSE = {
    "CHALLENGE_001": "FRESH_REQUIRED", "CHALLENGE_002": "FRESH_REQUIRED",
    "CHALLENGE_004": "REUSE_CONDITIONAL_ANCHOR_ONLY", "CHALLENGE_005": "FRESH_REQUIRED",
    "CHALLENGE_006": "FRESH_REQUIRED", "CHALLENGE_007": "FRESH_REQUIRED",
}
SOURCE_DURATIONS = {"CHALLENGE_001": 9.0, "CHALLENGE_002": 10.0, "CHALLENGE_004": 15.0,
                    "CHALLENGE_005": 7.0, "CHALLENGE_006": 9.0, "CHALLENGE_007": 10.0}
SHA_RE = re.compile(r"^[0-9a-f]{64}$")

# 24 protected source pins inherited from the accepted six-selector source contract.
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

# 16 route sources already rechecked by the successful CHVIS174 helper.
ROUTE_PINS = (
    ("docs/current/d/D1.1_CHALLENGE_VISUAL_EDITORIAL_MAPPING_V1.0.md", 2260, "7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84"),
    ("docs/current/d/D1.7_CHALLENGE_VISUAL_EDITORIAL_DECLARATIVE_MAPPING.md", 1797, "283a659af9c9d8c482355ef77fedd0ccc7bfc7461b60b867ecc1a9ac3a60950a"),
    ("artifacts/tests/c11d_d1/d1_1_visual_editorial_mapping.json", 44857, "667ea84a5e26dd2d218ec18c75d217e3dedaac0370ea47120673c494d81723c6"),
    ("artifacts/tests/c11d_d1/d1_7_challenge_mapping/d1_7_challenge_visual_editorial_mapping.json", 48247, "c78fe0d5f06387a6297a1dc8cf6f464b0df945968e2c81b328701f4e9a0e0b66"),
    ("artifacts/tests/c11d_d1/d1_5_layout_profile_instagram_reels_v1.json", 2193, "8d63102432cdac3c85ef2f04c4e3b87fae7c185a92434b329a996b5d748ab7fa"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_CONSUMPTION_AUDIT_CHECKPOINT_V1.md", 5560, "a4b540dce0797cf47bb3b6bc9405a9aedf792bfbb60ea8149322eecaac60a489"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_ROUTING_VISIBILITY_RECONCILIATION_CHECKPOINT_V1.md", 4606, "db2ed4a6565315e1446bec153b34bbe2fc6fc28e8083ecbee22e0dc5856312c3"),
    ("docs/current/d/D_RENDERER_EDITORIAL_FIELD_WINDOW_PROPOSAL_CHECKPOINT_V1.md", 3766, "0eff10de60f321dfb4d831da660016c457261379db1f52b7da3fc0df909260fd"),
    ("GeneradorMaestro.gd", 39767, "d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82"),
    ("Main.tscn", 1086, "5271714b9a5c31aeda1d7347347f1429ca37a48c081e59e6ec42383626731de7"),
    ("project.godot", 868, "d20b0f275c58a34881420705bb1990564d719427c550478c434345ced72805d3"),
    ("tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd", 26627, "c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc"),
    ("tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd", 14167, "d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846"),
    ("core/presentation/PresentationProfile.gd", 8837, "187b1cf8ab96b9031785a0f36b0054a60383c97cb3d81906c7d9bbcd373bef24"),
    ("core/presentation/C11CVisualEditorialLayer.gd", 19047, "f8f718c067a4d7a088cc16f244cc40209e7183bec93e44d8cb66eb6dd404cf7d"),
    ("tools/c11d/d9/c11e_e4a_challenge_pixel_review.py", 21702, "939a12f369df9eaa0dbaf5b06b0635a0d4dc906e14fd7d5bdf9c12b3ec2b97a0"),
)

class SeamError(RuntimeError):
    pass

def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def safe_relative(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise SeamError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    p = PurePosixPath(value)
    if p.is_absolute() or PureWindowsPath(value).is_absolute() or any(x in ("", ".", "..") for x in value.split("/")):
        raise SeamError(f"UNSAFE_RELATIVE_PATH:{value!r}")
    return p

def resolve_inside(root: Path, rel: str, must_exist: bool=True) -> Path:
    p = root.joinpath(*safe_relative(rel).parts)
    try: p.relative_to(root)
    except ValueError as exc: raise SeamError(f"PATH_ESCAPE:{rel}") from exc
    if must_exist and not p.is_file(): raise SeamError(f"SOURCE_FILE_MISSING:{rel}")
    cur = root
    for part in safe_relative(rel).parts:
        cur = cur / part
        if cur.exists() or cur.is_symlink():
            st = cur.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st, "st_file_attributes", 0) & 0x400):
                raise SeamError(f"REPARSE_OR_SYMLINK_FORBIDDEN:{rel}")
    return p

def verify_pin(root: Path, item: tuple[str,int,str]) -> dict[str,Any]:
    rel, size, digest = item
    p = resolve_inside(root, rel)
    actual_size = p.stat().st_size
    actual_sha = sha256_file(p)
    if actual_size != size or actual_sha != digest:
        raise SeamError(f"SOURCE_PIN_MISMATCH:{rel}:{actual_size}:{actual_sha}")
    return {"path": rel, "bytes": actual_size, "sha256": actual_sha, "status": "PASS"}

def read_json(path: Path) -> dict[str,Any]:
    try:
        obj = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SeamError(f"JSON_INVALID:{path.name}:{exc}") from exc
    if not isinstance(obj, dict): raise SeamError(f"JSON_ROOT_NOT_OBJECT:{path.name}")
    return obj

def verify_sidecar(path: Path, expected_sha: str) -> dict[str,str]:
    side = Path(str(path) + ".sha256")
    if not side.is_file(): raise SeamError(f"SIDECAR_MISSING:{path}")
    raw = side.read_bytes()
    line = raw.decode("ascii").strip()
    expected_line = f"{expected_sha}  {path.name}"
    if line != expected_line: raise SeamError(f"SIDECAR_CONTENT_MISMATCH:{path.name}")
    if sha256_file(path) != expected_sha: raise SeamError(f"FILE_SHA_MISMATCH:{path.name}")
    return {"content_sha256": expected_sha, "sidecar_sha256": sha256_bytes(raw)}

def verify_artifact_triplet(root: Path, run_dir: Path, names: tuple[str,...], hashes: Mapping[str,str]|None=None) -> dict[str,Any]:
    out: dict[str,Any] = {}
    for name in names:
        p = run_dir / name
        if not p.is_file(): raise SeamError(f"UPSTREAM_ARTIFACT_MISSING:{p}")
        digest = sha256_file(p)
        if hashes and name in hashes and digest != hashes[name]: raise SeamError(f"UPSTREAM_ARTIFACT_SHA_MISMATCH:{name}")
        side = verify_sidecar(p, digest)
        out[name] = {"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size, "sha256": digest, "sidecar_sha256": side["sidecar_sha256"]}
    return out

def audit_v174(root: Path) -> dict[str,Any]:
    marker_path = root / V174_ROOT / V174_MARKER
    if not marker_path.is_file(): raise SeamError("V174_OUTPUT_MARKER_MISSING")
    marker = read_json(marker_path)
    if marker.get("schema") != "C11E-CHALLENGE-VISUAL-RUNTIME-ROUTE-MARKER-V2" or marker.get("status") != "STARTED_ONCE_PREPARE_ONLY":
        raise SeamError("V174_MARKER_IDENTITY_INVALID")
    run_id = str(marker.get("run_id", ""))
    if not run_id.startswith(V174_RUN_PREFIX): raise SeamError("V174_RUN_ID_INVALID")
    if marker.get("godot") is not False or marker.get("pixels") is not False or marker.get("media") is not False:
        raise SeamError("V174_MARKER_EXECUTION_BOUNDARY_INVALID")
    run_dir = root / V174_ROOT / run_id
    files = verify_artifact_triplet(root, run_dir, ("CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json", "REPORT_V1.json", "RECEIPT_V1.json"))
    plan = read_json(root / files["CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json"]["path"])
    report = read_json(root / files["REPORT_V1.json"]["path"])
    receipt = read_json(root / files["RECEIPT_V1.json"]["path"])
    if plan.get("run_id") != run_id or report.get("run_id") != run_id or receipt.get("run_id") != run_id:
        raise SeamError("V174_RUN_LINK_MISMATCH")
    if plan.get("status") != "PASS_STATIC_ROUTE_GAP_RECONCILED_EXECUTION_HELD" or report.get("status") != plan.get("status") or receipt.get("status") != plan.get("status"):
        raise SeamError("V174_STATUS_NOT_PASS")
    plan_hash = files["CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json"]["sha256"]
    report_hash = files["REPORT_V1.json"]["sha256"]
    plan_ref = report.get("plan", {})
    receipt_plan = receipt.get("plan", {})
    receipt_report = receipt.get("report", {})
    if plan_ref.get("sha256") != plan_hash or receipt_plan.get("sha256") != plan_hash or receipt_report.get("sha256") != report_hash:
        raise SeamError("V174_PLAN_REPORT_RECEIPT_HASH_LINK_INVALID")
    if plan_ref.get("path") != "CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json" or receipt_report.get("path") != "REPORT_V1.json":
        raise SeamError("V174_PLAN_REPORT_FILENAME_LINK_INVALID")
    if plan_ref.get("bytes") != files["CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json"]["bytes"] or receipt_report.get("bytes") != files["REPORT_V1.json"]["bytes"]:
        raise SeamError("V174_PLAN_REPORT_BYTE_LINK_INVALID")
    if plan_ref.get("sidecar_sha256") != files["CHALLENGE_VISUAL_RUNTIME_ROUTE_PLAN_V1.json"]["sidecar_sha256"] or receipt_report.get("sidecar_sha256") != files["REPORT_V1.json"]["sidecar_sha256"]:
        raise SeamError("V174_PLAN_REPORT_SIDECAR_LINK_INVALID")
    marker_ref = receipt.get("marker", {})
    if marker_ref.get("path") != marker_path.relative_to(root).as_posix() or marker_ref.get("sha256") != sha256_file(marker_path) or marker_ref.get("status") != "CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION":
        raise SeamError("V174_MARKER_RECEIPT_LINK_INVALID")
    counts = plan.get("counts", {})
    if counts.get("selected_rows") != 6 or counts.get("nested_probes") != 18 or counts.get("future_consumer_instances") != 18 or counts.get("sample_frame_descriptors") != 117:
        raise SeamError("V174_COUNTS_INVALID")
    if counts.get("route_specific_source_files_rehashed") != 16 or counts.get("d1_1_d1_7_route_document_files_rehashed") != 8:
        raise SeamError("V174_ROUTE_SOURCE_REHASH_COUNT_INVALID")
    report_evidence = report.get("source_evidence", {})
    if len(report_evidence.get("route_sources", [])) != 8 or len(report_evidence.get("execution_sources", [])) != 8:
        raise SeamError("V174_REPORT_SOURCE_EVIDENCE_CARDINALITY_INVALID")
    gov = plan.get("governance", {})
    ex = plan.get("execution", {})
    if gov.get("release_authority") != "NONE" or gov.get("g4") != "BLOCKED" or gov.get("g5") != "NOT_AUTHORIZED":
        raise SeamError("V174_GOVERNANCE_INVALID")
    for key in ("godot","qimage","renderer","pixel_capture","ffmpeg","ffprobe","audio","mux","encode","media_files","dispatch"):
        if ex.get(key) not in (0, False): raise SeamError(f"V174_EXECUTION_NOT_ZERO:{key}")
    return {"run_id": run_id, "marker": {"path": marker_path.relative_to(root).as_posix(), "sha256": sha256_file(marker_path)},
            "artifacts": files, "counts": counts, "status": plan["status"]}

def validate_contract(contract: Mapping[str,Any]) -> dict[str,Any]:
    if contract.get("schema") != "C11E-E6-CHALLENGE-SIX-SELECTOR-VISUAL-CONSUMER-CONTRACT-V1": raise SeamError("CONTRACT_SCHEMA_MISMATCH")
    if contract.get("status") != "PASS_SIX_SELECTOR_VISUAL_CONSUMER_CONTRACT_PREPARE_ONLY_NO_MEDIA_TEST_ONLY": raise SeamError("CONTRACT_STATUS_NOT_PASS")
    rows = contract.get("rows")
    if not isinstance(rows, list) or len(rows) != 6: raise SeamError("CONTRACT_ROW_COUNT_NOT_SIX")
    selectors = tuple(str(row.get("selector", "")) for row in rows)
    if selectors != SELECTORS: raise SeamError("CONTRACT_SELECTOR_ORDER_MISMATCH")
    invocations=[]; total_samples=0; row_summary=[]; music_rows=[]; editorial_rows=[]
    for row in rows:
        selector=str(row["selector"])
        if row.get("reuse_disposition") != ROW_REUSE[selector]: raise SeamError(f"REUSE_DISPOSITION_MISMATCH:{selector}")
        timebase=row.get("source_timebase", {})
        fps=timebase.get("fps"); frames=timebase.get("frames")
        if fps != 60 or not isinstance(frames,int) or isinstance(frames,bool) or frames <= 0: raise SeamError(f"TIMEBASE_INVALID:{selector}")
        duration=frames/fps
        if duration != SOURCE_DURATIONS[selector] or timebase.get("duration_seconds") != duration: raise SeamError(f"SOURCE_DURATION_MISMATCH:{selector}")
        nested=row.get("nested_consumer_probes")
        if not isinstance(nested,list) or len(nested)!=3: raise SeamError(f"NESTED_PROBE_COUNT_INVALID:{selector}")
        if tuple(str(p.get("variant","")) for p in nested)!=VARIANTS: raise SeamError(f"VARIANT_ORDER_INVALID:{selector}")
        proj=[]
        per_row_samples=0
        for probe in nested:
            variant=str(probe["variant"])
            if probe.get("status")!="PREPARED_NOT_EXECUTED": raise SeamError(f"PROBE_ALREADY_EXECUTED_OR_INVALID:{selector}:{variant}")
            if probe.get("gameplay_seed") != row.get("gameplay_seed"): raise SeamError(f"GAMEPLAY_SEED_MISMATCH:{selector}:{variant}")
            seeds = probe.get("seeds", {})
            if seeds.get("gameplay_seed") != row.get("gameplay_seed"): raise SeamError(f"NESTED_GAMEPLAY_SEED_MISMATCH:{selector}:{variant}")
            if seeds.get("music_seed_metadata_only") != MUSIC_SEEDS[variant]: raise SeamError(f"MUSIC_SEED_METADATA_MISMATCH:{selector}:{variant}")
            if seeds.get("music_seed_is_metadata_only") is not True: raise SeamError(f"MUSIC_SEED_NOT_METADATA_ONLY:{selector}:{variant}")
            if probe.get("visual_projection",{}).get("triplet_equivalence_expected") is not True: raise SeamError(f"VISUAL_PROJECTION_NOT_TRIPLET_EQUIVALENT:{selector}:{variant}")
            proj.append(probe.get("visual_projection",{}).get("sha256"))
            tb=probe.get("timebase",{})
            if tb.get("fps")!=60 or tb.get("total_frames")!=frames or tb.get("duration_seconds")!=duration: raise SeamError(f"PROBE_TIMEBASE_DIFFERS:{selector}:{variant}")
            samples=probe.get("sampling_contract",{}).get("samples")
            if not isinstance(samples,list) or not samples: raise SeamError(f"SAMPLE_DESCRIPTORS_MISSING:{selector}:{variant}")
            phase_ranges = probe.get("phase_ranges")
            if not isinstance(phase_ranges, list) or len(phase_ranges) != 4:
                raise SeamError(f"PHASE_RANGES_MISSING_OR_INVALID:{selector}:{variant}")
            ordered_phases = tuple(str(x.get("phase", "")) for x in phase_ranges)
            if ordered_phases != ("HOOK", "GAME", "REVEAL", "CTA"):
                raise SeamError(f"PHASE_RANGE_ORDER_INVALID:{selector}:{variant}")
            prev_end = 0
            for phase_range in phase_ranges:
                start, end = phase_range.get("start_frame"), phase_range.get("end_frame")
                if (not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int) or isinstance(end, bool)
                    or start != prev_end or end < start or end > frames or phase_range.get("timebase") != "SOURCE_FPS_HALF_OPEN"):
                    raise SeamError(f"PHASE_RANGE_BOUNDARY_INVALID:{selector}:{variant}")
                prev_end = end
            if prev_end != frames:
                raise SeamError(f"PHASE_RANGE_TOTAL_COVERAGE_INVALID:{selector}:{variant}")
            field_contract = probe.get("field_contract", {})
            fields = field_contract.get("fields") if isinstance(field_contract, Mapping) else None
            if not isinstance(fields, list) or len(fields) != 6:
                raise SeamError(f"EDITORIAL_FIELD_CARDINALITY_INVALID:{selector}:{variant}")
            field_map = {str(f.get("field", "")): f for f in fields if isinstance(f, Mapping)}
            if set(field_map) != {"title", "subtitle", "player_name", "challenge_label", "call_to_action", "language"}:
                raise SeamError(f"EDITORIAL_FIELD_SET_INVALID:{selector}:{variant}")
            for field_name, expected_region, expected_windows in (
                ("title", "HEADER", ["HOOK"]), ("subtitle", "HEADER", ["HOOK"]),
                ("player_name", "CHALLENGE_OVERLAY", ["HOOK", "GAME"]),
                ("challenge_label", "CHALLENGE_OVERLAY", ["HOOK", "GAME"]),
                ("call_to_action", "FOOTER", ["CTA"]), ("language", "METADATA", []),
            ):
                field = field_map[field_name]
                if field.get("region") != expected_region or field.get("source_phase_windows") != expected_windows:
                    raise SeamError(f"EDITORIAL_FIELD_WINDOW_OR_REGION_INVALID:{selector}:{variant}:{field_name}")
                if field_name in ("player_name", "challenge_label") and field.get("disposition") not in ("BLOCKED_GEOMETRY_UNRESOLVED", "OMITTED_EMPTY"):
                    raise SeamError(f"BLOCKED_FIELD_DISPOSITION_CHANGED:{selector}:{variant}:{field_name}")
                if field_name == "language" and field.get("disposition") not in ("METADATA_ONLY", "OMITTED_EMPTY"):
                    raise SeamError(f"LANGUAGE_DISPOSITION_CHANGED:{selector}:{variant}")
            seen=set()
            for sample in samples:
                sf=sample.get("source_frame")
                if not isinstance(sf,int) or isinstance(sf,bool) or not 0<=sf<frames or sf in seen: raise SeamError(f"SAMPLE_FRAME_INVALID_OR_DUPLICATE:{selector}:{variant}")
                seen.add(sf)
                state=sample.get("expected_editorial_state",{})
                if state.get("reserved_header_background")!="OPAQUE_BLACK" or state.get("reserved_footer_background")!="OPAQUE_BLACK" or state.get("inactive_region_text_and_rule")!="HIDDEN": raise SeamError(f"SAMPLE_EDITORIAL_STATE_INVALID:{selector}:{variant}:{sf}")
                if any(x in state.get("visible_fields",[]) for x in ("player_name","challenge_label","language")): raise SeamError(f"BLOCKED_OR_METADATA_FIELD_DRAWABLE:{selector}:{variant}:{sf}")
                phase = next((str(r["phase"]) for r in phase_ranges if r["start_frame"] <= sf < r["end_frame"]), "OUTSIDE_PHASE_RANGE")
                expected_header = phase == "HOOK"
                expected_footer = phase == "CTA"
                if state.get("header_active") is not expected_header or state.get("footer_active") is not expected_footer:
                    raise SeamError(f"SAMPLE_REGION_ACTIVITY_MISMATCH:{selector}:{variant}:{sf}")
                expected_owner = "D_C11C_SHARED_FOOTER" if expected_footer else "C_CHALLENGE_PRESENTATION_UI"
                if state.get("native_cta_owner") != expected_owner:
                    raise SeamError(f"SAMPLE_NATIVE_CTA_OWNER_MISMATCH:{selector}:{variant}:{sf}")
                expected_visible = []
                for name in ("title", "subtitle", "call_to_action"):
                    f = field_map[name]
                    if f.get("disposition") == "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
                        ranges = f.get("source_frame_ranges", [])
                        if any(isinstance(r, Mapping) and isinstance(r.get("start_frame"), int) and isinstance(r.get("end_frame"), int)
                               and r["start_frame"] <= sf < r["end_frame"] for r in ranges):
                            expected_visible.append(name)
                if state.get("visible_fields") != expected_visible:
                    raise SeamError(f"SAMPLE_VISIBLE_FIELD_SET_MISMATCH:{selector}:{variant}:{sf}")
            per_row_samples+=len(samples); total_samples+=len(samples)
            invocations.append({"ordinal":len(invocations)+1,"selector":selector,"row_id":row.get("row_id"),"target_id":probe.get("target_id"),"variant":variant,
                                "canonical_definition":row.get("canonical_definition"),"envelope":probe.get("source",{}).get("e6_bound_envelope"),
                                "sample_frames":[s["source_frame"] for s in samples],"sample_count":len(samples),
                                "capture_pairs_per_sample":["NATIVE_PRE_D","COMPOSED_POST_D"],"capture_count":2*len(samples),
                                "visual_projection_sha256":probe.get("visual_projection",{}).get("sha256"),"music_seed_metadata_only":MUSIC_SEEDS[variant]})
            fields=probe.get("field_contract",{}).get("fields",[])
            if fields:
                field_map={f.get("field"):f for f in fields}
            editorial_rows.append({"selector":selector,"variant":variant,"target_id":probe.get("target_id"),
                                   "field_contract":probe.get("field_contract"),"samples":samples})
        if len(set(proj))!=1 or None in proj: raise SeamError(f"TRIPLET_VISUAL_PROJECTION_MISMATCH:{selector}")
        row_summary.append({"selector":selector,"gameplay_seed":row.get("gameplay_seed"),"frames":frames,"fps":fps,
                            "source_duration_seconds":duration,"music_duration_seconds":None,"tempo_bpm":None,
                            "music_seed_by_variant":dict(MUSIC_SEEDS),"reuse_disposition":ROW_REUSE[selector],"sample_frames_across_triplet":per_row_samples})
        music_rows.append({"selector":selector,"source_frames":frames,"fps":fps,"source_duration_seconds":duration,
                           "music_seed_A":840001,"music_seed_B_REPEAT":840001,"music_seed_C_CHANGED_MUSIC_SEED":840002,
                           "tempo_bpm":None,"music_duration_seconds":None,"duration_decision":"PENDING_OPERATOR_DECISION",
                           "engine":"D3_V5","profile":"challenge_8bit_v1","engine_invoked":False,"audio_created":False})
    if len(invocations)!=18 or total_samples!=117: raise SeamError(f"CONTRACT_CONSUMER_OR_SAMPLE_CARDINALITY_INVALID:{len(invocations)}:{total_samples}")
    return {"invocations":invocations,"rows":row_summary,"music_rows":music_rows,"editorial_rows":editorial_rows,
            "counts":{"rows":6,"nested_probes":18,"sample_frame_descriptors":total_samples,"future_invocations":18,"capture_pairs":total_samples,"future_image_captures":total_samples*2},
            "selector_order":list(selectors)}

def build_layout_register() -> dict[str,Any]:
    return {"schema":"C11E-E6-CHALLENGE-LAYOUT-MEASUREMENT-REGISTER-V1","status":"SOURCE_GEOMETRY_KNOWN_RENDER_MEASUREMENT_PENDING",
      "source_canvas":{"width":540,"height":960,"authority":"PROJECT_AND_D1_5_SOURCE_CONTRACT"},
      "regions":{"header":{"x":0,"y":0,"width":540,"height":144},"body":{"x":0,"y":144,"width":540,"height":672},"footer":{"x":0,"y":816,"width":540,"height":144}},
      "observed_c11c_layer_metrics":{"status":"CODE_OBSERVED_NOT_NEW_POLICY_AUTHORITY","content_x":36,"content_width":468,"header_font_size":29,"header_min_font_size":17,"header_text_y":0,"header_text_height":120,"header_separator_y":140,"footer_font_size":16,"footer_min_font_size":12,"footer_text_y":34,"footer_text_height":110,"footer_separator_y":14},
      "delivery_canvas":{"width":720,"height":1280,"relation":"POST_CAPTURE_TRANSFORM_NOT_MEASURED_BY_THIS_HELPER"},
      "master_canvas":{"width":1080,"height":1920,"transform_status":"NOT_RUNTIME_VERIFIED_DO_NOT_APPLY"},
      "safe_area":"UNKNOWN_DO_NOT_INFER_OR_INHERIT_DEFAULTS_AS_POLICY","cta_geometry":"UNKNOWN_DO_NOT_INVENT","generic_typography":"UNKNOWN_BEYOND_OBSERVED_C11C_IMPLEMENTATION","asset_fit_crop":"UNKNOWN","runtime_pixel_measurements":0}

def build_policy() -> dict[str,Any]:
    return {"schema":"C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-POLICY-PROPOSAL-V1","schema_version":"1.0","status":"DRAFT_TEST_ONLY_NOT_APPROVED_NOT_EXECUTABLE",
      "scope":{"family":"CHALLENGE","selectors":list(SELECTORS),"top_level_rows":6,"nested_probes":18,"max_concurrency":1,"processes":18,"sample_descriptors":117,"native_composed_capture_pairs":117,"image_captures":234},
      "capture_proposal":{"scene":"res://Main.tscn","base_script":"res://GeneradorMaestro.gd","mode":"D_OWNED_SUCCESSOR_CONTROLLER_REQUIRED","capture_order":["NATIVE_PRE_D","COMPOSED_POST_D"],"readback_api_proposal":["RenderingServer.force_draw()","get_viewport().get_texture().get_image()"],"headless":False,"validate_only":False,"audio_output_argument":"FORBIDDEN","audio_hook":"D_OWNED_OVERRIDE_MUST_RETURN_WITHOUT_AUDIO_EXPORT","godot_version_and_executable_sha":"MUST_BE_LIVE_PINNED_BEFORE_RUNTIME","compile_parse_probe":"REQUIRED_BEFORE_PIXEL_AUTHORIZATION","exact_cli_argv":"NOT_YET_APPROVED_OR_EXECUTABLE"},
      "pixel_assertions":["ROOT_VIEWPORT_DIMENSIONS_540X960","IMAGE_FORMAT_AND_BYTE_LENGTH_OBSERVED_AND_PINNED_NOT_INFERRED","BODY_PIXELS_IDENTICAL_PRE_D_VS_POST_D","RESERVED_HEADER_FOOTER_OPAQUE_BLACK_POST_D","TITLE_SUBTITLE_HEADER_ONLY_IN_ENVELOPE_HOOK_RANGES","CTA_FOOTER_ONLY_IN_ENVELOPE_CTA_RANGES","INACTIVE_TEXT_AND_RULES_HIDDEN_NO_STALE_VALUE","PLAYER_NAME_AND_CHALLENGE_LABEL_NOT_DRAWN_WHILE_GEOMETRY_BLOCKED","LANGUAGE_METADATA_ONLY_NOT_DRAWN","NATIVE_CTA_OWNER_COUNTS_MEASURED_FROM_RUNTIME_SUMMARY","A_B_C_PIXEL_IDENTITY_EXPECTED_WHEN_AUDIO_BYPASSED"],
      "policy_rules":{"legacy_e4a_consumer_reuse_for_six_selectors":False,"old_e4a_consumer_scope":"CHALLENGE_004_ONLY_PRESERVED","new_d_owned_policy_hash":"SEPARATE_FROM_E1_ENVELOPE_POLICY_PROVENANCE","envelope_policy_sha_preserved":"764629384896a255cf992da89fa427c19f60f9b2e623b81ad17d909674b466b5","d1_5_layout_sha256":"3a8e7bfc13a369acaf9d5abe9583f3e93e0990a3b1262b8a839e81ee873c6461","player_name":"OMIT_WHILE_GEOMETRY_BLOCKED","challenge_label":"OMIT_WHILE_GEOMETRY_BLOCKED","language":"METADATA_ONLY","visibility_authority":"E6_ENVELOPE_SOURCE_FRAME_RANGES_FIXTURE_ONLY_NOT_PRODUCTION_POLICY"},
      "layout_authority":build_layout_register(),"music_boundary":{"engine":"D3_V5","profile":"challenge_8bit_v1","tempo_bpm":None,"duration_seconds":None,"engine_invoked":False,"audio_created":False,"operator_decisions_required":["TEMPO_BPM","MUSIC_DURATION_POLICY_SOURCE_DURATION_OR_OTHER"]},
      "execution":{"godot":0,"renderer":0,"pixels":0,"image_files":0,"d3":0,"audio":0,"ffmpeg":0,"ffprobe":0,"mux":0,"encode":0,"dispatch":0,"release_authority":"NONE","runtime_authorized":False}}

def validate_upstream_contract(root: Path) -> tuple[dict[str,Any],dict[str,Any]]:
    base=root/CONTRACT_ROOT
    cp=base/CONTRACT_NAME; rp=base/"REPORT_V1.json"; recp=base/"RECEIPT_V1.json"
    if not cp.is_file() or not rp.is_file() or not recp.is_file(): raise SeamError("ACCEPTED_V152_CONTRACT_OUTPUTS_MISSING")
    if sha256_file(cp)!=CONTRACT_SHA: raise SeamError("V152_CONTRACT_HASH_MISMATCH")
    rep=read_json(rp); rec=read_json(recp)
    if sha256_file(rp)!=CONTRACT_REPORT_SHA or sha256_file(recp)!=CONTRACT_RECEIPT_SHA: raise SeamError("V152_REPORT_OR_RECEIPT_HASH_MISMATCH")
    for p,d in ((cp,CONTRACT_SHA),(rp,CONTRACT_REPORT_SHA),(recp,CONTRACT_RECEIPT_SHA)): verify_sidecar(p,d)
    contract=read_json(cp)
    summary=validate_contract(contract)
    return contract,{"contract":{ "path":cp.relative_to(root).as_posix(),"bytes":cp.stat().st_size,"sha256":CONTRACT_SHA},
                     "report":{"path":rp.relative_to(root).as_posix(),"bytes":rp.stat().st_size,"sha256":CONTRACT_REPORT_SHA},
                     "receipt":{"path":recp.relative_to(root).as_posix(),"bytes":recp.stat().st_size,"sha256":CONTRACT_RECEIPT_SHA}}

def write_json_exclusive(path: Path, value: Mapping[str,Any]) -> tuple[int,str,str]:
    raw=(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+"\n").encode("utf-8")
    digest=sha256_bytes(raw)
    fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    with os.fdopen(fd,"wb") as f: f.write(raw); f.flush(); os.fsync(f.fileno())
    side=Path(str(path)+".sha256"); side_raw=f"{digest}  {path.name}\n".encode("ascii")
    fd2=os.open(side,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    with os.fdopen(fd2,"wb") as f: f.write(side_raw); f.flush(); os.fsync(f.fileno())
    return len(raw),digest,sha256_bytes(side_raw)

def main(argv: Sequence[str]|None=None) -> int:
    parser=argparse.ArgumentParser(description="Challenge visual/editorial/layout/music PREPARE_ONLY seam plan")
    parser.add_argument("--project-root",required=True)
    args=parser.parse_args(argv)
    root=Path(args.project_root).resolve()
    if os.name=="nt" and str(root).casefold()!=ACTIVE_ROOT.casefold(): raise SeamError("ACTIVE_PROJECT_ROOT_MISMATCH")
    for part in ("release","definitions","docs","tools","artifacts"):
        if not (root/part).is_dir(): raise SeamError(f"PROJECT_ROOT_STRUCTURE_MISSING:{part}")
    protected=[verify_pin(root,x) for x in PROTECTED_PINS]
    route=[verify_pin(root,x) for x in ROUTE_PINS]
    v174=audit_v174(root)
    contract,contract_refs=validate_upstream_contract(root)
    derived=validate_contract(contract)
    policy=build_policy(); music={"schema":"C11E-E6-CHALLENGE-MUSIC-PARAMETER-DECISION-REGISTER-V1","status":"PARAMETERS_PENDING_OPERATOR_DECISION_NOT_GENERATED","profile":"challenge_8bit_v1","engine":"D3_V5","rows":derived["music_rows"],"no_defaults_inferred":True}
    layout=build_layout_register()
    editorial={"schema":"C11E-E6-CHALLENGE-EDITORIAL-PIXEL-ASSERTION-MATRIX-V1","status":"FIXTURE_MAPPING_STATIC_PIXEL_CAPTURE_PENDING","rows":derived["editorial_rows"],"rules":{"title":"HEADER_HOOK_HALF_OPEN_FROM_ENVELOPE","subtitle":"HEADER_HOOK_HALF_OPEN_FROM_ENVELOPE","call_to_action":"FOOTER_CTA_HALF_OPEN_FROM_ENVELOPE","player_name":"BLOCKED_NOT_DRAWN","challenge_label":"BLOCKED_NOT_DRAWN","language":"METADATA_ONLY_NOT_DRAWN","zero_width_fields":"PRESERVE_SUPPRESSED_NO_PHASE_FALLBACK"}}
    run_id=RUN_PREFIX+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"_"+uuid.uuid4().hex[:8].upper()
    plan={"schema":"C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-PREPARE-ONLY-PLAN-V1","status":"PASS_STATIC_VISUAL_EDITORIAL_LAYOUT_MUSIC_PLAN_PREPARE_ONLY_RUNTIME_HELD","run_id":run_id,"created_utc":datetime.now(timezone.utc).isoformat(),
          "upstream":{"v174":v174,"v152_contract":contract_refs},"scope":derived["counts"],"selectors":derived["selector_order"],"rows":derived["rows"],"future_invocations":derived["invocations"],
          "policy":policy,"music_register":music,"layout_register":layout,"editorial_assertion_matrix":editorial,
          "source_evidence":{"protected_pins":protected,"route_pins":route,"counts":{"protected":len(protected),"route":len(route)}},
          "execution":{"godot":0,"renderer":0,"pixel_capture":0,"image_files":0,"d3":0,"audio":0,"ffmpeg":0,"ffprobe":0,"mux":0,"encode":0,"media_files":0,"dispatch":0,"runtime_authorized":False},
          "governance":{"e6_accepted":"0/18","g3b":"NOT_COMPLETE","g4":"BLOCKED","g5":"NOT_AUTHORIZED","release_authority":"NONE"}}
    report={"schema":"C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-REPORT-V1","status":plan["status"],"run_id":run_id,"counts":derived["counts"],"upstream":plan["upstream"],"source_evidence_counts":{"protected_pins":len(protected),"route_pins":len(route)},"execution":plan["execution"],"governance":plan["governance"]}
    outroot=root/OUTPUT_REL
    cur=root
    for part in OUTPUT_REL.parts:
        cur=cur/part
        if cur.exists() or cur.is_symlink():
            st=cur.lstat()
            if stat.S_ISLNK(st.st_mode) or (getattr(st,"st_file_attributes",0)&0x400): raise SeamError("OUTPUT_REPARSE_POINT_FORBIDDEN")
        else: cur.mkdir()
    marker_path=outroot/MARKER_NAME
    marker={"schema":"C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-MARKER-V1","run_id":run_id,"status":"CREATED_PREPARE_ONLY_NOT_RUNTIME_AUTHORIZATION","created_utc":datetime.now(timezone.utc).isoformat(),"godot":False,"pixels":False,"audio":False,"media":False}
    marker_raw=(json.dumps(marker,sort_keys=True,indent=2)+"\n").encode("utf-8")
    fd=os.open(marker_path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    with os.fdopen(fd,"wb") as f: f.write(marker_raw); f.flush(); os.fsync(f.fileno())
    run_dir=outroot/run_id; run_dir.mkdir(exist_ok=False)
    created=[]
    try:
        plan_bytes,plan_sha,plan_side=write_json_exclusive(run_dir/"PLAN_V1.json",plan); created.append(run_dir/"PLAN_V1.json")
        report["plan"]={"path":"PLAN_V1.json","bytes":plan_bytes,"sha256":plan_sha,"sidecar_sha256":plan_side}
        report_bytes,report_sha,report_side=write_json_exclusive(run_dir/"REPORT_V1.json",report); created.append(run_dir/"REPORT_V1.json")
        receipt={"schema":"C11E-E6-CHALLENGE-VISUAL-EDITORIAL-PIXEL-SEAM-RECEIPT-V1","status":plan["status"],"run_id":run_id,
                 "plan":{"path":"PLAN_V1.json","bytes":plan_bytes,"sha256":plan_sha,"sidecar_sha256":plan_side},
                 "report":{"path":"REPORT_V1.json","bytes":report_bytes,"sha256":report_sha,"sidecar_sha256":report_side},
                 "marker":{"path":marker_path.relative_to(root).as_posix(),"sha256":sha256_bytes(marker_raw)},"governance":plan["governance"],"execution":plan["execution"]}
        receipt_bytes,receipt_sha,receipt_side=write_json_exclusive(run_dir/"RECEIPT_V1.json",receipt); created.append(run_dir/"RECEIPT_V1.json")
        for p,d in ((run_dir/"PLAN_V1.json",plan_sha),(run_dir/"REPORT_V1.json",report_sha),(run_dir/"RECEIPT_V1.json",receipt_sha),(marker_path,sha256_bytes(marker_raw))):
            if sha256_file(p)!=d: raise SeamError(f"POST_WRITE_REHASH_MISMATCH:{p.name}")
        print("CHVIS180_STATUS="+plan["status"])
        print("CHVIS180_RUN_ID="+run_id)
        print("CHVIS180_ROWS=6; PROBES=18; SAMPLE_FRAMES=117; CAPTURES_PLANNED=234")
        print("CHVIS180_SOURCE_PINS=24/24; ROUTE_SOURCES=16/16")
        print("CHVIS180_MUSIC=6_ROWS; BPM=NULL; DURATION=NULL; D3=0; AUDIO=0")
        print("CHVIS180_LAYOUT=540X960_LOGICAL; 720X1280_DELIVERY_POST_CAPTURE; 1080X1920_MASTER_UNVERIFIED")
        print("CHVIS180_EDITORIAL=TITLE_SUBTITLE_HOOK; CTA_FOOTER; IDENTITY_FIELDS_BLOCKED; LANGUAGE_METADATA")
        print("CHVIS180_PLAN="+str(run_dir/"PLAN_V1.json")); print("CHVIS180_PLAN_SHA256="+plan_sha)
        print("CHVIS180_REPORT="+str(run_dir/"REPORT_V1.json")); print("CHVIS180_REPORT_SHA256="+report_sha)
        print("CHVIS180_RECEIPT="+str(run_dir/"RECEIPT_V1.json")); print("CHVIS180_RECEIPT_SHA256="+receipt_sha)
        print("CHVIS180_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE")
        return 0
    except Exception:
        for name in ("PLAN_V1.json","REPORT_V1.json","RECEIPT_V1.json","PLAN_V1.json.sha256","REPORT_V1.json.sha256","RECEIPT_V1.json.sha256"):
            try: (run_dir/name).unlink(missing_ok=True)
            except OSError: pass
        raise

if __name__=="__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(f"CHVIS180_PREPARE_ONLY_STATUS=BLOCKED:{type(exc).__name__}:{exc}",file=__import__('sys').stderr)
        raise SystemExit(2)
