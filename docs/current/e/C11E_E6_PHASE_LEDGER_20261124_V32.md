# C11E E6 Phase Ledger V31 — 2026-11-23

| Gate | State | Evidence / next action |
|---|---|---|
| L2 | Technical PASS | Receipt `192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340`; do not rerun. |
| L3 | Technical PASS | Receipt `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52`; 9/9 controls; do not rerun. |
| L4 prep | PASS 17/17 | Receipt `daeffb3c8f14a858844f416776ab6ffe384d9e9bbadba6bd0ed5f2a9c9ee85f4`; reuse. |
| Attempt 2 | BLOCKED | Headless capture timeout; preserved; no retry. |
| Attempt 3 | BLOCKED/PARTIAL | L01 chromatic frame captured; L02 missing preload; grey host-window observation; no retry. |
| Attempt 4 | BLOCKED/PARTIAL | 59-source closure; runtime namespace guard rejected capture output; zero selectors/QImages; no retry. |
| Attempt 5 original installer | BLOCKED BEFORE COPY | A variable `godot_capture.stdout.log` was wrongly exact-SHA pinned. No payload mutation and no authorization. |
| Attempt 5 consolidated V2 | READY FOR INSTALL | 17 immutable predecessor SHA pins; eight runtime evidence semantic checks; 9 frozen C11-C dependency pins; 33 focused tests. Policy/Manifest V4 hashes unchanged and require fresh approval. |
| Smoke18 matrix | DRAFT | 18 rows; `E6_ACCEPTED=0`. |
| Smoke18 G0-G5 | BLOCKED/PENDING | L4 image capture/review, Loop/Challenge/Drill row qualification and separate Smoke18 approvals required. |

No accepted L2/L3 suites are rerun. No Git bookkeeping. C11-C and D4.8 remain unchanged. `release_authority=NONE`.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.
