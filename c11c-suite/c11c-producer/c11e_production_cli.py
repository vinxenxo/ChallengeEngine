"""C11-E CLI facade; delegates all request semantics to the shared E service."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

from c11e_production_service import C11EProductionServiceError


def _load_h2_family_dispatcher(root: Path):
    module_path = root / "tools" / "c11d" / "e6" / "c11de_family_dispatcher_h2_v1.py"
    if not module_path.is_file() or module_path.is_symlink():
        raise C11EProductionServiceError(f"H2 family dispatcher is missing or unsafe: {module_path}")
    try:
        resolved = module_path.resolve(strict=True)
        resolved.relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise C11EProductionServiceError("H2 family dispatcher escapes the active project root") from exc
    expected_sha256 = "36f7b866a079ada7753b0d6c865d99796b05e95bdcd21623e442dab84a63b597"
    actual_sha256 = hashlib.sha256(resolved.read_bytes()).hexdigest()
    if actual_sha256 != expected_sha256:
        raise C11EProductionServiceError(f"H2 family dispatcher SHA-256 mismatch: {actual_sha256}")
    spec = importlib.util.spec_from_file_location("c11de_h2_family_dispatcher_cli", resolved)
    if spec is None or spec.loader is None:
        raise C11EProductionServiceError(f"Unable to load H2 family dispatcher: {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _assert_h2_route_plan_integrity(plan: dict, dispatcher) -> None:
    if not isinstance(plan, dict):
        raise C11EProductionServiceError("H2 route plan must be a JSON object")
    supplied = plan.get("plan_sha256")
    unsigned = dict(plan)
    unsigned.pop("plan_sha256", None)
    if not isinstance(supplied, str) or dispatcher.canonical_hash(unsigned) != supplied:
        raise C11EProductionServiceError("H2 route-plan self-hash mismatch")
    if plan.get("status") != "ROUTE_RESOLVED_PREPARE_ONLY_RUNTIME_HELD":
        raise C11EProductionServiceError("H2 route plan is not fail-closed PREPARE_ONLY")
    governance = plan.get("governance", {})
    for key in (
        "dispatch_authorized", "adapter_invoked", "renderer_input_emitted",
        "renderer_dispatch_invoked", "godot_invoked", "ffmpeg_invoked",
        "ffprobe_invoked", "d3_invoked", "audio_generated", "mux_invoked", "media_created",
    ):
        if governance.get(key) is not False:
            raise C11EProductionServiceError(f"H2 route plan crossed fail-closed boundary: {key}")
    if governance.get("release_authority") != "NONE":
        raise C11EProductionServiceError("H2 route plan release authority must remain NONE")


def _write_utf8(stream, value: str) -> None:
    data = value.encode("utf-8")
    binary = getattr(stream, "buffer", None)
    if binary is not None:
        binary.write(data)
        binary.flush()
    else:
        stream.write(value)
        stream.flush()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C11-E shared production-intent CLI (E1 preparation only).")
    parser.add_argument("--request", required=True, help="D9.9 canonical universal request JSON")
    parser.add_argument("--origin", choices=("CLI", "API", "TEST", "UNKNOWN"), default="CLI")
    parser.add_argument("--output", help="Optional output JSON path")
    parser.add_argument("--print-json", action="store_true")
    parser.add_argument(
        "--execute-drill-av", action="store_true",
        help="Run the shared D-owned isolated E4C A/V qualification adapter after E1 validation (CLI origin only).",
    )
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    try:
        raw = json.loads(Path(args.request).read_text(encoding="utf-8-sig"))
        if args.execute_drill_av:
            if args.origin != "CLI":
                raise C11EProductionServiceError("--execute-drill-av requires --origin CLI; E1 planning remains available for all existing origins")
            d9_dir = root / "tools" / "c11d" / "d9"
            if str(d9_dir) not in sys.path:
                sys.path.insert(0, str(d9_dir))
            from c11e_e4c_drill_execution import execute_drill_av_request
            execution = execute_drill_av_request(raw, root, request_origin="CLI")
            rendered_execution = json.dumps(execution, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            if args.output:
                output_path = Path(args.output).resolve()
                output_path.parent.mkdir(parents=True, exist_ok=True)
                output_path.write_text(rendered_execution, encoding="utf-8")
            if args.print_json or not args.output:
                _write_utf8(sys.stdout, rendered_execution)
            else:
                _write_utf8(sys.stdout, json.dumps({
                    "status": execution.get("status"),
                    "request_id": execution.get("request_id"),
                    "selector": execution.get("selector"),
                    "final_A_sha256": execution.get("final_A_sha256"),
                    "video_bitstream_identical_A_C": execution.get("video_bitstream_identical_A_C"),
                    "audio_bitstream_changed_A_C": execution.get("audio_bitstream_changed_A_C"),
                    "release_authority": "NONE",
                }, ensure_ascii=False) + "\n")
            return 0 if execution.get("status") == "PASS_E4C_DRILL_SINGLE_SELECTOR_A_V_QUALIFICATION" else 2
        h2_dispatcher = _load_h2_family_dispatcher(root)
        routed = h2_dispatcher.prepare_family_route(raw, root, origin=args.origin)
        prepared = routed["prepared"]
        validation = routed["validation"]
        route_plan = routed["route_plan"]
        _assert_h2_route_plan_integrity(route_plan, h2_dispatcher)
        if validation.get("status") != "PASS_E1_PREPARATION_ONLY":
            raise C11EProductionServiceError("E1 validation did not pass before H2 routing")
        payload = {
            "schema": "C11-E-PRODUCTION-CLI-RESULT-V1",
            "status": "PASS_E1_PREPARATION_ONLY",
            "intent": prepared["intent"],
            "validation": validation,
            "route_plan": route_plan,
            "execution_boundary": prepared["intent"]["execution_boundary"],
        }
        rendered = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.output:
            output_path = Path(args.output).resolve()
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(rendered, encoding="utf-8")
        if args.print_json or not args.output:
            _write_utf8(sys.stdout, rendered)
        else:
            summary = {
                "status": payload["status"],
                "request_id": prepared["intent"]["request"]["request_id"],
                "intent_sha256": prepared["intent"]["intent_sha256"],
                "request_hash": prepared["intent"]["identity"]["request_hash"],
                "editorial_hash": prepared["intent"]["identity"]["editorial_hash"],
                "plan_hash": prepared["intent"]["identity"]["plan_hash"],
                "h2_route_status": route_plan["status"],
                "h2_route_plan_sha256": route_plan["plan_sha256"],
                "renderer": False,
                "media_created": False,
                "release_authority": "NONE",
            }
            _write_utf8(sys.stdout, json.dumps(summary, ensure_ascii=False) + "\n")
        return 0
    except Exception as exc:
        _write_utf8(sys.stderr, f"C11-E PRODUCTION SERVICE ERROR: {exc}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
