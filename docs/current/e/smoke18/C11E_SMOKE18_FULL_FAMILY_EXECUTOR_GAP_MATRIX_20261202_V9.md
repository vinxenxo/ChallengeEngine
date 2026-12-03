# Smoke18 Full-Family Executor Gap Matrix — V9 — 2026-12-02

| Family | Rows | Closed evidence (preserve; do not repeat) | Remaining engineering / QA |
|---|---:|---|---|
| Challenge | 6 | Fixture binding/adjudication; one-shot G2 18/18 readback; V2 current binding 6 rows/18 probes/6 logical slots; 38 old runtime logs rehashed; Matrix identities 18/18; V1.5.0 install 16/16 and 24 pins audit | Apply the V1.5.1 zero-window/V2-schema hotfix after Verify; then run the new PREPARE_ONLY helper once; separately authorize later visual/pixel consumer readback; CH004 human audio listening; fresh E6 A/V for CH001/002/005/006/007; A/B/C audio integrity and sync; human review |
| Visual Loop | 6 | G1 LSEQ full-timebase source/QImage sequence and six human reviews PASS_TEST_ONLY | Final source branch/lineage; explicit range/primaries/transfer/matrix/chroma/bit depth/plane layout; resampler algorithm/quality; six-row full-duration D consumer; pixels/editorial QA; family music, sync and human review |
| Visual Drill | 6 | PLAN_ONLY; 18 sampled QImages; 18 WAV source readback; 4,380-frame full-frame QImage composition; 30 source components | D+E A/V audio consumption, sync, playback/listening and human QA using existing MP4/WAV sources; no regeneration |

## V1.5.0 precise helper failure

The V1.5.0 helper stopped at `V2_EDITORIAL_PROJECTION_MISMATCH:E6-CH-001::A`. The consumer had counted empty overlay-only `player_name`/`challenge_label` as zero-window suppressions. CH001-A must instead expose CTA and suppress only the two zero-width HOOK fields `title` and `subtitle`. A second latent schema mismatch used `probe.editorial_fields.fields`, which the V2 producer does not emit.

V1.5.1 fixes both conditions, adds 4 regression checks (three zero-window tests plus V2 schema compatibility), and is tested against all 18 actual snapshot envelopes. The current snapshot integration check reports 18/18 envelope projection matches and 6/6 A/B/C triplet matches; the row builder emits 6 rows, 18 nested descriptors and 117 sample targets. This is static/snapshot evidence only, not current live target execution or pixel acceptance.

## Boundary retained

The new helper remains PREPARE_ONLY. It records 18 independent one-envelope descriptors, not an orchestrator. No Godot/QImage/pixel, renderer, FFmpeg/FFprobe, audio, mux, encode, media, BatchId, dispatch or human visual acceptance. The G2 authorization is consumed. `E6_ACCEPTED=0/18`; G3b incomplete; G4 blocked; G5 not authorized; release authority NONE.
