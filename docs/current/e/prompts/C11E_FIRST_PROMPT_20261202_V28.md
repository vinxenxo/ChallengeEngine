# C11-E first prompt — V28 — 2026-12-02

Continue ChallengeEngine C11-E Smoke18 from this state. Work in Spanish. Be exact; do not repeat completed gates or loop audits.

## Authority and constraints

Only active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. ZIPs are packages/evidence only; never extract into checkout. No Git/HEAD/status/branch checks. No checkout clone/copy/stage/Robocopy. Native PowerShell 5.1 AST required. C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` remain immutable.

## Global state

Smoke18 = 18 top-level rows (6 Challenge + 6 Loop + 6 Drill). `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; G3b incomplete; G4 blocked; G5 not authorized; release authority NONE.

## Closed evidence — no repeats

- Challenge fixture consumption adjudication PASS; G2 one-shot `E6CHALLENGERB_20261126T162227Z_8A803EE5` PASS 18/18 with authorization consumed. Never rerun.
- V2 current binding `CHALLE6ROWBIND_20261201T230115Z_BAE38A63` PASS: 6 rows, 18 probes, six logical visual slots, 18 envelopes/intents/D envelopes, 38 G2 logs rehashed, Matrix 18/18. Manifest `4391777cb0c0e66c4f47a940f274e45f1651c94f97baf609fc3a3d6da9ccf5c0`; report `3d1d6183832a226d9c86c4e33bbcfd5eaea67660795c5be3b39f6621a343ff16`; receipt `f3097acf45d24dcd789acc4d1fcfec85d50c5a5826e5ee20ad24484861155fbf`.
- V1.5.0 direct install audited 16/16 and 24/24. Its helper blocked once at CH001-A due to a precise zero-window classification bug; do not rerun V1.5.0.
- LSEQ PASS; Drill PLAN_ONLY, sampled visual, WAV source and 4,380-frame full-frame visual PASS. Do not repeat.

## V1.5.1 hotfix

Current package `C11E_SMOKE18_CHALLENGE_VISUAL_CONSUMER_CONTRACT_OVERLAY_V1_5_1_20261202.zip` plus matching sidecar and standalone direct installer. New helper path ends `_prepare_only_v1_0_1.py`; new output root ends `...prepare_only_v1_0_1`.

Root cause: V1.5.0 wrongly treated empty `player_name`/`challenge_label` as zero-window suppressions and referenced a `probe.editorial_fields.fields` property absent from the V2 producer. V1.5.1 limits suppression to `title`, `subtitle`, `call_to_action` with all source ranges zero-width and hashes the validated derived field object. Build-time tests 19/19 PASS; actual snapshot envelope projection match 18/18; A/B/C projection 6/6; pure row builder 6 rows/18 descriptors/117 samples.

First operator step: native PowerShell 5.1 installer `Verify` only. It must rehash 24 source pins and validate 16 new ADD_ONLY destinations, exact archive/sidecar/member manifest and collisions. Review its external preflight receipt/sidecar. Do not extract ZIP or apply without exact receipt/approval. After Apply, audit 16 postimages + 24 pins, then run the new helper once with Python 3.13.14.

## Boundaries

No Godot, QImage, viewport/pixel, renderer, FFmpeg/FFprobe, audio/music generation, mux, encode, media, BatchId, dispatch or G5. A future visual pixel run requires new separate one-shot authorization; G2 approval is consumed. CH001/002/005/006/007 remain fresh E6 A/V; CH004 conditional pending human audio listening. Loop branch/colorimetry/resampler decisions remain open; Drill next work is sync/listening/human QA using existing sources.
