# C11-D → C11-E Smoke18 full-family roadmap — V173 — 2026-12-02

## Objective and governance

Close Smoke18 as exactly 18 audiovisual top-level rows: six Challenge, six Visual Loop and six Visual Drill. CLI-first remains mandatory; the replacement GUI stays deferred until Smoke18, Matrix101 and E8 acceptance/freeze plus a separately approved cutover.

Current state: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Closed evidence — preserve and do not repeat

- G0 A.3 PASS; G1 LSEQ full-timebase PASS; G2 Challenge one-shot 18/18 no-media readback PASS (authorization consumed); E4C Drill source evidence; G3 CLI PREPARE_ONLY PASS.
- Drill: six plans, 18 sampled in-memory QImages, 18 existing WAV source readbacks, and 4,380/4,380 full-frame QImage compositions all PASS_TEST_ONLY.
- Challenge: fixture-consumption adjudication PASS and current-binding V2 six-row reconciliation PASS (six rows, 18 probes, six logical slots, 38 prior runtime logs rehashed, Matrix 18/18).
- V1.5.0 install audited: 16/16 direct ADD_ONLY postimages and 24/24 protected pins, no copy/staging/clone. Its first helper attempt blocked on a consumer-side editorial projection classification defect; it did not create its output subtree.

None of these results is final media, final pixel acceptance or E6 acceptance.

## Challenge — current next unit

Current-binding run `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`; manifest `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

V1.5.0 exposed two specific consumer-helper defects: (a) all `OMITTED_EMPTY` fields were incorrectly called zero-window suppressions, which misclassified empty overlay-only `player_name`/`challenge_label`; (b) the visual digest read `probe.editorial_fields.fields`, absent from the actual V2 producer schema. V1.5.1 fixes both without modifying any upstream producer, source envelope or G2 evidence.

V1.5.1 build-time checks: 19/19 unit tests; all 18 snapshot envelope projections match; six A/B/C triplet projections match; six row descriptors / 18 probe descriptors / 117 sample-frame descriptors were successfully built by the pure row-builder integration check. This does not claim live target execution.

V1.5.1 installation and audit are complete: 16/16 ADD_ONLY postimages and 24/24 protected pins rehashed PASS, plan/receipt/preflight linked, and no project copy or staging. Its single helper invocation stopped before output creation at `SOURCE_LINEAGE_UNIQUE_CONTENT_COUNT_NOT_36:72` because 36 source-content records and 36 PASS sidecar-validation records were counted together.

V1.5.2 is the narrow accounting correction. It introduces helper `...prepare_only_v1_0_2.py` and a unique output root; classifies content versus sidecar records by `expected_content_sha256`; checks 36 unique content path/SHA identities and one-to-one links to 36 sidecar checks; and keeps all 72 check records in the evidence. Build validation is 23/23 unit tests + Python compile PASS. Inherited V1.5.1 snapshot checks (18/18 field projections, 6/6 A/B/C triplets, 6 rows / 18 probes / 117 sample targets) are not repeated. Next: native PS 5.1 Verify, exact external preflight review, direct ADD_ONLY Apply, receipt-linked 16/16 postimage + 24/24 pin audit, then one target V1.5.2 helper invocation.

**Important:** V1.5.2 remains PREPARE_ONLY, not a Godot/pixel executor. One D consumer instance accepts one D envelope; 18 prepared descriptors do not prove a multi-selector MovieWriter orchestrator. Any later Godot/QImage/viewport readback needs new exact scope, live preflight and independent one-shot authorization; G2 authorization is consumed.

Challenge state remains CH001/002/005/006/007 `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY` pending human audio listening. Music seeds A/B_REPEAT `840001` and C `840002` are metadata only; tempo/duration remain null; do not invoke D3 music engine.

## Visual Loop — six rows

LSEQ is preserved PASS_TEST_ONLY and must never be repeated. Final branch/lineage, color range, primaries, transfer, matrix, chroma location, bit depth/plane layout and resampler algorithm/quality require explicit operator values. Historical MP4 choice applied only to the initial source-binding test. No inference or normalization of `yuvj420p` / `pc`.

## Visual Drill — six rows

Preserve closed PLAN_ONLY, sampled QImage, WAV-source and full-frame visual evidence. Next is D+E A/V consumption, sync, playback/listening and human visual review using existing native MP4/WAV sources. Do not regenerate gameplay or audio assets.

## Cross-family closure

1. Complete Challenge visual-consumer contract PREPARE_ONLY using V1.5.2; review 36 content / 36 sidecar lineage accounting, descriptors and field projections.
2. Close CH004 human audio listening and fresh A/V for five Challenge rows; future pixel readback is a distinct authorization.
3. Obtain Loop source/colorimetry/resampler decisions and qualify a six-row full-duration D consumer.
4. Complete Drill D+E sync/listening/human QA.
5. Reconcile all 18 predicates: inputs, copy/locale, timebase, seeds, reuse/freshness, argv/pins, outputs, receipts, pixel QA, A/V sync/audio quality and human review.
6. Only then complete G3b/Matrix V4 freeze review. G4 successor policy/manifest preparation follows; G5 remains independent.
7. Matrix101, E8 regression and GUI cutover are later, separate phases.

No production media, renderer, FFmpeg/FFprobe, D3 generation, mux, encode, dispatch or BatchId is authorized by this roadmap.
