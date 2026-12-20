#!/usr/bin/env python3
"""Read-only active-checkout H2 source-pin preflight; never invokes adapters."""
from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

MODULE_REL = "tools/c11d/e6/c11de_family_dispatcher_h2_v1.py"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    args = parser.parse_args(argv)
    root = Path(args.project_root).resolve(strict=True)
    module_path = root / MODULE_REL
    if not module_path.is_file() or module_path.is_symlink():
        print("H2_ACTIVE_PREFLIGHT=BLOCKED_DISPATCHER_MISSING")
        return 2
    spec = importlib.util.spec_from_file_location("c11de_h2_active_preflight", module_path)
    if spec is None or spec.loader is None:
        print("H2_ACTIVE_PREFLIGHT=BLOCKED_IMPORT")
        return 2
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    try:
        total = 0
        for family in ("challenges", "visual_loops", "visual_drills"):
            pins = module.verify_route_sources(root, family)
            total += len(pins)
            print(f"H2_ROUTE_SOURCE_PINS=PASS {family} {len(pins)}/{len(pins)}")
        print(f"H2_ACTIVE_PREFLIGHT=PASS routes=3 pins={total} runtime=0 media=0")
        return 0
    except Exception as exc:
        print(f"H2_ACTIVE_PREFLIGHT=BLOCKED {type(exc).__name__}:{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
