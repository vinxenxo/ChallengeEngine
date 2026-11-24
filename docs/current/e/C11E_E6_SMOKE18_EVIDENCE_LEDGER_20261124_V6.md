# E6 Smoke18 Evidence Ledger V5 — 2026-11-23

| Evidence | State | Authority |
|---|---|---|
| L2 V5 | Accepted technical predecessor | `192182958c08bf5c00b4756181481ebfea974eea06f9fe88af3cd9597e0fd340` |
| L3 | Accepted technical predecessor | `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52` |
| L4 prep | PASS 17/17; reused | Receipt `daeffb3c8f14a858844f416776ab6ffe384d9e9bbadba6bd0ed5f2a9c9ee85f4`; report `8c7663752459024c06f8557035c0d3ebe0f0c796ad3d37d0dde0e6153f7b7659` |
| Attempt 3 | BLOCKED/PARTIAL | Auth `8c44d30ae1ac8eb1a415f374b3de00cabfed3c3a82d0661742457a7c9f8766b8`; L01 PNG `39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908`; L02 missing preload; grey host-window observation separately retained |
| Attempt 4 | BLOCKED/PARTIAL | Auth `b33531a78c724064a5e04222a623c53f88a8774282d77876c434d819f4b2e0f7`; report `f2929d25d6492bfe75f6a9fe076e2f6964ccb7a78e5a8c7cd41e0a9ff175747c`; receipt `7d87f3d79e6ae85b48bcdc9c0f9f300d96b8c6daf4339fa785594aef7fa91cd7`; namespace guard; QImage 0 |
| Attempt 5 original installer | BLOCKED BEFORE COPY | Wrongly treated mutable `godot_capture.stdout.log` as an exact immutable SHA pin. No payload installed, no authorization. |
| Attempt 5 consolidated installer V2 | READY, not installed | 17 immutable exact pins; 8 semantic checks for Attempt 3/4 runtime logs and launch records; 9 C11-C dependency pins; 33 tests. |
| L4 six Loop captures | NOT ACCEPTED | New Attempt 5 run and visual review pending. |
| Smoke18 rows | 18 draft rows | 13 reuse candidates, 5 fresh Challenge A/V groups; CH004 conditional; acceptance 0. |

Attempt 4 `.NET: Failed to load project assembly` was non-causal for that run because Godot subsequently initialized GL, loaded and ran the GDScript harness, then explicitly rejected the output namespace. Runtime log hashes are archival facts, not immutable source pins; the consolidated installer checks their semantic markers instead.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.
