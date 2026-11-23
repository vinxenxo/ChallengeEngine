# C11-E L4 Operator Gate V3 — Runbook

## 1. Prerequisites

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Windows PowerShell 5.1.
- Python 3.13.14 and PySide6 6.11.2.
- Accepted L4 executor V1 install and 48/48 suite already present. Do not repeat.
- The exact V3 bootstrap and its `.sha256` sidecar in `%USERPROFILE%\Downloads`.

## 2. Run the one-file bootstrap

Verify the bootstrap against the SHA-256 in its separate delivery note and its sidecar. Then invoke it from Windows PowerShell 5.1. The bootstrap stages package and installer under a fresh `%TEMP%` directory outside checkout, validates the exact ZIP inventory and all payload hashes, parses bootstrap/installer/gate runner with the native PS5.1 parser, runs `py_compile` and the complete focused unittest suite on the staged package, then invokes the installer once.

A Python test failure or parse failure must stop before the first checkout payload write. No `PASS` line is emitted on failure. Preserve the stage and stdout/stderr logs.

## 3. ADD_ONLY installer transaction

The installer requires all parent directories to exist as containers. It does not create repository directories. All destinations are versioned and directly under existing parents. It aggregates differing collisions before any write. It checks reparse chains, full source/destination/temp paths, <=220-char budget, pinned predecessors and frozen C11-C/D4.8 before writing.

The immutable plan and journal are written once to the existing `artifacts\tests\c11e\l4i` directory before the first payload write. Final install receipt and sidecar use the same existing directory. If commit fails, only exact SHA/size-matching postimages created by that invocation may be removed; preserve plan, journal, logs and all uncertain files.

Required success: `INSTALL_STATUS=PASS_ADD_ONLY; FILES=16/16`, target focused suite `Ran 72 tests` / `OK`, receipt and sidecar postimage verification, and `L4_OPERATOR_GATE_V3_INSTALL_AND_TESTS=PASS`.

## 4. L4 approval gate

After installation/test PASS, inspect the full content (not only hashes) of:

- `definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json`
- `definitions\c11e\test_only\C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json`

The runner additionally revalidates the Gate V3 installation receipt and its own postimage. It verifies all exact source/runtime pins before prompting. Enter policy approval token, manifest approval token, operator identity and final token separately. General engineering permission is not a substitute for either hash-bound approval.

The gate creates exactly one L4 authorization record by `CreateNew`/flush/verify/atomic move, then invokes the existing Python executor exactly once. Do not retry after the executor launches. It captures stdout/stderr in separate files and records the actual child exit immediately.

## 5. Success and visual review

Only accept the executor result when the final report, global receipt/sidecar and all six selector receipts verify; Godot process count is 2; QImage attempts/pass are 6/6; all six selector directories contain source/composite PNG and RGB24 files; all 12 PNGs are 720x1280. The status remains pending human visual review.

Review each source/composite pair and record the decision against exact PNG hashes. Do not treat automated PASS as visual acceptance.

## 6. Smoke18 boundary

Smoke18 is a separate 18-row A/V phase: six Challenge, six Loop, six Drill. It requires G0-G5 in Roadmap V143, including the unresolved Loop A.3 receipt/source reconciliation, Loop Option C consumer, Challenge successor, frozen row-level reuse/acceptance matrix, a separate D4.8 Smoke18-only successor and distinct TEST_ONLY authorization. Do not reuse the L4 authorization. D4.8 V2 stays immutable/BLOCKED and C11-C stays frozen.
