# E6 Smoke18 Execution Roadmap V126 — 2026-11-23

## Current blocker

Attempt 4 reached Godot/GL and executed the capture harness, but the approved output-root guard rejected its mismatched namespace. Attempt 5 aligns the executor and harness namespace. The first Attempt 5 installer then stopped before copying because it exact-hash pinned a mutable stdout log. The consolidated V2 installer corrects only the evidence-integrity classification: stable artifacts remain exact-SHA pinned; runtime logs/launch records are validated semantically. No code/runtime execution has occurred under Attempt 5 yet.

## Gates

- L4A: Install the consolidated Attempt 5 V2 ADD_ONLY overlay once. It must verify 17 immutable predecessor pins, 8 semantic runtime-evidence checks, 9 frozen C11-C dependency pins and 33 focused tests. Do not run the superseded Attempt 5 installer from the original ZIP.
- L4B: approve Policy V4 and Manifest V4 independently by the exact hashes printed by the runner; create fresh Attempt 5 authorization; run six Loop frame-zero captures + six QImage compositions once.
- L4C: visually review all 12 images. Host-window appearance and 720x1280 SubViewport frames are separate observations; any gray/blank source frame blocks.
- G0: reconcile Loop Option C policy/receipt and exact ordered RGB24 lineage.
- G1: qualify D-owned Loop Option C across all six identities, preserving each family's grammar, binder, timeline and music.
- G2: Challenge runtime/editorial readback and A/B/C probes; five fresh Challenge A/V groups; CH004 remains conditional.
- G3: Drill row-level editorial readback and evidence reuse requalification.
- G4: freeze exact 18-row matrix only when each predicate passes; create a separate Smoke18-only D4.8 successor and exact manifest, with independent hashes and fresh consent. L4 authorization does not carry forward.
- G5: bounded Smoke18 visual qualification followed by separately authorized A/V qualification, row receipts and human visual/audio review.

Smoke18 remains 18 top-level rows (6 Challenge / 6 Loop / 6 Drill). Nested Challenge A/B/C probes are subruns. CH008/009 remain held for the 11s-vs-12s discrepancy. `E6_ACCEPTED=0`; `release_authority=NONE`.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.
