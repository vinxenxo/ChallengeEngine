# C11-E E6 phase ledger — V74 — 2026-12-03

## Latest Challenge visual route delta

| Item | Result | Interpretation |
|---|---|---|
| V1.7.1 direct install | PASS, 18/18 ADD_ONLY | Exact postimages, no copy/stage |
| V1.7.1 external install audit | PASS_READ_ONLY | 18/18 postimages, 24/24 protected pins |
| V1.7.1 unit suite | 31/31 PASS | Tests did not cover route-pin argument ordering |
| V1.7.1 helper | BLOCKED, exit 2 | Reversed tuple/API positional argument order; no helper output marker or route reports |
| V1.7.1 helper one-shot guard | CONSUMED | Never rerun V1.7.1 helper |
| V1.7.2 package tests | 33/33 PASS in active checkout | Test guard consumed; never repeat |
| V1.7.2 active install/helper | Apply 18/18 PASS; helper exit 0 | Output-root V1/V2 mismatch reconciled; both guards consumed; never repeat |

## Root cause

Pin declarations are `(relative_path, expected_bytes, expected_sha256)`. `verify_file` accepts `(root, relative_path, expected_sha256, expected_bytes)`. V1.7.1 reversed the tuple fields at the route-source precheck for both `ROUTE_PINS` and `EXECUTION_ROUTE_PINS`, and repeated the same error in the route-source post-write rehash. This produced `SOURCE_BYTES_MISMATCH:<path>:2260:<sha-string>` while size 2260 itself matched the snapshot D1.1 source.

## Evidence boundaries

No V1.7.1 helper project artifacts were emitted because the exception occurred before marker creation. V1.7.2 does not modify any existing source file or protected pin. D1.1, D1.5 and D1.7 are repackaged as unchanged source evidence only.

## Global state

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. No Godot, QImage, pixel capture, audio generation/playback, FFmpeg/FFprobe, mux, encode, media, BatchId or dispatch.


## V1.7.2 output-path reconciliation

| Item | Result | Interpretation |
|---|---|---|
| V1.7.2 direct Verify | PASS_READ_ONLY | 24/24 pins; 18/18 absent destinations; no mutation |
| V1.7.2 direct Apply | PASS_ADD_ONLY, 18/18 | 18 postimages and 24 protected pins rehashed; no copy/staging/clone |
| V1.7.2 tests | 33/33 PASS | Active Python 3.13 tests; external test guard consumed |
| V1.7.2 helper | Exit 0 | Static outputs emitted under V1 root; helper guard consumed |
| Post-run route audit | BLOCKED by package path mismatch | Helper declared V1, contract/runner expected V2 |
| Recovery audit | PASS_EXISTING_OUTPUTS_RECONCILED_NO_RERUN | 3/3 report artifacts/sidecars/links; 16/16 sources; 18 instances; 117 samples |
| V1.7.2 guards | 2/2 consumed | Never repeat tests/helper |
| V1.7.3 | BLOCKED_BEFORE_APPLY | Installer Verify found one different-content V2 design-doc collision; scan verified 17 absent / 1 collision; no tests/helper/guards |
| V1.7.4 | PREPARED | Preserve existing V2 design doc; add the new design at V3 path; use exact V1.7.3 scan receipt and fresh 18/18 preflight |

Recovery run `CHVISROUTEPREP2_20261202T222146Z_319A6F35`; audit SHA `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`; sidecar SHA `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`. The V1.7.2 V1 output is historical evidence and is not moved, renamed or overwritten.


## V1.7.3 read-only destination scan and V1.7.4 disposition

| Item | Result | Interpretation |
|---|---|---|
| V1.7.3 runner AST/package integrity | PASS | 19/19 archive members; 18 payloads; 24 manifest pins |
| V1.7.3 installer Verify | BLOCKED, exit 1 | No Apply; exact existing V2 design-doc path collision |
| Active destination scan | 17 absent / 0 exact / 1 collision | 24/24 protected pins and 19/19 members pass; no checkout mutation |
| Collision preimage | 3,583 bytes / `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d` | Preserve existing V2 document |
| V1.7.3 payload | 8,321 bytes / `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0` | Re-publish as V3 filename; do not replace V2 |
| V1.7.3 tests/helper | NOT RUN | Verify stopped before Apply; no guards consumed |
| V1.7.4 | PREPARED | New destination V3; unchanged helper/test V3; fresh native Verify required |

Destination-scan run `CHVIS173DESTSCAN_20261203T035809Z_4A85BD5F`; report SHA `723682c55cf08f6e8e84ab4e252be77bffce70a75d6a93a5b445fba3958edeb6`; sidecar file SHA `2f0761a3ea4516c9565ece8ef7acca8979325f0415ea4c1b42f0500e35fbf27a`. The V1.7.4 runner verifies this receipt and then performs a new full 18-destination preflight.


## V1.8.0 — Challenge visual/editorial/layout/music seam

State: package build / PREPARE_ONLY engineering. Upstream accepted inputs: V1.5.2 six-selector contract (18 probes, 117 frames, 24 pins) and V1.7.4 static route reconciliation. New planner validates upstream evidence and produces future invocation/register outputs only. Expected 18 process descriptors, 234 image captures planned, no Godot/QImage/pixel/audio/D3/media execution. Layout safe areas/CTA/typography/asset-fit and master transform remain unknown. Music BPM and music duration remain null. Editorial remains bound-envelope driven; identity fields are blocked and language is metadata only.

Next evidence: native PowerShell 5.1 AST, external archive/installer/sidecar and manifest validation, live preflight of 18 destinations/24 pins, direct ADD_ONLY receipt, 18 postimage rehash, 24 pin rehash, 43/43 tests, one-shot helper plan/report/receipt/marker audit.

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


## CHVIS180 — 2026-12-03 — PASS

Operator result: `CHVIS180_FINAL=PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE`. Verify PASS_READ_ONLY; 24/24 protected pins; 18/18 destinations absent; direct ADD_ONLY Apply 18/18; postimages 18/18; protected pins 24/24; plan/receipt/preflight links PASS; 43/43 tests PASS; helper exit 0; helper plan/report/receipt links and rehash PASS. Test and helper one-shot guards consumed. Do not rerun. No runtime, renderer, pixels, audio, D3 or media.

## CHVIS190 — next D-owned visual capture PREPARE_ONLY unit

The next package adds six-selector D-only consumer/controller/inherited scene and static helper. Planned: 18 sequential processes, one E6 D-envelope per process, max concurrency 1, 117 sample frames, 117 native/composed pairs and 234 PNGs. Runtime remains held by separate per-invocation authorization requests. Each request records null Godot path/version/SHA, null exact argv, 180-second proposed timeout with approval false, no audio/D3/media and `release_authority=NONE`.

All descriptors and requests are hash/sidecar-linked. Canonical Challenge JSON references require declared SHA plus live rehash; D envelopes require declared SHA plus sidecar. The report contains a 18-entry authorization-request manifest including bytes/SHA/sidecar SHA; receipt binds the manifest digest.

No native Godot/GDScript parse occurred in the assistant build environment. This remains an explicit pending pre-runtime gate. CHVIS190 helper/runner must not invoke Godot. No runtime, pixels, D3/audio, FFmpeg/FFprobe, mux, encode or media.

Editorial remains envelope-bound: title/subtitle HEADER/HOOK, CTA FOOTER/CTA, half-open ranges, zero/empty suppression; player_name/challenge_label blocked/not drawn; language metadata only. Layout source geometry remains 540×960 with Header 540×144, Body 540×672 and Footer 540×144. Safe area/CTA geometry/crop remain unknown; 720×1280 transform unmeasured; 1080×1920 unverified. Music BPM/duration remain null.

Governance remains `E6_ACCEPTED=0/18`, Matrix V4 candidate/not frozen, G3b incomplete, G4 blocked, G5 not authorized, release authority NONE.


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
