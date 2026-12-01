# C11-E Smoke18 Drill E6 Audio Source Readback Contract V1 — 2026-12-01

## Purpose

Add a no-generation audit of the 18 already-existing Drill A/B/C family WAVs. The gate follows the successful six-plan PLAN_ONLY run and 18-QImage sampled visual fixture readback. It checks audio source identity and PCM integrity only; it does not claim audible review or final audiovisual output.

## Inputs bound by exact evidence identity

- PLAN_ONLY run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`; report SHA `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`; receipt SHA `6d00285750ed98787a1268899eecb7fe25cab2026801973194e716fcf0a46152`.
- Visual readback run `DRILLE6VISUALTEST_20261201T195905Z_AB887645`; report SHA `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`; receipt SHA `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`.
- Drill source bindings SHA `915209820af9acce89afeecb9c17f7625b36c156f966e84dece454a9e25923fe`.
- D-owned plan adapter SHA `fda4cec58d5aaec8ccb96f228b76a92589835ef419611d54a1f74ab66bd3e243` and its 11 pinned source checks.

Each evidence JSON and sidecar must exist and match those exact hashes. The report/receipt pair must cross-link to the PLAN_ONLY source run. All six plan wrappers must still match their report hashes.

## Source contract

Per Drill row, audit WAV variants A, B and C from `C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json`:

- Exact path, byte count and SHA-256 must match both the source binding and visual readback component inventory.
- Uncompressed PCM: 2 channels, 16-bit samples, 44,100 Hz, `comptype=NONE`.
- Exact duration per row: 27 seconds (1,190,700 frames/channel) or 23 seconds (1,014,300 frames/channel), bound by the row timebase. No duration tolerance is used in this readback.
- Stream the PCM in bounded chunks and calculate peak/RMS. Retain the existing E4C family-music acceptance bounds: peak > 0.01, RMS > 0.002, peak < 0.999.
- A and B have identical music seed and SHA-256 but distinct file paths; C has a changed seed and a distinct SHA-256. Enforce all six row triplets independently.
- The 18 WAV paths must be unique.

The 30 native source components (six E4C receipts, six source MP4s, 18 WAVs) are rehashed before and after the readback. The 11 adapter source anchors are rechecked before and after. Any identity change, missing file, symlink/reparse point, wrong PCM metadata, silence/level breach, seed mismatch, or altered evidence blocks the run.

## Execution boundary

Allowed: Python file reads, standard-library `wave` parsing, streaming PCM statistics, SHA-256, reading exact report/receipt JSON, and writing one report + receipt + sidecars under `artifacts/tests/c11e/e6_drill_audio_source_readback_v1/<run_id>/`.

Forbidden: audio playback/listening, generating or modifying WAVs, invoking audio wrappers, subprocesses, FFmpeg, FFprobe, Godot, render/encode, mux, media output, dispatch, batch ID, or changes to source components. Never call the E4C full execution module.

## Meaning of PASS

`PASS_6_ROW_18_EXISTING_WAV_PCM_SOURCE_READBACK_TEST_ONLY` means the six bound triplets meet the static source/PCM/level/seed invariants at this read boundary. It is not audio QA listening, mixing validation, mux verification, A/V sync QA, E6 acceptance, Matrix freeze, G4 or G5 authorization.
