# C11-E Smoke18 status delta — V11 — 2026-12-03

## Added in this delta

- V1.7.1 direct install and postimage audit were PASS: 18/18 ADD_ONLY results, 18/18 postimages, 24/24 protected pins, no copy/staging/clone.
- V1.7.1 unit tests were 31/31 PASS.
- V1.7.1 PREPARE_ONLY helper exited 2 due a defect in the helper itself: pin tuples `(path, bytes, SHA)` were passed to `verify_file(root, path, SHA, bytes)` with `bytes` and `SHA` swapped. The first thrown error was `SOURCE_BYTES_MISMATCH` on D1.1, showing the actual size 2260 followed by the SHA string where the expected byte count should have been. This is not a D1.1 source-drift finding.
- Failure occurred before the internal marker and route plan/report/receipt were created. V1.7.1 external helper guard is consumed and must not be reused.
- Latest snapshot's 16 route-specific files all match their declared size and SHA-256. D1.1 remains unchanged at 2260 bytes / `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`.
- V1.7.2 centralizes tuple conversion for route and execution pin groups and for the post-write source rehash; adds two regression tests. Build suite 33/33 PASS; active-checkout execution remains pending.

## Not changed

No source documents, canonical definitions, renderer, consumer, generator, E4A route, policy semantics, layout geometry or protected pins are changed. All UNKNOWN fields remain UNKNOWN. V1.7.2 remains static PREPARE_ONLY; no Godot, pixels, audio, media, mux, encode, FFmpeg/FFprobe or dispatch.

## State

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.


## V1.7.2 actual active-checkout outcome

- Verify PASS_READ_ONLY: 24/24 protected pins, 18/18 destinations absent.
- Apply PASS_ADD_ONLY: 18 additions; 18/18 postimages and 24/24 pins rehashed; no clone/stage/copy.
- Unit suite 33/33 PASS; helper exit 0. Both V1.7.2 one-shot guards are consumed.
- Runner failed at post-helper path assertion: helper wrote below `...prepare_only_v1` although the runner expected `...prepare_only_v2`.
- Read-only recovery audit PASS: run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`, SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`, sidecar `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`; 3/3 plan/report/receipt and sidecars/links, sources 16/16, future consumers 18, samples 117. No helper/test rerun and no checkout mutation by recovery audit.

## V1.7.3 prepared correction (preflight blocked)

New helper/test/policy paths only. `OUTPUT_REL` is V2, marker V2 under same root, unique run prefix `CHVISROUTEPREP3_`, and 36 tests including three path regressions. New runner verifies the recovery receipt and preserves the historical V1 marker. No existing file is replaced.

## State unchanged

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No runtime, pixels, audio, media, encode, mux or dispatch.


## V1.7.3 direct Verify result and V1.7.4 correction

V1.7.3 runner AST and external package checks passed: ZIP/installer sidecars, 19/19 members, 18 payloads and 24 manifest pins. Direct installer Verify exited 1 on one `ADD_ONLY_COLLISION` at `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V2.md`. Read-only destination scan: 17 absent, 0 exact and 1 different-content collision; protected pins 24/24; archive members 19/19; checkout mutation NONE. Existing V2 preimage 3,583 bytes / `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d`; V1.7.3 payload 8,321 bytes / `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0`. The runner stopped before Apply; tests/helper were not run and V1.7.3 one-shot guards were not created.

Scan run `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`; JSON SHA `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`; sidecar file SHA `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`. V1.7.4 preserves the V2 preimage and reissues the new design content at a V3 destination; all other 17 destination names are retained. The V1.7.4 direct Verify remains mandatory and must independently see 18 absent/addable destinations and 24 exact pins.


## V1.8.0 — next Challenge evidence contract

The V1.7.4 PASS closes static route reconciliation only. V1.8.0 prepares the next Challenge validation schema: 6 rows, 18 envelopes, 117 sample frames, 234 intended pre/post image captures, source/layout/music/editorial registers, without execution. It does not close Challenge visual pixel review, music, layout qualification, E6 acceptance or Smoke18.

Challenge layout: 540×960 logical regions known; 720×1280 delivery transform pending; 1080×1920 master transform unverified. Safe area, CTA, font policy and asset fit unknown. Editorial: title/subtitle HOOK, CTA FOOTER/CTA, player_name/challenge_label blocked/not drawn, language metadata-only; zero-window values remain suppressed. Music: A/B seed840001, C seed840002 metadata only; BPM and music duration null, D3 not invoked.

The next user-visible gate is V1.8.0 native PS5.1/package/preflight/ADD_ONLY/43-test/one-shot helper audit. A future visual runtime route and D3 music generation require separate exact one-shot authorities. Existing CH004 human listening does not imply E6 acceptance; five other Challenge rows remain fresh-required. No Loop or Drill state changes.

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


## CHVIS180 completed PASS

The operator completed CHVIS180 V1.8.0 on the active checkout: Verify PASS; 18/18 direct ADD_ONLY additions; 18/18 postimages; 24/24 protected pins; install links PASS; 43/43 unit tests; helper exit 0; helper plan/report/receipt linked and rehashed; final `CHVIS180_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE`. Guards consumed; no repeat.

## CHVIS190 next engineering step

CHVIS190 defines a separate D-owned consumer/controller/inherited scene for six Challenge selectors; 18 sequential future invocations; 117 sample frames; 234 native/composed capture PNGs. Its helper only rehashes source inputs, writes descriptors and pending authorization requests, and records the static output links. All authorization requests remain pending. Godot, renderer, pixels, D3/audio and media must remain zero in PREPARE_ONLY.

The source package has 58 focused Python tests passing in the build environment. PowerShell 5.1 AST and active-checkout preflight/installation/tests/helper are still to be verified on Windows. The build environment has no native Godot parser, so the GDScript compile gate also remains pending; no source compile PASS is claimed.

Layout/editorial constraints and open fields are unchanged. BPM and duration remain null; visual work does not wait on music. E6 accepted remains 0/18; G3b incomplete; G4 blocked; G5 not authorized; release authority NONE.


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
