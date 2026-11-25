# C11-E E6 Smoke18 Evidence Ledger — V14 — 2026-11-25

## Global status

Smoke18 contains 18 top-level audiovisual rows: six Challenge, six Loop and six Drill. `E6_ACCEPTED=0`; matrix not frozen. Candidate/requalified evidence does not equal row acceptance.

## Reuse and fresh evidence

Baseline requalification identifies 13 reuse candidates only. Five fresh Challenge A/V groups remain. Six Loop closeout artifacts and six Drill closeouts are candidate evidence; they do not replace runtime readbacks, Smoke18 A/V outputs, QA or operator review.

## Loop evidence update

- L4 frame-zero source/composite visual acceptance: PASS 6/6, accepted by operator 2026-11-24.
- LSEQ full-timebase attempt: failed GDScript parse after Godot import; 0 source PNG and 0 QImage; failed authorization consumed and preserved.
- V6 installer failed before writes due malformed package preimage digest.
- V8 is a repair-only installer with no Godot/QImage/media invocation. Its target installation is not yet asserted here.
- Source Closure V2: 116 PASS, 2 PENDING, 0 FAIL; L2 false. Keep colorimetry UNDECLARED; do not assume BT.709. Operator/resampler review and real RGB24 buffers remain to be evidenced.

## Row acceptance requirements

Each row requires exact selector/family, source lineage, gameplay/music seeds, profile/duration/frame/timebase, full frame order, source/composite hashes, family binder/editorial semantics, correct family music, deterministic A/V output, authorized mux, FFprobe stream/duration/frame/audio/sync checks, negative controls, receipt/sidecar and human review. Only then may a row enter `E6_ACCEPTED`.
