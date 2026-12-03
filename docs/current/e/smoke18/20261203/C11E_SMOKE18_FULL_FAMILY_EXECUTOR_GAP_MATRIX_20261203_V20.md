# Smoke18 full-family executor gap matrix — V20 — 2026-12-03

| Family | Rows | Closed test-only evidence | Open gate / no-repeat rule |
|---|---:|---|---|
| Challenge | 6 | V1.5.2 consumer contract; V1.6.0 geometry PREPARE_ONLY; G2 runtime readback 18/18; CH004 source audio listening PASS | V1.7.2 install 18/18 and tests 33/33 PASS; helper exit 0 generated V1 path instead of V2. Recovery audit reconciled existing outputs; both one-shot guards consumed. V1.7.3 stopped at Verify on one document-path collision; V1.7.4 preserves V2 and reissues the new design under V3, then requires fresh 18/18 preflight before any Apply. D9.9 consumer, field windows, geometry and visual-only capture path remain unproven. Fresh A/V: CH001/002/005/006/007. |
| Visual Loop | 6 | LSEQ full timebase/QImage sequence PASS and six-row review PASS | Final source branch/lineage, range, primaries, transfer, matrix, chroma, bit depth/plane layout and resampler still require explicit operator values. Do not infer `yuvj420p` or raw `pc`. |
| Visual Drill | 6 | Existing source inventory/readback 30/30, sample QImage, 4,380 full-frame QImage compositions and A/C listening PASS for six rows | Reuse existing assets; no regeneration. D+E composition, A/V sync, mux/FFprobe, final playback and visual/audio output review remain separate future gates. |

## Challenge source-pin correction detail

V1.7.1 install and external postimage audit passed. Its helper did not reach marker creation: `(path, bytes, SHA)` tuples were passed to `verify_file(root, path, SHA, bytes)` in the wrong order at both source-group precheck and route post-write rehash. V1.7.2 uses one canonical adapter for both groups and adds two regression tests. No D1.1 edit, pin relaxation, upstream receipt change or protected-pin change is allowed.

## Global gates

18 top-level rows total, not 36. Challenge's A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes. `E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `release_authority=NONE`.


## V1.7.2 / V1.7.3 / V1.7.4 precise disposition

V1.7.2 is not a full pass of the runner because the final path assertion failed after the helper succeeded. Its install, postimages, pins, tests, helper process and outputs were independently reconciled by the recovery audit (run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`, SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`). V1.7.2 one-shot guards are consumed; do not repeat. V1.7.3 adds a separate new helper/test path with the correct V2 output root, marker binding and 36 regression tests. Runtime and media remain blocked.


V1.7.3 Verify was blocked before Apply by the single existing V2 pixel-layout document collision; the read-only scan report recorded 17 absent / 1 collision and 24/24 pins. Do not rerun V1.7.3. V1.7.4 renames only the new document destination to V3, retains the helper/test V3 bytes and 36-test suite, verifies the exact collision receipt, and must obtain a fresh 18/18 absent / 24/24 protected-pin Verify before Apply. All runtime and media gates remain blocked.


## Challenge V1.8.0 register status

| Area | Static source known | Runtime evidence | Open items |
|---|---|---|---|
| Visual route | V1.7.4 route-source audit 16/16; V1.5.2 contract 18/18 probes | No six-selector pixel readback | D-owned successor, exact argv, timeout, failure stop, viewport capture allowlist, one-shot authority |
| Pixel/layout | 540×960 logical, Header/Body/Footer dimensions | 0 captures | Safe area, CTA bounds, typography, asset fit, delivery/master transforms |
| Editorial | Field windows and 117 expected states | 0 D-consumer pixel assertions | Actual text consumption, clipping, CTA owner runtime counters; player/challenge identity still blocked |
| Music | D3 V5/profile, six gameplay seeds and A/B/C music seeds | 0 D3, 0 audio | BPM and duration policy; separate D3 TEST_ONLY authorization |

Drill and Loop gates remain independently governed and are not changed by this Challenge package.

## CHVIS180 outcome — 2026-12-03

The operator completed CHVIS180 V1.8.0 successfully on the active checkout. Direct Verify passed with 24/24 protected pins and 18/18 absent destinations; direct ADD_ONLY Apply added 18/18; 18/18 postimages and 24/24 pins were rehashed; plan/receipt/preflight links passed; unit tests passed 43/43; the PREPARE_ONLY helper exited 0 and its plan/report/receipt were independently linked and rehashed. Final console status: `CHVIS180_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE`.

This PASS closes only the V1.8.0 static register/preparation gate. It does not accept any E6 row, run Godot, capture pixels, create audio or media, authorize renderer input, or change G3b/G4/G5/release authority. The CHVIS180 unit-test and helper one-shot guards are consumed; do not rerun them.

## CHVIS190 next phase — D-owned pixel capture route PREPARE_ONLY

CHVIS190 introduces a separate D-owned successor consumer, controller and inherited scene. The old `C11EChallengeLiveEditorialConsumer.gd` and E4A pixel route remain CHALLENGE_004-only and are not widened. `GeneradorMaestro.gd`, `Main.tscn`, C11-C files, simulation, timeline, RNG, D4.8 V2 and source pins remain unchanged.

The controller is attached to a scene inheriting `Main.tscn` and extends the pinned `GeneradorMaestro.gd`. It overrides only three D-edge hooks: consumer configuration, post-native-bind consumption, and the audio/export hook. The audio/export override returns without calling its parent; D3/audio/media remain zero. Runtime is still held by a separate one-shot authorization record.

The planned capture protocol is one process per E6 envelope: 18 sequential invocations, maximum concurrency one, 117 frame descriptors and 234 PNGs. For each sample the controller waits for `RenderingServer.frame_post_draw`, reads the viewport image for NATIVE_PRE_D, applies the D consumer using the saved native render model and same source frame, pauses one `_process` cycle, waits for the next `frame_post_draw`, and captures COMPOSED_POST_D. It requires a 540×960 viewport, compares native and composed Body-region pixel hashes, checks reserved header/footer edge samples and records pixel hash, PNG hash, format, byte count and computed row stride.

The helper reads the successful CHVIS180 plan and rehashes the active source pins/config/envelope sidecars. It writes 18 invocation descriptors and 18 pending authorization requests only. No Godot, renderer, QImage, pixel capture, D3, audio, FFmpeg/FFprobe, mux, encode or media process is run by CHVIS190 PREPARE_ONLY.

Before runtime authorization, the next gate must verify the live Godot executable path, version and SHA-256, native GDScript parse/compile, exact argument vector and working directory, output allowlist, one-shot authorization text, timeout and stop-first-failure handling. The proposed 180-second timeout is not approved by implication and must remain a pending value until reviewed.

Global state remains `E6_ACCEPTED=0/18`; Matrix V4 is candidate/not frozen; G3b incomplete; G4 blocked; G5 not authorized; `release_authority=NONE`.


## CHVIS190 Challenge visual gap update

| Gap | Current state | Next evidence |
|---|---|---|
| CHVIS180 visual/editorial/layout/music registers | PASS_PREPARE_ONLY | Do not rerun; consume its exact linked plan/report/receipt |
| Six-selector D-owned consumer route | Implemented as new TEST_ONLY source payload; not installed yet | Direct ADD_ONLY + 58 focused tests + static PREPARE_ONLY plan/receipts |
| Native GDScript parse/compile | NOT VERIFIED | Actual local Godot binary and non-headless parser/import evidence under separate bounded permission |
| 18 runtime pixel invocations | HELD | Exact local executable identity, argv, working directory, output allowlist, timeout decision, one-shot authorization per descriptor |
| 117 native/composed pairs / 234 PNGs | PLANNED ONLY | Future authorized runtime and independent aggregate image audit |
| Challenge music BPM/duration | PENDING | Operator decisions; separately validate D3 V5 request |
| Layout safe area / CTA / transforms | UNKNOWN | Measure actual rendered output; do not infer |

The visual D-owned lane can progress independently of music parameter decisions. CH004 historical E4A remains CH004-only; it is not the six-selector capture engine.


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
