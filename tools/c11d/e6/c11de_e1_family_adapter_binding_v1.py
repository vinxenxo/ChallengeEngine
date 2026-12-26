#!/usr/bin/env python3
"""Versioned E1 family-adapter binding contract — PREPARE_ONLY.

This module creates and validates a declarative, hash-sealed binding between an
already-prepared E1 intent and an existing family adapter source set. It never
imports or invokes an adapter, launcher, renderer, media writer, D3, FFmpeg,
FFprobe, Godot, audio pipeline, or muxer.

Integration status: CANDIDATE_ONLY_NOT_INSTALLED. A separately authorized,
versioned E1 service source successor must call build_family_adapter_binding()
inside the existing E1 service. The sealed E1 intent's historical
family_adapter.status remains NOT_CONNECTED_E1; this binding is an adjacent
result record, not an in-place mutation of the signed intent.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path, PurePosixPath
from typing import Any

SCHEMA = "C11DE-E1-FAMILY-ADAPTER-BINDING-V1"
SUPPORTED = ("challenges", "visual_loops", "visual_drills")

# These source pins are grounded in the 2026-12-23 baseline snapshot and the
# H2 route registry. Every call re-reads the live project files before binding.
ROUTES: dict[str, dict[str, Any]] = {
    "challenges": {
        "adapter_id": "C11DE_H1_V2_CHALLENGE_FACTORY",
        "route_status": "EXISTING_ADAPTER_PREPARE_ONLY",
        "target_gate": "E2",
        "selector_field": "variant_id",
        "prepare_entrypoint": "tools/c11d/e6/c11de_challenge_c_factory_h1_v2.py",
        "prepare_entrypoint_sha256": "2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c",
        "runtime_path": "C11C_CHALLENGE_LAUNCHER_DERIVED_H1_V2.ps1",
        "supporting_sources": [
            {
                "path": "tools/c11d/d9/c11e_e4a6_challenge_live_editorial_envelope.py",
                "sha256": "5d17a5a1db21ae7bd89c0599233ae58d8a86eb89142415d8a211664e0d5c2a41",
            }
        ],
        "preparation_reference_field": None,
        "audio_mux_enabled_here": False,
    },
    "visual_loops": {
        "adapter_id": "C11DE_LSEQ_P09_LOOP_VISUAL_PIPELINE",
        "route_status": "EXISTING_ADAPTER_PREPARE_ONLY",
        "target_gate": "E4",
        "selector_field": "family_id",
        "prepare_entrypoint": "tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_8.py",
        "prepare_entrypoint_sha256": "2325a6cf14f1b322126bddc2b2f812fd9d402d2269fed93e97d050ec414d44d3",
        "runtime_path": "LSEQ_DIRECT_SOURCE_FRAMES + P09_QIMAGE_V3",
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
                "sha256": "89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae",
            },
        ],
        "preparation_reference_field": "preparation_sha256",
        "audio_mux_enabled_here": False,
    },
    "visual_drills": {
        "adapter_id": "C11DE_E4C_DRILL_VISUAL_QIMAGE_PIPELINE",
        "route_status": "EXISTING_VISUAL_READBACK_PREPARE_ONLY",
        "target_gate": "E4",
        "selector_field": "family_id",
        "prepare_entrypoint": "tools/c11d/d9/c11e_e6_drill_full_frame_visual_readback_v1_3_0.py",
        "prepare_entrypoint_sha256": "5f12bf5c14afdde1801195d075a003e15ab1cdbde356b94508ba79f7bb5b4038",
        "runtime_path": "EXISTING_DRILL_VISUAL_READBACK + P09_QIMAGE_V3 + H4_SILENT_RAWVIDEO_SINK_PENDING_INSTALL",
        "supporting_sources": [
            {
                "path": "tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py",
                "sha256": "89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae",
            }
        ],
        "preparation_reference_field": "preparation_sha256",
        "audio_mux_enabled_here": False,
        "excluded_execution_source": {
            "path": "tools/c11d/d9/c11e_e4c_drill_execution.py",
            "reason": "FULL_E4C_AV_EXECUTOR_EXCLUDED_FROM_D9_VISUAL_ONLY_BINDING",
        },
    },
}

# Existing service's own H2 route resolver remains frozen and unchanged. This
# successor is independently versioned and does not import it, avoiding the
# H2 resolver's historical pin to the previous E1 service source hash.


class FamilyAdapterBindingError(ValueError):
    """Raised when E1 intent, family route, or pinned source identity is invalid."""


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value, key=lambda item: str(item))}
    if isinstance(value, (list, tuple)):
        return [_canonical(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def canonical_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_project_file(root: Path, relative: str) -> Path:
    posix = PurePosixPath(relative)
    if not relative or posix.is_absolute() or ".." in posix.parts or "\\" in relative:
        raise FamilyAdapterBindingError(f"UNSAFE_SOURCE_PATH:{relative}")
    candidate = root.joinpath(*posix.parts)
    current = root
    for part in posix.parts:
        current = current / part
        if current.is_symlink():
            raise FamilyAdapterBindingError(f"SOURCE_REPARSE_POINT_REFUSED:{relative}")
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (ValueError, FileNotFoundError) as exc:
        raise FamilyAdapterBindingError(f"SOURCE_MISSING_OR_ESCAPES_ROOT:{relative}") from exc
    if not resolved.is_file():
        raise FamilyAdapterBindingError(f"SOURCE_NOT_REGULAR_FILE:{relative}")
    return resolved


def _verify_route_sources(root: Path, content_type: str) -> list[dict[str, str]]:
    route = ROUTES[content_type]
    declarations = [
        {"path": route["prepare_entrypoint"], "sha256": route["prepare_entrypoint_sha256"]},
        *route["supporting_sources"],
    ]
    by_path: dict[str, str] = {}
    for row in declarations:
        relative, expected = str(row["path"]), str(row["sha256"])
        previous = by_path.get(relative)
        if previous is not None and previous != expected:
            raise FamilyAdapterBindingError(f"CONFLICTING_SOURCE_PIN:{relative}")
        if len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
            raise FamilyAdapterBindingError(f"MALFORMED_SOURCE_PIN:{relative}")
        by_path[relative] = expected
    result: list[dict[str, str]] = []
    for relative, expected in sorted(by_path.items()):
        actual = sha256_file(_safe_project_file(root, relative))
        if actual != expected:
            raise FamilyAdapterBindingError(f"SOURCE_SHA_MISMATCH:{relative}:{actual}:{expected}")
        result.append({"path": relative, "sha256": actual})
    return result


def _validate_intent(intent: Mapping[str, Any]) -> tuple[str, Mapping[str, Any], Mapping[str, Any]]:
    if not isinstance(intent, Mapping):
        raise FamilyAdapterBindingError("E1_INTENT_MUST_BE_OBJECT")
    if intent.get("schema") != "C11-E-PRODUCTION-INTENT-V1":
        raise FamilyAdapterBindingError("E1_SCHEMA_MISMATCH")
    if intent.get("status") != "PREPARED_E1_NOT_DISPATCHED":
        raise FamilyAdapterBindingError("E1_INTENT_NOT_PREPARE_ONLY")
    supplied = intent.get("intent_sha256")
    unsigned = dict(intent)
    unsigned.pop("intent_sha256", None)
    if not isinstance(supplied, str) or canonical_hash(unsigned) != supplied:
        raise FamilyAdapterBindingError("E1_INTENT_SELF_HASH_MISMATCH")
    request = intent.get("request")
    if not isinstance(request, Mapping):
        raise FamilyAdapterBindingError("E1_REQUEST_MISSING")
    content_type = request.get("content_type")
    if content_type not in ROUTES:
        raise FamilyAdapterBindingError(f"UNSUPPORTED_CONTENT_TYPE:{content_type}")
    selection = request.get("selection")
    if not isinstance(selection, Mapping) or selection.get("content_type") != content_type:
        raise FamilyAdapterBindingError("E1_SELECTION_MISSING_OR_FAMILY_MISMATCH")
    adapter = intent.get("family_adapter")
    if not isinstance(adapter, Mapping):
        raise FamilyAdapterBindingError("E1_FAMILY_ADAPTER_MISSING")
    route = ROUTES[str(content_type)]
    if adapter.get("status") != "NOT_CONNECTED_E1":
        raise FamilyAdapterBindingError("E1_SIGNED_ADAPTER_STATE_MUST_REMAIN_NOT_CONNECTED")
    if adapter.get("adapter_id") != f"c11e_{content_type}_adapter":
        raise FamilyAdapterBindingError("E1_FAMILY_ADAPTER_ID_MISMATCH")
    if adapter.get("target_gate") != route["target_gate"] or adapter.get("renderer_input_emitted") is not False:
        raise FamilyAdapterBindingError("E1_FAMILY_ADAPTER_GATE_OR_BOUNDARY_MISMATCH")
    boundary = intent.get("execution_boundary")
    if not isinstance(boundary, Mapping):
        raise FamilyAdapterBindingError("E1_EXECUTION_BOUNDARY_MISSING")
    required_false = (
        "dispatch_authorized", "renderer_input_emitted", "renderer_dispatch_invoked",
        "renderer_activation", "production_execution", "media_created",
    )
    for field in required_false:
        if boundary.get(field) is not False:
            raise FamilyAdapterBindingError(f"E1_BOUNDARY_NOT_FAIL_CLOSED:{field}")
    if boundary.get("d4_8") != "BLOCKED" or boundary.get("release_authority") != "NONE":
        raise FamilyAdapterBindingError("E1_GOVERNANCE_BOUNDARY_INVALID")
    identity = intent.get("identity")
    if not isinstance(identity, Mapping):
        raise FamilyAdapterBindingError("E1_IDENTITY_MISSING")
    for field in ("request_hash", "editorial_hash", "plan_hash"):
        value = identity.get(field)
        if not isinstance(value, str) or len(value) != 64 or any(ch not in "0123456789abcdef" for ch in value):
            raise FamilyAdapterBindingError(f"E1_SEMANTIC_IDENTITY_INVALID:{field}")
    selector_field = route["selector_field"]
    selector = selection.get(selector_field)
    if not isinstance(selector, str) or not selector.strip():
        raise FamilyAdapterBindingError(f"E1_SELECTOR_MISSING:{selector_field}")
    return str(content_type), request, selection


def _family_preparation_reference(intent: Mapping[str, Any], content_type: str) -> dict[str, Any]:
    preparation = intent.get("d9_boundary_preparation")
    if content_type == "challenges":
        if preparation is not None:
            raise FamilyAdapterBindingError("CHALLENGE_MUST_NOT_INHERIT_LOOP_OR_DRILL_BOUNDARY_PREPARATION")
        return {
            "status": "H1_V2_PREPARE_ONLY_REQUIRED_AS_SEPARATE_FAMILY_GATE",
            "preparation_sha256": None,
            "consumed_by_binding": False,
        }
    if not isinstance(preparation, Mapping):
        raise FamilyAdapterBindingError(f"{content_type.upper()}_D9_BOUNDARY_PREPARATION_MISSING")
    expected_schema = (
        "C11E-E4B-SHARED-LOOP-BOUNDARY-PREPARATION-V1"
        if content_type == "visual_loops"
        else "C11E-E4C-SHARED-DRILL-BOUNDARY-PREPARATION-V1"
    )
    if preparation.get("schema") != expected_schema:
        raise FamilyAdapterBindingError(f"{content_type.upper()}_PREPARATION_SCHEMA_MISMATCH")
    prep_sha = preparation.get("preparation_sha256")
    unsigned = {key: value for key, value in preparation.items() if key != "preparation_sha256"}
    if not isinstance(prep_sha, str) or canonical_hash(unsigned) != prep_sha:
        raise FamilyAdapterBindingError(f"{content_type.upper()}_PREPARATION_SELF_HASH_MISMATCH")
    # The binding records identity only; it does not materialize or execute the
    # family preparation. Family-specific validator remains owned by E1.
    return {
        "status": "EXISTING_E1_FAMILY_PREPARATION_IDENTITY_LINKED",
        "preparation_sha256": prep_sha,
        "consumed_by_binding": False,
    }


def build_family_adapter_binding(intent: Mapping[str, Any], project_root: Path | str) -> dict[str, Any]:
    """Create a sealed PREPARE_ONLY adapter binding from an E1 intent."""
    content_type, request, selection = _validate_intent(intent)
    root = Path(project_root).resolve(strict=True)
    route = ROUTES[content_type]
    source_pins = _verify_route_sources(root, content_type)
    selector_field = route["selector_field"]
    semantic_identity = intent["identity"]
    binding: dict[str, Any] = {
        "schema": SCHEMA,
        "schema_version": "1.0",
        "status": "FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED",
        "request_id": request.get("request_id"),
        "content_type": content_type,
        "selection": {"field": selector_field, "value": selection[selector_field]},
        "adapter": {
            "adapter_id": route["adapter_id"],
            "route_status": route["route_status"],
            "target_gate": route["target_gate"],
            "prepare_entrypoint": route["prepare_entrypoint"],
            "entrypoint_activation_status": "DECLARATIVE_REFERENCE_ONLY_NOT_INVOKED",
            "family_binding_may_invoke_entrypoint": False,
            "runtime_path": route["runtime_path"],
            "runtime_requires_separate_sha_bound_authorization": True,
        },
        "semantic_identity": {
            "request_hash": semantic_identity["request_hash"],
            "editorial_hash": semantic_identity["editorial_hash"],
            "plan_hash": semantic_identity["plan_hash"],
        },
        "e1_intent_identity": {
            "intent_sha256": intent["intent_sha256"],
            "request_origin": intent.get("request_origin"),
            "signed_family_adapter_status_preserved": "NOT_CONNECTED_E1",
        },
        "family_preparation_reference": _family_preparation_reference(intent, content_type),
        "source_pins": source_pins,
        "output_sink": {
            "contract": "C11DE_H4_SILENT_RAWVIDEO_SINK_V1",
            "status": "NOT_INSTALLED_IN_CHECKOUT_NOT_BOUND_TO_RUNTIME",
            "media_creation_authorized": False,
        },
        "lifecycle": {
            "process_owner": "EXISTING_E1_SERVICE",
            "lifecycle_owner": "EXISTING_E1_SERVICE",
            "parallel_factory_created": False,
            "second_dispatcher_created": False,
        },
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
            "c11c_source_mutation": False,
            "d4_8": "BLOCKED",
            "release_authority": "NONE",
        },
    }
    binding["binding_sha256"] = canonical_hash(binding)
    return binding


def validate_family_adapter_binding(
    binding: Mapping[str, Any], intent: Mapping[str, Any], project_root: Path | str
) -> dict[str, Any]:
    """Rebuild and compare a binding; source files are rehashed on every call."""
    if not isinstance(binding, Mapping):
        raise FamilyAdapterBindingError("FAMILY_ADAPTER_BINDING_MUST_BE_OBJECT")
    supplied = binding.get("binding_sha256")
    unsigned = dict(binding)
    unsigned.pop("binding_sha256", None)
    if not isinstance(supplied, str) or canonical_hash(unsigned) != supplied:
        raise FamilyAdapterBindingError("FAMILY_ADAPTER_BINDING_SELF_HASH_MISMATCH")
    expected = build_family_adapter_binding(intent, project_root)
    if dict(binding) != expected:
        raise FamilyAdapterBindingError("FAMILY_ADAPTER_BINDING_DOES_NOT_MATCH_CURRENT_E1_OR_SOURCES")
    return {
        "schema": "C11DE-E1-FAMILY-ADAPTER-BINDING-VALIDATION-V1",
        "status": "PASS_FAMILY_ADAPTER_BINDING_PREPARE_ONLY",
        "binding_sha256": supplied,
        "source_pin_count": len(binding.get("source_pins", [])),
        "adapter_invoked": False,
        "media_created": False,
        "release_authority": "NONE",
    }


def validate_gui_cli_binding_parity(gui_binding: Mapping[str, Any], cli_binding: Mapping[str, Any]) -> dict[str, Any]:
    """Compare semantic bindings while allowing GUI/CLI provenance to differ."""
    if not isinstance(gui_binding, Mapping) or not isinstance(cli_binding, Mapping):
        raise FamilyAdapterBindingError("GUI_CLI_BINDINGS_MUST_BE_OBJECTS")
    semantic_fields = (
        "schema", "schema_version", "status", "request_id", "content_type", "selection",
        "adapter", "semantic_identity", "family_preparation_reference", "source_pins",
        "output_sink", "lifecycle", "governance",
    )
    for field in semantic_fields:
        if gui_binding.get(field) != cli_binding.get(field):
            raise FamilyAdapterBindingError(f"GUI_CLI_FAMILY_BINDING_PARITY_MISMATCH:{field}")
    required_false = (
        "dispatch_authorized", "adapter_invoked", "renderer_input_emitted",
        "renderer_dispatch_invoked", "godot_invoked", "ffmpeg_invoked",
        "ffprobe_invoked", "d3_invoked", "audio_generated", "mux_invoked",
        "media_created", "c11c_source_mutation",
    )
    for label, item in (("GUI", gui_binding), ("CLI", cli_binding)):
        supplied = item.get("binding_sha256")
        unsigned = dict(item)
        unsigned.pop("binding_sha256", None)
        if not isinstance(supplied, str) or canonical_hash(unsigned) != supplied:
            raise FamilyAdapterBindingError(f"{label}_BINDING_SELF_HASH_MISMATCH")
        if item.get("schema") != SCHEMA or item.get("status") != "FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED":
            raise FamilyAdapterBindingError(f"{label}_BINDING_SCHEMA_OR_STATUS_INVALID")
        governance = item.get("governance", {})
        for field in required_false:
            if governance.get(field) is not False:
                raise FamilyAdapterBindingError(f"{label}_BINDING_CROSSED_PREPARE_ONLY_BOUNDARY:{field}")
        if governance.get("d4_8") != "BLOCKED" or governance.get("release_authority") != "NONE":
            raise FamilyAdapterBindingError(f"{label}_BINDING_GOVERNANCE_INVALID")
    return {
        "schema": "C11DE-E1-GUI-CLI-FAMILY-BINDING-PARITY-V1",
        "status": "PASS_E1_GUI_CLI_FAMILY_BINDING_PARITY_PREPARE_ONLY",
        "semantic_binding_equal": True,
        "gui_request_origin": gui_binding.get("e1_intent_identity", {}).get("request_origin"),
        "cli_request_origin": cli_binding.get("e1_intent_identity", {}).get("request_origin"),
        "runtime_invocations": 0,
        "media_created": False,
        "release_authority": "NONE",
    }
