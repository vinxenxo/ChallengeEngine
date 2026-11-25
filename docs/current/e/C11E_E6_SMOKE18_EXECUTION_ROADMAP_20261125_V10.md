# C11-E Smoke18 Execution Roadmap — V10 — 2026-11-25

## Objective and status

E6 is the first 18-row audiovisual acceptance gate before E7 Matrix101. Current status: 18 planned top-level rows (6 Challenge, 6 Loop, 6 Drill), 0 accepted, matrix not frozen. Historical reuse is candidate evidence, not acceptance.

## Execution order

### Loop
L4 frame-zero 6/6 visual acceptance is closed. LSEQ must now prove the six full-timebase source PNG sequences and QImage composite PNG sequences; 3,990 frames at 30 fps, PTS step 512, time base 1/15360. Import then GDScript `--check-only` must pass before one-shot auth consumption and capture. Output remains PNG-only; no media/mux. Operator reviews all six complete sequences. Resolve real RGB24 buffers, colorimetry and operator/resampler predicates rather than assuming them.

### Challenge
Six selectors with 18 A/B/C envelopes and 117 static vectors. Run row runtime/editorial readbacks and reconcile primary/fallback HOOK/CTA windows, header/footer occupancy, native hook/CTA ownership and family text. Five new A/V groups remain; CH004 is conditional; CH003 excluded for seed collision; CH008/009 held (11s declared vs 12s phase sum).

### Drill
Six row readbacks, exact review envelopes, phase/countdown/END_CTA precedence, editorial identity, native family music, source/seed/timebase integrity.

## Matrix freeze and media authority

Before freeze: exact row id, selector, seeds, profile, duration, fps/timebase, source/output pins, provenance, family semantics, negative controls, A/V predicates, QA and human-review state. D4.8 V2 remains immutable/BLOCKED. Create a separate Smoke18 D4.8 successor and exact media manifest/authorization; only then run approved family A/V rendering, music, FFmpeg mux, FFprobe/sync/audio QA, receipts and human review.

## E7/E8 and factory cutover

E7 Matrix101: 54 Challenge +27 Loop +20 Drill (99 provisional until CH008/009 reconciled). E8: historical C→E regression, independent acceptance, immutable freeze and explicit production cutover. C11-C stays factory until E1 family adapters connect and all E6/E7/E8 and governance conditions pass. Smoke18 itself is not a production authority change.
