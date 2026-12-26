"""C11-E CLI facade — coordinated E1B1 binding path, PREPARE_ONLY."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

EXPECTED_E1_SERVICE_SHA256 = "9a104d03e8d1fc62240430f080d73815330bee0d7bc001d367cc1879c2f6cfa7"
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
    parser.add_argument("--request", required=True, help="D9.9 canonical universal request JSON")
    parser.add_argument("--origin", choices=("CLI", "API", "TEST", "UNKNOWN"), default="CLI")
    parser.add_argument("--output", help="Optional output JSON path")
    parser.add_argument("--print-json", action="store_true")
    parser.add_argument(
        "--execute-drill-av", action="store_true",
        help="Legacy E4C A/V execution switch; explicitly blocked pending separate one-shot authorization.",
    )
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    try:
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
