# C11-D → C11-E Smoke18 full-family roadmap — V171 — 2026-12-02

## Objective and governance

Close Smoke18 as exactly 18 audiovisual top-level rows: 6 Challenge, 6 Visual Loop and 6 Visual Drill. A passing family test is not Smoke18 completion. CLI-first remains mandatory; the replacement GUI remains deferred until Smoke18, Matrix101 and E8 acceptance/freeze plus a separately approved cutover.

Current state: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Closed evidence — preserve and do not repeat

- G0 A.3 PASS; G1 LSEQ full-timebase PASS; G2 Challenge one-shot 18/18 no-media readback PASS (authorization consumed); E4C Drill source evidence; G3 CLI PREPARE_ONLY PASS.
- Drill: six plans, 18 sampled in-memory QImages, 18 existing WAV source readbacks, and 4,380/4,380 full-frame QImage compositions all PASS_TEST_ONLY.
- Challenge: fixture-consumption adjudication PASS and current-binding V2 six-row reconciliation PASS (six rows, 18 probes, six logical slots, 38 prior runtime logs rehashed, Matrix 18/18).

None of those results is final media, final pixel acceptance or E6 acceptance.

## Challenge — current next unit

V1.4.2 current-binding run: `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`.
Manifest SHA `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report SHA `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt SHA `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.

V1.5.0 adds a new D-owned visual-consumer contract builder. It reads six Challenge rows and 18 current bound envelopes and produces six row plans / 18 independent single-envelope probe descriptors / six logical visual-source slots. It derives half-open phase ranges and deterministic sample targets around phase interiors and boundaries; it records expected editorial visibility, reserved-band ownership and later-consumer counters. It does not instantiate the Godot consumer or compose a pixel.

**Important execution distinction:** one existing consumer instance accepts one D envelope. Eighteen prepared descriptors are not proof that a multi-selector orchestrator exists. The V1.5.0 contract explicitly leaves a future native CTA owner count unresolved, because the old G2 output did not record it. Any future Godot pixel/QImage/viewport readback needs a new, separately reviewed one-shot authorization; G2's authorization is consumed.

V1.5.0 package flow:
1. Native PowerShell 5.1 direct-checkout `Verify` only: 24 pinned source files, exact ZIP/sidecar/member manifest, 16 ADD_ONLY targets, parent/path/reparse/collision checks and external preflight receipt.
2. Independent receipt review; only then a separately exact-bound Apply authorization may be used. No automatic Apply.
3. After Apply, audit all 16 postimages + 24 pins; invoke V1.5.0 helper once in target Python 3.13.14; review contract/report/receipt.
4. Stop at PREPARE_ONLY. Pixel readback is a future task and must have its own G3b-consistent scope, preflight and one-shot approval.

Challenge row state remains: CH001/002/005/006/007 `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY` pending human audio listening and exact E6 predicates. Music seeds A/B_REPEAT `840001` and C `840002` are metadata only; tempo/duration are null; never invoke D3 music engine in this stage. CH005 zero-width fields must not fall through to GAME.

## Visual Loop — six rows

LSEQ is preserved PASS_TEST_ONLY and must never be repeated. Final branch/lineage, color range, primaries, transfer, matrix coefficients, chroma location, bit depth/plane layout and resampler algorithm/quality require explicit operator values. Historical MP4 choice applied only to the initial source-binding test. No inference or normalization of `yuvj420p` / `pc`.

## Visual Drill — six rows

Preserve closed PLAN_ONLY, sampled QImage, WAV-source and full-frame visual evidence. Next is D+E A/V consumption, sync, playback/listening and human visual review using existing native MP4/WAV sources. Do not regenerate gameplay or audio assets.

## Cross-family closure

1. Complete Challenge visual-consumer contract and later separately authorized pixel QA.
2. Close CH004 human audio listening and fresh A/V for five Challenge rows.
3. Obtain Loop source/colorimetry/resampler decisions and qualify a six-row full-duration D consumer.
4. Complete Drill D+E sync/listening/human QA.
5. Reconcile all 18 predicates (inputs, editorial copy/locale, timebase, seeds, reuse/freshness, argv/pins, outputs, receipts, pixel QA, A/V sync/audio quality and human review).
6. Only then complete G3b/Matrix V4 freeze review. G4 successor policy/manifest preparation follows; G5 remains an independent one-shot approval.
7. Matrix101, E8 regression and GUI cutover are later, separate phases.

No production media, renderer, FFmpeg/FFprobe, D3 generation, mux, encode, dispatch or BatchId is authorized by this roadmap.
