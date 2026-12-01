# C11-D → C11-E Full-Family Smoke18 Roadmap V167 — 2026-12-01

## Objective

Deliver and accept one complete Smoke18 audiovisual test across exactly 18 top-level rows: 6 Challenge, 6 Visual Loop and 6 Visual Drill. The deliverable must consume D+E editorial copy, approved layout/typography and family music, with row-level visual/audio evidence and synchronized A/V QA. The current work remains pre-G5 TEST_ONLY engineering.

## Current position

Drill has three operator-confirmed readback gates: six derived editorial plans (4,380 frames), 18 sampled QImages, and 18 existing WAV source audits. The next new gate is full-frame silent in-memory composition of all 4,380 existing Drill frames. It does not write image/video files or touch music. V1.3.0 overlay carries this helper, 26 tests, contracts, status documents and direct installer.

Challenge G2 nested probes are already closed and must not be repeated. Loop LSEQ full timebase is retained as TEST_ONLY and must not be repeated. No previously closed Challenge/Loop baseline tests are to be rerun unless a specific regression is established.

## Workstreams and gates

### Workstream A — Drill E6 (six rows)

1. Retain the PLAN_ONLY, sampled visual and 18-WAV readback receipts; do not repeat them.
2. Install V1.3.0 by direct active-checkout Verify/Apply only; no staging, clone, mirror, copy or robocopy.
3. Run `c11e_e6_drill_full_frame_visual_readback_v1_3_0.py` once on Python 3.13.14 / PySide6 6.11.2 with FFmpeg decode-only. Expected 6 rows / 4,380 in-memory QImages / 30 component rehashes pre/post / 11 pins pre/post.
4. If PASS, record full visual composition, not final media acceptance. Next build a distinct D-owned Drill A/V synchronization/consumption gate, reusing existing native game MP4 and 18 WAV A/B/C; never regenerate gameplay or music.

### Workstream B — Challenge E6 (six rows)

1. Do not rerun G2 nested A/B/B_REPEAT/C tests.
2. Preserve CH004 historical 1,801/1,803 anchors, conditional reuse only; obtain the open human listening and fixture readback evidence.
3. Build/qualify the D-owned six-selector execution and row-receipt seam. CH001/002/005/006/007 remain `FRESH_REQUIRED`; CH004 is not silently promoted to full reuse.
4. Then prepare the family-specific visual/audio consumer. A/B repeat and changed-C semantics remain nested probes within each row.

### Workstream C — Visual Loop E6 (six rows)

1. Preserve LSEQ run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` (3,990 source + 3,990 QImage) as TEST_ONLY; do not repeat it or use it as final media.
2. Resolve source branch and lineage from the current decision dossier.
3. Obtain operator decisions for color range, primaries, transfer, matrix and resampler qualification. Do not guess or silently normalize `yuvj420p`/`pc` or choose a production resampler from LSEQ.
4. Only then build a separate six-row full-duration Loop executor and row receipts.

## Cross-family closeout

1. Reconcile all 18 row identities, source bindings, plan/run receipts, visual consumption, audio sources, D/E copy and layout.
2. Complete family-specific A/V execution, audio mix/listening, sync and technical/visual QA with separate receipts.
3. Complete G3b and Matrix V4 review/freeze prerequisites; G4 remains blocked until its acceptance package is complete.
4. G5 is a separate approval for production media; it must not be inferred from prior TEST_ONLY approvals. Release authority remains `NONE` until authorized acceptance.

## Non-negotiable boundaries

One active checkout only: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Do not copy/clone/mirror/stage it; never use robocopy. Install only direct ADD_ONLY overlays with external read-only Verify and exact receipt-bound Apply. Preserve C11-C/D4.8 anchors. No Git metadata checks. No media generation/playback/encode/mux/dispatch/Godot/FFprobe without their distinct phase authorization. Keep docs, prompts, ledgers and contracts packaged in every ZIP.
