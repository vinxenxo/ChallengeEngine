# C11-D → C11-E Full-Family Roadmap V164 — 2026-12-01

## Delivery objective

Complete Smoke18 visual and audio across all three families: Challenge (6) + Visual Loop (6) + Visual Drill (6). CLI-first. The GUI remains deferred until Smoke18, Matrix101 and E8 close and a separately approved cutover exists.

## Closed evidence — preserve, never replay

- E4A/B/C accepted in their declared scopes; E4C 20/20.
- E5 cross-family `PASS_CLOSED_TEST_ONLY`.
- G0 A.3 PASS; G1 LSEQ PASS as test-only sequence evidence; G2 Challenge PASS as no-media nested probes; E4C Drill PASS; G3 CLI PREPARE_ONLY PASS.
- Matrix V4 row/root identity recomputation 19/19 PASS, but Matrix V4 remains `CANDIDATE_NOT_FROZEN`.
- D9 config and C6 effective-seed readback remain auxiliary; do not integrate D9→C6.

## Current gate state

| Gate | State | Next action |
|---|---|---|
| G0 | CLOSED PASS | Preserve. |
| G1 | CLOSED / preserve | Preserve LSEQ; no recapture/replay. |
| G2 | CLOSED / preserve | Preserve Challenge nested no-media evidence. |
| E4C | CLOSED / preserve | Reuse only eligible native Drill components, never historical E4C final MP4s as E6 final. |
| G3 | CLOSED PASS | Preserve. |
| G3b / Matrix freeze | NOT COMPLETE | Reconcile all 18 row predicates and evidence first. |
| G4 | BLOCKED | No successor policy until all family executors and G3b close. |
| G5 | NOT AUTHORIZED | Independent exact-hash, one-shot production permission after G4. |

## E6 family status at this checkpoint

### Challenge (6)

- CH001/002/005/006/007 are `FRESH_REQUIRED`.
- CH004 is `REUSE_CONDITIONAL_ANCHOR_ONLY`; audio listening and actual E6 fixture consumption remain open. Preserve old 1,801/1,803 history without rewriting it.
- G2's 18/18 nested no-media tests are already closed. Next engineering item is inspect/build/test a D-owned six-selector execution seam that produces complete row receipts and can later feed authorised A/V execution. No G2 rerun and no media generation in this checkpoint.

### Visual Loop (6)

- All six remain `BLOCKED` for final E6.
- LSEQ run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` is accepted test-only evidence: 3,990 source frames + 3,990 QImage compositions. Do not replay or treat it as final output.
- The source MP4 branch decision from the first source-binding overlay is not final reuse authority. Operator decision is required for source branch and color interpretation. `yuvj420p`/`pc` source metadata lacks fully qualified primaries/transfer/matrix. Resampler qualification is also outstanding; do not choose a production conversion or kernel by assumption.
- Next: close source lineage docket and obtain the operator's explicit source branch/colorimetry/resampler decision, then design the full-duration E6 Loop executor and its tests.

### Visual Drill (6)

- Reuse only the existing 30 native components: six E4C receipts, six native gameplay MP4s, and 18 family WAVs (A/B/C). Never regenerate gameplay or music for these rows.
- PLAN_ONLY run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`: 6 derived plans, 4,380 frames, 30 source component checks pre/post, 11 anchors.
- Visual fixture readback `DRILLE6VISUALTEST_20261201T195905Z_AB887645`: 18 in-memory QImage compositions (three representative phases per row), 30 source components pre/post, 11 pins. It proves sampled E6 fixture consumption only; it is not a full 4,380-frame render.
- The next V1.2.0 no-media gate audits all 18 existing WAVs for exact source identity, PCM16 stereo 44.1 kHz, full expected duration, level bounds, A/B bit-identical repeat source and C changed-seed/content. It does not play, generate, encode or mux audio.
- After this audit, build a D-owned full-frame silent E6 composition path and then A/B/C audio binding/mux path only under the future G4/G5 authority.

## Smoke18 common execution sequence

1. Install the V1.2.0 audio-source-readback overlay only after its exact ZIP/sidecar/member checks and native PS5.1 direct-checkout Verify PASS. Its ZIP contains the complete updated documentation and prompts.
2. Run the V1.2.0 read-only Drill audio source audit against the exact PLAN_ONLY and visual evidence runs. Review 18 WAV checks and 30 component rehashes.
3. Develop/qualify Challenge six-selector seam and Loop source/color/resampler decisions plus full-duration seam. Preserve old closed gates.
4. Qualify D-owned Drill full-frame silent composition and the exact existing WAV A/B/C binding (reuse only; no regeneration). Keep 6 rows / 18 variants visible in Matrix reconciliation.
5. Reconcile all 18 row predicates: source lineage/reuse/freshness, copy/locale, timebase, seed domains, code pins/argv, output identity, receipts, visual QA, audio QA, and human review.
6. G3b / Matrix V4 freeze review only after every row predicate qualifies.
7. Prepare successor G4 policy and exact immutable production manifest with binaries/versions/hashes/argv, input/output allowlists, limits/timeouts, failure stop conditions, and evidence receipts.
8. Obtain independent, exact-hash G5 one-shot permission. Only then create production silent visuals, bind existing A/B/C WAVs, mux, run FFprobe/technical audio QA, conduct human review, and determine acceptance.
9. E7 Matrix101; E8 historical C→E regression; independent acceptance/freeze and separately approved cutover.

## No-skip execution boundary

Current permission permits read-only source verification and test-only visual/source readbacks. It does not permit media generation, full-frame render, audio playback/generation, mux, FFprobe, dispatch, batch IDs, or release. `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
