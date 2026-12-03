# Challenge visual runtime route design — V6 — 2026-12-03

## Purpose and current defect

V1.7.2's active direct installation and its read-only postimage audit passed, and its 33/33 active-checkout unit tests passed. Its helper process returned exit 0 and generated a complete static plan/report/receipt plus marker. A post-run runner assertion then failed because the helper wrote to output root V1 while the package contract and runner expected output root V2.

The defect is a single path declaration in the V1.7.2 helper: `OUTPUT_REL` pointed to `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v1`. The marker filename/schema was already V2 and therefore appeared inside the V1 folder. The recovery audit verified the existing V1 outputs and their sidecars/links without rerunning the helper. It did not move or rewrite them.

## V1.7.2 incident evidence

- Direct active-checkout Verify: PASS_READ_ONLY, 24/24 pins, 18/18 absent destinations.
- Direct active-checkout Apply: 18/18 ADD_ONLY additions; exact postimages 18/18; protected pins 24/24; no clone, staging or checkout copy.
- Unit tests: 33/33 PASS; external test guard consumed.
- Helper process: exit 0; external helper guard consumed.
- Helper run id: `CHVISROUTEPREP2_20261202T222146Z_319A6F35`.
- Read-only recovery audit: `PASS_EXISTING_OUTPUTS_RECONCILED_NO_RERUN`; audit SHA-256 `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`; sidecar file SHA-256 `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`.
- The audit confirms V1 helper output versus V2 runner expectation, 3/3 plan/report/receipt hashes, sidecars and links, 16/16 source evidence, 18 future consumer instances and 117 sample descriptors.
- Never rerun V1.7.2 tests/helper or regenerate its V1 output. Its guards are consumed; the old output is retained as historical evidence.

## V1.7.3 output-root correction package (blocked before Apply)

V1.7.3 adds a new helper and new test module at version-unique ADD_ONLY paths. The new helper sets `OUTPUT_REL` to `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`, uses `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json` below that exact root, and emits a distinct `CHVISROUTEPREP3_` run id. The policy proposal remains semantically unchanged but is copied to a new version-unique path. Existing 16 route pins, 24 protected pins, upstream V1.6.0 links, selectors, envelope mapping and all route findings remain unchanged.

Three new regressions prove: (1) output root is exactly V2 and not V1; (2) marker name/path and run-id namespace match the V2 contract; and (3) the D9 scanner ignores the new helper's own token reference. Total suite: 36 tests.

The V1.7.3 runner rehashes the V1.7.2 recovery audit receipt before install, preserves the old V1 marker hash, requires the V2 output root absent before its helper stage, then verifies every newly emitted plan/report/receipt, sidecar and marker link under V2. It creates fresh V1.7.3-specific one-shot guards. A consumed guard is never repeated.

## Unchanged route findings and authority

The V1.6.0 geometry evidence, D1.1/D1.5/D1.7 mappings, D renderer audit (14/14 review-chain parity, 0/14 visual payload consumption), zero approved universal-field windows (0/5), CH004-only E4A consumer/pixel backend, and absence of an executable six-selector visual-only runner remain unchanged. The static route remains `BLOCKED_NOT_EXECUTABLE`.

No Godot, QImage, pixel capture, renderer, D3 generation, FFmpeg/FFprobe, audio, mux, encode, media, BatchId, dispatch or release operation is authorized. `release_authority=NONE`, G4 remains BLOCKED, G5 remains NOT_AUTHORIZED, and E6 acceptance remains 0/18.


## V1.7.3 destination collision and V1.7.4 ADD_ONLY resolution

V1.7.3's native PS5.1 runner passed AST, archive/installer sidecars, 19/19 member rehash and manifest cardinalities. Direct installer Verify exited 1 before Apply because the V2 pixel-layout design destination already existed with different content. A subsequent read-only full scan proved 19/19 archive members and 24/24 pins, 17 absent destinations and the single collision described in the pixel-layout V3 design document. No checkout mutation, tests, helper or V1.7.3 guards occurred.

V1.7.4 changes only the new pixel-layout document destination from V2 to V3 while preserving the active 3,583-byte V2 file. The V3 design preserves the 8,321-byte V1.7.3 content and appends the V1.7.4 disposition. The V1.7.4 runner binds the exact collision-scan report and relies on a fresh installer Verify for all 18 destinations and 24 pins. The helper V3 and its 36 tests remain byte-identical to the uninstalled V1.7.3 payload.


## V1.8.0 D-owned visual/editorial/pixel seam plan (2026-12-03)

The accepted V1.5.2 contract contributes six rows, 18 nested probes, 117 source-frame descriptors and 6/6 A/B/C visual projection matches. V1.7.4 separately reconciled route sources and kept execution held. V1.8.0 reads both outputs, verifies their hashes/sidecars/links and prepares 18 future sequential invocations (one E6 D envelope per process; maximum concurrency 1).

For each descriptor the future capture pair is NATIVE_PRE_D and COMPOSED_POST_D (234 image captures planned). The D-owned successor controller is still not implemented by this package. The legacy E4A consumer/pixel path remains CHALLENGE_004-only and must not be generalized. A new D-owned implementation must bypass the current audio/export hook without invoking media export, preserve native Challenge rendering, bind the E6 envelope after native presentation bind, and expose an explicit viewport capture boundary. `--validate-only` is not a pixel route because its frame loop is suppressed.

Before any runtime execution, separately pin the actual Godot executable/version/SHA, project and scene, exact CLI argv, non-headless rendering mode, visual-only audio bypass, capture API, process timeout, stop-first-failure behavior, output allowlist, receipt format and one-shot authorization. This package grants none of those permissions.

The draft capture policy proposes a non-headless rendering process and viewport readback after a completed draw. The future implementation must demonstrate actual 540×960 viewport dimensions and image-byte identity before claiming anything about delivery/master transforms. A/B/C pixel identity is expected only because audio is bypassed; no audio or media is produced here.

## CHVIS190 D-owned successor controller — V5 (2026-12-03)

The static CHVIS180 PASS is recorded. CHVIS190 defines a separate successor consumer/controller/scene under `tools/c11d/e6/`. It does not widen or replace the pinned E4A CH004 consumer. The new scene inherits `Main.tscn`; its attached controller extends `GeneradorMaestro.gd` and overrides only `_configure_c11e_live_editorial_consumer`, `_apply_c11e_live_editorial_after_native_bind`, and `_process_audio_export_pipeline`. The latter bypasses the parent hook, so no audio-export bridge is invoked.

For each invocation, the controller accepts one descriptor and one envelope. It verifies the six-selector allowlist, A/B/C variant, one-shot authorization schema, plan binding, descriptor SHA, exact Godot executable path/version/SHA, project root, policy SHA and output-root allowlist. It rejects `--validate-only`, `--audio-output` and headless rendering. A process corresponds to one envelope; no batch/movie-writer coordinator is added.

The sample protocol is two `RenderingServer.frame_post_draw` readbacks around D composition. Native and composed images must both be 540×960; the Body rect `(0,144,540,672)` must hash identically. Header/footer edge samples must be opaque black after D. PNG and raw pixel hashes, image format, byte length and row stride are recorded. The controller pauses one `_process` cycle after the native readback so the same source frame remains on the viewport for the composed readback.

The route remains a TEST_ONLY candidate. The helper's 18 authorization requests are pending, not valid approvals. No runtime is executed until a separately reviewed one-shot authorization binds the live Godot executable, version/hash, exact argv, invocation/output path, timeout and failure policy. D9.9 production visibility windows remain not approved, and G4/G5 remain blocked.


## CHVIS190 implementation detail and gates

The D-owned route is implemented in a separate consumer/controller and an inherited scene. The controller extends the pinned `GeneradorMaestro.gd`; the inherited scene derives from `Main.tscn`. The base generator and scene are not members of the overlay and must remain unchanged. Only the D consumer setup hook, post-native-bind consumer hook and audio/export hook are overridden. The audio/export override returns without calling its parent.

Each one-envelope process validates the exact plan, descriptor, authorization JSON and sidecars in the same run directory; the canonical config path/hash; D-envelope path/hash/sidecar; policy SHA; project root; Godot executable path/version/SHA; exact user argument vector; and an exact per-invocation output directory. Runtime rejects `--validate-only`, headless display, and `--audio-output`. No process is run by PREPARE_ONLY.

Per sample: wait for `RenderingServer.frame_post_draw`; read and save NATIVE_PRE_D; compute native Body hash; apply D to the saved render model using that source frame; hold one controller `_process` cycle; wait for next `frame_post_draw`; read/save COMPOSED_POST_D; compare Body hash; sample reserved-band edge pixels; record pixel/PNG hashes, format, bytes and row stride. The 18 invocations are sequential, concurrency one. Runtime failure policy is STOP_FIRST_FAILURE; no auto-retry.

The PREPARE_ONLY report binds 18 descriptors and 18 authorization-request JSON files, including sidecar hashes. Runtime requests remain pending with Godot path/version/SHA and exact argv unset and timeout approval false. The proposed 180-second timeout needs an explicit operator decision. No GDScript compile claim is made; use the actual local Godot executable for a separate, explicitly scoped parser/import gate before any pixel runtime.

The capture result file is per-invocation and will later require an independent collector to verify all 18 results, 117 pairs, 234 PNGs, triplet pixel identity where expected and cross-row completeness. This design does not itself constitute final E6 acceptance.
