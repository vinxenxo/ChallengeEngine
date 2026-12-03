# C11-E master continuation prompt — V29 — 2026-12-02

You are continuing an exact engineering audit/implementation thread for ChallengeEngine C11-E. Use Spanish. Prioritize precision, continuity and no repeated work. Do not guess missing source pins or operator decisions.

## 1. Authority / immutable rules

Single implementation authority: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- ZIPs are evidence/packages only; never extract over the checkout.
- No Git/HEAD/status/branch checks.
- No full checkout copy, mirror, stage, clone, Robocopy or second checkout.
- Native PowerShell 5.1 AST is mandatory for installers.
- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` immutable.
- D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` immutable.
- AGENTS SHA `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`; CONTINUE SHA `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.
- TEST_ONLY engineering continuation is approved; it does not grant G5/production media. New active Apply must use a current exact preflight/approval tuple.

## 2. Global Smoke18 state

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes, not additional top-level rows.

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G3b `NOT_COMPLETE`; G4 `BLOCKED`; G5 `NOT_AUTHORIZED`; `release_authority=NONE`.

## 3. Preserved evidence — never repeat absent a concrete regression

### Challenge
- Fixture binding `E6CHEDITORIALBIND_20261119T074340Z_361029B4`; manifest `1e0cf76c7664d3224678f887b9915afad21ce27eef71e4e73e16e4a6a54e8ff3`.
- G2 one-shot `E6CHALLENGERB_20261126T162227Z_8A803EE5`; report `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`; receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`. Authorization consumed; never rerun.
- Fixture consumption adjudication PASS; not pixel/hash/human visual acceptance; CH004 human audio listening remains pending.
- Current binding V2 `CHALLE6ROWBIND_20261201T230115Z_BAE38A63` PASS: 6 rows, 18 nested probes, 6 slots, 18 current envelopes/intents/D envelopes, 38 old G2 logs rehashed, Matrix 18/18. Manifest `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

### Loop
LSEQ `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` is PASS_TEST_ONLY; preserve it. Do not repeat. Final source branch/lineage, color range/primaries/transfer/matrix/chroma/bit-depth/plane-layout and resampler choices are explicit operator decisions; do not infer `yuvj420p`/`pc`.

### Drill
Preserve PLAN_ONLY, sampled QImage, 18 existing WAV source-readback and 4,380-frame full-frame visual passes. Next D+E sync/listening/human QA must reuse existing MP4/WAV assets; do not regenerate.

## 4. Latest read-only snapshot

`ChallengeEngineV01_STATELESS_AI_WORK_20261201_222244_079_8a6ac3d0.zip`; size 71,054,977 bytes; SHA `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`. Operator confirms ZIP reopen/entry rehash PASS. Read-only context only; not a live mirror; never extract over checkout.

## 5. V1.5.0 direct installation and failed helper

V1.5.0 direct Apply PASS: 16 added, zero idempotent, active checkout only. Independent receipt audit: plan/receipt/preflight linkage PASS; 16/16 postimages; 24/24 protected pins; copy/staging/clone false. Receipt SHA `b9361aa7bdf71820a706471ef5597f712250f8cbc1abe4a25b1a49961bb57a08`.

V1.5.0 helper invoked once and BLOCKED at `V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A`. Do not rerun. It failed before creating its output subtree.

Root cause: V1.5.0 classified every OMITTED_EMPTY field except language as zero-window suppression. CH001-A has visible CTA, suppressed title/subtitle; empty player_name/challenge_label have HOOK/GAME source windows and are not zero-window header/footer suppressions. A second latent bug accessed `probe.editorial_fields.fields`, absent from the V2 producer schema (which emits `probe.editorial` visible/suppressed lists).

## 6. V1.5.2 surgical lineage-accounting correction

New helper: `tools/c11d/d9/c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py`.

- V1.5.1 already fixed the zero-window editorial projection and V2 producer schema access. Preserve these fixes.
- V1.5.1 direct Apply and independent receipt audit passed (16/16 postimages, 24/24 pins); its helper then stopped once before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72`.
- Root cause: 36 source-content files (18 intents + 18 D envelopes) plus 36 PASS sidecar-check records were counted together. It was not a duplicate-source or hash-integrity problem.
- V1.5.2 v1_0_2 classifies sidecars by `expected_content_sha256`, requires 36 unique content paths/hashes, 36 one-to-one sidecar checks and retains/rechecks all 72 records.
- Distinct output root ends `...visual_consumer_contract_prepare_only_v1_0_2/`; never reuse V1.5.1 output path.
- Build validation 23/23 tests + compile PASS. Inherited V1.5.1 evidence: 18/18 snapshot envelope projections, 6/6 triplets, 6 rows / 18 probes / 117 sample targets; do not rerun them or G2.

Next: native PowerShell 5.1 Verify; inspect exact preflight receipt/sidecar; direct ADD_ONLY Apply after the existing TEST_ONLY continuation authority; audit plan/receipt, 16 postimages and 24 pins; invoke V1.5.2 helper once using target Python 3.13.14. No G2, LSEQ or Drill reruns.
## 7. Family predicates and boundaries

- Challenge CH001/002/005/006/007: `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY` pending human audio listening. Music seeds A/B 840001 and C 840002 are metadata only; tempo/duration null; no D3 invocation.
- Loop: six rows blocked pending source branch and explicit color/resampler choices; preserve LSEQ.
- Drill: preserve all closed visual/source evidence; remaining D+E sync/listening/human QA uses existing sources.
- One D consumer instance accepts one D envelope. Eighteen descriptors do not prove a batch/movie orchestrator.
- No Godot, QImage, viewport pixels, pixel hashes, renderer, FFmpeg/FFprobe, audio/music generation, mux, encode, media, BatchId, dispatch or G5 in this stage. Future pixel consumer readback is a separate one-shot authorization; G2 is consumed.

## 8. Cross-family closure

Close Challenge no-media contract first; then separately designed/authorized pixel QA, CH004 listening and five fresh A/V rows; resolve Loop branch/color/resampler; complete Drill sync/listening/human review; reconcile every one of 18 predicates; complete G3b/Matrix V4 freeze review; then G4; G5 separate. Matrix101/E8 and GUI cutover remain later stages.
