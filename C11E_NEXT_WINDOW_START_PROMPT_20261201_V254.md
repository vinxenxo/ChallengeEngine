# C11-E Next Window Start V254 — 2026-12-01

Continue from authority V248 / ledger V57. Do not repeat closed gates.

## Evidence
- PLAN_ONLY `DRILLE6PLAN_20261201T194427Z_6E0D0E1D` report `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4` / receipt `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152`: 6 plans, 4,380 frames, 30 components pre/post, 11 pins.
- Sampled visual `DRILLE6VISUALTEST_20261201T195905Z_AB887645` report `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699` / receipt `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`: 6 rows, 18 QImages, 30 components pre/post, 11 pins.
- V1.2.0 direct install PASS (15 files). Its audio readback failed pre-PCM on relative/absolute path representation.
- V1.2.1 path correction is 14/14 static tests + compile PASS, but installer Verify failed at line 113 due schema disagreement; no Apply/project mutation. Do not rerun V1.2.1 installer.

## Immediate task
Run native PowerShell 5.1 AST + direct Verify on V1.2.2. Its installer expects exactly `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`, matching the manifest, and validates root, preflight receipt/read-only flags, 9/15 counts and no-copy/no-stage/no-clone/no-robocopy. Review receipt; then separate exact token direct Apply. Run `c11e_e6_drill_audio_source_readback_v1_2_1.py` once with Python 3.13.14. No WAV source changes/playback/generation, no media tools.

## Smoke18 beyond Drill
Exactly 18 rows: 6 Challenge + 6 Loop + 6 Drill. Challenge: CH004 listen/fixture and six-selector seam. Loop: source branch/lineage/colorimetry/resampler operator decisions then full-duration executor. Drill: 18-WAV source readback then full-frame silent composition. Preserve G0/G1/G2/E4C/G3. `E6_ACCEPTED=0/18`, G3b incomplete, G4 blocked, G5 not authorized, release authority none.

Use only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; no checkout duplication/staging/robocopy or Git checks. Every future overlay keeps documentation/prompts/installer together in its ZIP.
