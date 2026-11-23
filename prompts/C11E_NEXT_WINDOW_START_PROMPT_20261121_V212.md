# C11-E next window start — 2026-11-21 V212

Start by reading `C11E_CURRENT_AUTHORITY_20261121_V212.md`, `C11E_E6_NEXT_GATES_20261121_V23.md`, `C11E_E6_PHASE_LEDGER_20261121_V44.md`, the V1 executor README/runbook and the V1 incident notes. Do not repeat V1.6 installation or 134 tests.

Check the V1 executor install receipt and its sidecar, then verify the 48-test result. The V1.7 read-only auditor now uses the exact L3 receipt leaf with `_L3_`; it should report its real status, not trust post-throw `Write-Host` markers.

Before execution, verify the exact V2 policy and manifest hashes and the operator authorization record. If either approval is absent, stop before launching Godot. When both approvals are explicit and exact, run the V1 executor once. It performs exactly two Godot processes and six QImage compositions, preserves raw and composite PNG/RGB24 files, and emits per-selector/global receipts. No retry after failure.

Then review the six source and six composite PNGs, record the visual verdict and proceed to the separate Smoke18 gate. Do not describe the six frame-zero images as Smoke18 or E6 acceptance.

Keep C11-C/D4.8 immutable, Git checks skipped, commits operator-managed, source pins enforced, renderer/media/dispatch OFF outside the narrow approved TEST_ONLY run, `E6_ACCEPTED=0`, `RELEASE_AUTHORITY=NONE`.
