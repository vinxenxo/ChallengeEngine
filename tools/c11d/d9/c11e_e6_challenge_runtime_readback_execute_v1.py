#!/usr/bin/env python3
"""One-shot, no-media Challenge D consumer runtime readback executor.

Execution is impossible without a matching, operator-approved one-shot record.
The approved scope is exactly 18 nested A/B/C probes across six Challenge IDs.
It creates logs and JSON receipts only; no image/video/audio/mux/media outputs.
"""
from __future__ import annotations
import argparse, hashlib, json, ntpath, os, re, subprocess, sys, time, zipfile
sys.dont_write_bytecode = True
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from c11e_e6_challenge_drill_next_gate_prepare_v1 import (
    AuditError, collect, sha256, read_json, assert_hash, safe_project_file,
    PROJECT_WIN, GODOT_PATH, GODOT_SHA, GODOT_BYTES, GODOT_VERSION,
    C11C_SHA, D48_SHA, CHALLENGE_IDS, VARIANTS, windows_project_path,
    ARTIFACTS_SCAN_EXCLUSION, validate_artifact_scan_exclusion,
)

CONSENT = "AUTHORIZE_E6_CHALLENGE_ONE_EDITOR_IMPORT_PLUS_18_NESTED_HEADLESS_D_CONSUMER_READBACK_NO_MEDIA_TEST_ONLY"
GOVERNANCE_APPROVAL = "APPROVE_D4_8_SUCCESSOR_FOR_CHALLENGE_ONE_IMPORT_PLUS_18_RUNTIME_READBACK_ONLY_NO_MEDIA_TEST_ONLY"
SUMMARY_MARKER = "C11E_E4A6_LIVE_CONSUMER_SUMMARY="

class ExecuteError(RuntimeError):
    pass

def json_write_new(path: Path, value: dict[str, Any]) -> str:
    raw = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw); stream.flush(); os.fsync(stream.fileno())
    return hashlib.sha256(raw).hexdigest()

def sidecar_check(path: Path, digest: str) -> None:
    side = Path(str(path) + ".sha256")
    if not side.is_file() or side.read_text(encoding="ascii").strip() != f"{digest}  {path.name}":
        raise ExecuteError(f"SIDECAR_MISMATCH:{path.name}")

def protected_path_state(project: Path) -> list[dict[str, Any]]:
    """Snapshot root protected documents and the complete .continue tree."""
    rows: list[dict[str, Any]] = []
    for rel in ("AGENTS.md", "CONTINUE.md"):
        path = project / rel
        if path.is_symlink():
            raise ExecuteError(f"PROTECTED_ROOT_FILE_IS_SYMLINK:{rel}")
        exists = path.is_file()
        rows.append({"path": rel, "kind": "FILE", "exists": exists, "bytes": path.stat().st_size if exists else 0, "sha256": sha256(path) if exists else ""})
    continue_root = project / ".continue"
    if continue_root.is_symlink():
        raise ExecuteError("PROTECTED_CONTINUE_ROOT_IS_SYMLINK")
    continue_exists = continue_root.is_dir()
    rows.append({"path": ".continue", "kind": "DIRECTORY", "exists": continue_exists, "bytes": 0, "sha256": ""})
    if continue_exists:
        items = sorted(continue_root.rglob("*"), key=lambda p: p.relative_to(project).as_posix().casefold())
        for path in items:
            if path.is_symlink():
                raise ExecuteError(f"PROTECTED_CONTINUE_TREE_CONTAINS_SYMLINK:{path.relative_to(project).as_posix()}")
            rel = path.relative_to(project).as_posix()
            if path.is_dir():
                rows.append({"path": rel, "kind": "DIRECTORY", "exists": True, "bytes": 0, "sha256": ""})
            elif path.is_file():
                rows.append({"path": rel, "kind": "FILE", "exists": True, "bytes": path.stat().st_size, "sha256": sha256(path)})
    return rows

def union_interval_frames(env: dict[str, Any], allowed_fields: set[str]) -> int:
    intervals: list[tuple[int, int]] = []
    total = int(env["source_timebase"]["total_frames"])
    for row in env.get("fields", []):
        if row.get("field") not in allowed_fields or row.get("disposition") != "READY_FOR_ISOLATED_TEST_PIXEL_DRAW":
            continue
        if not str(row.get("effective_value", "")).strip():
            continue
        for span in row.get("source_frame_ranges", []):
            start, end = int(span["start_frame"]), int(span["end_frame"])
            if start < 0 or end < start or end > total:
                raise ExecuteError("ENVELOPE_FIELD_RANGE_INVALID")
            if end > start:
                intervals.append((start, end))
    if not intervals:
        return 0
    intervals.sort()
    current_start, current_end = intervals[0]
    count = 0
    for start, end in intervals[1:]:
        if start <= current_end:
            current_end = max(current_end, end)
        else:
            count += current_end - current_start
            current_start, current_end = start, end
    count += current_end - current_start
    return count

def validate_auth(project: Path, policy_path: Path, manifest_path: Path, auth_path: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], str, str]:
    if not policy_path.is_file() or not manifest_path.is_file() or not auth_path.is_file():
        raise ExecuteError("POLICY_MANIFEST_OR_AUTHORIZATION_MISSING")
    policy_sha, manifest_sha, auth_sha = sha256(policy_path), sha256(manifest_path), sha256(auth_path)
    sidecar_check(policy_path, policy_sha); sidecar_check(manifest_path, manifest_sha); sidecar_check(auth_path, auth_sha)
    policy, manifest, auth = read_json(policy_path), read_json(manifest_path), read_json(auth_path)
    try:
        active_artifact_exclusion = validate_artifact_scan_exclusion(
            project, manifest.get("source_dependency_pins", [])
        )
    except AuditError as exc:
        raise ExecuteError(f"ARTIFACT_SCAN_EXCLUSION_INVALID:{exc}") from exc
    if policy.get("artifact_scan_exclusion") != ARTIFACTS_SCAN_EXCLUSION or manifest.get("artifact_scan_exclusion") != ARTIFACTS_SCAN_EXCLUSION or active_artifact_exclusion != ARTIFACTS_SCAN_EXCLUSION:
        raise ExecuteError("ARTIFACT_SCAN_EXCLUSION_POLICY_MANIFEST_OR_SOURCE_MISMATCH")
    runtime_requirements = policy.get("runtime_requirements", {})
    if runtime_requirements.get("require_artifacts_scan_exclusion") is not True or runtime_requirements.get("artifact_scan_exclusion_path") != ARTIFACTS_SCAN_EXCLUSION["path"] or runtime_requirements.get("artifact_envelopes_read_by_absolute_fileaccess") is not True:
        raise ExecuteError("ARTIFACT_SCAN_EXCLUSION_RUNTIME_REQUIREMENT_MISMATCH")
    if auth.get("scope", {}).get("artifact_scan_exclusion") != ARTIFACTS_SCAN_EXCLUSION:
        raise ExecuteError("AUTHORIZATION_ARTIFACT_SCAN_EXCLUSION_MISMATCH")
    if policy.get("status") != "DRAFT_NOT_APPROVED_NOT_EFFECTIVE":
        raise ExecuteError("POLICY_STATUS_MISMATCH")
    if manifest.get("status") != "DRAFT_NOT_AUTHORIZED_NOT_EXECUTED":
        raise ExecuteError("MANIFEST_STATUS_MISMATCH")
    if auth.get("schema") != "C11E-E6-CHALLENGE-RUNTIME-READBACK-AUTHORIZATION-V1" or auth.get("status") != "APPROVED_ONE_SHOT_TEST_ONLY":
        raise ExecuteError("AUTHORIZATION_SCHEMA_OR_STATUS_MISMATCH")
    if auth.get("execution_authorized") is not True or auth.get("operator_identity") != "Vicente":
        raise ExecuteError("AUTHORIZATION_NOT_ACTIVE_FOR_OPERATOR")
    if auth.get("one_shot") is not True or auth.get("final_consent") != CONSENT or auth.get("governance_approval") != GOVERNANCE_APPROVAL:
        raise ExecuteError("AUTHORIZATION_CONSENT_GOVERNANCE_OR_ONE_SHOT_MISMATCH")
    if auth.get("policy_sha256") != policy_sha or auth.get("manifest_sha256") != manifest_sha:
        raise ExecuteError("AUTHORIZATION_TOP_LEVEL_HASH_BINDING_MISMATCH")
    if auth.get("approvals", {}).get("policy_sha256") != policy_sha or auth.get("approvals", {}).get("manifest_sha256") != manifest_sha:
        raise ExecuteError("AUTHORIZATION_HASH_APPROVAL_MISMATCH")
    if auth.get("protected_baseline_path_snapshot") != protected_path_state(project):
        raise ExecuteError("PROTECTED_BASELINE_FILES_CHANGED_AFTER_AUTHORIZATION")
    expected_policy_ref = policy_path.resolve().relative_to(project.resolve()).as_posix()
    if manifest.get("policy_ref") != expected_policy_ref:
        raise ExecuteError("MANIFEST_POLICY_REFERENCE_MISMATCH")
    if manifest.get("policy_sha256") != policy_sha or manifest.get("authorization", {}).get("policy_sha256") != policy_sha:
        raise ExecuteError("MANIFEST_POLICY_HASH_MISMATCH")
    if manifest.get("manifest_sha256_binding") != "EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD" or manifest.get("authorization", {}).get("manifest_sha256_binding") != "EXTERNAL_ONE_SHOT_AUTHORIZATION_RECORD":
        raise ExecuteError("MANIFEST_SELF_HASH_BINDING_DECLARATION_MISMATCH")
    if manifest.get("authorization", {}).get("governance_approval_required") != GOVERNANCE_APPROVAL or manifest.get("authorization", {}).get("final_consent_required") != CONSENT or manifest.get("authorization", {}).get("one_shot") is not True or manifest.get("authorization", {}).get("operator_identity") != "Vicente":
        raise ExecuteError("MANIFEST_AUTHORIZATION_REQUIREMENTS_MISMATCH")
    if manifest.get("project_root") != PROJECT_WIN or manifest.get("scene") != "res://Main.tscn":
        raise ExecuteError("MANIFEST_PROJECT_OR_SCENE_MISMATCH")
    pred = policy.get("immutable_predecessor", {})
    if pred.get("sha256") != D48_SHA or pred.get("status") != "UNCHANGED_BLOCKED":
        raise ExecuteError("D4_8_PREDECESSOR_PIN_OR_STATUS_MISMATCH")
    scope = policy.get("proposed_scope", {})
    for key in ("audio", "ffmpeg", "ffprobe", "mux", "media_output", "production_dispatch", "renderer_release", "batch_id"):
        if scope.get(key) is not False:
            raise ExecuteError(f"POLICY_FORBIDDEN_SCOPE_NOT_FALSE:{key}")
    if policy.get("status") != "DRAFT_NOT_APPROVED_NOT_EFFECTIVE" or policy.get("governance", {}).get("D4_8_V2") != "BLOCKED_UNCHANGED":
        raise ExecuteError("POLICY_DRAFT_GOVERNANCE_MISMATCH")
    if policy.get("proposed_scope", {}).get("editor_import_processes") != 1 or policy.get("proposed_scope", {}).get("challenge_runtime_invocations") != 18 or policy.get("proposed_scope", {}).get("godot_processes_total") != 19 or policy.get("proposed_scope", {}).get("max_processes_per_attempt") != 19:
        raise ExecuteError("POLICY_TOTAL_PROCESS_SCOPE_MISMATCH")
    expected_import = {
        "process_count": 1,
        "argv": ["--headless", "--editor", "--path", PROJECT_WIN, "--import"],
        "timeout_seconds": 300,
        "required_exit_code": 0,
        "required_stderr_bytes": 0,
        "global_script_class_cache": ".godot/global_script_class_cache.cfg",
        "required_global_classes": ["VideoTimeline", "FrameSnapshot", "SimulationResult", "ChallengeRuntimeContext", "UnifiedSocialFrame", "PresentationProfile", "CoordinateMapper"],
    }
    if manifest.get("import_preflight") != expected_import:
        raise ExecuteError("GODOT_EDITOR_IMPORT_PREFLIGHT_MANIFEST_MISMATCH")
    source_dependencies = manifest.get("source_dependency_pins", [])
    if len(source_dependencies) != 12 or len({x.get("path") for x in source_dependencies}) != 12:
        raise ExecuteError("SOURCE_DEPENDENCY_PIN_CARDINALITY_OR_DUPLICATE")
    expected_dependency_paths = {
        "project.godot", "Main.tscn", "core/authoring/ChallengeMigrationAdapter.gd",
        "core/execution/ChallengeTimelineBuilder.gd", "core/authoring/ChallengeTimeLiine.gd",
        "core/authoring/TemporalCore.gd", "core/validation/ChallengeDefinitionValidator.gd",
        "core/presentation/PresentationProfile.gd", "core/validation/PresentationProfileValidator.gd",
        "tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd",
        "tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd", "GeneradorMaestro.gd",
    }
    if {x.get("path") for x in source_dependencies} != expected_dependency_paths:
        raise ExecuteError("SOURCE_DEPENDENCY_PIN_SET_MISMATCH")
    for pin in source_dependencies:
        pinned_path = safe_project_file(project, pin["path"])
        assert_hash(pinned_path, pin["sha256"], pin["bytes"], f"Challenge source dependency {pin['path']}")
    runtime_support = manifest.get("runtime_support", [])
    expected_support = {
        "tools/c11d/d9/c11e_e6_challenge_drill_next_gate_prepare_v1.py",
        "tools/c11d/d9/c11e_e6_challenge_runtime_readback_execute_v1.py",
        "tools/c11d/d9/RUN_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1",
        "tools/c11d/d9/APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1",
    }
    if {x.get("path") for x in runtime_support} != expected_support:
        raise ExecuteError("RUNTIME_SUPPORT_PIN_SET_MISMATCH")
    for pin in runtime_support:
        sp = safe_project_file(project, pin["path"])
        assert_hash(sp, pin["sha256"], pin["bytes"], f"Runtime support pin {pin['path']}")
    if manifest.get("godot", {}).get("path") != GODOT_PATH or manifest.get("godot", {}).get("sha256") != GODOT_SHA or manifest.get("godot", {}).get("bytes") != GODOT_BYTES or manifest.get("godot", {}).get("version") != GODOT_VERSION:
        raise ExecuteError("GODOT_PATH_HASH_SIZE_OR_VERSION_PIN_MISMATCH")
    if manifest.get("process_model") != {"sequential": True, "max_concurrent": 1, "total_godot_processes": 19, "editor_import_processes": 1, "runtime_invocations": 18, "stop_on_first_failure": True, "timeout_seconds_per_process": 300}:
        raise ExecuteError("PROCESS_MODEL_MISMATCH")
    if scope.get("selectors") != CHALLENGE_IDS or scope.get("nested_probes_per_selector") != VARIANTS or scope.get("editor_import_processes") != 1 or scope.get("challenge_runtime_invocations") != 18 or scope.get("godot_processes_total") != 19 or scope.get("max_concurrent_godot_processes") != 1 or scope.get("max_processes_per_attempt") != 19:
        raise ExecuteError("POLICY_SELECTOR_OR_PROCESS_SCOPE_MISMATCH")
    if len(manifest.get("invocations", [])) != 18:
        raise ExecuteError("INVOCATION_COUNT_MISMATCH")
    if manifest.get("runtime_expected_frame_total_across_nested_probes") != 10800:
        raise ExecuteError("RUNTIME_FRAME_TOTAL_MISMATCH")
    expected_forbidden = ["PNG", "JPG", "MP4", "WAV", "PCM", "AAC", "MP3", "AVI", "muxed files", "MovieWriter", "BatchId", "any canonical source mutation", "any C11-C/D4.8 write"]
    expected_allowed = ["one editor-import stdout log", "one editor-import stderr log", "one stdout log per runtime invocation", "one stderr log per runtime invocation", "one JSON process receipt per invocation", "one summary receipt", "sidecars", "compact evidence ZIP", "Godot .godot import/class cache only"]
    if manifest.get("outputs", {}).get("forbidden") != expected_forbidden:
        raise ExecuteError("FORBIDDEN_OUTPUT_SET_MISMATCH")
    if manifest.get("outputs", {}).get("allowed") != expected_allowed:
        raise ExecuteError("ALLOWED_OUTPUT_SET_MISMATCH")
    expected_pairs = [(s, v) for s in CHALLENGE_IDS for v in VARIANTS]
    actual_pairs = [(x.get("smoke18_parent_row"), x.get("probe_variant")) for x in manifest["invocations"]]
    for invocation in manifest["invocations"]:
        config = safe_project_file(project, invocation["canonical_config"]["path"])
        envelope = safe_project_file(project, invocation["envelope"]["path"])
        assert_hash(config, invocation["canonical_config"]["sha256"], invocation["canonical_config"]["bytes"], f"Challenge canonical {invocation['smoke18_parent_row']}")
        assert_hash(envelope, invocation["envelope"]["sha256"], invocation["envelope"]["bytes"], f"Challenge envelope {invocation['ordinal']}")
        sidecar_check(envelope, invocation["envelope"]["sha256"])
        expected_argv = ["--headless", "--path", PROJECT_WIN, "--scene", "res://Main.tscn", "--", "--config=" + windows_project_path(invocation["canonical_config"]["path"]), "--c11e-editorial-envelope=" + windows_project_path(invocation["envelope"]["path"])]
        if invocation.get("argv") != expected_argv:
            raise ExecuteError(f"MANIFEST_ARGV_MISMATCH_PRECONSUMPTION:{invocation.get('ordinal')}")
        for token in ("--write-movie", "--audio-output", "--movie", "--path-to-movie", "--render"):
            if any(token in str(arg) for arg in invocation.get("argv", [])):
                raise ExecuteError(f"FORBIDDEN_ARGV_TOKEN_PRECONSUMPTION:{token}")
    if actual_pairs != expected_pairs or [int(x.get("ordinal", -1)) for x in manifest["invocations"]] != list(range(1, 19)):
        raise ExecuteError("INVOCATION_ORDER_OR_IDENTITY_MISMATCH")
    if auth.get("scope", {}).get("selectors") != CHALLENGE_IDS or auth.get("scope", {}).get("variants") != VARIANTS:
        raise ExecuteError("AUTHORIZATION_SCOPE_MISMATCH")
    if auth.get("scope", {}).get("godot_processes_total") != 19 or auth.get("scope", {}).get("editor_import_processes") != 1 or auth.get("scope", {}).get("challenge_runtime_invocations") != 18 or auth.get("scope", {}).get("max_concurrent_godot_processes") != 1 or auth.get("scope", {}).get("max_processes_per_attempt") != 19:
        raise ExecuteError("AUTHORIZATION_PROCESS_LIMIT_MISMATCH")
    if auth.get("scope", {}).get("release_authority") != "NONE":
        raise ExecuteError("AUTHORIZATION_RELEASE_AUTHORITY_NOT_NONE")
    for flag in ("media_output", "audio", "ffmpeg", "ffprobe", "mux", "production_dispatch", "smoke18", "batch_id"):
        if auth.get("scope", {}).get(flag) is not False:
            raise ExecuteError(f"AUTHORIZATION_MEDIA_SCOPE_MISMATCH:{flag}")
    if auth.get("governance_approval") != GOVERNANCE_APPROVAL:
        raise ExecuteError("AUTHORIZATION_GOVERNANCE_APPROVAL_MISSING")
    if auth.get("approvals", {}).get("d4_8_successor_governance") != GOVERNANCE_APPROVAL:
        raise ExecuteError("AUTHORIZATION_GOVERNANCE_APPROVAL_NOT_PINNED")
    return policy, manifest, auth, policy_sha, manifest_sha

def validate_summary(summary: dict[str, Any], env: dict[str, Any], invocation: dict[str, Any]) -> None:
    total = int(invocation["total_frames"])
    expected_header = union_interval_frames(env, {"title", "subtitle"})
    expected_footer = union_interval_frames(env, {"call_to_action"})
    checks = {
        "schema": "C11E-E4A6-LIVE-CONSUMER-RUNTIME-SUMMARY-V1",
        "status": "PASS_TEST_ONLY",
        "enabled": True,
        "failed": False,
        "envelope_sha256": invocation["envelope"]["sha256"],
        "intent_hash": env["intent_hash"],
        "frames_seen": total,
        "mount_count": 1,
        "header_d_owner_frames": expected_header,
        "footer_d_owner_frames": expected_footer,
        "reserved_band_black_frames": total,
        "production_dispatch": False,
        "renderer_input_emitted": False,
        "media_created": False,
        "release_authority": "NONE",
    }
    for key, expected in checks.items():
        if summary.get(key) != expected:
            raise ExecuteError(f"RUNTIME_SUMMARY_MISMATCH:{key}:EXPECTED={expected!r}:ACTUAL={summary.get(key)!r}")
    cta_phase_frames = int(invocation.get("phase_frames", {}).get("CTA", {}).get("duration", 0))
    expected_native_cta_owner_frames = max(0, cta_phase_frames - expected_footer)
    if summary.get("native_cta_owner_frames") != expected_native_cta_owner_frames:
        raise ExecuteError(f"NATIVE_CTA_OWNER_FRAME_COUNT_MISMATCH:EXPECTED={expected_native_cta_owner_frames}:ACTUAL={summary.get('native_cta_owner_frames')}")
    if summary.get("reserved_band_policy") != "OPAQUE_BLACK_ALWAYS_WHILE_D_ENVELOPE_ENABLED":
        raise ExecuteError("RESERVED_BAND_POLICY_MISMATCH")

def run(project: Path, policy_path: Path, manifest_path: Path, auth_path: Path, godot_path: Path) -> Path:
    # Revalidate the full source/evidence closure immediately before consuming authorization.
    collected = collect(project)
    policy, manifest, auth, policy_sha, manifest_sha = validate_auth(project, policy_path, manifest_path, auth_path)
    if manifest.get("invocations") != collected.get("challenge_invocations"):
        raise ExecuteError("MANIFEST_INVOCATIONS_DO_NOT_MATCH_CURRENT_REHASHED_EVIDENCE")
    if manifest.get("source_dependency_pins") != collected.get("challenge_dependencies"):
        raise ExecuteError("MANIFEST_SOURCE_DEPENDENCY_PINS_DO_NOT_MATCH_CURRENT_REHASHED_EVIDENCE")
    godot = godot_path.resolve()
    if not godot.is_file() or godot.stat().st_size != GODOT_BYTES or sha256(godot) != GODOT_SHA:
        raise ExecuteError("PINNED_GODOT_EXECUTABLE_MISSING_OR_HASH_MISMATCH")

    consumed_auth_marker = auth_path.parent / "AUTHORIZATION_CONSUMED_ONCE.json"
    if consumed_auth_marker.exists():
        raise ExecuteError("AUTHORIZATION_ALREADY_CONSUMED_DO_NOT_RETRY")
    parent = project / "artifacts/tests/c11e/e6_challenge_runtime_readback"
    parent.mkdir(parents=True, exist_ok=True)
    run_id = "E6CHALLENGERB_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + hashlib.sha256(os.urandom(32)).hexdigest()[:8].upper()
    run_root = parent / run_id
    run_root.mkdir(exist_ok=False)

    consumed_marker = run_root / "AUTHORIZATION_CONSUMED_ONCE.json"
    marker = {
        "schema": "C11E-E6-CHALLENGE-RUNTIME-READBACK-CONSUMED-V1",
        "run_id": run_id, "authorization_sha256": sha256(auth_path),
        "policy_sha256": policy_sha, "manifest_sha256": manifest_sha,
        "one_shot": True, "consumed_before_first_godot_process": True,
        "artifact_scan_exclusion": manifest["artifact_scan_exclusion"],
    }
    json_write_new(consumed_marker, marker)
    # Separate one-shot marker beside the authorization prevents reusing the same record in a later run.
    json_write_new(consumed_auth_marker, marker)
    # Copy authorization to run root for immutable audit lineage; the source record is not modified.
    auth_copy_sha = json_write_new(run_root / "AUTHORIZATION_RECORD_COPY.json", auth)
    summary_rows: list[dict[str, Any]] = []
    errors: list[str] = []
    import_receipt: dict[str, Any] = {"status": "NOT_RUN"}
    import_stdout_path = run_root / "00_GODOT_EDITOR_IMPORT.stdout.log"
    import_stderr_path = run_root / "00_GODOT_EDITOR_IMPORT.stderr.log"
    import_argv = [str(godot)] + list(manifest["import_preflight"]["argv"])
    import_start = time.monotonic()
    try:
        with import_stdout_path.open("xb") as out, import_stderr_path.open("xb") as err:
            import_proc = subprocess.Popen(import_argv, cwd=str(project), stdout=out, stderr=err, shell=False)
            try:
                import_code = import_proc.wait(timeout=300)
            except subprocess.TimeoutExpired:
                import_proc.kill(); import_proc.wait()
                errors.append("GODOT_EDITOR_IMPORT_TIMEOUT")
                import_code = -9
    except Exception as exc:
        errors.append(f"GODOT_EDITOR_IMPORT_START_FAILED:{type(exc).__name__}:{exc}")
        import_code = -1
    import_elapsed = round(time.monotonic() - import_start, 3)
    import_stdout_text = import_stdout_path.read_text(encoding="utf-8", errors="replace") if import_stdout_path.exists() else ""
    import_stderr_text = import_stderr_path.read_text(encoding="utf-8", errors="replace") if import_stderr_path.exists() else ""
    class_cache_rel = str(manifest["import_preflight"]["global_script_class_cache"])
    class_cache = project / Path(class_cache_rel)
    required_classes = list(manifest["import_preflight"]["required_global_classes"])
    cache_text = class_cache.read_text(encoding="utf-8", errors="replace") if class_cache.is_file() else ""
    missing_classes = [name for name in required_classes if name not in cache_text]
    if import_code != 0:
        errors.append(f"GODOT_EDITOR_IMPORT_EXIT_NONZERO:{import_code}")
    if import_stderr_path.exists() and import_stderr_path.stat().st_size != 0:
        errors.append("GODOT_EDITOR_IMPORT_STDERR_NOT_EMPTY")
    if re.search(r"(?im)SCRIPT ERROR|Parse Error|ERROR:", import_stdout_text + "\n" + import_stderr_text):
        errors.append("GODOT_EDITOR_IMPORT_ERROR_MARKER")
    if not class_cache.is_file() or class_cache.stat().st_size <= 0 or missing_classes:
        errors.append("GODOT_GLOBAL_SCRIPT_CLASS_CACHE_INVALID:" + ",".join(missing_classes))
    if not errors:
        import_receipt = {
            "status": "PASS_TEST_ONLY",
            "argv": import_argv,
            "exit_code": import_code,
            "elapsed_seconds": import_elapsed,
            "stdout_path": import_stdout_path.name,
            "stdout_sha256": sha256(import_stdout_path),
            "stderr_path": import_stderr_path.name,
            "stderr_sha256": sha256(import_stderr_path),
            "stderr_bytes": import_stderr_path.stat().st_size,
            "class_cache_path": class_cache_rel,
            "class_cache_bytes": class_cache.stat().st_size,
            "class_cache_sha256": sha256(class_cache),
            "required_global_classes": required_classes,
            "missing_global_classes": missing_classes,
            "artifact_scan_exclusion": manifest["artifact_scan_exclusion"],
        }
        print("GODOT_EDITOR_IMPORT=PASS; GLOBAL_SCRIPT_CLASS_CACHE=PASS/7_CLASSES")

    for invocation in (manifest["invocations"] if not errors else []):
        ordinal = int(invocation["ordinal"])
        prefix = f"{ordinal:02d}_{invocation['smoke18_parent_row']}_{invocation['probe_variant']}"
        stdout_path = run_root / (prefix + ".stdout.log")
        stderr_path = run_root / (prefix + ".stderr.log")
        config = project / Path(invocation["canonical_config"]["path"])
        envelope = project / Path(invocation["envelope"]["path"])
        if config.stat().st_size != invocation["canonical_config"]["bytes"] or sha256(config) != invocation["canonical_config"]["sha256"] or envelope.stat().st_size != invocation["envelope"]["bytes"] or sha256(envelope) != invocation["envelope"]["sha256"]:
            errors.append(f"INPUT_PIN_CHANGED_BEFORE_LAUNCH:{prefix}")
            break
        try:
            sidecar_check(envelope, invocation["envelope"]["sha256"])
        except Exception as exc:
            errors.append(f"ENVELOPE_SIDECAR_CHANGED_BEFORE_LAUNCH:{prefix}:{exc}")
            break
        argv = [
            str(godot), "--headless", "--path", str(project), "--scene", "res://Main.tscn", "--",
            "--config=" + str(config), "--c11e-editorial-envelope=" + str(envelope),
        ]
        if invocation.get("argv") != ["--headless", "--path", PROJECT_WIN, "--scene", "res://Main.tscn", "--", "--config=" + windows_project_path(invocation["canonical_config"]["path"]), "--c11e-editorial-envelope=" + windows_project_path(invocation["envelope"]["path"])]:
            errors.append(f"MANIFEST_ARGV_MISMATCH:{prefix}")
            break
        forbidden = ("--write-movie", "--audio-output", "--movie", "--path-to-movie", "--render")
        if any(any(token in arg for token in forbidden) for arg in argv):
            errors.append(f"FORBIDDEN_MEDIA_ARGUMENT:{prefix}")
            break
        start = time.monotonic()
        try:
            with stdout_path.open("xb") as out, stderr_path.open("xb") as err:
                proc = subprocess.Popen(argv, cwd=str(project), stdout=out, stderr=err, shell=False)
                try:
                    code = proc.wait(timeout=300)
                except subprocess.TimeoutExpired:
                    proc.kill(); proc.wait()
                    errors.append(f"GODOT_TIMEOUT:{prefix}")
                    break
        except Exception as exc:
            errors.append(f"GODOT_PROCESS_START_FAILED:{prefix}:{type(exc).__name__}:{exc}")
            break
        elapsed = round(time.monotonic() - start, 3)
        stdout_text = stdout_path.read_text(encoding="utf-8", errors="replace")
        stderr_text = stderr_path.read_text(encoding="utf-8", errors="replace")
        marker_matches = re.findall(re.escape(SUMMARY_MARKER) + r"(\{[^\r\n]*\})", stdout_text)
        if code != 0:
            errors.append(f"GODOT_EXIT_NONZERO:{prefix}:{code}")
            break
        if re.search(r"(?im)SCRIPT ERROR|Parse Error|ERROR:|C11E_E4A6_LIVE_CONSUMER_FAILED", stdout_text + "\n" + stderr_text):
            errors.append(f"GODOT_ERROR_MARKER:{prefix}")
            break
        if len(marker_matches) != 1:
            errors.append(f"RUNTIME_SUMMARY_CARDINALITY:{prefix}:{len(marker_matches)}")
            break
        try:
            runtime_summary = json.loads(marker_matches[0])
        except Exception as exc:
            errors.append(f"RUNTIME_SUMMARY_JSON_INVALID:{prefix}:{exc}")
            break
        key = (invocation["smoke18_parent_row"], invocation["probe_variant"])
        envelope_json = read_json(project / Path(invocation["envelope"]["path"]))
        try:
            validate_summary(runtime_summary, envelope_json, invocation)
        except Exception as exc:
            errors.append(f"RUNTIME_SUMMARY_REJECTED:{prefix}:{exc}")
            break
        row_receipt = {
            "ordinal": ordinal, "selector": key[0], "variant": key[1],
            "exit_code": code, "elapsed_seconds": elapsed,
            "stdout_path": stdout_path.name, "stdout_sha256": sha256(stdout_path),
            "stderr_path": stderr_path.name, "stderr_sha256": sha256(stderr_path),
            "runtime_summary": runtime_summary,
            "status": "PASS_TEST_ONLY",
        }
        summary_rows.append(row_receipt)
        print(f"CHALLENGE_RUNTIME_READBACK=PASS/{prefix}; FRAMES={invocation['total_frames']}; MOUNT=1")

    final_status = "PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY" if not errors and len(summary_rows) == 18 else "FAIL_CHALLENGE_RUNTIME_READBACK_TEST_ONLY"
    # Rehash evidence and protected authorities after the runtime group.
    try:
        collect(project)
        if sha256(project / "release/C11C_FREEZE_PACKAGE_MANIFEST.json") != C11C_SHA or sha256(project / "definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json") != D48_SHA:
            errors.append("PROTECTED_AUTHORITY_POSTIMAGE_MISMATCH")
            final_status = "FAIL_CHALLENGE_RUNTIME_READBACK_TEST_ONLY"
        if protected_path_state(project) != auth.get("protected_baseline_path_snapshot"):
            errors.append("PROTECTED_BASELINE_PATH_POSTIMAGE_MISMATCH")
            final_status = "FAIL_CHALLENGE_RUNTIME_READBACK_TEST_ONLY"
    except Exception as exc:
        errors.append(f"POST_RUN_SOURCE_RECONCILIATION_FAILED:{exc}")
        final_status = "FAIL_CHALLENGE_RUNTIME_READBACK_TEST_ONLY"

    report = {
        "schema": "C11E-E6-CHALLENGE-RUNTIME-READBACK-REPORT-V1",
        "run_id": run_id, "status": final_status,
        "authorization_sha256": sha256(auth_path), "authorization_copy_sha256": auth_copy_sha,
        "policy_sha256": policy_sha, "manifest_sha256": manifest_sha,
        "godot": {"path": str(godot), "bytes": godot.stat().st_size, "sha256": GODOT_SHA, "version": GODOT_VERSION},
        "artifact_scan_exclusion": manifest.get("artifact_scan_exclusion"),
        "godot_processes_planned_total": 19, "godot_processes_completed_total": (1 if import_receipt.get("status") == "PASS_TEST_ONLY" else 0) + len(summary_rows),
        "editor_import_processes_planned": 1, "editor_import_receipt": import_receipt,
        "runtime_processes_planned": 18, "runtime_processes_completed": len(summary_rows), "max_concurrent_processes": 1,
        "nested_probe_rows": summary_rows, "errors": errors,
        "media_outputs_created": 0, "audio_generated": False, "ffmpeg_invoked": False, "ffprobe_invoked": False, "mux_invoked": False,
        "production_dispatch": False, "renderer_input_emitted": False, "new_batch_id_consumed": False,
        "d4_8_v2": "BLOCKED_UNCHANGED", "smoke18": False, "e6_accepted": 0, "release_authority": "NONE",
        "source_mutation": "NONE", "godot_project_cache_may_be_written": ".godot only; no canonical source files",
    }
    report_path = run_root / "C11E_E6_CHALLENGE_RUNTIME_READBACK_REPORT_V1.json"
    report_sha = json_write_new(report_path, report)
    (run_root / "C11E_E6_CHALLENGE_RUNTIME_READBACK_REPORT_V1.json.sha256").write_text(f"{report_sha}  {report_path.name}\n", encoding="ascii")
    receipt = {"schema":"C11E-E6-CHALLENGE-RUNTIME-READBACK-RECEIPT-V1","run_id":run_id,"status":final_status,"report_path":report_path.name,"report_sha256":report_sha,"authorization_sha256":sha256(auth_path),"processes_completed":len(summary_rows),"e6_accepted":0,"release_authority":"NONE"}
    receipt_path = run_root / "C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json"
    receipt_sha = json_write_new(receipt_path, receipt)
    (run_root / "C11E_E6_CHALLENGE_RUNTIME_READBACK_RECEIPT_V1.json.sha256").write_text(f"{receipt_sha}  {receipt_path.name}\n", encoding="ascii")
    zip_path = run_root / (run_id + "_EVIDENCE.zip")
    with zipfile.ZipFile(zip_path, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in sorted(run_root.iterdir()):
            if p.is_file() and p != zip_path and p.name != "AUTHORIZATION_CONSUMED_ONCE.json":
                zf.write(p, p.name)
    zip_sha = sha256(zip_path)
    (run_root / (zip_path.name + ".sha256")).write_text(f"{zip_sha}  {zip_path.name}\n", encoding="ascii")
    print(f"CHALLENGE_RUNTIME_STATUS={final_status}; EDITOR_IMPORT={import_receipt.get('status')}; RUNTIME_PROBES={len(summary_rows)}/18; GODOT_PROCESSES={(1 if import_receipt.get('status') == 'PASS_TEST_ONLY' else 0) + len(summary_rows)}/19")
    print(f"CHALLENGE_RUNTIME_REPORT={report_path}")
    print(f"CHALLENGE_RUNTIME_REPORT_SHA256={report_sha}")
    print(f"CHALLENGE_RUNTIME_EVIDENCE_ZIP={zip_path}")
    print(f"CHALLENGE_RUNTIME_EVIDENCE_ZIP_SHA256={zip_sha}")
    print("AUDIO=0; FFMPEG=0; FFPROBE=0; MUX=0; MEDIA=0; SMOKE18=FALSE; E6_ACCEPTED=0; RELEASE_AUTHORITY=NONE")
    if errors or len(summary_rows) != 18:
        raise ExecuteError("ONE_SHOT_RUNTIME_FAILED; PRESERVE_OUTPUTS; DO_NOT_RETRY_AUTHORIZATION")
    return run_root

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-root", required=True)
    ap.add_argument("--policy", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--authorization", required=True)
    ap.add_argument("--godot", default=GODOT_PATH)
    args = ap.parse_args()
    root = Path(args.project_root).resolve()
    try:
        run(root, Path(args.policy), Path(args.manifest), Path(args.authorization), Path(args.godot))
    except Exception as exc:
        print(f"CHALLENGE_RUNTIME_EXECUTION_FAILED={type(exc).__name__}:{exc}", file=sys.stderr)
        return 3
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
