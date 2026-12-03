# C11-E next-window start prompt — V271 — 2026-12-03

Start from the successful CHVIS180 result recorded in the latest V1.8.0 artifacts. Do not rerun CHVIS180, its 43 tests, helper, or consumed one-shot guards.

The next engineering package is CHVIS190, a separate D-owned Challenge visual pixel capture route. First complete the versioned ADD_ONLY install and PREPARE_ONLY helper, rehashing 24 protected pins and 16 D route sources, the CHVIS180 plan/report/receipt and sidecars, and all 18 canonical-config/envelope JSON. Each canonical config must match its declared SHA and be live-rehashed (a sidecar is optional where the canonical source has none); every D envelope must have a matching sidecar. Expected static outputs: 18 invocation descriptors, 18 pending runtime-authorization requests, 117 samples, 234 planned PNGs, no Godot/pixels/audio/media.

Do not execute the 18 Godot invocations yet. Runtime requires a separate precise one-shot TEST_ONLY authorization bound to the live Godot executable path, version and SHA-256, native GDScript parse result, exact argv/working directory, output allowlist, timeout and stop-first-failure behavior. The proposed 180-second timeout is not approved.

No changes to GeneradorMaestro.gd, Main.tscn, C11-C, D4.8 V2, timeline, RNG or old CH004-only E4A consumer. Preserve 540×960 and D1.5 regions; 720×1280 relation not measured, 1080×1920 not verified, safe area and CTA geometry unknown. Editorial remains envelope-bound; blocked fields not drawn. BPM/duration remain pending; no D3/audio.

Global status remains E6_ACCEPTED=0/18, Matrix V4 candidate/not frozen, G3b incomplete, G4 blocked, G5 not authorized, release_authority NONE. Continue toward the 18 Smoke18 rows without repeating accepted Drill/LSEQ work.


CHVIS180 is complete and must not be repeated: Verify PASS, Apply 18/18, postimages18/18, pins24/24, tests43/43, helper plan/report/receipt links PASS; its one-shot guards are consumed. Continue with CHVIS190 only: direct ADD_ONLY + 58 focused tests + one PREPARE_ONLY helper; confirm its 18 descriptors and 18 fully linked pending authorization requests/sidecars, 117 sample assertions and 234 PNG plan. No Godot, pixels, D3, audio or media during PREPARE_ONLY. GDScript native compile is pending; use a separate explicitly scoped local Godot gate and do not claim it PASS without real evidence. Runtime still needs exact executable/argv/timeout/output scope and separate one-shot operator authorization. Music BPM/duration remain null and do not block visual preparation. Keep E6 accepted 0/18; G4 blocked; G5 not authorized; release authority NONE.


## CHVIS191 — runner argument transport correction — 2026-12-03

The operator's CHVIS190 V1.9.0 Windows run completed Verify and ADD_ONLY Apply (18/18 payloads; 24/24 protected pins), then created its external unit-test one-shot guard. Python 3.13 failed before test discovery with `ImportError: Start directory is not importable`; the stderr log proves that the `-s` value had absorbed the closing quote and all following `-p ... -v` arguments. Consequently **0 tests ran**. This was an argument-transport failure, not a failing test assertion. The V1.9.0 unit-test guard is consumed and must never be reused. Its helper guard was not created; the helper did not run.

CHVIS191 V1.9.1 is intentionally a **documentation-only direct ADD_ONLY overlay**: nine new, versioned documentation destinations. It does not reinstall or overwrite any of the 18 CHVIS190 code/policy/test destinations already installed. A fresh live Verify must show all nine new destinations absent and all 24 protected pins exact before Apply.

The V1.9.1 runner passes an explicit string-array argument vector through a Windows CRT-compatible quoting serializer and `.NET ProcessStartInfo.Arguments`; stdout and stderr are drained asynchronously to avoid pipe deadlock and persisted as separate logs. Process/log details use `Write-Host`, so they are not swallowed into the returned process object. The test gate is consistently named `UNIT_TESTS_58`, counts 58 methods, and requires exit code zero plus `Ran 58 tests` and `OK`. The helper guard is created only after that complete PASS. The guard and log namespace is CHVIS191 and is bound to the new archive SHA; V1.9.0 guards remain untouched.

The one-click bootstrap performs package verification and native Windows PowerShell 5.1 AST parsing, then invokes the runner **without** `-Apply` or `-RunHelper`. It therefore performs only a fresh read-only direct preflight. Active-checkout Apply and the one-shot test/helper stages require the operator to invoke the runner again with `-Apply -RunHelper` after reviewing the printed SHA-bound preflight token.

The helper remains PREPARE_ONLY. It may create static descriptors and pending authorization requests only. No Godot, renderer, pixel capture, D3, audio, FFmpeg/FFprobe, mux, encode, production media, dispatch, G4/G5 authority or release authority is granted. Global state remains `E6_ACCEPTED=0/18`, Matrix V4 candidate/not frozen, G3b incomplete, G4 blocked, G5 not authorized, `release_authority=NONE`.


CHVIS190 V1.9.0 did not run any tests on Windows: `unittest discover` failed before test discovery because the test directory string absorbed the trailing `-p ... -v` arguments; the one-shot test guard is consumed. Never rerun V1.9.0. Use CHVIS191 V1.9.1 only: nine documentation-only ADD_ONLY destinations, live Verify first (24 pins, 9 absent destinations), then explicit `-Apply -RunHelper` only after review. The corrected runner uses vector-based Windows argument serialization, separate async stdout/stderr logs and a consistent 58-test gate; helper guard follows test PASS only. No runtime/media authority.


## CHVIS192 — Windows symlink regression portability — 2026-12-03

The operator executed CHVIS191 V1.9.1 on Windows PowerShell 5.1 / Python 3.13. Direct Verify and Apply passed (9/9 ADD_ONLY; 24/24 pins unchanged). `unittest` discovered all 58 tests; 57 passed and one errored before reaching the helper assertion: `test_upstream_run_loader_rejects_symlink_run_directory` called `Path.symlink_to`, which Windows rejected with `OSError: [WinError 1314]` because the process lacked the required symbolic-link privilege. The test did not test a product failure; it depended on an OS capability not guaranteed on the target workstation. The V1.9.1 test guard is consumed. The CHVIS191 helper guard was not created, and the helper did not run. Never rerun CHVIS191 or its consumed test guard.

CHVIS192 V1.9.2 adds a version-unique test module at `tests/c11d/e6/test_c11e_e6_challenge_visual_pixel_capture_prepare_only_v1_9_2.py`. It keeps 58 test methods and tests both symlink metadata (`stat.S_IFLNK`) and Windows reparse-point metadata (`st_file_attributes & 0x400`) by substituting `lstat` metadata for a real temporary directory. It does not create an OS symlink, request administrator rights, enable Developer Mode, or change system security settings. The helper's actual `load_unique_upstream_run` path is invoked and must reject both simulated metadata cases with `CHVIS180_RUN_DIRECTORY_REPARSE_OR_SYMLINK_FORBIDDEN`. The test module is new and ADD_ONLY; the existing V1.9.0 test module is preserved unchanged.

CHVIS192's runner points only to the new versioned test module, verifies its SHA-256 and 58 method count, and requires `Ran 58 tests` plus an exact `OK` summary with exit code zero. It does not downgrade the test count, skip the security test, or accept `OK (skipped=1)`. It creates the PREPARE_ONLY helper guard only after all 58 tests pass. The CHVIS191 test guard remains consumed and is not reused. The CHVIS191 helper guard remains absent.

The V1.9.2 direct overlay comprises ten new ADD_ONLY destinations: the new test module plus nine versioned authority/ledger/roadmap/index/prompt/matrix/delta/audit documents. It leaves CHVIS190 helper, policy, GDScript controller, scene, prior test module, C11-C, D4.8 V2, timeline, RNG, and all protected sources unchanged. Live Verify must check all 24 protected pins and all ten destinations before Apply; exact existing files are collisions unless identical postimages are explicitly supported by the installer. No checkout copy, staging, clone, Git check or branch/HEAD/status check is allowed.

A successful V1.9.2 58/58 test result may be followed by the static PREPARE_ONLY helper exactly once. It creates 18 descriptors and 18 pending authorization requests only. No Godot, renderer, QImage, pixel capture, D3, audio, FFmpeg/FFprobe, mux, encode, media, dispatch, G4/G5 authority or release authority is authorized. Global status remains `E6_ACCEPTED=0/18`; Matrix V4 candidate/not frozen; G3b incomplete; G4 blocked; G5 not authorized; `release_authority=NONE`.


## Immediate continuity — CHVIS192 V1.9.2

CHVIS191 Apply is complete: 9/9 docs ADD_ONLY, 9/9 postimages rehashed, pins 24/24. CHVIS191 unittest ran 58 tests: 57 pass, one error caused by the test trying to create a symlink without Windows privilege (WinError 1314). Its test guard is consumed; helper guard is absent; helper not run. Never rerun CHVIS191. Use CHVIS192 V1.9.2 only: Verify 24 pins and ten absent destinations, then Apply 10/10 ADD_ONLY. The new versioned test simulates symlink and Windows reparse-point lstat metadata without creating a real symlink; it must pass all 58 tests, no skips. Only after 58/58 PASS may the static PREPARE_ONLY helper run once. No Godot, runtime, pixels, audio, media, G4/G5 or release authority.
