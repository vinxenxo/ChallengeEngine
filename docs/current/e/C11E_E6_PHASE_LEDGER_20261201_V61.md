# C11-E E6 Phase Ledger — V61 — 2026-12-01

## Completed / closed evidence (do not repeat without a concrete regression)

| Family / gate | Run ID | Key evidence |
|---|---|---|
| Challenge E6 binding | `E6CHEDITORIALBIND_20261119T074340Z_361029B4` | Manifest `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16a4e6a54e8ff3`; receipt `ef0e2b7b6c3efdbb6a715730b783da79c0c13f5ca9df34e00e2ce6cbfcbc6b83` |
| Challenge G2 runtime readback | `E6CHALLENGERB_20261126T162227Z_8A803EE5` | Report `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`; 18/18 probes, one-shot auth consumed |
| Drill PLAN_ONLY | `DRILLE6PLAN_20261201T194427Z_6E0D0E1D` | Receipt `6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152`; six plans, 4,380 declared frames |
| Drill sampled visual | `DRILLE6VISUALTEST_20261201T195905Z_AB887645` | Receipt `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`; 18 QImages |
| Drill WAV readback | `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` | Report `63f1b488a2563398ced1e447b711d6824e5b6c50020afeb381752693ed27d757`; receipt `9c035c98807b29b04649c530f5941a331b40bfae9385b1cbd476ab8843678b16`; 18 sources |
| Drill full-frame visual | `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` | Report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`; 4,380 QImages |
| Loop LSEQ | `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` | Report `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`; receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f` |

The Challenge fixture-consumption adjudication adds 18/18 exact envelope hash and D-owner frame-counter reconciliations. It does not establish viewport pixel hashes or human visual acceptance. CH004 human audio listening remains pending.

Drill's 4,380-frame full-frame pass is silent/in-memory only. Its 18 WAV source readback is not playback, mix, sync or listening QA. Keep the Qt `lib/fonts` warning as an environment note; do not replace pinned project fonts.

## New V1.4.2 work (not yet run in active checkout)

- V1.4.2 installer: direct ADD_ONLY, 16 payloads (manifest-declared); Verify and Apply must be performed on the single active checkout only. Native PowerShell 5.1 AST remains pending target Verify.
- V1.4.1 helper `..._v1.py` was invoked once and failed closed before outputs due to a sidecar count defect (`108 PASS` includes 54 content + 54 present optional sidecars). Do not rerun it. V1.4.2 adds `tools/c11d/d9/c11e_e6_challenge_six_row_binding_prepare_only_v2.py`.
- New run: one read-only reconciliation of six Challenge row identities, 18 current E6-bound envelope refs, 18 source E1 intents, 18 source D envelopes and 18 prior G2 runtime refs; 38 G2 log rehashes; six logical visual-source slots. All 54 source content hashes are mandatory; adjacent historical sidecars are verified if present and never synthesized. Top-level binding/G2 evidence sidecars are mandatory.
- V1.4.2 separates 54 mandatory content checks from 54 optional sidecar records, validates all 108 records, and has regression tests for all-present/all-absent/mixed/malformed cases. This is not a new G2 runtime test, capture, pixel hash or media production.

## Open predicates

- Challenge: six-row pixel consumer not yet run; CH004 human listening pending; five rows require fresh final E6 A/V; no six-selector MovieWriter/A/V executor qualified.
- Loop: final branch/lineage, colorimetry and resampler still require explicit decisions; no full-duration final E6 consumer or A/V sync acceptance.
- Drill: D+E audio consumption, sync and human listening/visual QA remain open despite visual and source-readback PASS.
- Cross-family: G3b and 18-row reconciliation review remain open; G4 blocked; G5 not authorized.

## Global

`E6_ACCEPTED=0/18`; Matrix V4 remains candidate/unfrozen; D4.8 V2 stays blocked/immutable; renderer OFF; dispatch/audio generation/mux/production media false; release authority NONE. Do not rerun closed gates or mutate C11-C/D4.8 anchors.

## V1.4.1 package-pin correction

V1.4.0 Verify failed before writes because its manifest's Matrix V4 SHA pin contained a one-character transcription error. Active checkout and verified snapshot agree on the exact file SHA `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7` (151,984 bytes). The operator readback independently confirms 18/18 row identities, stored/recomputed/reference root `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`, and `matrix_frozen=false`. V1.4.1 corrected the manifest and companion references only; no Matrix bytes or identities were changed. Its live PS 5.1 Verify and direct Apply both passed; postimage rehash 16/16 and protected pin rehash 9/9 passed. The new V1.4.2 helper correction has its own pending Verify/Apply.


## V1.4.2 — helper-sidecar accounting correction

- V1.4.1 installed: ADD_ONLY 16/16, no staging/copy; postimage rehash 16/16 PASS; protected pins 9/9 PASS.
- V1.4.1 helper invocation: BLOCKED before output creation. Error `BINDING_SOURCE_COMPONENT_COUNTS_INVALID:files=108:optional_sidecars_absent=0` arose because all 54 source sidecars were present and the helper counted them together with 54 required source contents.
- Corrective implementation: count content records (must be 54) separately from optional sidecar records (must be 54; each must be PASS or OPTIONAL_ABSENT_NOT_SYNTHESIZED). Present-but-mismatched sidecars continue to fail closed. No sidecar is synthesized.
- V1.4.2 uses a new helper V2 path and tests, strictly ADD_ONLY; never overwrite or rerun V1.4.1 helper. Verify/Apply V1.4.2 on the sole active checkout is pending.
- G2 remains closed; no Godot, media, audio, FFmpeg/FFprobe, mux, encode, BatchId, dispatch or authority transition is included.
