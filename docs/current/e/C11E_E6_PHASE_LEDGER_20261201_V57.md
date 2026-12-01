# C11-E E6 Phase Ledger V57 — 2026-12-01

## Global Smoke18 state

- Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill.
- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`.
- `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Operator-confirmed Drill evidence — retain

- PLAN_ONLY `DRILLE6PLAN_20261201T194427Z_6E0D0E1D` PASS: six plans, 4,380 frames, 30 component rehashes pre/post, 11 pins; report `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`, receipt `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152`.
- Sampled visual `DRILLE6VISUALTEST_20261201T195905Z_AB887645` PASS: six rows / 18 QImages, 30 components pre/post, 11 pins; report `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`, receipt `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`. Samples are PRE_ROLL/GAME/END_CTA, not full render.
- V1.2.0 direct Verify + Apply PASS, 15 ADD_ONLY files; archive `6eee1ad7147d962be41b9be7c0ca4de7aeba9eadd2fd725aa4f97f65b1362fa7`; preflight `d46476d58fdfd2f726f80faf429d8d286a47e1b312188978f55748d8c9ea9b60`; install receipt `6733a1c4eda85806c246ee55fa8bf95905661e112a9aad1629f259487416a7e0`.

## V1.2.0 WAV audit — blocked before WAV read

Error: `WAV_PLAN_BINDING_COMPONENT_MISMATCH:E6-DR-01:A:path`. Root cause: relative POSIX binding path vs absolute Windows component-report path compared as raw strings. No WAV PCM/hash/duration/level conclusion. No source was modified.

## V1.2.1 audio auditor — code-level repair

- `tools/c11d/d9/c11e_e6_drill_audio_source_readback_v1_2_1.py`; SHA `9a51fdc0386fbc1b452d50af3aa2b53d44d64497571cae929eab26adeede23d1`.
- Canonicalizes both path representations under the active root while retaining exact bytes/SHA, traversal/outside-root/reparse and duplicate-path controls.
- Static tests 14/14 and `py_compile` PASS; test module SHA `1b71022bfa71e7c8529d4d6adb82ea13667e91b448ff3774c9b9f22e553ad7a0`.

## V1.2.1 installer Verify — blocked, no project mutation

Operator error: `DIRECT_INSTALL_CONTRACT_SCHEMA_INVALID` at installer line 113, before direct destination preflight. Manifest contract schema was `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_1`; inherited installer still expected `C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1`. Thus V1.2.1 did not pass Verify, was not applied, and the WAV readback script remains uninstalled. No project files were written by that attempt. Do not rerun V1.2.1 installer.

## V1.2.2 correction

- New versioned direct installer expects exactly `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`, matching manifest.
- Validates root binding, exact-root and receipt requirements, preflight read-only writes, counts (9 pins / 15 destinations), and false flags for full copy, stage, clone and robocopy.
- Retains the V1.2.1 path-corrected audio auditor and its 14-test suite unchanged.
- Static builder integration asserts schema agreement and all safety fields, checks every archive-member hash, ZIP CRC, payload map and path budget. Native PS5.1 AST and target direct Verify remain pending operator execution.

## Family states

| Family | Rows | State | Next |
|---|---:|---|---|
| Challenge | 6 | G2 closed; five `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY` | CH004 listen + fixture readback; six-selector D-owned executor |
| Visual Loop | 6 | Final E6 blocked; LSEQ remains TEST_ONLY | Operator source branch/lineage, colorimetry and resampler decisions; full-duration executor |
| Visual Drill | 6 | PLAN_ONLY + sampled visual PASS; WAV readback code fix ready; V1.2.1 installer blocked | V1.2.2 direct Verify/Apply, then one 18-WAV readback; next full-frame silent composition |

## Immediate sequence

1. Native PowerShell 5.1 AST + V1.2.2 direct Verify: nine pins, 15 absent destinations, no project writes or checkout duplication.
2. Review direct preflight receipt, then independent exact-bound Apply to primary checkout only.
3. Run V1.2.1 readback once under Python 3.13.14; expect six rows/18 WAVs, 30 component hashes pre/post and 11 pins pre/post.
4. Continue Drill full-frame silent composition; Challenge six-selector/CH004; Loop source branch/colorimetry/resampler.
5. Reconcile 18 rows, G3b/Matrix V4, successor G4 and separate G5.

No playback, audio generation/modification, MP4 render, FFmpeg/FFprobe/Godot, encode, mux, batch ID, dispatch or release. Preserve closed G0/G1/G2/E4C/G3 and 37 Option C tests.
