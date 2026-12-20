#!/usr/bin/env python3
"""C11DE H2 shared family route resolver — PREPARE_ONLY, no runtime dispatch.

This additive module resolves a sealed C11-E E1 intent to one of the existing
family adapters. It is intentionally not wired into the existing GUI or CLI
entrypoints: doing so requires a source replacement to the shared E1 service
and the operator's separate approval. Neither route planning nor this module
invokes a family adapter, renderer, process, media writer, D3, audio or mux.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

SCHEMA = "C11DE-FAMILY-DISPATCH-PLAN-H2-V1"
EXPECTED_E1_SERVICE_SHA256 = "e5dbf9baa72d4c066ff8ba24006df954700d72a5b0f11f9f88aec653e84dce87"
EXPECTED_P09_V3_SHA256 = "89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae"

# All hashes below came from the H1/R3 package or the active-checkout snapshot
# staged for this work. They are source pins, not proof that the files remain
# identical in the operator's live checkout. Every call rehashes them.
ROUTES: dict[str, dict[str, Any]] = {
    "challenges": {
        "adapter_id": "C11DE_H1_V2_CHALLENGE_FACTORY",
        "route_status": "EXISTING_ADAPTER_PREPARE_ONLY",
        "prepare_entrypoint": "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py",
        "prepare_entrypoint_sha256": "2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c",
        "supporting_sources": [
            {
                "path": "tools/c11d/d9/c11e_e4a6_challenge_live_editorial_envelope.py",
                "sha256": "5d17a5a1db21ae7bd89c0599233ae58d8a86eb89142415d8a211664e0d5c2a41",
            }
        ],
        "selector_field": "variant_id",
        "runtime_path": "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1",
        "runtime_requires_separate_sha_bound_authorization": True,
        "audio_mux_enabled_here": False,
        "runtime_dispatch_enabled": False,
    },
    "visual_loops": {
        "adapter_id": "C11DE_LSEQ_P09_LOOP_VISUAL_PIPELINE",
        "route_status": "EXISTING_ADAPTER_PREPARE_ONLY",
        "prepare_entrypoint": "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_8.py",
        "prepare_entrypoint_sha256": "2325a6cf14f1b322126bddc2b2f812fd9d402d2269fed93e97d050ec414d44d3",
        "supporting_sources": [
            {
                "path": "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py",
                "sha256": "91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889",
            },
            {
                "path": "tools/c11d/d9/c11e_e6_loop_full_timebase_sequence_v1.py",
                "sha256": "1a4fe1dd0f5de3c53e5b6eebedb3f1ad9c222aad79a912e4aba530891535c4d3",
            },
            {
                "path": "tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py",
                "sha256": "4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249",
            },
            {
                "path": "tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py",
                "sha256": EXPECTED_P09_V3_SHA256,
            },
        ],
        "selector_field": "family_id",
        "runtime_path": "LSEQ_DIRECT_CAPTURE + P09_QIMAGE_V3",
        "runtime_requires_separate_sha_bound_authorization": True,
        "audio_mux_enabled_here": False,
        "runtime_dispatch_enabled": False,
    },
    "visual_drills": {
        "adapter_id": "C11DE_E4C_DRILL_VISUAL_QIMAGE_PIPELINE",
        "route_status": "EXISTING_VISUAL_READBACK_PREPARE_ONLY",
        "prepare_entrypoint": "tools/c11d/d9/c11e_e6_drill_full_frame_visual_readback_v1_3_0.py",
        "prepare_entrypoint_sha256": "5f12bf5c14afdde1801195d075a003e15ab1cdbde356b94508ba79f7bb5b4038",
        "supporting_sources": [
            {
                "path": "tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py",
                "sha256": EXPECTED_P09_V3_SHA256,
            },
            {
                "path": "tools/c11d/d9/c11e_e4c_drill_execution.py",
                "sha256": "b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe",
            },
        ],
        "selector_field": "family_id",
        "runtime_path": "EXISTING_E4C_NATIVE_MP4_INPUT + P09_QIMAGE_V3; final video writer remains H4/H5-bound",
        "runtime_requires_separate_sha_bound_authorization": True,
        "audio_mux_enabled_here": False,
        "runtime_dispatch_enabled": False,
    },
}


class DispatcherError(ValueError):
    """Raised when E1 intent or the pinned family route is invalid."""


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_hash(value: Any) -> str:
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return sha256_bytes(payload)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _project_file(root: Path, relative: str) -> Path:
    posix = PurePosixPath(relative)
    if posix.is_absolute() or ".." in posix.parts or not relative:
        raise DispatcherError(f"UNSAFE_SOURCE_PATH:{relative}")
    path = root.joinpath(*posix.parts)
    if path.is_symlink() or not path.is_file():
        raise DispatcherError(f"SOURCE_FILE_MISSING_OR_REPARSE:{relative}")
    try:
        path.resolve(strict=True).relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise DispatcherError(f"SOURCE_ESCAPES_PROJECT_ROOT:{relative}") from exc
    return path


def verify_route_sources(project_root: Path | str, content_type: str) -> list[dict[str, Any]]:
    root = Path(project_root).resolve(strict=True)
    if content_type not in ROUTES:
        raise DispatcherError(f"UNSUPPORTED_CONTENT_TYPE:{content_type}")
    route = ROUTES[content_type]
    declarations = [
        {"path": "c11c-suite/c11c-producer/c11e_production_service.py", "sha256": EXPECTED_E1_SERVICE_SHA256},
        {"path": route["prepare_entrypoint"], "sha256": route["prepare_entrypoint_sha256"]},
        *route["supporting_sources"],
    ]
    # Collapse duplicate paths while rejecting conflicting declarations.
    by_path: dict[str, str] = {}
    for item in declarations:
        rel, expected = str(item["path"]), str(item["sha256"])
        prior = by_path.get(rel)
        if prior is not None and prior != expected:
            raise DispatcherError(f"CONFLICTING_SOURCE_PIN:{rel}")
        by_path[rel] = expected
    result: list[dict[str, Any]] = []
    for rel, expected in sorted(by_path.items()):
        actual = sha256_file(_project_file(root, rel))
        if actual != expected:
            raise DispatcherError(f"SOURCE_SHA_MISMATCH:{rel}:{actual}:{expected}")
        result.append({"path": rel, "sha256": actual})
    return result


def _selection_key(intent: Mapping[str, Any], route: Mapping[str, Any]) -> str:
    request = intent.get("request")
    if not isinstance(request, Mapping):
        raise DispatcherError("E1_REQUEST_MISSING")
    selection = request.get("selection")
    if not isinstance(selection, Mapping):
        raise DispatcherError("E1_SELECTION_MISSING")
    field = str(route["selector_field"])
    value = selection.get(field)
    if not isinstance(value, str) or not value.strip():
        raise DispatcherError(f"E1_SELECTION_FIELD_MISSING:{field}")
    return value


def resolve_family_dispatch_plan(
    prepared: Mapping[str, Any],
    project_root: Path | str,
) -> dict[str, Any]:
    """Resolve one already-E1-prepared request without invoking any adapter."""
    if not isinstance(prepared, Mapping):
        raise DispatcherError("PREPARED_E1_PAYLOAD_MUST_BE_OBJECT")
    intent = prepared.get("intent")
    if not isinstance(intent, Mapping):
        raise DispatcherError("E1_INTENT_MISSING")
    if intent.get("schema") != "C11-E-PRODUCTION-INTENT-V1":
        raise DispatcherError("E1_SCHEMA_MISMATCH")
    if intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise DispatcherError("E1_INTENT_NOT_PREPARE_ONLY")
    supplied_intent_sha = intent.get("intent_sha256")
    unsigned_intent = dict(intent)
    unsigned_intent.pop("intent_sha256", None)
    if not isinstance(supplied_intent_sha, str) or canonical_hash(unsigned_intent) != supplied_intent_sha:
        raise DispatcherError("E1_INTENT_SELF_HASH_MISMATCH")
    e1_adapter = intent.get("family_adapter")
    if not isinstance(e1_adapter, Mapping) or e1_adapter.get("status") != "NOT_CONNECTED_E1":
        raise DispatcherError("E1_FAMILY_ADAPTER_STATE_NOT_PRESERVED")
    boundary = intent.get("execution_boundary")
    if not isinstance(boundary, Mapping):
        raise DispatcherError("E1_EXECUTION_BOUNDARY_MISSING")
    for field in ("dispatch_authorized", "renderer_input_emitted", "renderer_dispatch_invoked", "renderer_activation", "production_execution", "media_created"):
        if boundary.get(field) is not False:
            raise DispatcherError(f"E1_BOUNDARY_NOT_FAIL_CLOSED:{field}")
    if boundary.get("release_authority") != "NONE" or boundary.get("d4_8") != "BLOCKED":
        raise DispatcherError("E1_RELEASE_OR_D4_8_BOUNDARY_INVALID")

    content_type = intent.get("request", {}).get("content_type") if isinstance(intent.get("request"), Mapping) else None
    if content_type not in ROUTES:
        raise DispatcherError(f"UNSUPPORTED_CONTENT_TYPE:{content_type}")
    route = ROUTES[str(content_type)]
    selection_key = _selection_key(intent, route)
    source_pins = verify_route_sources(project_root, str(content_type))

    # Route identity deliberately excludes request origin and intent hash so a
    # GUI and CLI run of the same request resolve to the same semantic plan.
    semantic_identity = intent.get("identity", {})
    for field in ("request_hash", "editorial_hash", "plan_hash"):
        if not isinstance(semantic_identity.get(field), str) or len(semantic_identity[field]) != 64:
            raise DispatcherError(f"E1_SEMANTIC_IDENTITY_INVALID:{field}")
    plan: dict[str, Any] = {
        "schema": SCHEMA,
        "status": "ROUTE_RESOLVED_PREPARE_ONLY_RUNTIME_HELD",
        "request_id": intent.get("request", {}).get("request_id"),
        "content_type": content_type,
        "selection_key": selection_key,
        "adapter": {
            "adapter_id": route["adapter_id"],
            "route_status": route["route_status"],
            "prepare_entrypoint": route["prepare_entrypoint"],
            "runtime_path": route["runtime_path"],
            "runtime_requires_separate_sha_bound_authorization": route["runtime_requires_separate_sha_bound_authorization"],
        },
        "semantic_identity": {
            "request_hash": semantic_identity["request_hash"],
            "editorial_hash": semantic_identity["editorial_hash"],
            "plan_hash": semantic_identity["plan_hash"],
        },
        "e1_preparation_identity": {
            "intent_sha256": intent.get("intent_sha256"),
            "request_origin": intent.get("request_origin"),
            "family_adapter_status_preserved": e1_adapter.get("status"),
        },
        "source_pins": source_pins,
        "governance": {
            "dispatch_authorized": False,
            "adapter_invoked": False,
            "renderer_input_emitted": False,
            "renderer_dispatch_invoked": False,
            "godot_invoked": False,
            "ffmpeg_invoked": False,
            "ffprobe_invoked": False,
            "d3_invoked": False,
            "audio_generated": False,
            "mux_invoked": False,
            "media_created": False,
            "e1_family_adapter_state_mutated": False,
            "release_authority": "NONE",
        },
    }
    unsigned = dict(plan)
    plan["plan_sha256"] = sha256_bytes(json.dumps(unsigned, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))
    return plan


def validate_gui_cli_parity(gui_plan: Mapping[str, Any], cli_plan: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(gui_plan, Mapping) or not isinstance(cli_plan, Mapping):
        raise DispatcherError("GUI_CLI_DISPATCH_PLANS_MUST_BE_OBJECTS")
    for key in ("schema", "content_type", "selection_key", "adapter", "semantic_identity", "source_pins", "governance"):
        if gui_plan.get(key) != cli_plan.get(key):
            raise DispatcherError(f"GUI_CLI_ROUTE_PARITY_MISMATCH:{key}")
    if gui_plan.get("governance", {}).get("dispatch_authorized") is not False:
        raise DispatcherError("GUI_ROUTE_PLAN_CROSSED_RUNTIME_BOUNDARY")
    if cli_plan.get("governance", {}).get("dispatch_authorized") is not False:
        raise DispatcherError("CLI_ROUTE_PLAN_CROSSED_RUNTIME_BOUNDARY")
    return {
        "status": "PASS_H2_GUI_CLI_ROUTE_PARITY_PREPARE_ONLY",
        "semantic_route_equal": True,
        "gui_request_origin": gui_plan.get("e1_preparation_identity", {}).get("request_origin"),
        "cli_request_origin": cli_plan.get("e1_preparation_identity", {}).get("request_origin"),
        "runtime_invocations": 0,
        "media_created": False,
        "release_authority": "NONE",
    }


def prepare_family_route(raw_request: Mapping[str, Any], project_root: Path | str, *, origin: str = "CLI") -> dict[str, Any]:
    """Standalone shared facade for test/CLI use; existing GUI still needs wiring."""
    root = Path(project_root).resolve(strict=True)
    service_path = _project_file(root, "c11c-suite/c11c-producer/c11e_production_service.py")
    spec = importlib.util.spec_from_file_location("c11de_h2_shared_e1_service", service_path)
    if spec is None or spec.loader is None:
        raise DispatcherError("E1_SERVICE_IMPORT_FAILED")
    service = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = service
    spec.loader.exec_module(service)
    prepared = service.prepare_c11e_production_intent(raw_request, root, request_origin=origin)
    validation = service.validate_c11e_production_intent(prepared["intent"], root)
    if validation.get("status") != "PASS_E1_PREPARATION_ONLY":
        raise DispatcherError("E1_INTENT_VALIDATION_FAILED")
    route = resolve_family_dispatch_plan(prepared, root)
    return {"prepared": prepared, "validation": validation, "route_plan": route}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--request", required=True, help="Canonical D9.9 request JSON")
    parser.add_argument("--origin", choices=("GUI", "CLI", "API", "TEST"), default="CLI")
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        raw = json.loads(Path(args.request).read_text(encoding="utf-8-sig"))
        result = prepare_family_route(raw, args.project_root, origin=args.origin)
        output = json.dumps({"schema": "C11DE-H2-CLI-RESULT-V1", "status": "PASS_H2_ROUTE_PREPARE_ONLY", "validation": result["validation"], "route_plan": result["route_plan"]}, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        target = Path(args.output).resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise DispatcherError("OUTPUT_EXISTS_OVERWRITE_DENIED")
        target.write_text(output, encoding="utf-8")
        print("H2_ROUTE_PLAN=PASS_PREPARE_ONLY")
        print("H2_ADAPTER_INVOKED=0;RUNTIME=0;MEDIA=0")
        print("H2_OUTPUT=" + str(target))
        return 0
    except Exception as exc:
        print(f"H2_DISPATCHER_ERROR={type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
