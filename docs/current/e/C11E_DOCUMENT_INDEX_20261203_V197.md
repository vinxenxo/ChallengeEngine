# C11-E document index — V197 — 2026-12-03

## Current Smoke18 Challenge authority and continuation
- `smoke18/20261203/C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261203_V190.md` — top-level 18-row roadmap and current gate order.
- `smoke18/20261203/C11E_CURRENT_AUTHORITY_20261203_V262.md` — authoritative constraints and CHVIS180 PASS / CHVIS190 held scope.
- `smoke18/20261203/C11E_E6_PHASE_LEDGER_20261203_V71.md` — chronological gate evidence and consumed guards.
- `smoke18/20261203/C11E_SMOKE18_FULL_FAMILY_EXECUTOR_GAP_MATRIX_20261203_V17.md` — family-level outstanding execution gaps.
- `smoke18/20261203/C11E_SMOKE18_STATUS_DELTA_20261203_V8.md` — current state delta.
- `smoke18/20261203/C11E_CHALLENGE_VISUAL_RUNTIME_ROUTE_DESIGN_20261203_V5.md` — D-owned capture route and one-shot gate.
- `smoke18/20261203/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261203_V5.md` — source geometry and measurement protocol.
- `smoke18/20261203/C11E_CHALLENGE_EDITORIAL_FIELD_RECONCILIATION_20261203_V6.md` — envelope-bound editorial semantics.
- `smoke18/20261203/C11E_CHALLENGE_MUSIC_PARAMETER_DECISIONS_20261203_V2.md` — BPM and duration decisions still pending.
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261203_V36.md` — master continuity prompt.
- `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261203_V268.md` — next-window prompt.

## CHVIS190 code and policy
- `tools/c11d/e6/C11EChallengeVisualPixelSeamConsumer.gd` — TEST_ONLY D-owned successor consumer; legacy CH004 route untouched.
- `tools/c11d/e6/C11EChallengeVisualPixelCaptureController.gd` — one-envelope visual-only controller.
- `tools/c11d/e6/C11EChallengeVisualPixelCaptureMain.tscn` — inherited Main scene with controller.
- `tools/c11d/e6/c11e_e6_challenge_visual_pixel_capture_prepare_only_v1.py` — static plan/descriptors/authorization requests only.
- `definitions/c11e/test_only/c11e_visual_pixel_capture_route_v1/C11E_E6_CHALLENGE_VISUAL_PIXEL_CAPTURE_POLICY_PROPOSAL_V1.json` — pending separate runtime authorization; not a production policy.
- `tests/c11d/e6/test_c11e_e6_challenge_visual_pixel_capture_prepare_only_v1.py` — focused regression suite.


## CHVIS190 installed-package continuity references
- `smoke18/20261203/C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261203_V192.md` — current Smoke18 family order and CHVIS180/CHVIS190 status.
- `smoke18/20261203/C11E_CURRENT_AUTHORITY_20261203_V264.md` — TEST_ONLY authority boundaries and pending runtime authorization.
- `smoke18/20261203/C11E_E6_PHASE_LEDGER_20261203_V73.md` — completed and next gate evidence.
- `smoke18/20261203/C11E_SMOKE18_FULL_FAMILY_EXECUTOR_GAP_MATRIX_20261203_V19.md` — outstanding Challenge/Loop/Drill requirements.
- `smoke18/20261203/C11E_SMOKE18_STATUS_DELTA_20261203_V10.md` — latest state delta.
- `smoke18/20261203/C11E_CHALLENGE_VISUAL_RUNTIME_ROUTE_DESIGN_20261203_V6.md` — D-owned capture route.
- `smoke18/20261203/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261203_V6.md` — geometry and pixel assertions.
- `smoke18/20261203/C11E_CHALLENGE_EDITORIAL_FIELD_RECONCILIATION_20261203_V7.md` — envelope-bound editorial fields.
- `smoke18/20261203/C11E_CHALLENGE_MUSIC_PARAMETER_DECISIONS_20261203_V3.md` — unresolved BPM/duration.
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261203_V38.md` and `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261203_V270.md` — continuity prompts.

## CHVIS191 runner correction
- `smoke18/20261203/C11E_CHVIS191_RUNNER_ARGUMENT_TRANSPORT_AUDIT_20261203_V1.md` — root-cause, successor runner behavior and preflight limits.
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261203_V38.md` and `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261203_V270.md` — updated continuity and one-shot rules.


## CHVIS191 — runner argument transport correction — 2026-12-03

The operator's CHVIS190 V1.9.0 Windows run completed Verify and ADD_ONLY Apply (18/18 payloads; 24/24 protected pins), then created its external unit-test one-shot guard. Python 3.13 failed before test discovery with `ImportError: Start directory is not importable`; the stderr log proves that the `-s` value had absorbed the closing quote and all following `-p ... -v` arguments. Consequently **0 tests ran**. This was an argument-transport failure, not a failing test assertion. The V1.9.0 unit-test guard is consumed and must never be reused. Its helper guard was not created; the helper did not run.

CHVIS191 V1.9.1 is intentionally a **documentation-only direct ADD_ONLY overlay**: nine new, versioned documentation destinations. It does not reinstall or overwrite any of the 18 CHVIS190 code/policy/test destinations already installed. A fresh live Verify must show all nine new destinations absent and all 24 protected pins exact before Apply.

The V1.9.1 runner passes an explicit string-array argument vector through a Windows CRT-compatible quoting serializer and `.NET ProcessStartInfo.Arguments`; stdout and stderr are drained asynchronously to avoid pipe deadlock and persisted as separate logs. Process/log details use `Write-Host`, so they are not swallowed into the returned process object. The test gate is consistently named `UNIT_TESTS_58`, counts 58 methods, and requires exit code zero plus `Ran 58 tests` and `OK`. The helper guard is created only after that complete PASS. The guard and log namespace is CHVIS191 and is bound to the new archive SHA; V1.9.0 guards remain untouched.

The one-click bootstrap performs package verification and native Windows PowerShell 5.1 AST parsing, then invokes the runner **without** `-Apply` or `-RunHelper`. It therefore performs only a fresh read-only direct preflight. Active-checkout Apply and the one-shot test/helper stages require the operator to invoke the runner again with `-Apply -RunHelper` after reviewing the printed SHA-bound preflight token.

The helper remains PREPARE_ONLY. It may create static descriptors and pending authorization requests only. No Godot, renderer, pixel capture, D3, audio, FFmpeg/FFprobe, mux, encode, production media, dispatch, G4/G5 authority or release authority is granted. Global state remains `E6_ACCEPTED=0/18`, Matrix V4 candidate/not frozen, G3b incomplete, G4 blocked, G5 not authorized, `release_authority=NONE`.


## CHVIS192 — Windows symlink regression portability — 2026-12-03

The operator executed CHVIS191 V1.9.1 on Windows PowerShell 5.1 / Python 3.13. Direct Verify and Apply passed (9/9 ADD_ONLY; 24/24 pins unchanged). `unittest` discovered all 58 tests; 57 passed and one errored before reaching the helper assertion: `test_upstream_run_loader_rejects_symlink_run_directory` called `Path.symlink_to`, which Windows rejected with `OSError: [WinError 1314]` because the process lacked the required symbolic-link privilege. The test did not test a product failure; it depended on an OS capability not guaranteed on the target workstation. The V1.9.1 test guard is consumed. The CHVIS191 helper guard was not created, and the helper did not run. Never rerun CHVIS191 or its consumed test guard.

CHVIS192 V1.9.2 adds a version-unique test module at `tests/c11d/e6/test_c11e_e6_challenge_visual_pixel_capture_prepare_only_v1_9_2.py`. It keeps 58 test methods and tests both symlink metadata (`stat.S_IFLNK`) and Windows reparse-point metadata (`st_file_attributes & 0x400`) by substituting `lstat` metadata for a real temporary directory. It does not create an OS symlink, request administrator rights, enable Developer Mode, or change system security settings. The helper's actual `load_unique_upstream_run` path is invoked and must reject both simulated metadata cases with `CHVIS180_RUN_DIRECTORY_REPARSE_OR_SYMLINK_FORBIDDEN`. The test module is new and ADD_ONLY; the existing V1.9.0 test module is preserved unchanged.

CHVIS192's runner points only to the new versioned test module, verifies its SHA-256 and 58 method count, and requires `Ran 58 tests` plus an exact `OK` summary with exit code zero. It does not downgrade the test count, skip the security test, or accept `OK (skipped=1)`. It creates the PREPARE_ONLY helper guard only after all 58 tests pass. The CHVIS191 test guard remains consumed and is not reused. The CHVIS191 helper guard remains absent.

The V1.9.2 direct overlay comprises ten new ADD_ONLY destinations: the new test module plus nine versioned authority/ledger/roadmap/index/prompt/matrix/delta/audit documents. It leaves CHVIS190 helper, policy, GDScript controller, scene, prior test module, C11-C, D4.8 V2, timeline, RNG, and all protected sources unchanged. Live Verify must check all 24 protected pins and all ten destinations before Apply; exact existing files are collisions unless identical postimages are explicitly supported by the installer. No checkout copy, staging, clone, Git check or branch/HEAD/status check is allowed.

A successful V1.9.2 58/58 test result may be followed by the static PREPARE_ONLY helper exactly once. It creates 18 descriptors and 18 pending authorization requests only. No Godot, renderer, QImage, pixel capture, D3, audio, FFmpeg/FFprobe, mux, encode, media, dispatch, G4/G5 authority or release authority is authorized. Global status remains `E6_ACCEPTED=0/18`; Matrix V4 candidate/not frozen; G3b incomplete; G4 blocked; G5 not authorized; `release_authority=NONE`.


- **CHVIS192 V1.9.2:** Windows symlink/reparse metadata regression test made privilege-independent; new 58-test module and one-shot PREPARE_ONLY runner. See `C11E_CHVIS192_WINDOWS_SYMLINK_TEST_PORTABILITY_AUDIT_20261203_V1.md`.
