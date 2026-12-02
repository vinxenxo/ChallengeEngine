# C11-E Current Authority — 2026-12-01 — V252

**Authority state:** TEST_ONLY engineering continuation approved by operator. No production-media authority is granted.

## Global Smoke18 identity

Smoke18 remains exactly **18 top-level rows**: 6 Challenge + 6 Visual Loop + 6 Visual Drill. Challenge variants A, B_REPEAT and C_CHANGED_MUSIC_SEED are 18 nested probes inside the six Challenge rows, not additional Smoke18 rows.

| Control | Current state |
|---|---|
| E6 accepted | `0/18` |
| Matrix V4 | `CANDIDATE_NOT_FROZEN` |
| G3b | `NOT_COMPLETE` |
| G4 | `BLOCKED` |
| G5 | `NOT_AUTHORIZED` |
| D4.8 V3 | immutable `BLOCKED` |
| Renderer / dispatch | `OFF` / `FALSE` |
| Release authority | `NONE` |

Operator approval permits the next TEST_ONLY engineering phases. It does not authorize final media, D3 music generation, playback/mix, encoding, mux, renderer activation or dispatch.

## Drill — six rows: current evidence chain

All four gates below are already PASS_TEST_ONLY and must not be repeated unless a specific regression is established.

| Gate | Run | Result |
|---|---|---|
| Editorial PLAN_ONLY | `DRILLE6PLAN_20261201T194427Z_6E0D0E1D` | 6 plans; 4,380 declared frames; 30 source components rehashed pre/post; 11 source pins |
| Sampled visual fixture | `DRILLE6VISUALTEST_20261201T195905Z_AB887645` | 6 rows; 18 in-memory QImages; 30 components pre/post; 11 pins |
| Existing WAV source readback | `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` | 18 WAVs; 6 A/B same-source pairs; 6 C changed variants; 30 components pre/post |
| Full-frame silent visual | `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` | 4,380/4,380 QImages; 540 PRE_ROLL + 3,300 GAME + 540 END_CTA; 30 components and 11 pins pre/post |

Full-frame report SHA-256: `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`  
Full-frame receipt SHA-256: `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`

Full-frame FFmpeg use was decode-only (six invocations). FFprobe, Godot, audio, mux, encode, media-file creation and dispatch were zero. The Qt `lib/fonts` warning remains an environment QA note; it did not prevent the pinned project fonts from being registered in the successful consumer run. Do not substitute fonts or change project typography without a real font/glyph failure.

Drill still needs D+E audio consumption, playback/listening, sync and human QA. Reuse its six native gameplay MP4s and eighteen native WAVs; do not regenerate them.

## Challenge — six rows: no-repeat evidence and next gate

The one-shot G2 runtime run remains closed and must not be repeated:

- Run: `E6CHALLENGERB_20261126T162227Z_8A803EE5`
- Report SHA-256: `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`
- Receipt SHA-256: `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`
- E6 editorial binding run: `E6CHEDITORIALBIND_20261119T074340Z_361029B4`
- Binding manifest SHA-256: `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16a4e6a54e8ff3`
- Binding receipt SHA-256: `ef0e2b7b6c3efdbb6a715730b783da79c0c13f5ca9df34e00e2ce6cbfcbc6b83`

The independent 2026-12-01 adjudication confirms 18/18 exact bound-envelope SHA matches and 18/18 runtime readbacks with header/footer D-owner frame counters. This is **envelope/region-owner TEST_ONLY consumption**, not a viewport pixel hash, screenshot or human visual acceptance. The G2 authorization was consumed once; never reuse it.

The next Challenge engineering step is the V1.4.2 **current-binding six-row PREPARE_ONLY reconciler**. It reads existing binding intents, source envelopes, current E6-bound envelopes, G2 report/log evidence, six canonical definitions and Matrix V4 row identities. The 54 content files are mandatory SHA-256 inputs; adjacent sidecars are verified if present and missing optional historical sidecars are recorded, never synthesized. The binding/G2 top-level receipt sidecars remain mandatory. It emits six top-level row records and eighteen nested probe records plus six logical visual-source slots. It does not create intents/envelopes, rerun G2, invoke Godot/MovieWriter or generate media.

Challenge state after reconciliation remains:

- CH001, CH002, CH005, CH006 and CH007: `FRESH_REQUIRED` for final E6 A/V.
- CH004: `REUSE_CONDITIONAL_ANCHOR_ONLY`; human audio listening is still pending. Historical MP4 candidates are not final E6 outputs.
- CH005's zero-width HOOK/CTA values remain omitted; no fallback to GAME is permitted.
- The current D3 music binding is metadata only. Music seeds A/B_REPEAT `840001` and C `840002` remain TEST_ONLY; E1 `tempo_bpm` and `duration_seconds` remain null. Do not invoke the music engine.

After V1.4.2, the next engineering gate is a D-owned six-selector visual/pixel consumer contract and no-media test. G2 is not repeated. Any new Godot readback requires its own narrowly scoped, one-shot authorization; it is not implicitly authorized by the prior G2 approval.

## V1.4.1 package correction — exact Matrix V4 file pin

V1.4.0 target Verify stopped at `PROTECTED_SOURCE_PIN_MISMATCH` for the Matrix V4 candidate. The target readback then confirmed that the active file is present and has 151,984 bytes; its exact SHA-256 is `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`. This is also the exact SHA-256 of the same Matrix member in the verified 2026-12-01 11:01 snapshot. The V1.4.0 manifest and two companion JSON references had a one-character transcription error in that file SHA; the helper source already contained the correct value.

The operator's read-only semantic readback confirms 18/18 row identity hashes, no bad rows, stored/recomputed/reference Matrix root equality (`ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`), and `matrix_frozen=false`. No Matrix bytes, row identities, root identity or project files were changed to produce this correction. The failed V1.4.0 Verify made no checkout writes.

V1.4.1 corrected the exact file pin and companion references. Its live native PowerShell 5.1 Verify and direct Apply both passed; the operator's subsequent active-checkout audit rehashed 16/16 postimages and 9/9 protected pins. The V1.4.1 helper was then invoked once and failed closed on the separately documented component-count defect. V1.4.2 is a new ADD_ONLY follow-up with a new helper path; its Verify/Apply remain pending.

## V1.4.2 helper correction — sidecar component accounting

The operator's V1.4.1 post-install audit confirmed 16/16 payload postimages and 9/9 protected pins. Its helper then stopped before creating outputs with `BINDING_SOURCE_COMPONENT_COUNTS_INVALID:files=108:optional_sidecars_absent=0`. Inspection of the installed source identified a counting defect: the 54 mandatory content files and the 54 optional sidecar records were both counted as mandatory `PASS` records when every sidecar was present. The output schema already separated these counts.

V1.4.2 adds a separately named helper and tests as ADD_ONLY destinations; it does not overwrite or execute the failed V1.4.1 helper. Its accounting requires exactly 54 mandatory content records and exactly 54 optional-sidecar records; sidecars may be present and valid or absent and recorded as `OPTIONAL_ABSENT_NOT_SYNTHESIZED`. A present mismatched sidecar still fails closed. It emits explicit counts for all 108 component records. Six-row source identities and G2 links are otherwise unchanged. The failed V1.4.1 invocation failed during input validation before its output directory/run manifest/report/receipt write phase.

V1.4.2 must pass a new native PowerShell 5.1 direct-checkout Verify for 9 source pins and 16 new destinations before Apply. No helper run should occur until V1.4.2 is installed and postimages verified.

## Visual Loop — six rows: open decisions, no repeated LSEQ

LSEQ full-timebase evidence remains PASS_TEST_ONLY and must not be repeated:

- Run: `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`
- Report SHA-256: `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`
- Receipt SHA-256: `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`

`HISTORICAL_MP4_FOR_ALL_SIX_ROWS` was adopted only for the first source-binding test overlay. It is not a final Matrix V4 source-branch freeze and does not make LSEQ an output fallback.

Final Loop qualification remains blocked until the operator explicitly fixes: final source branch/lineage; color range; color primaries; transfer characteristics; matrix coefficients; chroma location; bit depth/plane layout where applicable; resampler algorithm and quality parameters. Observed `yuvj420p`/decoded `yuv420p` and raw range token `pc` are observations, not authority to infer or normalize metadata. The V1.4.2 package includes an all-null decision template; it supplies no defaults.

## Immutable anchors

- C11-C freeze manifest SHA-256: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2 policy SHA-256: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- Matrix V4 candidate JSON SHA-256: `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`; matrix identity root: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.

No C11-C generator/core audio/timeline/RNG canonical changes. No Git checks. ZIP snapshots are read-only context; no snapshot is extracted over the active checkout. No checkout clone, mirror, stage or `robocopy` is permitted.
