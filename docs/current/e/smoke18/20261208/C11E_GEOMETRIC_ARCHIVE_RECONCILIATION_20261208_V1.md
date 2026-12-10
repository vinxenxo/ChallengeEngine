# Geometric archive and baseline reconciliation V1 — 8 December 2026

## Archive identity

- `geometric.zip`: 70,156,610 bytes; SHA-256 `bf445b3cf0fb50c5dd424b70fe968ab72844d4c8ac4fcdd00f6a1e132cdad694`.
- 107 ZIP entries; 104 regular files; CRC PASS; zero duplicate names.
- New baseline snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261208_162100_262_08cf0d89.zip`, 72,051,380 bytes; SHA-256 `f57a254965fcff649ed9362b60142f1d3f23641ca597fd28f91b915beda90b6f`.

## Exact content reconciliation

96/104 regular files in `geometric.zip` match the new snapshot byte-for-byte and by SHA-256 at `artifacts/tests/c11e/e4b_loop22_av/L22_191801_27ABF3/source/geometric/`. There are zero mismatches. The eight files not represented in the snapshot are exactly the R02–R05 A/B MP4s. This is consistent with the snapshot's `Representative` media policy; it is **not** evidence that those files are absent from the live checkout.

## R02 A/B authoring and manifest context

Both authoring records are 1,152 bytes and byte-identical (SHA-256 `bf7992c0629883e794bdbafcb9c008d53ffc79884b781d1d73f2cf5c3bcee067`). They declare `CIRCUIT_PULSE`, `FAMILY_MUSIC_V4`, gameplay seed 100002, `interference_plane`, 690 frames at 30 fps and 23 seconds.

The A manifest is 3,247 bytes, SHA-256 `fd9426662963ebf8d0138f5967f7581c610019654ef14012884eb6378afaa6ee`; B is 3,247 bytes, SHA-256 `ef149aa15f49571b07845f95a5422ddabd3435cb14825302a3af434634cec488`. Both declare production family `c11c_geometric_waves_v1`, grammar `interference_plane`, and family music `CIRCUIT_PULSE` at 44.1 kHz stereo for 23 seconds.

The V4 live-checkout LOOP22 AV report—not the prototype authoring file by itself—provides the explicit `C11CSafeAmbient.py` command/output binding for both native R02 WAVs with music seed 500002. The separate V4 L06 audit rehashed both actual WAV payloads and parsed their RIFF headers without decoding sample data. Keep those evidence layers distinct.

## Interpretation

This reconciliation is provenance/document inventory only. It does not import historical MP4 media into the LSEQ source branch, does not alter source frames or pixels, and does not authorize decode, render, audio generation/playback, mux or dispatch. `LSEQ_DIRECT_CAPTURE` remains the sole canonical visual D input for all six Loop rows.
