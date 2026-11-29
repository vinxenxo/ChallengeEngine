> HISTORICAL RECORD — superseded by the consolidated Smoke18 Day28 Overlay V2. This file is preserved verbatim as evidence and is not the current operating authority.

# Smoke18 PLAN_ONLY Runner V2 — Development Drop

This ZIP is a source/evidence development drop. It is **not an installer**, it does not modify any active checkout, and it does not authorize Smoke18 production.

## Contents

- `payload/tools/.../c11e_e6_smoke18_plan_runner_v2.py`: read-only evidence reconciler and PLAN_ONLY coordinator. Its only accepted mode is `PLAN_ONLY`.
- `payload/definitions/...V4_CANDIDATE...json`: 18-row candidate matrix; unfrozen and not accepted.
- `payload/tests/...test...py`: nine contract tests.
- `evidence/`: two distinct PLAN_ONLY receipts, sidecars and logs; two independent test-suite logs.
- `docs/`: state, evidence and next-work report.
- `manifest.json`: per-file byte counts and SHA-256 hashes.

## Verified result

Two separate CLI processes each passed 268/268 read-only checks. The new nine-test suite passed 9/9 in each of two independent Python processes. No external process, Godot, FFmpeg, FFprobe, renderer, audio, mux, dispatch or production media was invoked.

## Important boundary

This does not close E6 Smoke18. The matrix remains unfrozen, E6 accepted remains 0/18, G4 remains blocked and G5 is not authorized. The runner is deliberately incapable of a production mode. The three family audiovisual execution routes remain engineering work.

The actual family CLI contracts and source hashes are in `docs/SMOKE18_FAMILY_EXECUTOR_GAP_MATRIX_20261128.md`. The active user checkout was not modified. Do not extract this package over it. Inspect the files and hashes first; integration/install packaging will be produced only after the remaining implementation and Windows PowerShell 5.1 validation are ready.
