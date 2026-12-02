# Smoke18 Full-Family Executor Gap Matrix — V5 — 2026-12-01

| Family | Rows | Closed evidence (do not repeat) | Remaining engineering / QA |
|---|---:|---|---|
| Challenge | 6 | E6 binding; one-shot G2 runtime; 18/18 bound-envelope hash and D-owner frame-counter adjudication | V1.4.2 six-row current-binding PREPARE_ONLY reconciliation; then D-owned six-selector pixel consumer; CH004 human audio listening; fresh E6 A/V for CH001/002/005/006/007; family music A/B/B_REPEAT/C and sync; human review |
| Visual Loop | 6 | G1/LSEQ full-timebase sequence and review | Final source branch/lineage; explicit color range/primaries/transfer/matrix/chroma/bit depth; resampler; six-row full-duration D consumer; editorial layout/pixel QA; family music and sync |
| Visual Drill | 6 | PLAN_ONLY; 18 sampled QImages; 18 WAV source readback; full 4,380-frame QImage composition | D+E A/V audio consumption/sync and human playback/listening QA using existing MP4/WAV sources; no media regeneration |

## Challenge details

- V1.4.2 joins the current binding outputs to source E1 intents and source D envelopes and to the already-existing G2 runtime evidence. Keep Matrix historical static references separate from the current binding input lineage.
- Verify all 54 current source content files (18 bound-envelope JSONs, 18 source intents and 18 source D envelopes) by exact SHA-256; verify adjacent sidecars when present and fail on any present mismatch. Missing optional historical sidecars are recorded, not synthesized. Binding/G2 top-level evidence sidecars remain mandatory. Rehash six canonical definitions, all Matrix V4 row identities and 38 G2 stdout/stderr logs.
- Output shape is six rows + eighteen nested probes + six logical visual source slots. Logical source slot does not imply captured pixels or an existing final MP4.
- CH005 zero-width HOOK/CTA values remain OMITTED_EMPTY; no fallback to GAME. A/B and B_REPEAT share gameplay/music seeds; C changes only music seed.
- CH004 remains conditional; human audio listening is still pending. The historical MP4/A/V candidate is not a final E6 output.

## Loop decisions are hard prerequisites

The previous `HISTORICAL_MP4_FOR_ALL_SIX_ROWS` choice applied only to the initial source-binding test overlay. The final source branch is not frozen. The operator must supply explicit values for color range, primaries, transfer, matrix coefficients, chroma location, applicable bit-depth/plane layout, resampler algorithm and quality. The observed `yuvj420p`/`yuv420p` and `pc` token must not be normalized or interpreted by inference.

## Shared Smoke18 completion

All 18 rows require current editorial fixture + layout/typography + family music mapping, full-duration visual/pixel evidence, A/V sync, music-variant integrity, audio quality/playback and human review, row receipts and Matrix reconciliation. No family-only PASS closes the full Smoke18.

`G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `E6_ACCEPTED=0/18`; `release_authority=NONE`.

## Installer package correction

V1.4.2 replaces V1.4.0 after the latter's read-only Verify detected a one-character Matrix file SHA pin typo. Exact source SHA: `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`; Matrix semantic root: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`; all 18 row identities passed the operator readback. This is packaging correction only; all Challenge, Loop and Drill open predicates remain as stated above.
