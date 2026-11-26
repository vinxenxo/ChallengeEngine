# C11-E E6 Smoke18 Execution Roadmap V136 — 2026-11-26

## Fixed denominator

Exactly 18 top-level rows: six Challenge, six Visual Loop, six Visual Drill. Challenge A/B/C are nested readback variants and never increase the denominator.

## Current family readiness

- **Loop:** six full-timebase/QImage sequences and operator visual review PASS 6/6. Do not regenerate. Compact JSONL/manifest evidence export and source reconciliation remain pending; colorimetry is `UNDECLARED`.
- **Drill:** six E4C media/receipts and operator A/V approvals are reusable candidates. Six receipts and 91 source pins were rehashed; 1,680 nested checks are historical. Do not rerun E4C or regenerate media.
- **Challenge:** 18 envelopes, 117 vectors and nine route dependencies pass static audit. The first approved runtime attempt timed out in the initial editor import before any nested probe completed. A single bounded scan-exclusion fix is staged: empty `artifacts/.gdignore`, consumer/FileAccess check, and `res://artifacts` reference rejection.

## Incident disposition

The consumed authorization from the failed attempt is retired. Evidence run `E6CHALLENGERB_20261125T222517Z_C84328B3` records one editor-import process launched and killed at 300 seconds, zero completed Godot processes, 0/18 runtime probes and no media. No accepted E4 work is invalidated.

## Ordered gates

### G0 — Loop compact evidence

Run the installed compact exporter once after its wrapper pin correction. Do not copy large frame directories or regenerate PNG/QImage sequences. Resolve frame order, PTS/timebase, RGB24 stride/packing, exact hashes and source links. Keep colorimetry undeclared unless proven.

### G1 — Drill reuse

Reuse the six accepted E4C receipts/media/reviews. Rehash only defined receipt/source references. Keep all six as candidates until the exact frozen Smoke18 row predicates reconcile. No E4C reruns.

### G2 — Challenge runtime readback

Install `C11E_E6_CHALLENGE_ARTIFACT_SCAN_EXCLUSION_V1`. The package pins the empty 0-byte `artifacts/.gdignore`; prep/gate/executor bind its SHA and verify the Challenge envelope consumer uses absolute `FileAccess`. Static source scanning rejects `res://artifacts` references before preparing or consuming an authorization.

Generate fresh PREPARE_ONLY policy/manifest, inspect exact scope/hashes, and obtain new independent approvals. The previous one-shot authorization is consumed and must never be reused. A successful new attempt is exactly one editor import plus 18 sequential no-media runtime probes, 19 invocations total, max concurrency 1, timeout 300s each, stop on first failure.

A PASS is Challenge consumer readback only—not Smoke18 A/V acceptance, visual review or E6 acceptance.

### G3 — Freeze exact Smoke18 matrix

Bind each row to exact receipt/source/media hashes, family timeline/timebase, editorial/layout, seed, music, media QA and human review. Challenge A/B/C remain nested. Do not freeze while Loop export/source closure or any row reuse predicate is unresolved.

### G4 — Separate Smoke18 authorization

Create distinct Smoke18-only successor policy, allowlisted execution manifest and separate approvals. The Challenge no-media authorization does not grant any rendering/audio/mux/FFprobe/BatchId/dispatch action.

### G5 — Bounded audiovisual qualification

Only after G3/G4: six Challenge, six Loop, six Drill rows; family-native music/audio, visual output, FFmpeg mux, FFprobe and row-specific QA; human visual/listening review. E6 acceptance remains 0 until all per-row predicates are met.

## Downstream

E7 Matrix101: 54 Challenge + 27 Loop + 20 Drill; 99 provisional runnable with CH_008/009 held on 11s/12s. E8: full historic C-to-E regression, independent acceptance, immutable freeze and explicit promotion.

## Locks

C11-C SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Immutable. E1 PREPARE_ONLY; renderer OFF; dispatch/media OFF; E6 accepted 0; release authority NONE.
