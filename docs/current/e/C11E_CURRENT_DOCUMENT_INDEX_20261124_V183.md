# C11E Current Document Index V182 — 2026-11-23

- Authority: `docs/current/e/C11E_CURRENT_AUTHORITY_20261123_V221.md`
- Phase ledger: `docs/current/e/C11E_E6_PHASE_LEDGER_20261123_V31.md`
- Smoke18 roadmap: `docs/current/e/C11E_E6_SMOKE18_EXECUTION_ROADMAP_20261123_V126.md`
- Smoke18 evidence ledger: `docs/current/e/C11E_E6_SMOKE18_EVIDENCE_LEDGER_20261123_V5.md`
- Attempt 5 runbook: `docs/current/e/C11E_E6_L4_ATTEMPT5_RUNBOOK_20261123_V2.md`
- Attempt 5 contract: `definitions/c11e/test_only/C11E_E6_L4_ATTEMPT5_EXECUTION_CONTRACT_V1.json`
- Policy V4 / Execution Manifest V4: `definitions/c11e/test_only/`; unchanged hashes, fresh approvals required.
- Attempt 5 original installer defect and consolidated installer correction: `docs/history/c11e/overlays/C11E_E6_L4_ATTEMPT5_CAPTURE_NAMESPACE_ALIGNMENT_V1_20261123/04_ATTEMPT5_BUILD_VALIDATION.md`
- Historical forensics: Attempt 3/4 diagnosis, architecture and governance in the same history folder.
- Master Handover V26, First Prompt V116 and Next Window Prompt V226: `docs/master-prompts/`

Use only the consolidated Attempt 5 installer included in the FINAL_CONSOLIDATED_V2 overlay. The old original Attempt 5 ZIP is superseded. Runtime remains frame-zero TEST_ONLY; Smoke18 stays unauthorized.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.
