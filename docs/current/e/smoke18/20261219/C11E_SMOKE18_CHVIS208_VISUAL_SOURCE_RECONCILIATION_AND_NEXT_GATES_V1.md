# Smoke18 C11-E — CHVIS208 visual-source reconciliation — 19-12-2026

## Executive result

CHVIS207 execution passed installation and static tests. The active audit located 299 Challenge-named MP4 candidates, but names/extensions are not proof of D-composition or zero audio. G4 itself did not encode Challenge videos (`video_encode_invoked=false`) and has only Challenge PNG sample records.

The full 18-row G4 evidence was then reconciled against Matrix V5:

- Challenge: six selectors, 18 A/B/C sample invocations; no full-frame D-composited silent MP4 outputs are bound. CHALLENGE_004 has one exact historical silent anchor candidate, but it remains conditional.
- Loop: all six G4 row receipts have full-frame `composed_rgba8888_sha256` ledgers (3,990 frames total) and LSEQ source-frame manifests. The old MP4 assets are explicitly reference-only/not feed. No silent MP4 was written by G4.
- Drill: all six G4 row receipts have full-frame composition hashes (4,380 frames total) and exact native MP4 video-only decode inputs. Every receipt states `video_file_written=false`. No silent D-composited MP4 was written by G4.

This means the next visual step is an 18-row D9-owned silent-video materialization, not another human review. Loop and Drill materialization must recompute every full-frame RGBA hash and match the accepted G4 ledgers before any encoder is given the frame. Challenge requires five fresh full-frame selector captures, with accepted PNG sample parity; CH004 can be reused only after explicit source-pin adjudication, otherwise it must be freshly materialized. Each top-level row produces one silent video shared by A/B/C.

## CHALLENGE_004 anchor

Candidate path: `artifacts/tests/c11e/e4a6_reserved_bands_black/RECOVERY_V1_2/CHALLENGE_004_D_BLACK_BANDS_720x1280_30FPS_SILENT.mp4`; bytes `671647`; SHA-256 `841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f`. E4A.7 receipt: `artifacts/tests/c11e/e4a_d_composited_av_review/RUN_20261106T070808Z-62F31F9C/C11E_E4A7_D_COMPOSITED_CHALLENGE_AV_RECEIPT.json`; SHA-256 `102cf07a0b8920318c3ba211a3bd4374c3e080018486363d701f81e65613aaa0`. Its source probe records H.264 High, 720x1280, 30/1, 450 frames, 15 seconds, yuv420p, TV range and zero audio streams. It is not automatically accepted as E6: the D9 capture receipt has `historical_ch004_reuse=DISALLOWED_PENDING_ADJUDICATION`, and the route audit records source-pin divergence requiring adjudication or a fresh capture.

## Loop and Drill path to materialization

Loop source remains `LSEQ_DIRECT_CAPTURE` only. Never use historical MP4 reference files or `composited_frames` as input. Each row has a G4 per-frame digest ledger and exact LSEQ source manifest path/hash. Re-compose with pinned D-only QImage compositor V3, compare every output frame digest to the G4 ledger, then write one silent MP4. Keep colorimetry `UNDECLARED_NO_TRANSFORM` and the established frame rate/timebase.

Drill uses the exact native E4C source MP4 only as video-only decode input, with the established D-only QImage composition and D9.10 contract. Compare every composed output frame digest to the G4 row ledger; then write one silent MP4. Do not use Media Foundation. Preserve the existing A/B/C family WAVs byte-for-byte; they are not inputs to the silent visual materialization.

No G4 receipt or human-review record is rewritten. P14 is G4 execution approval, not human visual acceptance: its governance field remains `0/18_PENDING_HUMAN_VISUAL_REVIEW`. Retain the 306 PNGs and their hashes; close the human review once against those exact files, without regenerating captures.

## Toolchain and authority

FFmpeg remains pinned by exact active path, byte count and SHA-256. FFprobe is now pinned by exact active path, byte count and SHA-256 (`51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b`); its release family is corroborated by the `ffmpeg-9.0-full_build` WinGet directory and the historical E4A.7 banner. `FileVersionInfo` is blank. No FFprobe CLI was invoked, and this record grants no runtime authority.

D4.8 R1V V2 remains protected and not superseded. It still blocks Smoke18 D3 audio/PCM/mux. No G5 one-shot authorization has been requested or granted. All runtime invocation counts remain zero.

## Blockers

1. Five Challenge full-frame silent video sources need fresh D9 capture/materialization.
2. CHALLENGE_004 historical silent reuse remains conditional pending source-pin adjudication; fresh capture is the fallback.
3. Six Loop silent MP4s must be materialized from LSEQ, with complete G4 frame-hash parity.
4. Six Drill silent MP4s must be materialized from native video-only sources, with complete G4 frame-hash parity.
5. D4.8 R1V V2 must be superseded by a separate approved E6 policy before D3/PCM/mux; final manifest still needs exact SHA-bound one-shot authorization.

## Primary artifacts

- Matrix: `docs/current/e/smoke18/20261219/C11E_SMOKE18_D9_SILENT_VISUAL_SOURCE_MATERIALIZATION_MATRIX_CHVIS208_V1.json` (SHA-256 `da85f364cd1322f5491bcf7d823efcf9e4e107087919f73281fc6bbef26686ab`)
- FFprobe pin: `docs/current/e/smoke18/20261219/C11E_SMOKE18_FFPROBE_BINARY_PIN_CHVIS208_V1.json` (SHA-256 `aab48cd313a405962b29e02650d175a66504184bbe640cf9190a02e1979611b8`)
- G5 candidate V3: `docs/current/e/smoke18/20261219/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261219_V3.json` (SHA-256 `ce442f0d0963735b993e10e2443aec3c3ab158eb97771c409d80d5c8857fc9a8`)
- Read-only preflight: `tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis208_v1.py` (rehashes V3/V2, decision record, Loop register, Matrix V5, P14/G4/D9 receipts, C11-C freeze, D4.8, D9.10 contract, compositor, FFmpeg and FFprobe pins)
- Static tests: `tests/c11d/e6/test_smoke18_g5_candidate_chvis208_v1.py`
