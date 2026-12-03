# C11-E Challenge six-selector pixel/layout gate design V6 — 2026-12-03

**State:** DESIGN / PREPARE_ONLY — not installed, not preflighted against the live checkout, not authorized for execution.

## 1. Purpose

Define the next independent visual evidence stage after the V1.5.2 six-selector consumer contract PASS. It must consume the 18 existing E6-bound Challenge D envelopes and their 117 sample-frame descriptors, and measure rendered layout/pixel behavior without repeating G2 or rebuilding the descriptor contract.

This is not a MovieWriter, media-export, audio, mux or production stage. The G2 one-shot authorization is consumed and must not be reused.

## 2. Current contract inputs

- V1.5.2 visual-consumer run: `CHALLESIXVISCONTRACT_20261202T102621Z_3C23022A`.
- Contract SHA-256: `f228aa7d9f484a594143f10c625699d58c1d1cc07eef6ed64a1712edc41e49ff`.
- Six rows; 18 probe descriptors; six logical visual-source slots; 117 sample-frame descriptors; 6/6 A/B/C visual projections.
- Source lineage was checked as 36 content files + 36 sidecars = 72 checks; source pins 24/24.
- Do not rerun this helper or rehash G2 logs again absent a concrete regression. The pixel gate must rehash its immediate exact inputs as its own preflight.

## 3. Source-level layout facts confirmed in the read-only 2026-12-01 snapshot

The snapshot is read-only context and not proof of the current live source bytes. The next live preflight must rehash every dependency before execution.

- `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd` has a six-field allowlist: title, subtitle, player_name, challenge_label, call_to_action, language.
- `title` and `subtitle` are HEADER fields; CTA is FOOTER. The live consumer mounts the existing `C11CVisualEditorialLayer` on `UnifiedSocialFrame`, forces reserved header/footer backgrounds opaque black while the E6 envelope is enabled, and shows each field-bearing text/rule only when the corresponding region is active.
- `player_name` and `challenge_label` are `BLOCKED_GEOMETRY_UNRESOLVED` in the envelope contract and the E6 fixture explicitly requires them to remain unknown or blocked. The pixel gate must verify they are not drawn; it must not invent positions or render them.
- `language` is metadata-only.
- The consumer applies D after the native Challenge render-model bind and preserves native hook/countdown/CTA visibility according to the validated source-phase model. Native CTA ownership must be measured from the runtime summary, not inferred.
- Observed snapshot hashes (for planning only): `C11EChallengeLiveEditorialConsumer.gd` `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc`; `GeneradorMaestro.gd` `d42782e8f5bb94ff0ede653a1c4624dc91541cc8203abf136b09a8fc288a7d82`; `C11EChallenge001E2.gd` `4787b4459eb509117c6d752d1b6744236bb5a291372f2ef5a5cb1eb58755dae5`; `c11e_challenge_editorial_presentation_adapter.gd` `d17568882eb63ba2eb48649cb9cd46edafe122d72c0c5ed29275e79b8d6d5846`.

## 4. Pixel assertions required

The executor must derive actual region geometry from live pinned C11C/D layout sources and the active `UnifiedSocialFrame`; no geometry may be guessed from another family or from Drill's 720x1280 layout.

For every declared sample descriptor:

1. Capture the native frame immediately before D editorial application and the composed frame immediately after D application, without mutating the source frame.
2. Verify exact dimensions, pixel format, stride/byte length and deterministic frame identity against the live pinned profile/contract.
3. Verify that native body/gameplay pixels remain identical outside the approved D-owned header/footer regions.
4. Verify reserved header/footer regions are opaque black, including periods with no visible text.
5. Verify title/subtitle pixels occur only in the approved HEADER rectangle and active source windows; CTA pixels occur only in FOOTER and its approved CTA source window.
6. Verify inactive text/rules are hidden and no stale value leaks across phase boundaries.
7. Verify `player_name` and `challenge_label` remain non-rendered while their disposition is geometry-blocked; verify `language` is not drawn.
8. Record actual header/footer owner frames and native CTA owner frames from the runtime; never infer counts when the source summary did not record them.
9. Confirm A/B/C visual input projection equivalence. A/B/C visual pixel results should be compared only for their shared gameplay/editorial inputs; their different music seed is not a visual difference source.

A helper PASS is not human visual acceptance. The pixel report must preserve reviewable sample evidence or an explicit visual-review representation, and operator review remains a separate predicate.

## 5. Runtime architecture constraints

- The existing D consumer is a single-envelope instance. Eighteen descriptors do not constitute a batch orchestrator.
- The exact run plan must explicitly identify one runtime process per envelope (18 sequential invocations, max concurrency 1) unless a source-proven alternative is demonstrated. Do not silently add a MovieWriter or broaden the D consumer.
- No G2 rerun. No use of the consumed G2 one-shot token.
- A dedicated readback harness must capture `UnifiedSocialFrame`/viewport pixels at the sample indexes without invoking a delivery encoder, audio pipeline or media writer.
- Whether Godot `--headless` can provide the required viewport pixels must be proven by a narrowly scoped harness/runtime preflight. Do not assume headless pixel capture works; stop before execution if the backend cannot supply the required render target.

## 6. Required bounded authorization package before any runtime

The successor package must define and hash-pin:

- exact Godot executable path, version token and SHA-256;
- Python/PySide versions if used by the pixel reader;
- the 18 envelope JSONs and sidecars, source configs, scene/script, D consumer, adapter, C11C layer, presentation profile, fonts, assets and all support files;
- exact argv for import and each envelope run, working directory, environment, process count, concurrency, timeout, stop-on-first-failure and cleanup rules;
- exact evidence output root and maximum file cardinality, exclusive-create behavior, no overwrite, no reparse/symlink paths;
- report/receipt schema, pixel-region checks, source pre/post rehash and post-run protected pins;
- prohibited side effects: no MovieWriter, FFmpeg, FFprobe, D3/D3.3, audio, mux, encode, MP4/WAV/PCM/AAC, renderer dispatch, BatchId, production or release.

The exact policy and manifest hashes must be reviewed and approved independently before a one-shot authorization record can be created. Generic TEST_ONLY continuation is not the pixel-run authorization.

## 7. Smoke18 boundaries and remaining family dependencies

- Challenge CH001/002/005/006/007 remain fresh A/V rows. `tempo_bpm` and `duration_seconds` remain null; the generic `challenge_8bit_v1` style profile specifies timbre/harmony/rhythm/texture/determinism but contains no BPM or duration. Do not infer either value or copy historical CH004 defaults.
- CH004 E4A7 audio listening is operator PASS, but CH004 remains conditional until current E6 fixture consumption and pixel/layout evidence pass.
- Drill existing source A/C audio listening is operator PASS for six rows; final D+E A/V output and sync remain unproven and require a separate exact media authorization.
- Loop remains blocked on final source lineage, color range, primaries, transfer, matrix, chroma location, bit depth/plane layout and resampler algorithm/quality. Preserve LSEQ; do not normalize `yuvj420p` or raw `pc`.

Global state remains `E6_ACCEPTED=0/18`; Matrix V4 candidate-not-frozen; G3b incomplete; G4 blocked; G5 not authorized; release authority none. C11-C and D4.8 V2 stay immutable.


## CHVIS172 / CHVIS173 / CHVIS174 path disposition

V1.7.2 completed static source analysis but wrote its marker and plan/report/receipt below output root V1, contrary to its V2 contract. The operator's read-only recovery audit reconciled the existing outputs and one-shot guards; do not rerun V1.7.2. V1.7.3 changes only the new helper's output root to V2 and audits the V2 marker path. This path repair does not close any layout unknown: the master transform, safe areas, CTA geometry, typography and asset fit remain unverified.


## V1.7.3 ADD_ONLY collision and V1.7.4 resolution

The V1.7.3 runner completed its archive/member/pin checks, then direct installer Verify stopped before Apply. The read-only destination scan found 17/18 destinations absent and one real `ADD_ONLY` collision at `docs/current/e/smoke18/20261202/C11E_CHALLENGE_PIXEL_LAYOUT_GATE_DESIGN_20261202_V2.md`. The active file is 3,583 bytes / SHA-256 `7a0ea16c9e2e266bfee8ee6159a670a5794f8e45b6331f355450b8043ec0982d`; the V1.7.3 payload is 8,321 bytes / SHA-256 `07fb69074c876103acbd4a64e3fb374d41048f21fb05cdb457a58b947f60f0a0`. The existing V2 file is preserved and is not an alias for this design document.

V1.7.4 carries forward the original 8,321-byte V1.7.3 design payload, adds this correction appendix, and installs the resulting V3 document at `...PIXEL_LAYOUT_GATE_DESIGN_20261202_V3.md`. It does not replace, delete, rename or edit the existing V2 file. The V1.7.3 destination-scan JSON and sidecar are bound into the new runner as historical preflight evidence; V1.7.4's own direct Verify must independently confirm all 18 destinations are absent/addable and all 24 protected pins still match before Apply.

The V1.7.3 runner failed before installer Apply, tests, helper or any V1.7.3 one-shot guard. Do not retry V1.7.3. This V3 document still leaves all runtime geometry, safe-area, CTA, typography and asset-fit unknowns open; its version bump is only to avoid the conflicting path.


## V1.8.0 static measurement contract (2026-12-03)

This revision binds the existing V1.5.2 six-selector descriptor contract to a future pixel/layout assertion plan. It does not execute rendering. The source canvas remains 540×960: Header (0,0,540,144), Body (0,144,540,672), Footer (0,816,540,144). Delivery 720×1280 remains a post-capture transform; the 1080×1920 master transform is not runtime verified. Safe areas, CTA geometry, typography policy, asset fit/crop and final text clipping remain unresolved.

The static contract will read 117 existing sample-frame descriptors across 18 A/B/C probes and plans 234 images (NATIVE_PRE_D and COMPOSED_POST_D for each descriptor). These are future capture counts only; no image files, QImages, pixels or runtime measurements are created. Body identity, reserved black header/footer, field bounds, line count, clipping, safe-area occupancy and scale transforms must be measured from actual captures under a separately authorized D-owned visual-only route.

Current C11C code metrics (content X=36, width=468, header font 29/min17, footer font16/min12, and related y/height positions) are recorded only as source-observed values, not newly approved Challenge layout policy. Do not normalize master or delivery dimensions by assumption.

V1.8.0 keeps `player_name` and `challenge_label` not drawn while geometry is blocked, language metadata-only, and zero-width editorial windows suppressed without phase fallback. This register is PREPARE_ONLY and not a pixel acceptance or E6 acceptance.

## CHVIS190 pixel readback protocol — V5 (2026-12-03)

CHVIS180 V1.8.0 finished with `PASS_PREPARE_ONLY_RUNTIME_HELD_MEDIA_ZERO_RELEASE_NONE`. The next route is a D-owned TestOnly consumer and viewport readback, not a production layout policy.

For each of 117 samples, record NATIVE_PRE_D and COMPOSED_POST_D PNGs (234 planned). Readback is scheduled after `RenderingServer.frame_post_draw`; controller captures the viewport image, stores the native model, applies D at that same source-frame index and suppresses one `_process` cycle before the next draw/readback. Compare exact Body region `(0,144,540,672)` hashes before/after D. Record viewport dimensions, image format, raw byte length, row stride, PNG hash and raw pixel hash. Reserved header/footer edge samples must be opaque black. This is pixel-integrity evidence; it does not by itself prove typography/copy acceptance or universal D9.9 policy.

No geometry is invented: Header 540×144, Body 540×672, Footer 540×144 are the only source-defined regions. Safe areas, CTA geometry, text fit/crop, generic typography and 720×1280/1080×1920 transforms remain unknown or unverified. Operator visual review remains separate from machine assertions.

The controller's runtime invocation is one envelope per process, 18 sequential processes, max concurrency 1. Runtime authorization remains held pending live Godot executable path/version/SHA, native GDScript parse, exact argv, allowlisted output, approved timeout and a one-shot TEST_ONLY authorization. No audio, D3, mux, encode, FFmpeg/FFprobe or media output is in this route.


## CHVIS190 capture evidence extension

CHVIS190 captures the logical 540×960 root viewport only. It samples Header (0,0,540,144), Body (0,144,540,672) and Footer (0,816,540,144), reads post-draw images through the viewport texture, and stores the raw image format, byte count and computed row stride rather than normalizing the source format. Body-region pixel SHA must be identical before and after the D-only overlay. Opaque-black edge samples are asserted for the reserved Header/Footer bands.

This is a test-only pixel assertion, not a new layout policy. It does not infer a safe area, text padding, CTA geometry, font scale, asset fit/crop or any transformation. The 720×1280 relation remains unmeasured post-capture; 1080×1920 master transform is not verified and must not be applied. Actual GDScript parse/runtime measurement remains pending.
