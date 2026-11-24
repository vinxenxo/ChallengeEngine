# L4 Attempt 5 Runbook V2 — Consolidated Installer

## Why V2 exists

The original Attempt 5 installer aborted before copying any payload because it exact-SHA pinned `godot_capture.stdout.log`. This is a mutable process log, not a frozen source or a stable receipt. Do not rerun that superseded installer. The corrected installer keeps strict SHA-256 pins for immutable sources, authorization records, receipts, reports, manifests and the accepted L01 PNG, while validating eight runtime log/launch artifacts using required content markers and parsed launch facts. No execution authorization was produced by the failed installer.

## Install once

Extract `C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V2_20261123.zip` to Downloads. Run the root `INSTALL_C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V2.ps1` in Windows PowerShell 5.1 with `ProjectRoot`, `PackageRoot` and Python 3.13.14. It asks no questions and performs no Godot launch. Expected checks: 17/17 immutable pins, 8/8 runtime-evidence semantic checks, 9/9 frozen C11-C dependencies, 33/33 focused tests, `INSTALL_STATUS=PASS_ADD_ONLY`. It verifies all inputs before the copy phase; conflicts fail closed. It never deletes or overwrites a destination.

## Execute after install PASS only

Run `tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_CAPTURE_NAMESPACE_ALIGNMENT_V1.ps1` once with the pinned Godot 4.7.1 Mono executable. It asks:

1. `ACKNOWLEDGE_ATTEMPT_4_CAPTURE_OUTPUT_NAMESPACE_REJECTED_AFTER_GODOT_SCRIPT_LOAD`
2. Operator identity: `Vicente`
3. Policy V4: `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
4. Manifest V4: `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
5. `AUTHORIZE_ATTEMPT_5_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY`

No previous authorization carries forward. On any runtime failure preserve the new evidence and do not retry.

## Scope

One headless import process; one windowed Windows GL Compatibility capture process with Dummy audio; six Loop frame-zero 720x1280 RGB24 captures and six QImage compositions. No full-duration render, audio, FFmpeg, FFprobe, mux, dispatch, BatchId, Smoke18, E6 acceptance or release. Human review of all 12 images remains mandatory.

Policy V4 SHA `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`; Manifest V4 SHA `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`. Capture namespace: `artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1`.


## Update 2026-11-24 — Attempt 5 Consolidated V3 installer deadlock fix

**Incident:** The consolidated V2 installer emitted `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8` and then appeared to stop. Forensic inspection of its next stage identified a .NET pipe deadlock: PowerShell synchronously read redirected stdout to EOF before reading stderr, while `python -m unittest -v` writes over 20 KB to stderr. The bounded anonymous pipe filled, preventing the Python child from exiting and therefore preventing stdout EOF.

**Correction:** V3 starts `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` concurrently before waiting. `WaitForExit(120000)` enforces a 120-second test limit; timeout kills only the focused-test Python process, emits `FOCUSED_TESTS_TIMEOUT_120S`, and occurs before any ADD_ONLY copy. Both async tasks are drained and collected after process exit. Five new static installer-contract tests protect this behavior. Existing 33 focused adapter/contract tests remain; total is 38.

**Attempt state:** The V2 instance was stopped during focused tests, before the install/copy loop. No Attempt 5 payload, install receipt or execution authorization was created by that hung instance. V3 is an installer-only correction plus documentation/tests; it does not change the Attempt 5 capture runner, GDScript, adapter runtime behavior, Policy V4, Manifest V4 or their exact SHA values. Existing approvals are not interpreted as fresh consent; runner still requires the prescribed V4 hash approvals and Attempt 5 fresh consent at execution time.

`GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. Frozen C11-C manifest and D4.8 V2 remain immutable. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 full rendering remains unauthorized.

## V3 installer procedure

Use `C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V3_20261124.zip`, not either previous Attempt 5 installer package. Verify ZIP SHA before extraction. Invoke `INSTALL_C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V3.ps1` with `ProjectRoot`, `PackageRoot`, and Python 3.13.14.

Expected installer milestones:

- `RUNTIME_EVIDENCE_CONTRACT=PASS/8_OF_8`
- `FOCUSED_TESTS_RUNNING=TRUE; STDOUT_AND_STDERR_DRAINED_CONCURRENTLY; TIMEOUT=120S`
- `FOCUSED_TESTS=PASS/38_OF_38`
- `INSTALL_STATUS=PASS_ADD_ONLY`

No prompts during installation. If the test phase exceeds 120 seconds, the installer terminates only the Python test process, fails before copy, and reports `FOCUSED_TESTS_TIMEOUT_120S`. Do not retry that package; preserve logs and report.

If V3 install passes, Attempt 5 execution uses unchanged runner and these exact answers:

- Acknowledge Attempt 4: `ACKNOWLEDGE_ATTEMPT_4_CAPTURE_OUTPUT_NAMESPACE_REJECTED_AFTER_GODOT_SCRIPT_LOAD`
- Operator identity: `Vicente`
- Policy V4: `APPROVE_L4_SUCCESSOR_POLICY_V4_SHA256:1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`
- Manifest V4: `APPROVE_L4_EXECUTION_MANIFEST_V4_SHA256:9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`
- Fresh consent: `AUTHORIZE_ATTEMPT_5_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY`

V3 installer adds no authorization and does not launch Godot. No Git checks. Smoke18 remains unapproved for full rendering; E6 accepted remains zero.
