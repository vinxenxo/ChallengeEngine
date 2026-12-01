# C11-E Current Authority V249 — 2026-12-01

## 1. Sole checkout, implementation and installer policy

The only implementation checkout is `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. All changes are direct ADD_ONLY into that checkout. Do not copy, clone, mirror, stage, or recursively duplicate the checkout. Never use `robocopy`. ZIP snapshots are evidence/context only and must never be extracted over the checkout. No Git/HEAD/status/branch checks: `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

Every installer requires native Windows PowerShell 5.1 AST parsing. Every overlay must carry its own authority, roadmap, index, ledger, family contracts, gap matrix, compliance record, README and continuity prompts inside the ZIP. Do not publish these documents as loose Library files.

Operator runtime baseline: Python `3.13.14`, PySide6 `6.11.2`. CLI-first remains the execution path.

## 2. Immutable anchors

Keep these source pins unchanged:

- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` (796,318 bytes).
- D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` (12,996 bytes).
- `AGENTS.md` SHA `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`.
- `.continue/rules/CONTINUE.md` SHA `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.
- E4C visual consumer SHA `d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8` (79,200 bytes).
- E4C execution SHA `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe`.
- E4C requalifier SHA `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb`.
- E6 fixture SHA `a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa`.
- Matrix V4 candidate SHA `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1c582d549b7`; root identity `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.

## 3. Global Smoke18 governance

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B/B_REPEAT/C are nested probes, not additional Smoke18 rows.

- `E6_ACCEPTED=0/18`; Matrix V4 remains `CANDIDATE_NOT_FROZEN`.
- `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
- No G5 production media, mux, dispatch, batch ID or release is authorized.
- The operator has approved continuation of TEST_ONLY engineering gates. That approval does not grant G5.
- D9/C6 remain auxiliary evidence, outside the Smoke18 critical path; no D9→C6 integration.

## 4. Accepted Drill evidence — retain, do not repeat

### PLAN_ONLY

- Run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`.
- Report SHA `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`; receipt SHA `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152`.
- PASS: six derived plans, six rows, 4,380 declared frames, 30 source component checks pre/post, 11 source anchor pins.

### Sampled visual fixture readback

- Run `DRILLE6VISUALTEST_20261201T195905Z_AB887645`.
- Report SHA `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`; receipt SHA `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`.
- PASS: six rows / 18 QImages (PRE_ROLL, representative GAME, END_CTA per row); 30 components pre/post; 11 pins. This is sampled, not full-frame.

### WAV source readback

- Run `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463`.
- Report SHA `63f1b488a2563398ced1e447b711d6824e5b6c50020afeb381752693ed27d757`; receipt SHA `9c035c98807b29b04649c530f5941a331b40bfae9385b1cbd476ab8843678b16`.
- PASS: six rows / 18 pre-existing PCM WAVs; six A/B same-seed/hash pairs; six C changed variants; 30 components pre/post. This proves file/source contract, not playback, mix review, synchronization or human listening.

### Direct audio readback overlay V1.2.2

- Archive SHA `41fe6009f9cb0afdca10db0e548a1cec22c31683535b622d510fc44cbafde936`.
- Native PS5.1 Verify PASS: 9/9 pins, 15 destinations absent, project mutation none; no checkout copy/staging.
- Direct Apply PASS: 15 ADD_ONLY files, 0 idempotent, target primary checkout only. Receipt SHA `75a98c1f91732ddd31efb896b89c01720a26a1e736c6543a13c76b4af5b19707`.
- Retain the installed, path-corrected audio reader `tools/c11d/d9/c11e_e6_drill_audio_source_readback_v1_2_1.py`, SHA `9a51fdc0386fbc1b452d50af3aa2b53d44d64497571cae929eab26adeede23d1`.

## 5. New Drill full-frame visual gate V1.3.0

The new helper `tools/c11d/d9/c11e_e6_drill_full_frame_visual_readback_v1_3_0.py` performs a new, non-duplicative test. It verifies all three accepted upstream report/receipt pairs by exact SHA and sidecar, loads the pinned E6 PLAN_ONLY adapter and E4C QImage consumer, checks 11 pins, and rehashes the 30 existing source components before and after.

It decodes the six existing native MP4 files through FFmpeg raw RGB24 stdout pipes and composes all 4,380 decoded frames in memory, one at a time:

| Phase | Frames | Composition assertion |
|---|---:|---|
| PRE_ROLL | 540 | D family title visible; native body and footer remain pixel-identical |
| GAME | 3,300 | D family title, subtitle and CTA visible; native gameplay body remains pixel-identical |
| END_CTA | 540 | C11-C native full-frame passthrough; D does not override native CTA |

Expected result: `PASS_6_ROW_4380_FRAME_FULL_IN_MEMORY_QIMAGE_COMPOSITION_TEST_ONLY`.

The helper writes only report/receipt JSON and SHA sidecars under `artifacts/tests/c11e/e6_drill_full_frame_visual_readback_v1/`. It writes no PNG, MP4, WAV or other media. FFmpeg is decode-only; FFprobe/Godot/audio access/playback/generation/mux/encode/dispatch/batch ID are zero. The test module has 26 focused unit tests; `py_compile` passes. Native Windows runtime execution and PowerShell 5.1 installer AST/Verify are not yet operator-confirmed.

This test is not a final E6 render, soundtrack mix, audio playback or sync test and does not change `E6_ACCEPTED`.

## 6. Family dispositions — no repetition of closed tests

### Challenge — six rows

- CH001/002/005/006/007: `FRESH_REQUIRED` for final E6 A/V outputs.
- CH004: `REUSE_CONDITIONAL_ANCHOR_ONLY`; retain its historical 1,801/1,803 evidence. Human listening and E6 fixture consumption remain open.
- G2 nested Challenge probes are closed. Do not rerun them.
- Next: D-owned six-selector execution/receipt seam, CH004 human listening/readback, then family-specific full visual/audio execution gate. Preserve the existing D9 seeds and avoid defaulting CH004.

### Visual Loop — six rows

- Retain `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` as TEST_ONLY evidence (3,990 source + 3,990 QImage). Do not rerun and do not treat as final output.
- Source branch/lineage decision remains unresolved.
- Operator decision remains required for color range, primaries, transfer, matrix and production resampler qualification. Do not infer metadata or resampler from LSEQ.
- Next: record source/branch decision and operator colorimetry/resampler decisions, then build a separate full-duration Loop executor.

### Visual Drill — six rows

- Reuse the six historical E4C receipts, six gameplay MP4s and 18 A/B/C WAVs only. Never regenerate gameplay or music.
- PLAN_ONLY, sampled visual and WAV source readback are already PASS; do not repeat them.
- Next new gate: six native MP4s / 4,380 frames through full-frame silent D editorial QImage composition; no output media.
- After that PASS, design the A/V consumption/synchronization gate separately under the applicable G4/G5 governance.

## 7. Full Smoke18 destination

The objective remains one reconciled 18-row audiovisual Smoke18 with D+E editorial copy, layout/typography and music across Challenge, Loop and Drill. The three family executors and their receipts must be reconciled before G3b/G4. Music source hashes alone do not prove playback, mix, timing or sync. No final output is accepted before the appropriate QA and approvals.

## 8. Hard boundaries

No checkout duplicate; no Git metadata checks; do not overwrite or extract snapshots into the checkout. No audio generation, playback, modification, final MP4 render, encode, mux, FFprobe, Godot, renderer dispatch, batch ID or release from V1.3.0. Preserve closed G0/G1/G2/E4C/G3 and the 37 Option C tests. G5 remains `NOT_AUTHORIZED`; release authority remains `NONE`.
