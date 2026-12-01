# C11-E E6 Drill Full-Frame Visual Consumption Contract V1 — 2026-12-01

## Purpose and scope

This contract defines a new TEST_ONLY readback gate for the six E6 Drill rows. It consumes the exact, already accepted PLAN_ONLY, sampled QImage and 18-WAV source readback receipts, then decodes each of the six existing native gameplay MP4 streams and passes every source frame through the existing pinned D-owned E4C QImage consumer.

It is a silent, in-memory visual composition proof. It does not create PNG, MP4, WAV or other media files. It does not play, generate or modify audio. It does not encode, mux, call FFprobe/Godot, dispatch a renderer, consume a batch ID or promote release authority.

## Fixed upstream evidence — do not repeat

| Gate | Run | Report SHA-256 | Receipt SHA-256 | Accepted result |
|---|---|---|---|---|
| PLAN_ONLY | `DRILLE6PLAN_20261201T194427Z_6E0D0E1D` | `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4` | `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152` | 6 derived plans / 4,380 frames |
| Sampled visual | `DRILLE6VISUALTEST_20261201T195905Z_AB887645` | `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699` | `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a` | 18 QImages / 6 rows |
| WAV source readback | `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` | `63f1b488a2563398ced1e447b711d6824e5b6c50020afeb381752693ed27d757` | `9c035c98807b29b04649c530f5941a331b40bfae9385b1cbd476ab8843678b16` | 18 existing WAVs / A-B repeat 6 / C changed 6 |

All report and receipt hashes and sidecars are fixed in the reader. A missing, changed, cross-linked or sidecar-mismatched upstream evidence item blocks the run. The gate does not rerun or relabel any upstream test.

## Source and frame contract

The only native visual media inputs are the six MP4 files already bound by the six Drill plans and by the pinned V3 row reconciliation. All 30 pre-existing native components (six E4C receipts, six MP4s, 18 WAV A/B/C) are rehashed before and after the operation. The 11 source/authority pins are checked before and after.

The native stream metadata is read from the pinned V3 ledger and must describe 720x1280, progressive 30/1 video with exact frame cardinality. The helper decodes the video stream to RGB24 stdout, frame by frame, using FFmpeg decode only. No scaling, frame-rate conversion, trim, filter graph, video encoder or output media path is allowed. The decoder must emit exactly the frame count fixed by the row timebase; early EOF, partial frame or overrun blocks the run.

| Row | Total | PRE_ROLL | GAME | END_CTA |
|---|---:|---:|---:|---:|
| E6-DR-01 | 810 | 90 | 630 | 90 |
| E6-DR-02 | 690 | 90 | 510 | 90 |
| E6-DR-03 | 690 | 90 | 510 | 90 |
| E6-DR-04 | 690 | 90 | 510 | 90 |
| E6-DR-05 | 810 | 90 | 630 | 90 |
| E6-DR-06 | 690 | 90 | 510 | 90 |
| **Total** | **4,380** | **540** | **3,300** | **540** |

## Editorial/layout assertions per frame

- PRE_ROLL: the approved E6 family title is actually composed; native body/countdown and footer pixel identity remain exact.
- GAME: the approved D family title, subtitle and call-to-action are consumed by the E4C consumer; native gameplay body pixels remain exact.
- END_CTA: the C11-C native full frame is passed through unchanged; D must not override native CTA authority.
- Every source QImage remains unmodified; every composed QImage is 720x1280 RGB.
- All 4,380 inputs are processed sequentially. Only one decoded/source/composed frame is resident at a time; per-frame source/output hashes are folded into phase and row proof hashes. No image is saved.

Expected aggregate counts: 4,380 decoded frames and 4,380 in-memory compositions; 3,840 title frames (PRE_ROLL+GAME), 3,300 subtitle frames, and 3,300 call-to-action frames.

## Runtime and execution

- Python `3.13.14` and PySide6 `6.11.2` are required and checked.
- FFmpeg is resolved from `--ffmpeg`, `FFMPEG_BIN` or PATH and its version output is checked. FFprobe is never called.
- The active root is exactly `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Output is JSON report/receipt plus SHA-256 sidecars under `artifacts/tests/c11e/e6_drill_full_frame_visual_readback_v1/<RUN_ID>/` only.
- Source media and previously accepted evidence are read-only.

## Result interpretation

The expected result string is `PASS_6_ROW_4380_FRAME_FULL_IN_MEMORY_QIMAGE_COMPOSITION_TEST_ONLY`. This proves full-frame silent editorial/layout consumption for the six Drill rows against the pinned source MP4s and plans. It does not prove audio playback, human listening, soundtrack mixing, audiovisual synchronization, final encoding/mux, or complete Smoke18 acceptance.

The global state remains `E6_ACCEPTED=0/18`, `G3b=NOT_COMPLETE`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`. G5 is separate and is not granted by this readback approval.
