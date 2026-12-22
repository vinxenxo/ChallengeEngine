# Smoke18 Full Launch Control Plane V1 — 22-12-2026

## Purpose and status

This is the consolidated control plane for one complete Smoke18 test launch with family-specific music, layout and editorial. It joins the 18-row visual matrix, audio variant slots, editorial targets, visual geometry and roadmap gates into one machine-readable contract.

**Status: `CANDIDATE_ONLY_ALL_MEDIA_EXECUTION_GATES_BLOCKED`.** It is not a D9 or G5 execution approval. It does not edit D4.8 V2, C11-C freeze, H2 resolver or E1 service. It does not invoke Godot, FFmpeg, FFprobe, D3, audio, PCM, mux, dispatch or production release.

## Consolidated target

| Dimension | Target |
|---|---:|
| Smoke18 top-level rows | 18 (6 Challenge + 6 Loop + 6 Drill) |
| D9 silent visual MP4s | 18 |
| Silent video frames | 10,170 (1,800 Challenge + 3,990 Loop + 4,380 Drill) |
| Challenge D3 V5 request slots | 18 (A, B_REPEAT, C_CHANGED_MUSIC_SEED per selector) |
| Loop existing-family music slots | 12 (A/B × 6, no C) |
| Drill existing-family music slots | 18 (A/B/C × 6) |
| Candidate final A/V variant slots | 48 |
| Editorial fixture targets | 30 (18 Challenge probes + 6 Loop + 6 Drill) |
| Existing G4 review PNGs | 306 preserved; do not regenerate or repeat G4 |

The 48 A/V slots are a planning count, **not an approved output allowlist**. The historical G5 V3 candidate has 162 Challenge supporting/output artifact paths but leaves the Loop/Drill final mux allowlist unbound; it must not be used as the final manifest.

## Work already closed in the active checkout

- H2 GUI/CLI wiring: 2/2 source replacements; 8/8 ADD_ONLY; 13/13 post-pins. Apply receipt SHA `605e877299dc23013d9338b099332634200719c39dde88d9d99877f0ecf1f7c6`; recovery receipt SHA `5398762a4c9524eb67dcdd69d108fa7e910374f29ddcc07fa30a9b7ba8329765`.
- H1 R4.3 PrepareOnly: 6/6 selectors; 72/72 payloads; 48/48 even phase boundaries; 14/14 focused tests; 9/9 ADD_ONLY; H3 five accepted prepares reused without rerun; CH004 prepared in memory. Master receipt SHA `b24ece04b960812fc3e3b1ea92bb00c2767aea7c6fcdb242e34d8ebc8d794d1c`; operator receipt SHA `d7f26bce0f100bbb65de7bf8f51fbadc24181840bcf2ccb4eaaeb19ec04ac445`.
- Loop WAV source binding: 12/12 previously rehashed in the operator CHVIS207 run. Do not rehash unless drift.
- Drill WAV source binding: 18/18 previously rehashed in the operator CHVIS207 run. Do not rehash unless drift.
- H2/H3/H4/L4 historical prepare-only reconciliation V3.4.3 HF1: PASS; receipt SHA `fa2a11e3371d1978727ee01609c51b0a92d1491a97a2c66517aaa63affccc200`.
- G4 visual source and 306 review PNG evidence remain preserved. Do not rerun G4 or regenerate those PNGs.

## Per-family composition contract

### Challenge

- Six selectors: `CHALLENGE_001`, `002`, `004`, `005`, `006`, `007`.
- Source 60 fps; delivery 30 fps; exact planned frames: 270, 300, 450, 210, 270, 300 (1,800 total).
- R4.3 has prepared six selector-specific launch descriptors. It did not capture frames or create media.
- CHVIS212 GAP-02 remains the critical blocker: historical E4A.6 Movie Maker AVI contained PCM despite audio export disabled. A PCM-free Challenge source capture route is not implemented/proven. Do not use Movie Maker under the proposed no-PCM D9 scope.
- Candidate timebase mapping `source_index = 2 * output_index` is arithmetic-only, **not adopted**. It requires a separately approved resolution.

### Loop

- Six rows use `LSEQ_DIRECT_CAPTURE/source_frames`; no historical MP4 fallback and no `composited_frames` substitution.
- 3,990 full-sequence frames must be recomposed and match each G4 frame-hash ledger exactly.
- Preserve QImage `SmoothTransformation`; the frame-zero 6/6 result is not full-sequence acceptance.
- Layout is 720×1280 with 504×896 content at (108,192), header/footer 720×192 and black side gutters.
- Colorimetry remains `UNDECLARED`; exact decode/encode argv and process bounds are null. These block the run.

### Drill

- Six native E4C MP4s are video-only source inputs; full source identities and G4 frame-hash ledgers are retained.
- The accepted QImage readback covers 4,380 frames in memory (PRE_ROLL 540, GAME 3,300, END_CTA 540); the G4 receipts state no final video was written.
- Drill layout is 720×1280: header 720×192, body 720×896 at y=192, footer 720×192. PRE_ROLL title bridge, GAME native-body pixel exact, END_CTA full-frame pass-through.
- A dedicated E6 silent MP4 writer with exact argv/process bounds is still missing. Do not use the E4C A/V engine as a shortcut; do not add Media Foundation.

## Music contract

### Challenge — D3 V5

- Engine `c11d_music_engine_v5`, profile `challenge_8bit_v1`, 104 BPM, `variation_index=0`.
- Each selector has three requests. A and B_REPEAT use music seed 840001; C_CHANGED_MUSIC_SEED uses 840002. Gameplay seed is unchanged and identical across the three variants for each selector.
- Duration comes from the canonical phase sum, but only after FFprobe validates the exact D-composited silent input.
- Candidate D3.3 mastering preserves the raw WAV, uses the deterministic 30-second measurement window and pinned loudnorm/resample method; no unapproved fades, ducking, tempo adaptation or DSP.
- Candidate mux is AAC 192 kb/s, 48 kHz stereo; one video plus one audio stream; video stream copy; A/V duration delta ≤0.15 s. This remains a candidate method pending E6-specific policy and exact final manifest approval.

### Loop — preserve C11-C music

- Preserve the exact existing C11-C Family Music V4 WAV A/B files and seeds per row.
- No D3 invocation, no WAV regeneration, no invented C variant.

### Drill — preserve C11-C music

- Preserve the exact existing Drill WAV A/B/C variants (18 files total).
- No D3 invocation or WAV regeneration.

## Layout and editorial

Three distinct profiles must remain distinct. Do not apply a common Challenge layout to Loop or Drill. The 30 editorial fixture assignments are `TEST_ONLY` sentinel copy (“EN PRUEBA”), not approved production copy. Pixel consumption is not yet proven across all three consumers: Challenge runtime readback pending; Loop consumer not implemented/admitted; Drill E6 editorial readback pending.

## Fail-closed execution policy target

The eventual one-shot must have concurrency 1, stop-first-failure, no same-run retry, no overwrite, all inputs/outputs preflighted before first effect, runtime marker before first effect, and preservation of partial outputs plus stdout/stderr/receipts on failure. A failed stage must not cause rerunning a completed family. No G4 repeat.

## Ordered gates before a full run

1. Close H4 family adapter binding without replacing the H2 resolver or E1 service.
2. Implement and prove a PCM-free Challenge capture path; resolve and adopt the timebase policy.
3. Freeze Loop colorimetry, exact full-sequence compose/decode/encode argv, timeouts, process counts and full-frame parity checks.
4. Implement a dedicated silent Drill writer using the accepted video-only source and D consumer; freeze exact argv/counts.
5. Freeze a shared read-only FFprobe QA contract and binary identity.
6. Obtain explicit operator and governance approval for the E6-only visual D9 exception. Keep D4.8 V2 unchanged.
7. Build the final 18-row D9 manifest with all source hashes, exact argv, process bounds, output allowlist, timeouts and one-shot approval bound to its exact SHA.
8. Execute D9 once, sequentially, only after every gate passes. Verify 18/18 silent MP4s, 10,170 frames, one video stream, zero audio streams, and all family-specific frame-hash identities.
9. Close final-video visual review against exact hashes; preserve the 306 G4 PNGs.
10. Build a new final G5 manifest with exact 48-slot paths, re-pin toolchains live, E6-specific music/mux governance and its separate exact-SHA one-shot approval.
11. Execute G5 once sequentially, stop-first-failure. Verify 48 candidate A/V slots according to final policy, D3 only on Challenge, preserve Loop/Drill WAVs, verify loudness/duration/stream map/A-V sync and final editorial/layout readback.
12. Only after explicit separate release governance may roadmap promotion proceed. Current release authority is `NONE`.

## Explicit non-authorizations

This control plane does not authorize Godot, FFmpeg, FFprobe, D3, PCM, audio generation, mux, dispatch, renderer, production delivery, promotion or release. Installing this package cannot create that authority. CHVIS210 remains draft; CHVIS212 remains PREPARE_ONLY; G5 V3 remains historical candidate-only.
