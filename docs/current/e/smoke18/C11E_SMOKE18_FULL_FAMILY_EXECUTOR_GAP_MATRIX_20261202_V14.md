# Smoke18 full-family executor gap matrix — V14 — 2026-12-02

| Family | Rows | Closed test-only evidence | Open gate / no-repeat rule |
|---|---:|---|---|
| Challenge | 6 | V1.5.2 consumer contract; V1.6.0 geometry PREPARE_ONLY; G2 runtime readback 18/18; CH004 source audio listening PASS | V1.7.1 helper blocked by its own pin tuple/API argument-order bug; V1.7.2 correction prepared with 33 tests. Run only the V2 helper once after new install/audit. D9.9 consumer, field windows, geometry and visual-only capture path remain unproven. Fresh A/V: CH001/002/005/006/007. |
| Visual Loop | 6 | LSEQ full timebase/QImage sequence PASS and six-row review PASS | Final source branch/lineage, range, primaries, transfer, matrix, chroma, bit depth/plane layout and resampler still require explicit operator values. Do not infer `yuvj420p` or raw `pc`. |
| Visual Drill | 6 | Existing source inventory/readback 30/30, sample QImage, 4,380 full-frame QImage compositions and A/C listening PASS for six rows | Reuse existing assets; no regeneration. D+E composition, A/V sync, mux/FFprobe, final playback and visual/audio output review remain separate future gates. |

## Challenge source-pin correction detail

V1.7.1 install and external postimage audit passed. Its helper did not reach marker creation: `(path, bytes, SHA)` tuples were passed to `verify_file(root, path, SHA, bytes)` in the wrong order at both source-group precheck and route post-write rehash. V1.7.2 uses one canonical adapter for both groups and adds two regression tests. No D1.1 edit, pin relaxation, upstream receipt change or protected-pin change is allowed.

## Global gates

18 top-level rows total, not 36. Challenge's A/B_REPEAT/C_CHANGED_MUSIC_SEED are 18 nested probes. `E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `release_authority=NONE`.
