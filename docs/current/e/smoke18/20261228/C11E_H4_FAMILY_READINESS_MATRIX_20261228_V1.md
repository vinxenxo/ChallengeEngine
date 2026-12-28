# C11-E Smoke18 — H4 family readiness matrix V1

**Date:** 2026-12-28  
**State:** `FAMILY_PREPARATION_EVIDENCE_RECONCILED; VISUAL_EXECUTION_BLOCKED`  
**Identity:** Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; canonical root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.

## 1. Current family matrix

| Family | PREPARE_ONLY / source evidence | Exact remaining closure | H4 disposition |
|---|---|---|---|
| Challenge (6 rows; 1,800 delivery frames) | H1 R4.3: 6 selectors / 72 payloads / 48 even phase boundaries; E1 Challenge intent validation previously PASS; CHVIS212 18 Challenge envelope + sidecar identities historically rehashed; C11-C route statically traced. | Existing Movie Maker raw AVI route has observed PCM S16LE 48 kHz stereo even under audio-disabled capture. A fresh PCM-free source route is not implemented/proven. Even-index 60→30 mapping is a proposal only. Exact Godot/FFmpeg/FFprobe argv, process counts and timeouts unbound. CHVIS210 draft approval false. | `PREPARE_ONLY_READY; CAPTURE_BLOCKED` |
| Visual Loop (6 rows; 3,990 frames) | Real E1→D9 preparation PASS 2/2 (GUI/CLI origins); 20 intent pins and 5 binding pins. Accepted full-timebase LSEQ evidence reused; preserve `source_frames`, do not repeat LSEQ. | Preparation V1.8 / frame-zero executor V1.7 mismatch; full-sequence executor binding and colorimetry/range/primaries/transfer/matrix/chroma/resampler policy unresolved. Rawvideo sink's 13 synthetic tests pass, but sink is not installed or media-validated; exact FFmpeg/FFprobe argv and bounds unbound. | `D9_PREPARE_PASS; FULL_SEQUENCE_BLOCKED` |
| Visual Drill (6 rows; 4,380 frames) | Real E1→D9 preparation PASS 2/2; 91 intent pins and 2 binding pins. Historical accepted readback/composition covers 4,380 QImage frames in memory (540 PRE_ROLL / 3,300 GAME / 540 END_CTA). Six native source MP4 identities preserved. | Dedicated E6 silent MP4 writer not bound; exact visual-only source/decode route, encode argv, process bounds and FFprobe QA unbound. Never use full mixed A/V `c11e_e4c_drill_execution.py` as the silent visual route; do not add Media Foundation. | `D9_PREPARE_PASS; SILENT_WRITER_BLOCKED` |

## 2. Shared E1 and H4 invariants

- E1 remains the sole lifecycle/process owner. The family-binding record remains `FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED`; `intent.family_adapter.status` remains `NOT_CONNECTED_E1`.
- The 2026-12-28 real D9 preparation test covered Loop and Drill only: four calls, two GUI/CLI semantic parity pairs, four E1 intent validations, 123 live source pins before/after, zero project writes/subprocess attempts/media.
- It does not prove GUI/CLI entrypoint runtime, any physical family adapter invocation, pixel rendering, output writing, FFprobe QA, or Challenge D9 capture.
- C11C frozen manifest and D4.8 V2 remain immutable. H2 V1 remains unchanged. Matrix V5 identity remains unchanged. No second factory, renderer, dispatcher, process owner or C++ extension.

## 3. Shared execution contract gaps

The CHVIS212 plan has 18 rows and 10,170 output frames, but exact Godot, FFmpeg decode/encode and FFprobe argv, process counts, timeouts, max concurrency, working directories and log allowlist are null/unbound. Stop-first-failure is required for a future run but not yet frozen. No exact-SHA one-shot exists.

The CHVIS210 visual-only exception is still a draft awaiting explicit approval. It does not amend D4.8 V2. Any future D9 silent execution requires a separate E6-scoped approval and exact SHA-bound one-shot. G5 needs separate policy and approval after all visual deliverables/review.

## 4. Dependency-ordered next work

1. Close Challenge source identity via the companion read-only 19-pin active-checkout audit, then design a capture path that does not use Movie Maker and can prove zero audio streams at the raw source boundary.
2. Resolve/adopt or reject the even-index 60→30 Challenge mapping by a separate decision record; do not silently promote the CH004 precedent.
3. Resolve Loop's V1.8/V1.7 executor mismatch; publish colorimetry, resampler, exact full-sequence source frame and sink contracts. Reuse accepted LSEQ and frame-zero evidence; do not rerun them absent drift.
4. Specify a Drill-only silent writer from accepted native video source and the reviewed D-only compositor; never use the mixed E4C A/V execution wrapper.
5. Test the Python/PySide6/QImage rawvideo sink against synthetic fixtures only (frame count, stride, RGB24 layout, timeout/backpressure, failure/partial-output behavior) before any process-enabled integration. The prior 13/13 synthetic test evidence is reusable; do not repeat it without a code change.
6. Publish one exact H4 family binding/readiness matrix with per-family source/input/output/tool/process/log allowlists.
7. Only then assemble the 18-row D9 execution manifest and request separate policy + one-shot approval.

## 5. Explicit non-authorizations

No Godot, FFmpeg, FFprobe, QImage pixel processing, PCM/audio, D3, mux, renderer, capture, media, dispatch, G4 repeat, G5, production, promotion or release is authorized by this matrix or by the 12/28 PREPARE_ONLY evidence. The 306 accepted G4 review PNGs must remain byte-identical; no repeat review or regeneration.

**Current gates:** H4 `OPEN`; D9 media `0/18`; final-video review `0/18`; G5 `NOT_AUTHORIZED`; E6 `0/18`; release authority `NONE`.
