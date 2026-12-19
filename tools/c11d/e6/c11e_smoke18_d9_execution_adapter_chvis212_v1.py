#!/usr/bin/env python3
"""CHVIS212 D9 PREPARE_ONLY execution adapter. No external process APIs are imported or called."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

ACTIVE_ROOT = Path(r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS")
BASELINE_SHA = "ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e"
PLAN_REL = Path("definitions/c11d/test_only/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.json")
POLICY_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_VISUAL_POLICY_RESOLUTION_CANDIDATE_CHVIS210_V1.json")
GAPS210_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS210_V1.json")
CONTRACT_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_ADAPTER_CONTRACT_CHVIS212_V1.json")
GAPS212_REL = Path("definitions/c11d/test_only/C11E_SMOKE18_D9_EXECUTION_AUTHORIZATION_GAPS_CHVIS212_V1.json")
V4_REL = Path("definitions/c11d/test_only/references/C11E_SMOKE18_CHALLENGE_RUNTIME_DESCRIPTOR_RECONCILIATION_V4_20261210.json")
OUT_REL = Path("artifacts/tests/c11e/e6_d9_execution_adapter_prepare_only/CHVIS212_20261219_V1")
PLAN_SHA = "5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5"
PLAN_RECORD_SHA = "df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2"
POLICY_SHA = "21b7bf7c619454f13db092475b4f79ce7bbd57382f8d1c9986e9e1f9a22e051b"
GAPS210_SHA = "106781ed223b93200a813628129d2a9d1f9fbad87cdb73382cb8f5a5380789ab"
CONTRACT_SHA = "6178b664c285b8bd822e8e5765573abb99b296b6521b197b29170c0c61ddba92"
GAPS212_SHA = "efdcffe018a47dd77046acf4b275dc39b278504d7648d434f91f8abeaf21c68c"
V4_SHA = "2eb31bbf03900c697ad1a9c7528950a1e93778c91cb98a78805f3783caa64861"
PROTECTED = {
    "release/C11C_FREEZE_PACKAGE_MANIFEST.json": "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953",
    "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json": "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07",
    "definitions/c11d/production/C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.json": "af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f",
    "tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py": "89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae",
    "docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json": "aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f",
    PLAN_REL.as_posix(): PLAN_SHA,
    POLICY_REL.as_posix(): POLICY_SHA,
    GAPS210_REL.as_posix(): GAPS210_SHA,
    CONTRACT_REL.as_posix(): CONTRACT_SHA,
    GAPS212_REL.as_posix(): GAPS212_SHA,
    V4_REL.as_posix(): V4_SHA,
}
EXPECTED_SELECTORS = ["CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"]
PHASE_SOURCE_FRAMES = {
    "CHALLENGE_001": {"HOOK": 0, "GAME": 420, "REVEAL": 0, "CTA": 120},
    "CHALLENGE_002": {"HOOK": 180, "GAME": 420, "REVEAL": 0, "CTA": 0},
    "CHALLENGE_004": {"HOOK": 180, "GAME": 420, "REVEAL": 180, "CTA": 120},
    "CHALLENGE_005": {"HOOK": 0, "GAME": 420, "REVEAL": 0, "CTA": 0},
    "CHALLENGE_006": {"HOOK": 0, "GAME": 420, "REVEAL": 0, "CTA": 120},
    "CHALLENGE_007": {"HOOK": 180, "GAME": 420, "REVEAL": 0, "CTA": 0},
}
VARIANTS = ["A", "B_REPEAT", "C_CHANGED_MUSIC_SEED"]


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def canonical_record_sha(record: dict, field: str) -> str:
    body = dict(record)
    body.pop(field, None)
    encoded = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha_bytes(encoded)


def verify_chvis209_plan_record_identity(plan: dict) -> bool:
    observed = plan.get("record_sha256")
    if observed != canonical_record_sha(plan, "record_sha256"):
        raise ValueError("CHVIS209_PLAN_SELF_HASH_INVALID")
    if observed != PLAN_RECORD_SHA:
        raise ValueError("CHVIS209_PLAN_IDENTITY_MISMATCH")
    return True


def source_frame_for_output_index(output_index: int) -> int:
    if type(output_index) is not int or output_index < 0:
        raise ValueError("OUTPUT_FRAME_INDEX_INVALID")
    return 2 * output_index


def candidate_phase_projection(selector: str, source_frames: int) -> dict:
    if selector not in PHASE_SOURCE_FRAMES:
        raise ValueError("CHALLENGE_SELECTOR_UNSUPPORTED")
    phases = PHASE_SOURCE_FRAMES[selector]
    if sum(phases.values()) != source_frames:
        raise ValueError(f"CHALLENGE_PHASE_SUM_MISMATCH:{selector}")
    if any(v % 2 for v in phases.values()):
        raise ValueError(f"CHALLENGE_PHASE_BOUNDARY_NOT_EVEN:{selector}")
    projected = {k: v // 2 for k, v in phases.items()}
    if sum(projected.values()) != source_frames // 2:
        raise ValueError(f"CHALLENGE_PROJECTED_PHASE_SUM_MISMATCH:{selector}")
    return {"source_phase_frames": phases, "candidate_output_phase_frames": projected,
            "status": "ARITHMETIC_ONLY_PROPOSAL_NOT_ADOPTED"}


def safe_relative(value: str) -> str:
    p = Path(value.replace("\\", "/"))
    if p.is_absolute() or ":" in value or ".." in p.parts or not value:
        raise ValueError(f"UNSAFE_RELATIVE_PATH:{value}")
    return p.as_posix()


def verify_sidecar_text(sidecar_bytes: bytes, digest: str, filename: str) -> bool:
    try:
        text = sidecar_bytes.decode("ascii").strip()
    except UnicodeDecodeError:
        return False
    return text == f"{digest}  {filename}"


def build_challenge_groups(plan_rows: list, descriptor: dict) -> list:
    challenge_rows = [r for r in plan_rows if r.get("family") == "challenge"]
    if len(challenge_rows) != 6:
        raise ValueError("CHALLENGE_TOP_LEVEL_ROWS_NOT_SIX")
    entries = descriptor.get("entries")
    if not isinstance(entries, list) or len(entries) != 18:
        raise ValueError("CHALLENGE_DESCRIPTOR_ENTRIES_NOT_18")
    groups = []
    for row in challenge_rows:
        selector = row.get("selector")
        if selector not in EXPECTED_SELECTORS:
            raise ValueError(f"CHALLENGE_SELECTOR_NOT_IN_V5_SET:{selector}")
        group_entries = [e for e in entries if e.get("selector") == selector]
        if len(group_entries) != 3:
            raise ValueError(f"CHALLENGE_NESTED_PROBES_NOT_THREE:{selector}")
        group_entries.sort(key=lambda e: int(e.get("ordinal", 0)))
        if [e.get("variant") for e in group_entries] != VARIANTS:
            raise ValueError(f"CHALLENGE_VARIANT_ORDER_INVALID:{selector}")
        identity = row.get("source_identity", {})
        canonical = safe_relative(identity.get("canonical_definition_path", ""))
        canonical_sha = identity.get("canonical_definition_sha256")
        frames = int(row.get("source_frame_count", -1))
        source_tb = row.get("source_timebase", {})
        seed = int(identity.get("gameplay_seed", -1))
        if frames <= 0 or int(source_tb.get("frames", -2)) != frames or int(source_tb.get("fps", -2)) != 60:
            raise ValueError(f"CHALLENGE_SOURCE_TIMEBASE_INVALID:{selector}")
        envelope_rows = []
        for entry in group_entries:
            if entry.get("scenario_id") != row.get("row_id"):
                raise ValueError(f"CHALLENGE_SCENARIO_ID_DRIFT:{selector}")
            if entry.get("gameplay_seed") != seed or entry.get("fps") != 60 or entry.get("frames") != frames or entry.get("duration_seconds") != row.get("source_timebase", {}).get("duration_seconds"):
                raise ValueError(f"CHALLENGE_PROBE_IDENTITY_DRIFT:{selector}:{entry.get('variant')}")
            cdef = entry.get("canonical_definition", {})
            if cdef.get("path") != canonical or cdef.get("sha256") != canonical_sha:
                raise ValueError(f"CHALLENGE_CANONICAL_DEFINITION_DRIFT:{selector}")
            env = entry.get("editorial_envelope", {})
            for k in ("path", "sha256", "sidecar_path", "sidecar_sha256_expected"):
                if not env.get(k):
                    raise ValueError(f"CHALLENGE_ENVELOPE_BINDING_INCOMPLETE:{selector}:{k}")
            safe_relative(env["path"]); safe_relative(env["sidecar_path"])
            if entry.get("runtime_authorized") is not False:
                raise ValueError(f"CHALLENGE_OLD_AUTH_FLAG_NOT_FALSE:{selector}")
            auth = entry.get("authorization_candidate", {})
            if auth and (auth.get("runtime_authorized") is not False or auth.get("status") != "PENDING_OPERATOR_AUTHORIZATION"):
                raise ValueError(f"CHALLENGE_OLD_AUTH_CANDIDATE_NOT_PENDING:{selector}")
            envelope_rows.append({
                "variant": entry["variant"], "music_seed_metadata": entry.get("music_seed"),
                "envelope_path": env["path"], "envelope_sha256": env["sha256"],
                "sidecar_path": env["sidecar_path"], "sidecar_sha256": env["sidecar_sha256_expected"],
                "live_rehash_status": "REQUIRED_BY_PREFLIGHT"
            })
        if group_entries[0].get("music_seed") != group_entries[1].get("music_seed") or group_entries[0].get("music_seed") == group_entries[2].get("music_seed"):
            raise ValueError(f"CHALLENGE_MUSIC_METADATA_RELATION_INVALID:{selector}")
        frame_map = candidate_phase_projection(selector, frames)
        out = row.get("output_video", {})
        groups.append({
            "row_id": row["row_id"], "selector": selector, "gameplay_seed": seed,
            "source_timebase": source_tb, "canonical_definition": {"path": canonical, "sha256": canonical_sha},
            "one_visual_output": safe_relative(row.get("planned_output_path", "")), "expected_output_frames": row.get("expected_output_frame_count"),
            "expected_output_duration_seconds": row.get("expected_output_duration_seconds"),
            "linked_probe_count": 3, "linked_probe_variants": VARIANTS, "linked_probe_envelopes": envelope_rows,
            "abc_visual_projection_equality": "NOT_RECOMPUTED_HERE; REQUIRES VISUAL-PROJECTION-SPECIFIC SEMANTIC CONTRACT",
            "challenge_capture_disposition": "BLOCKED_PCM_LEAK_NO_PCM_FREE_CAPTURE_ROUTE",
            "historical_movie_maker_command": None,
            "candidate_timebase_projection": frame_map,
            "output_video_contract": out,
            "runtime_authorized": False
        })
    if [g["selector"] for g in groups] != EXPECTED_SELECTORS:
        raise ValueError("CHALLENGE_SELECTOR_ORDER_MISMATCH")
    return groups


def build_family_rows(plan_rows: list, family: str) -> list:
    rows = [r for r in plan_rows if r.get("family") == family]
    if len(rows) != 6:
        raise ValueError(f"FAMILY_ROW_COUNT_INVALID:{family}")
    results = []
    for row in rows:
        safe_relative(row.get("planned_output_path", ""))
        identity = row.get("source_identity", {})
        if family == "visual_loop":
            if row.get("source_mode") != "LSEQ_DIRECT_CAPTURE_SOURCE_PNGS" or identity.get("branch") != "LSEQ_DIRECT_CAPTURE" or identity.get("canonical_input") != "source_frames":
                raise ValueError(f"LOOP_SOURCE_POLICY_INVALID:{row.get('row_id')}")
            color = "UNDECLARED"
            decoder = "SOURCE_PNG_MANIFEST_READ; EXACT_QIMAGE_COMPOSITION_HASH_PARITY_REQUIRED"
        else:
            if row.get("source_mode") != "E4C_NATIVE_SOURCE_MP4_VIDEO_ONLY" or identity.get("decoder_policy") != "VIDEO_ONLY; NO AUDIO STREAM MAPPED":
                raise ValueError(f"DRILL_SOURCE_POLICY_INVALID:{row.get('row_id')}")
            if identity.get("video_file_written") is not False:
                raise ValueError(f"DRILL_G4_VIDEO_FILE_FLAG_INVALID:{row.get('row_id')}")
            color = "E4C_ACCEPTED_PIPELINE_REFERENCE_ONLY; EXACT ARGV STILL TO BE PINNED"
            decoder = "E4C_NATIVE_MP4_VIDEO_ONLY; NO AUDIO STREAM MAPPED; MEDIA FOUNDATION PROHIBITED"
        results.append({
            "row_id": row["row_id"], "selector": row["selector"],
            "source_mode": row["source_mode"], "source_reference_path": safe_relative(row["source_reference_path"]),
            "source_identity": identity, "source_frames": row["source_frame_count"],
            "expected_output_frames": row["expected_output_frame_count"],
            "expected_output_duration_seconds": row["expected_output_duration_seconds"],
            "output_path": row["planned_output_path"], "decode_policy": decoder,
            "colorimetry": color, "exact_encode_argv": None, "exact_decode_argv": None,
            "exact_process_count": None, "runtime_authorized": False
        })
    return results


def build_manifest(plan: dict, descriptor: dict, pin_results: list) -> dict:
    rows = plan.get("rows")
    if not isinstance(rows, list) or len(rows) != 18:
        raise ValueError("CHVIS209_PLAN_ROW_COUNT_NOT_18")
    counts = {fam: sum(1 for r in rows if r.get("family") == fam) for fam in ("challenge", "visual_loop", "visual_drill")}
    if counts != {"challenge": 6, "visual_loop": 6, "visual_drill": 6}:
        raise ValueError("CHVIS209_FAMILY_DISTRIBUTION_INVALID")
    challenge = build_challenge_groups(rows, descriptor)
    loop = build_family_rows(rows, "visual_loop")
    drill = build_family_rows(rows, "visual_drill")
    family_frames = {fam: sum(int(r.get("expected_output_frame_count", -1)) for r in rows if r.get("family") == fam) for fam in ("challenge", "visual_loop", "visual_drill")}
    if family_frames != {"challenge": 1800, "visual_loop": 3990, "visual_drill": 4380}:
        raise ValueError(f"OUTPUT_FAMILY_FRAME_TOTALS_INVALID:{family_frames}")
    total = sum(family_frames.values())
    if total != 10170:
        raise ValueError(f"OUTPUT_FRAME_TOTAL_INVALID:{total}")
    paths = [r["planned_output_path"] for r in rows]
    if len(set(paths)) != 18:
        raise ValueError("OUTPUT_TARGET_PATHS_NOT_UNIQUE")
    manifest = {
        "schema": "C11E-CHVIS212-D9-PREPARE-ONLY-EXECUTION-MANIFEST-V1",
        "schema_version": "1.0", "run_id": "CHVIS212_20261219_V1",
        "status": "PASS_PREPARE_ONLY_PLAN; MEDIA_EXECUTION_BLOCKED",
        "baseline": {"active_checkout": str(ACTIVE_ROOT), "snapshot_sha256": BASELINE_SHA},
        "inputs": pin_results,
        "chvis209_plan_identity": {"file_sha256": PLAN_SHA, "canonical_record_sha256": PLAN_RECORD_SHA, "comparison": "SEPARATE_HASH_DOMAINS_VERIFIED"},
        "row_counts": counts,
        "output_frames": {**family_frames, "total": total},
        "challenge_groups": challenge, "loop_rows": loop, "drill_rows": drill,
        "output_contract": plan.get("common_silent_video_contract"),
        "output_root": plan.get("output_root"),
        "challenge_pcm_safety": {
            "historical_e4a6_movie_maker_avi_pcm_stream": "PCM_S16LE_48KHZ_STEREO_OBSERVED_WHEN_AUDIO_EXPORT_DISABLED",
            "policy_disposition": "BLOCKED; DO NOT USE MOVIE MAKER ROUTE UNDER CHVIS210 NO_PCM SCOPE",
            "raw_source_zero_audio_proof_required": True,
            "pcm_free_alternative_capture_route": "NOT_IMPLEMENTED_NOT_PROVEN",
            "godot_argv": None, "godot_process_count": None
        },
        "timebase_policy": {"candidate_rule": "source_index=2*output_index", "status": "PROPOSAL_ONLY_NOT_ADOPTED", "no_filter_emitted": True},
        "execution_contract": {
            "godot_argv": None, "ffmpeg_decode_argv": None, "ffmpeg_encode_argv": None, "ffprobe_argv": None,
            "process_counts": None, "timeouts": None, "max_concurrency": None, "stop_first_failure": "REQUIRED_BUT_NOT_FROZEN",
            "execution_schedule": [], "no_external_process_apis": True
        },
        "review": {"human_visual_review": "PENDING_0_OF_18", "existing_png_count": 306, "regenerate_png": False, "repeat_g4": False},
        "governance": {"d4_8_v2_modified": False, "d4_8_v2_superseded": False, "policy_approved": False, "d9_one_shot_created": False, "execution_authorized": False, "g5_authorized": False, "release_authority": "NONE"},
        "runtime_invocations": {"GODOT": 0, "FFMPEG": 0, "FFPROBE": 0, "D3": 0, "AUDIO": 0, "PCM": 0, "MUX": 0, "G5": 0, "DISPATCH": 0},
        "record_sha256": "PENDING"
    }
    manifest["record_sha256"] = canonical_record_sha(manifest, "record_sha256")
    return manifest


def read_json(root: Path, rel: Path) -> dict:
    return json.loads((root / rel).read_text(encoding="utf-8"))


def perform_preflight(root: Path) -> tuple[dict, list]:
    if not root.is_dir():
        raise ValueError("PROJECT_ROOT_MISSING")
    pin_results=[]
    for rel, expected in PROTECTED.items():
        p = root / Path(rel)
        if not p.is_file():
            raise ValueError(f"PINNED_INPUT_MISSING:{rel}")
        actual = sha_file(p)
        if actual != expected:
            raise ValueError(f"PINNED_INPUT_SHA_MISMATCH:{rel}:{actual}")
        pin_results.append({"path": rel, "bytes": p.stat().st_size, "sha256": actual, "status": "PASS"})
    plan=read_json(root, PLAN_REL)
    # PLAN_SHA is the SHA-256 of the complete on-disk JSON file (checked above in PROTECTED).
    # record_sha256 is a separate canonical-object digest and MUST NOT be compared to PLAN_SHA.
    verify_chvis209_plan_record_identity(plan)
    policy=read_json(root, POLICY_REL)
    gaps=read_json(root, GAPS210_REL)
    if policy.get("status") != "DRAFT_PENDING_EXPLICIT_OPERATOR_AND_GOVERNANCE_APPROVAL_NOT_AUTHORIZED":
        raise ValueError("CHVIS210_POLICY_STATUS_UNEXPECTED")
    if gaps.get("execution_authorized") is not False:
        raise ValueError("CHVIS210_GAP_REGISTER_RUNTIME_FLAG_INVALID")
    descriptor=read_json(root, V4_REL)
    if descriptor.get("schema") != "C11E-CHALLENGE-RUNTIME-DESCRIPTOR-RECONCILIATION-V4" or len(descriptor.get("entries", [])) != 18:
        raise ValueError("CHALLENGE_V4_DESCRIPTOR_SCHEMA_OR_COUNT_INVALID")
    # Live rehash the six canonical Challenge definitions and all 18 current envelope/sidecar pairs.
    checked_defs={}
    checked_env=[]
    for entry in descriptor["entries"]:
        cdef=entry["canonical_definition"]
        cpath=root / safe_relative(cdef["path"])
        if not cpath.is_file() or sha_file(cpath) != cdef["sha256"]:
            raise ValueError(f"CHALLENGE_CANONICAL_LIVE_PIN_MISMATCH:{cdef['path']}")
        checked_defs[cdef["path"]]={"sha256":cdef["sha256"],"bytes":cpath.stat().st_size}
        env=entry["editorial_envelope"]
        ep=root / safe_relative(env["path"]); sp=root / safe_relative(env["sidecar_path"])
        if not ep.is_file() or sha_file(ep) != env["sha256"]:
            raise ValueError(f"CHALLENGE_ENVELOPE_LIVE_PIN_MISMATCH:{env['path']}")
        sb=sp.read_bytes() if sp.is_file() else b""
        if not sp.is_file() or sha_bytes(sb) != env["sidecar_sha256_expected"]:
            raise ValueError(f"CHALLENGE_ENVELOPE_SIDECAR_SHA_MISMATCH:{env['sidecar_path']}")
        if not verify_sidecar_text(sb, env["sha256"], Path(env["path"]).name):
            raise ValueError(f"CHALLENGE_ENVELOPE_SIDECAR_CONTENT_MISMATCH:{env['sidecar_path']}")
        checked_env.append({"path":env["path"],"sha256":env["sha256"],"sidecar_path":env["sidecar_path"],"sidecar_sha256":env["sidecar_sha256_expected"],"status":"PASS"})
    if len(checked_defs)!=6 or len(checked_env)!=18:
        raise ValueError("CHALLENGE_LIVE_BINDING_COUNTS_INVALID")
    pin_results.append({"path":"LIVE_CHALLENGE_DEFINITIONS","count":len(checked_defs),"status":"PASS"})
    pin_results.append({"path":"LIVE_CHALLENGE_ENVELOPES_AND_SIDECARS","count":len(checked_env),"status":"PASS"})
    # Recheck the 18 planned output targets are still absent; do not touch them.
    output_targets=[]
    for row in plan["rows"]:
        target=root / safe_relative(row["planned_output_path"])
        if target.exists():
            raise ValueError(f"CHVIS209_OUTPUT_TARGET_COLLISION:{row['planned_output_path']}")
        output_targets.append(row["planned_output_path"])
    manifest=build_manifest(plan, descriptor, pin_results)
    manifest["live_challenge_rehash"]={"canonical_definitions":checked_defs,"envelopes_and_sidecars":checked_env}
    manifest["output_targets_absent"]={"count":len(output_targets),"paths":output_targets,"status":"PASS"}
    manifest["record_sha256"]=canonical_record_sha(manifest,"record_sha256")
    return manifest, pin_results


def bundle_bytes(manifest: dict) -> dict[str, bytes]:
    raw=json.dumps(manifest,ensure_ascii=False,indent=2).encode("utf-8")+b"\n"
    msha=sha_bytes(raw)
    receipt={"schema":"C11E-CHVIS212-D9-PREPARE-ONLY-RECEIPT-V1","run_id":manifest["run_id"],"status":manifest["status"],"manifest_path":(OUT_REL/"CHVIS212_EXECUTION_MANIFEST_V1.json").as_posix(),"manifest_sha256":msha,"rows":18,"challenge_envelopes_rehashed":18,"challenge_definitions_rehashed":6,"output_frames":manifest["output_frames"],"runtime_invocations":manifest["runtime_invocations"],"execution_authorized":False,"media_created":False,"release_authority":"NONE"}
    rraw=json.dumps(receipt,ensure_ascii=False,indent=2).encode("utf-8")+b"\n"
    return {
        "CHVIS212_EXECUTION_MANIFEST_V1.json":raw,
        "CHVIS212_EXECUTION_MANIFEST_V1.json.sha256":f"{msha}  CHVIS212_EXECUTION_MANIFEST_V1.json\n".encode("ascii"),
        "CHVIS212_EXECUTION_RECEIPT_V1.json":rraw,
        "CHVIS212_EXECUTION_RECEIPT_V1.json.sha256":f"{sha_bytes(rraw)}  CHVIS212_EXECUTION_RECEIPT_V1.json\n".encode("ascii")
    }


def write_bundle(root: Path, bundle: dict[str, bytes]) -> tuple[int,int]:
    out=root/OUT_REL
    if out.exists():
        if not out.is_dir(): raise ValueError("PREPARE_OUTPUT_ROOT_COLLISION_NOT_DIRECTORY")
        existing={p.name:p.read_bytes() for p in out.iterdir() if p.is_file()}
        if existing == bundle and len(existing)==len(bundle): return 0,len(bundle)
        raise ValueError("PREPARE_OUTPUT_ROOT_COLLISION_DIFFERENT_CONTENT")
    out.mkdir(parents=True,exist_ok=False)
    written=0
    try:
        for name,data in bundle.items():
            target=out/name
            with target.open("xb") as stream: stream.write(data)
            if target.read_bytes()!=data: raise ValueError(f"PREPARE_POSTWRITE_MISMATCH:{name}")
            written+=1
    except Exception:
        # Roll back only the exact files created by this call, never pre-existing evidence.
        for name,data in bundle.items():
            target=out/name
            if target.is_file() and target.read_bytes()==data: target.unlink()
        try: out.rmdir()
        except OSError: pass
        raise
    return written,0


def main(argv=None) -> int:
    ap=argparse.ArgumentParser(description="CHVIS212 D9 PREPARE_ONLY adapter; never launches runtime/media processes")
    ap.add_argument("--project-root",required=True)
    ap.add_argument("--mode",choices=["ValidateOnly","PrepareOnly"],required=True)
    args=ap.parse_args(argv)
    root=Path(args.project_root)
    if str(root).casefold() != str(ACTIVE_ROOT).casefold():
        print("CHVIS212_PROJECT_ROOT=BLOCKED_NOT_ACTIVE_CHECKOUT",flush=True);return 2
    try:
        manifest,pins=perform_preflight(root)
        bundle=bundle_bytes(manifest)
        output_root=root/OUT_REL
        if args.mode=="ValidateOnly":
            if output_root.exists():
                expected={p.name:p.read_bytes() for p in output_root.iterdir() if p.is_file()}
                if expected != bundle: raise ValueError("CHVIS212_PREPARE_OUTPUT_COLLISION_DIFFERENT_CONTENT")
                print("CHVIS212_PREPARE_OUTPUT=PASS_ALREADY_IDENTICAL")
            else: print("CHVIS212_PREPARE_OUTPUT=PASS_ABSENT")
            print("CHVIS212_PROTECTED_AND_PLAN_PINS=PASS")
            print("CHVIS212_CHALLENGE_DEFINITIONS=PASS_6/6")
            print("CHVIS212_CHALLENGE_ENVELOPES_AND_SIDECARS=PASS_18/18")
            print("CHVIS212_ROW_MATRIX=PASS_18/18; FRAMES=10170")
            print("CHVIS212_PCM_SAFE_CHALLENGE_ROUTE=BLOCKED_E4A6_PCM_LEAK_NO_ALTERNATIVE")
            print("CHVIS212_EXACT_ARGV_COUNTS_TIMEOUTS=BLOCKED_NOT_EMITTED")
            print("CHVIS212_POLICY_AND_ONESHOT=NOT_APPROVED_NOT_CREATED")
            print("PROJECT_WRITES=0")
        else:
            written,identical=write_bundle(root,bundle)
            print(f"CHVIS212_PREPARE_ONLY=PASS_METADATA_ONLY files_written={written} identical={identical}")
            print("CHVIS212_MEDIA_OUTPUTS=0")
            print("CHVIS212_PCM_SAFE_CHALLENGE_ROUTE=BLOCKED_E4A6_PCM_LEAK_NO_ALTERNATIVE")
            print("CHVIS212_EXACT_ARGV_COUNTS_TIMEOUTS=BLOCKED_NOT_EMITTED")
            print("CHVIS212_POLICY_AND_ONESHOT=NOT_APPROVED_NOT_CREATED")
            print("RUNTIME_INVOCATIONS=GODOT:0;FFMPEG:0;FFPROBE:0;D3:0;AUDIO:0;PCM:0;MUX:0;G5:0;DISPATCH:0")
            print(f"METADATA_FILES_WRITTEN={written}")
            print(f"RECEIPT_PATH={(OUT_REL/'CHVIS212_EXECUTION_RECEIPT_V1.json').as_posix()}")
        return 0
    except Exception as exc:
        print(f"CHVIS212_PREFLIGHT=BLOCKED:{exc}",file=sys.stderr,flush=True)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
