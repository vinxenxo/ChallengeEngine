# C11-D → C11-E Smoke18 full-family roadmap — V193 — 2026-12-03

## Objective and governance

Close Smoke18 as exactly 18 audiovisual top-level rows: six Challenge, six Visual Loop and six Visual Drill. CLI-first remains mandatory; replacement GUI is deferred until Smoke18, Matrix101, E8 acceptance/freeze and separately approved cutover.

Global state remains `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## New incident: V1.7.1 helper argument-order defect

V1.7.1 direct installation itself passed: 18/18 ADD_ONLY payloads, exact postimages 18/18, protected source pins 24/24, with no checkout clone/staging/copy. The external install audit also passed. Its 31/31 unit tests passed.

The V1.7.1 PREPARE_ONLY helper then exited 2 before creating its internal marker or any plan/report/receipt. The reported `SOURCE_BYTES_MISMATCH` was a helper call-site defect, not evidence that D1.1 had drifted. Both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS` are declared as `(relative_path, expected_bytes, expected_sha256)`, while `verify_file` accepts `(root, relative_path, expected_sha256, expected_bytes)`. Three code paths supplied those fields in the wrong order. The exact error rendered the real file size `2260` next to the 64-character SHA string as the supposed expected byte count.

The V1.7.2 helper live route-source verification and subsequent read-only recovery audit rehashed 16/16 current route-specific source files successfully. The earlier snapshot cross-check covered only its available entries and is not treated as a substitute for that live verification. D1.1 is still 2,260 bytes / SHA-256 `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`. Do not edit or relax D1.1 or any source pin. The V1.7.1 helper external one-shot guard is consumed; do not rerun it. The failure occurred before the helper's first project write.

## V1.7.2 surgical correction

V1.7.2 introduces a single `verify_source_pin_group()` adapter for the declared tuple order and `verify_route_source_pins()` for both groups. The same canonical path is used during initial validation and post-write rehash. Two regression tests assert exact SHA/byte argument order across both groups and prove size/SHA drift still fails closed. All other route logic, 24 protected pins, upstream V1.6.0 evidence, policy proposal semantics, mapping values, geometry unknowns and governance remain unchanged.

V1.7.2's 33 tests passed in the active checkout; direct Verify/Apply added 18/18 payloads and rehashed 18 postimages plus 24 protected pins. Its helper exited 0 but wrote to output root V1 while the runner expected V2. The operator's recovery audit revalidated the existing plan/report/receipt and sidecars/links, 16/16 source evidence, 18 future consumer instances and 117 samples. Both V1.7.2 one-shot guards are consumed; do not rerun or move the V1 outputs. V1.7.3 was packaged to correct the helper output root to V2, but its direct Verify stopped before Apply on one existing documentation-path collision. V1.7.4 preserves that V2 file and assigns the new design payload a V3 filename.

## Challenge route remains static-only

- D1.1: nine mapping rows; selected six video/presentation/assets recovered, native timing and logical geometry UNKNOWN.
- D1.7: nine unique mappings; selected six reference `instagram_reels_v1` at 540×960 with 720×1280 delivery; timing, geometry, copy, typography, safe areas, CTA geometry and asset-fit remain UNKNOWN.
- D1.5 defines only Header (0,0,540,144), Body (0,144,540,672) and Footer (0,816,540,144). It does not define safe-area insets, CTA geometry, typography or asset crop/fit.
- D renderer checkpoints remain 14/14 review-chain parity, 0/14 visual payload consumption and 0/5 approved Challenge D9.9 visibility windows.
- Current consumer remains pinned to CHALLENGE_004-only E4A policy. E4A pixel runner is CH004-only. No six-selector MovieWriter coordinator or approved visual-only capture route is established.
- `GeneradorMaestro.gd` validate-only remains frame-suppressed after its disabled audio-hook call; the non-validate route remains unsuitable as an unguarded visual-only path.

A V1.7.2 pass can establish only static route evidence and the future 6-selector / 18-envelope proposal. It cannot authorize Godot, QImage, pixel capture or media.

## Next order

1. Complete V1.7.4 with its native PowerShell 5.1 AST runner: verify the V1.7.2 recovery receipt and V1.7.3 destination-scan report/sidecars; rehash ZIP/installer members; independently require 24 exact protected pins and 18 absent/addable destinations after the V3 document path correction; only then perform direct ADD_ONLY Apply and audit plan/receipt links, 18 postimages and 24 pins.
2. Run the unchanged V3 helper/test package from V1.7.3 (36 tests) under fresh V1.7.4 one-shot guards, then execute helper V3 once. Its output root and V2 marker must both be under `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`; its run ID begins `CHVISROUTEPREP3_`. Preserve the historical V1.7.2 V1 output and marker. Never rerun a consumed guard.
3. If static reconciliation passes, design the D-owned successor consumer/coordinator and resolve actual D9.9 editorial-window and geometry decisions. Keep runtime held until exact executable, argv, capture/output allowlist, timeouts, failure behavior and separate operator authority are defined.
4. Resolve Challenge BPM/duration before D3 generation; prepare Drill existing-source sync route without mux; obtain Loop branch/colorimetry/resampler decisions.
5. Reconcile all 18 row predicates, then G3b/Matrix V4. G4/G5 remain separate.

No Godot, QImage runtime, D3 generation, FFmpeg/FFprobe, mux, encode, generated media, BatchId, dispatch or release authority is authorized by this roadmap.


## V1.7.2 outcome, V1.7.3 preflight block and V1.7.4 correction

V1.7.2 direct active-checkout Verify and Apply passed: 18/18 new ADD_ONLY payloads, 18/18 postimages and 24/24 protected pins; no clone, stage or checkout copy. Its 33/33 tests passed. The helper exited 0, created the static evidence, and consumed its own one-shot guard. The post-run runner rejected the output path because the helper's `OUTPUT_REL` was V1 while the installer/runner contract expected V2. The operator's read-only recovery audit reconciled the plan/report/receipt (3/3 hashes, sidecars and links), 16/16 route source evidence, 18 future consumer instances and 117 samples. Recovery audit SHA-256 `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`; sidecar file SHA-256 `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`. V1.7.2 guards are consumed. Do not rerun V1.7.2 tests/helper or alter/move the V1 outputs.

V1.7.3 adds a new helper/test/policy/doc set under version-unique paths. It corrects only the new helper `OUTPUT_REL` to `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`, uses the V2 marker under that path, and uses `CHVISROUTEPREP3_` run IDs. It adds three regressions and expects 36 tests. Its runner verifies the V1.7.2 recovery receipt, preserves the old V1 marker hash, and requires the new V2 root absent before the new one-shot helper. No D1.1/D1.5/D1.7 source changes, geometry decisions, field-window decisions or policy approvals occur.

The next engineering milestone remains static Challenge route reconciliation, followed by design of a D-owned successor visual consumer/coordinator and separate operator decisions for geometry/field windows. Challenge fresh A/V still required for CH001/002/005/006/007; CH004 reuse remains conditional. Loop still waits for explicit branch, colorimetry and resampler inputs. Drill source reuse stands. All 18 row gates remain to be reconciled before G3b/Matrix V4. No runtime or media authorization.


## V1.7.3 destination collision and V1.7.4 resolution

V1.7.3 reached runner AST PASS, archive/installer/sidecar PASS, 19/19 archive-member rehash, 18 payloads and 24 manifest pins PASS. The installer Verify process exited 1 before Apply. The read-only full destination scan on the active checkout independently confirmed 19/19 archive members and 24/24 protected pins, with 17 absent destinations and one `COLLISION_DIFFERENT_CONTENT` at `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V2.md`. Expected payload: 8,321 bytes / `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0`; actual file: 3,583 bytes / `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d`. No checkout mutation, Apply, tests, helper or V1.7.3 guards occurred. Destination-scan run `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`; report SHA-256 `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`; sidecar file SHA-256 `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`.

V1.7.4 retains the existing V2 file untouched and changes the new design destination to `C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V3.md`. The runner verifies the blocked V1.7.3 scan as historical evidence, then calls the unmodified direct installer Verify, which must independently return 18/18 absent/addable and 24/24 pins. The package does not assume the previous scan remains current.


## V1.8.0 Challenge visual/editorial/layout/music PREPARE_ONLY package

V1.7.4 completed direct active-checkout install 18/18 ADD_ONLY, postimage rehash 18/18, protected pin rehash 24/24, 36/36 unit tests and its V3 static route helper. The route remains runtime held and media zero. V1.8.0 adds a separately versioned static seam planner that reads (does not rerun) the accepted V1.5.2 18-probe/117-frame descriptor contract and V1.7.4 route receipt. Its outputs are a policy proposal, 18 future invocation descriptors, 234 planned pre/post capture images, a layout measurement register, a row-specific music decision register and an editorial assertion matrix.

The helper must validate all 24 protected pins and 16 route sources, V1.5.2 contract/report/receipt hashes and sidecars, V1.7.4 marker/plan/report/receipt hashes and sidecars, 18 envelope projections, all 117 sample frames, phase ranges, field windows, visible-field sets and native CTA owners. It emits only plan/report/receipt JSON and sidecars plus a single-use PREPARE_ONLY marker. Do not rerun the accepted upstream V1.5.2 or V1.7.4 helpers.

Layout remains 540×960 logical with Header/Body/Footer regions 540×144 / 540×672 / 540×144. Delivery 720×1280 is a post-capture relation, not yet measured. Master 1080×1920 remains unverified. Safe areas, CTA geometry, final typography, asset crop/fit and text clipping require actual authorized pixel measurements. Current C11C code metrics are observations, not E6 policy.

Editorial fields remain envelope-driven: title/subtitle in HOOK/HEADER; CTA in CTA/FOOTER; player_name/challenge_label blocked/not drawn; language metadata-only. Half-open windows and intentional zero-window suppression have no fallback. The helper does not hardcode row strings or create a substitute editorial policy; the future capture controller must read text values from the exact active bound envelopes.

Music remains metadata-only. D3 V5 / `challenge_8bit_v1`, A/B=840001 and C=840002, with gameplay seeds fixed per selector. Source durations derived from frames/fps are reference facts only. BPM and music duration stay null; no D3 invocation, audio, playback or media. Operator decisions and separate execution authority are still required.

Next: run V1.8.0 native PS5.1 AST + exact archive/sidecar/member/pin/destination preflight; direct ADD_ONLY Apply only after 18 absent/addable destinations; rehash postimages and 24 pins; 43 regression tests; helper once; verify all generated links. On PASS, implement—but do not execute—D-owned visual-only successor design and precise runtime authorization. Resolve music BPM/duration separately. Preserve all Loop/Drill status and do not repeat accepted gates.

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


## CHVIS180 PASS and next execution unit — CHVIS190

The operator completed CHVIS180 V1.8.0 on the active checkout. Direct Verify passed (24/24 protected pins; 18/18 absent destinations); direct ADD_ONLY Apply added 18/18; 18 postimages and 24 protected pins were rehashed; install plan/receipt/preflight links passed; unit tests passed 43/43; the one-shot helper exited 0 and its plan/report/receipt were linked and rehashed. Final console marker: `CHVIS180_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE`. Both CHVIS180 unit-test/helper guards are consumed; do not repeat.

The next engineering package is CHVIS190, a D-owned pixel-capture route PREPARE_ONLY for the six Challenge selectors and their 18 already-bound E6 probes. It is not a MovieWriter or media route. It adds a successor consumer, inherited scene and controller outside C11-C; `GeneradorMaestro.gd`, `Main.tscn`, the old E4A CH004-only path, C11-C, D4.8 V2, timeline and RNG remain unchanged.

CHVIS190's plan is 18 sequential processes (one D envelope per process; max concurrency 1), 117 sample frames, 117 native/composed pairs and 234 planned PNGs. For each sample it uses `RenderingServer.frame_post_draw`, reads a 540×960 viewport image, stores NATIVE_PRE_D, applies D using the saved native render model/source frame, holds one controller process cycle, then reads COMPOSED_POST_D. Runtime checks Body-region pixel identity, reserved-band edge samples, exact E6 half-open field visibility, blocked identity fields, metadata-only language and CTA ownership. The controller overrides the audio/export hook without calling its parent; D3/audio/media remain zero.

The CHVIS190 helper consumes CHVIS180 plan/report/receipt and marker; it rehashes 24 protected pins and 16 route pins plus all 18 canonical-config/envelope inputs. Canonical Challenge JSONs are pinned by declared SHA and live rehash (a `.sha256` sidecar is not mandatory where the repository has none); every D envelope requires a matching `.sha256` sidecar. It emits 18 descriptors and 18 pending authorization requests, each with a sidecar, with full hashes bound through report/receipt. It executes no Godot, renderer, pixels, audio or media.

**Runtime remains separately held.** No GDScript native parse was performed in the build environment (no local Godot parser binary); do not claim source compilation. Before any visual runtime invocation, collect and verify the actual installed Godot executable path/version/SHA, run a non-headless import/parser/compile gate only under its own explicit permission, bind exact command arguments/working directory/output directories and stop-first-failure handling, and create exact per-invocation one-shot authorization. The current 180-second proposed timeout is not approved by implication and remains unapproved until explicitly accepted. Never run `--headless`, `--validate-only` or `--audio-output` for pixel capture.

The visual route is independent from music generation. Seeds A/B=840001 and C=840002 remain metadata-only; BPM and music duration stay unresolved. Continue visual engineering and source-layout measurement without waiting for D3; no audio defaults or CH004 seed may be inferred.

## Current next order

1. Install CHVIS190 by direct ADD_ONLY after a read-only preflight of all 18 destinations and 24 protected pins; run its 58 focused tests and one-shot PREPARE_ONLY helper; preserve the output and guards.
2. Verify all 18 descriptors, 18 sidecar-bound pending authorization requests, 117 sample assertions, 234 future captures and exact links. Report that native GDScript compilation is still unverified until the local executable is provided.
3. Prepare the separate Godot parse/compile and runtime-authority gate. No pixels until that independent gate and the explicit one-shot runtime authorization are satisfied.
4. Continue Challenge music parameter decision independently (BPM and duration policy still null), then separately validate D3 inputs/route.
5. Keep Loop's branch/colorimetry/resampler decisions and Drill's final D+E sync QA in their own lanes; do not repeat LSEQ or accepted Drill evidence.
6. Reconcile all 18 E6 row predicates before G3b/Matrix V4; G4/G5 and release authority remain separately blocked.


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
