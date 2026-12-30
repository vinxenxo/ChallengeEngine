"""C11-E CLI facade — coordinated E1B1 binding path, PREPARE_ONLY."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

EXPECTED_E1_SERVICE_SHA256 = "e155ede53ada04b32c1030b9490b1880cfd91f678e25962ed87b13f03f6f6dbb"
E4C_AV_EXECUTION_AUTHORIZED = False


def _load_pinned_e1_service(root: Path):
    module_path = root / "c11c-suite" / "c11c-producer" / "c11e_production_service.py"
    if not module_path.is_file() or module_path.is_symlink():
        raise RuntimeError(f"E1 service is missing or unsafe: {module_path}")
    try:
        resolved = module_path.resolve(strict=True)
        resolved.relative_to(root.resolve(strict=True))
    except (ValueError, FileNotFoundError) as exc:
        raise RuntimeError("E1 service escapes the project root") from exc
    actual = hashlib.sha256(resolved.read_bytes()).hexdigest()
    if actual != EXPECTED_E1_SERVICE_SHA256:
        raise RuntimeError(f"E1 service SHA-256 mismatch: {actual}")
    name = "c11de_e1_production_service_cli_v1"
    existing = sys.modules.get(name)
    if existing is not None:
        return existing
    spec = importlib.util.spec_from_file_location(name, resolved)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load pinned E1 service: {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:
        sys.modules.pop(name, None)
        raise
    return module


ROOT = Path(__file__).resolve().parents[2]
E1_SERVICE = _load_pinned_e1_service(ROOT)
C11EProductionServiceError = E1_SERVICE.C11EProductionServiceError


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
    parser = argparse.ArgumentParser(description="C11-E shared production-intent CLI (E1B1 binding, preparation only).")
    parser.add_argument("--request", help="D9.9 canonical universal request JSON (required for PREPARE_ONLY mode)")
    parser.add_argument("--origin", choices=("CLI", "API", "TEST", "UNKNOWN"), default="CLI")
    parser.add_argument("--output", help="Optional output JSON path")
    parser.add_argument("--print-json", action="store_true")
    parser.add_argument("--execute-challenge-viewport-batch", help="E1-owned one-shot TEST_ONLY Challenge viewport batch descriptor; no direct process ownership in CLI.")
    parser.add_argument("--prepare-challenge-viewport-batch-from-r43", action="store_true", help="E1 PREPARE_ONLY: verify and bind the six historical H1 R4.3 Challenge prepares; creates no authorization or runtime.")
    parser.add_argument("--batch-output-directory", help="New external directory for the PREPARE_ONLY batch descriptor.")
    parser.add_argument("--binding-output-directory", help="New external directory for the six E1 viewport bindings.")
    parser.add_argument("--cache-transaction-root", help="New external same-volume cache transaction root; preflight only, no redirect created.")
    parser.add_argument("--godot-executable", help="Pinned Godot 4.7.1 executable path; hash checked, not executed.")
    parser.add_argument("--godot-version", default="4.7.1-stable_mono", help="Exact structured Godot version label for the pinned executable.")
    parser.add_argument(
        "--execute-drill-av", action="store_true",
        help="Legacy E4C A/V execution switch; explicitly blocked pending separate one-shot authorization.",
    )
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    try:
        if args.prepare_challenge_viewport_batch_from_r43:
            if args.request or args.output or args.execute_drill_av or args.execute_challenge_viewport_batch or args.print_json:
                raise C11EProductionServiceError("R4.3 viewport PREPARE_ONLY mode cannot be combined with request/output/execute flags")
            required = {
                "--batch-output-directory": args.batch_output_directory,
                "--binding-output-directory": args.binding_output_directory,
                "--cache-transaction-root": args.cache_transaction_root,
                "--godot-executable": args.godot_executable,
            }
            missing = [key for key, value in required.items() if not value]
            if missing:
                raise C11EProductionServiceError("Missing PREPARE_ONLY arguments: " + ", ".join(missing))
            result = E1_SERVICE.prepare_challenge_viewport_batch_from_r43(
                batch_output_directory=args.batch_output_directory,
                binding_output_directory=args.binding_output_directory,
                cache_transaction_root=args.cache_transaction_root,
                godot_executable_path=args.godot_executable,
                godot_version=args.godot_version,
                project_root=root,
            )
            rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            _write_utf8(sys.stdout, rendered)
            return 0
        if args.execute_challenge_viewport_batch:
            if args.request or args.output or args.execute_drill_av or args.prepare_challenge_viewport_batch_from_r43:
                raise C11EProductionServiceError("Viewport batch execute mode accepts only --execute-challenge-viewport-batch")
            if any((args.batch_output_directory, args.binding_output_directory, args.cache_transaction_root, args.godot_executable)):
                raise C11EProductionServiceError("Prepare-only path arguments cannot be combined with batch execution")
            result = E1_SERVICE.execute_challenge_viewport_batch(args.execute_challenge_viewport_batch, root)
            rendered = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            _write_utf8(sys.stdout, rendered)
            return 0
        if any((args.batch_output_directory, args.binding_output_directory, args.cache_transaction_root, args.godot_executable)):
            raise C11EProductionServiceError("R4.3 viewport path arguments require --prepare-challenge-viewport-batch-from-r43")
        if not args.request:
            raise C11EProductionServiceError("--request is required for PREPARE_ONLY mode")
        if args.execute_drill_av:
            if not E4C_AV_EXECUTION_AUTHORIZED:
                raise C11EProductionServiceError(
                    "E4C Drill A/V execution is blocked in E1B1; it requires a separate SHA-bound one-shot authorization."
                )
            raise C11EProductionServiceError("No E1B1 build enables the legacy E4C A/V execution path")
        raw = json.loads(Path(args.request).read_text(encoding="utf-8-sig"))
        prepared = E1_SERVICE.prepare_c11e_production_intent(raw, root, request_origin=args.origin)
        validation = E1_SERVICE.validate_c11e_production_intent(prepared["intent"], root)
        if validation.get("status") != "PASS_E1_PREPARATION_ONLY":
            raise C11EProductionServiceError("E1 validation did not pass")
        binding = prepared.get("family_adapter_binding")
        binding_validation = prepared.get("family_adapter_binding_validation")
        if not isinstance(binding, dict) or binding.get("status") != "FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED":
            raise C11EProductionServiceError("E1 family-adapter binding is missing or not PREPARE_ONLY")
        if not isinstance(binding_validation, dict) or binding_validation.get("status") != "PASS_FAMILY_ADAPTER_BINDING_PREPARE_ONLY":
            raise C11EProductionServiceError("E1 family-adapter binding validation did not pass")
        intent = prepared["intent"]
        payload = {
            "schema": "C11-E-PRODUCTION-CLI-RESULT-E1B1-V1",
            "status": "PASS_E1_PREPARATION_ONLY",
            "intent": intent,
            "validation": validation,
            "resolver_result": prepared["resolver_result"],
            "family_adapter_binding": binding,
            "family_adapter_binding_validation": binding_validation,
            "execution_boundary": intent["execution_boundary"],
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
                "request_id": intent["request"]["request_id"],
                "intent_sha256": intent["intent_sha256"],
                "family_adapter_binding_status": binding["status"],
                "family_adapter_binding_sha256": binding["binding_sha256"],
                "adapter_invoked": False,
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
