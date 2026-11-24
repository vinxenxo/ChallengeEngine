# Attempt 5 forensic chronology — assistant-owned package failures

This chronology distinguishes the L4 capture attempt number (Attempt 5) from successive versions/corrections of its installer and runner. The fifth capture attempt has not yet reached a successful six-selector run.

## Attempt 2–4 technical sequence
- Attempt 2: capture process still used headless mode; timeout after 180s. Partial evidence preserved.
- Attempt 3: windowed GL Compatibility launched and renderer initialized; L-01 produced a chromatic source frame. L-02 then failed because `GeometricWavesRenderer.gd` was absent from temporary project closure; secondary `int` constructor error followed. The user's visual report described the host window as grey.
- Attempt 4: nine frozen C11-C transitive dependencies were added to the temporary project. Godot launched and loaded the harness, then the harness rejected a capture output path because its namespace guard disagreed with the executor's namespace. It exited before any selector/QImage completed.

## Attempt 5 package/runner sequence on 2026-11-24
1. Namespace Alignment V1 runner: installer rejected a mutable Attempt 4 stdout log by raw SHA. The failure was a package design defect: a runtime-generated log was in an immutable hash map.
2. Final Consolidated V2 installer: stalled because stdout and stderr pipes were drained sequentially. This was an installer deadlock introduced by the assistant.
3. Final Consolidated V3 installer: corrected concurrent stream draining and passed 38/38 tests; installation succeeded ADD_ONLY (31/31). The V3 runner rejected a fresh-consent token with surrounding whitespace because it did not trim input. That was a runner usability defect, not an operator mistake; subsequent consent input passed.
4. Pin Correction V2: installer falsely rejected the frozen manifest byte count due `[Nullable[long]]`/`.Value` PowerShell handling. This was an assistant bug.
5. Pin Correction V3: installer fixed the nullable comparison; 25/25 tests, PowerShell 5.1 AST PASS and ADD_ONLY 14/14. Runner stopped before Godot because Attempt 4 `godot_capture.stdout.log` was still raw-SHA-pinned in the adapter.
6. Runtime Evidence Contract V4: package sidecar comparison failed due case-sensitive digest formatting. A one-file local installer repair allowed it to progress, then the installer rejected the V3 predecessor runner because its expected SHA was wrong. The repair script corrected the predecessor digest from the exact V3 ZIP bytes.
7. Repaired V4 install: 33/33 tests, Attempt 3/4 semantic evidence audit PASS, 59-member source closure PASS, 17/17 ADD_ONLY; receipt SHA `73fb0ab830861cf313d1baeb523b3b7af51ea0e4a1e2fe428a7ee74e1d78ce84`. No authorization was created and Godot was not launched.

## Root causes / accountability
All incorrect hashes, omitted dependency coverage, namespace mismatch, stale runtime-log hash pins, sidecar case handling, PowerShell nullable handling, pipe-drain deadlock and predecessor pin drift were defects in assistant-generated overlays/scripts. They are not operator errors and must not be attributed to the user.
