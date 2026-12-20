# C11E Master Handover V74 — Smoke18 H2/H3/H4 source preparation

**Date:** 20 December 2026  
**Active checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Acceptance:** Smoke18 remains `0/18`; release authority `NONE`.

## Mission

Complete the 18-row Smoke18 E6 chain end-to-end: six Challenge, six Loop and six Drill rows; preserve accepted G4 review; produce complete D-composited silent video inputs; integrate approved family music; perform final audio/video/editorial/layout QA; obtain a new audiovisual human acceptance. Smoke18 is not C11-C cutover authority.

## Frozen baseline / must preserve

- Matrix V5 SHA-256 `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` (18 rows, 6+6+6).
- C11-C freeze manifest SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 R1V V2 SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- G4 final manifest SHA-256 `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`.
- G4 run receipt SHA-256 `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`.
- G4 human review attestation SHA-256 `2dd57711216dccd463d526e2d205f9dfa6165f0b82870f0d622e83c2c0130396`.
- CH004 H1 R4.2 silent canary MP4 SHA-256 `3512c66b6876235c3424e7c8dc2c2e83feb28b2af2ac6c958694f32dd1697c66` (only CH004).

## Operating rules

1. Work directly on the active checkout; no clones. ZIPs are evidence/delivery only and must never be extracted over the checkout.
2. No Git/HEAD/branch/status commands (`COMMITS=OPERATOR_MANAGED`).
3. ADD_ONLY only. Same path + same SHA is idempotent; same path + different SHA is a hard collision. Never overwrite an existing prompt or source. No broad replacements without a distinct path-scoped approval.
4. Keep every absolute path at or below 220 characters.
5. PowerShell 5.1 AST must pass before Apply. Do not claim it passed based on assistant-side parsing.
6. Preserve C11-C freeze and D4.8 pins. Do not repeat G2/G4/CHVIS205, R3 106 tests, or the accepted 306-PNG human review unless a concrete drift is detected.
7. No `AGENTS.md` or `CONTINUE.md` in packages.
8. No runtime, media, D3, audio, mux, video encode, dispatch, BatchId, release or production action without exact one-shot SHA-bound authorization for that phase.

## Accepted / closed evidence

- Matrix V5 frozen; 18 rows.
- G4 closed with 18 row receipts, 8,370 in-memory Loop+Drill QImage compositions and 306 sampled PNGs; operator reviewed all 306.
- G4 did **not** create full-sequence MP4s or persist all frames: `no_video_file_created=true`, `no_full_sequence_png_persistence=true`, `review_sample_png_only=true`.
- CH004 R4.2 canary accepted; do not treat it as the other five Challenge rows or the Loop/Drill outputs.
- H1 V2 R3 106/106 earlier accepted; do not rerun without drift.

## Current work: H2/H3/H4

### H2

`tools/c11d/e6/c11de_family_dispatcher_h2_v1.py` is an ADD_ONLY route resolver candidate. Staging source-pin checks pass 13/13 (Challenge 3, Loop 6, Drill 4), but it is **not wired** into the shared E1 service, GUI callback or canonical CLI. The E1 service remains `NOT_CONNECTED_E1`. Actual wiring needs a specific source-replacement authorization; do not pretend H2 is production-connected.

### H3

Six Challenge selectors ValidateOnly 6/6 in staging. Five non-CH004 selectors each prepared 14 metadata files (70 total) in staging. CH004 was skipped to reuse the R4.2 canary; H3 receipt explicitly says the batch did not rehash CH004. H3 `PrepareOnly` must be run against the active checkout after package install.

Approved Challenge music decisions (TEST_ONLY metadata): D3 V5 `challenge_8bit_v1`, 104 BPM, variation 0; A/B_REPEAT music seed 840001, C_CHANGED_MUSIC_SEED 840002; gameplay seeds fixed. E1 tempo/duration remain null. Duration will be sourced from a fully verified D-composited silent visual, not a 4s CLI default. No D3 invocation yet. Loop/Drill retain native C11-C family WAV; do not regenerate or modify them.

### H4

`tools/c11d/e6/c11de_h4_source_inventory_preflight_v1.py` is a read-only, stdlib-only inventory. Matrix V5 already supplies exact Loop A/B WAV pins and Drill A/B/C WAV pins. It hashes Challenge definitions, Loop JSONL manifests, Loop WAVs, Drill native E4C MP4s, E4C receipts and Drill WAVs. Loop source PNGs are checked for presence only; the manifest's hash is RGB24 pixels, not PNG-container bytes.

Representative snapshot result only: 22 source hash records PASS; 34 expected-hash files absent (12 Loop WAV, 5 Drill native MP4, 17 Drill WAV); Loop source PNGs 0/3,990 in the Representative ZIP. This is snapshot incompleteness, not an active-checkout result. Active checkout H4 must be run without `--allow-incomplete-source-snapshot` and must fully pass.

### L4 Loop v1.8

ADD_ONLY file `tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1_8.py`; parent v1.7 SHA `91e9124098b2d2e7b976407215f105cd098a27bd6a083084d4d396470c0eb889`; v1.8 SHA `2325a6cf14f1b322126bddc2b2f812fd9d402d2269fed93e97d050ec414d44d3`. It corrects the L3 negative-controls reader by counting nine list entries with `REJECTED_AS_EXPECTED`. v1.7 remains unchanged. Staging got past the corrected L3 check but stopped at a source PNG omitted by the Representative snapshot; live `PrepareOnly` remains pending.

## Latest staging proof

- 37/37 Python tests PASS (H1 R3 + H2 + H3 + H4 tests).
- H2 route source pins: 13/13 PASS.
- H3 ValidateOnly: 6/6 PASS.
- H3 PrepareOnly: 5/5 PASS, 14 metadata files each; CH004 reuse not rehashed by the batch.
- H4 representative snapshot: partial, expected as above.
- Windows PowerShell 5.1 AST is not verified until operator runner executes on Windows.
- Assistant staging did not invoke Godot, FFmpeg, FFprobe, D3, audio, mux, video encoding or dispatch; no project writes/media.

## Next steps in strict order

1. Use the H2/H3/H4 ADD_ONLY bundle; verify its SHA sidecar; extract to a fresh Downloads folder. Run its PS5.1 wrapper. Stop on any collision; never overwrite.
2. Review active-checkout H4 inventory result. Missing or changed hashes are blockers, not waivable staging differences.
3. After H4 full PASS, run L4 v1.8 `--prepare-only` against the active checkout. It is metadata preparation only; its `--execute` path is explicitly blocked.
4. Run H3 batch `PrepareOnly` against the active checkout; retain receipt outside project. Ensure six ValidateOnly and five PrepareOnly pass.
5. Prepare Drill P09/full-frame route against actual E4C native sources and rehashed A/B/C WAVs; do not reuse E4C final AV media as E6 output.
6. Build a deterministic per-row D-composited silent materialization plan for all 18 rows. G4 review PNGs are not full video input. CH004 canary is not a family substitute.
7. Resolve GUI/CLI H2 connection only after a distinct narrow replacement approval.
8. Request and receive an exact manifest-bound one-shot authorization before any remaining Challenge runtime or Loop/Drill capture/composition that invokes renderers or writes media.
9. Only after all 18 exact silent MP4s pass FFprobe constraints, prepare final Challenge D3 V5 / Loop+Drill family WAV integration, mux, A/V sync and codec QA. G5 runtime needs separate approval bound to the exact final G5 manifest hash.
10. New final audiovisual outputs require fresh independent human review. Do not repeat old 306 PNG review.

**Do not claim full Smoke18 complete until all 18 final audiovisual rows, receipts, hashes, QA and human acceptance are present.**
