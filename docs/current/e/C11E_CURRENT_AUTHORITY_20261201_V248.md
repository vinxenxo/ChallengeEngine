# C11-E Current Authority V248 — 2026-12-01

## 1. Sole implementation authority and hard constraints

The only implementation checkout is `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. All code and document installation is direct ADD_ONLY into that checkout. Do not copy, clone, mirror, stage, or recursively duplicate the checkout. Never use `robocopy`. ZIP snapshots are evidence/context only and must never be extracted over the checkout. No Git/HEAD/status/branch checks: `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.

PowerShell 5.1 AST is mandatory for every installer. Operator runtime baseline is Python 3.13.14 / PySide6 6.11.2. CLI-first remains the execution path. Every overlay includes its current authority, roadmap, index, ledger, contracts, compliance, README and continuity prompts inside the ZIP.

## 2. Immutable anchors

- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` (796,318 bytes).
- D4.8 V2 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` (12,996 bytes).
- `AGENTS.md` SHA `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5` (4,181 bytes).
- `.continue/rules/CONTINUE.md` SHA `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728` (2,176 bytes).
- E4C visual consumer SHA `d5cd8e24c0cfdd83ec035b006c76468ed637d6babf5f0a9fcca8a93817ba1aa8` (79,200 bytes); E4C execution SHA `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe` (53,851 bytes).
- E4C historical requalifier SHA `91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb` (39,252 bytes).
- E6 fixture SHA `a63aeb9b97be29c716d6ab8a1f303ef66843a5eb9fb4f972a4ac6cd89f0a78aa` (8,128 bytes).
- Matrix V4 candidate SHA `6a974795d225dba6a0066215ef017a7af03b8336c60d64afa4af1ac582d549b7`; root identity `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.

## 3. Global Smoke18 governance

Exactly 18 top-level rows: six Challenge + six Visual Loop + six Visual Drill. Challenge A/B/B_REPEAT/C are nested probes, not additional rows.

- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`.
- `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
- No E6 production media, mux, dispatch, batch ID or release is authorized.
- D9/C6 remain auxiliary evidence, outside the Smoke18 critical path; no D9→C6 integration.

## 4. Accepted Drill E6 evidence — do not repeat

### PLAN_ONLY
- Run `DRILLE6PLAN_20261201T194427Z_6E0D0E1D`; report SHA `07a5e5f19f6fd5bfd3e7cda306668a77c9a8ce212892e7e7f376c593190e03a4`; receipt SHA `6d00285750ed98787a1268899ecb7fe25cab2026801973194e716fcf0a46152`.
- Six derived plans / six rows / 4,380 declared frames; 30 source components rehashed pre/post; 11 source anchors.
- `PASS_SIX_DERIVED_PLANS_PREPARED_TEST_ONLY_NOT_RENDERED`.

### Sampled visual fixture readback
- Run `DRILLE6VISUALTEST_20261201T195905Z_AB887645`; report SHA `87349be6328fcd1f72c5f79bb50543cb707cedec9031a25c918f26c1564c7699`; receipt SHA `2328861efba7f4b5ed216fc5811806103b20871dd0d5f3fcb1518fdd2deb0f3a`.
- Six rows / 18 in-memory QImages (PRE_ROLL, representative GAME, END_CTA per row); 30 components pre/post; 11 pins.
- Decode-only sample consumption; not a full 4,380-frame render or E6 A/V acceptance.

## 5. V1.2.0 Drill audio readback path-identity defect — superseded

The operator installed V1.2.0 direct ADD_ONLY (15 payloads), archive SHA `6eee1ad7147d962be41b9be7c0ca4de7aeba9eadd2fd725aa4f97f65b1362fa7`, preflight SHA `d46476d58fdfd2f726f80faf429d8d286a47e1b312188978f55748d8c9ea9b60`, Apply receipt SHA `6733a1c4eda85806c246ee55fa8bf95905661e112a9aad1629f259487416a7e0`. Its readback stopped before WAV inspection at `WAV_PLAN_BINDING_COMPONENT_MISMATCH:E6-DR-01:A:path`.

The source-binding document stores repository-relative POSIX paths. The D adapter component report serializes absolute Windows checkout paths. V1.2.0 compared those raw strings. It did not establish any WAV defect or modify source media.

## 6. V1.2.1 WAV auditor path-identity correction — code valid, installer not applied

The V1.2.1 readback script `tools/c11d/d9/c11e_e6_drill_audio_source_readback_v1_2_1.py` resolves both forms under the one active checkout and compares canonical resolved identity while retaining exact bytes/SHA, safe path, reparse and uniqueness checks. Static regression tests 14/14 and `py_compile` PASS. Script SHA `9a51fdc0386fbc1b452d50af3aa2b53d44d64497571cae929eab26adeede23d1`; test SHA `1b71022bfa71e7c8529d4d6adb82ea13667e91b448ff3774c9b9f22e553ad7a0`.

The operator then ran V1.2.1 installer Verify. It stopped before destination preflight at `DIRECT_INSTALL_CONTRACT_SCHEMA_INVALID` (installer line 113). Root cause: its manifest declares `installation_contract.schema=C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_1`, but the inherited installer still hard-coded `C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1`. This is a package contract/installer mismatch, not a checkout collision or a WAV failure. Verify performed no project mutation; V1.2.1 was not installed. Do not rerun its Verify or Apply.

## 7. V1.2.2 installer schema correction

V1.2.2 uses one exact schema string in its manifest and installer: `C11E-SMOKE18-AUDIO-READBACK-DIRECT-INSTALL-CONTRACT-V1_2_2`. In addition to the schema equality, the installer explicitly validates direct-checkout root binding, exact-root and receipt requirements, direct-preflight read-only flags, counts (9 pins / 15 payloads), and all four no-copy/no-stage/no-clone/no-robocopy flags. The rest of the proven V1.2.0 direct installation mechanics remain unchanged: ZIP members streamed to absent declared destinations in the sole checkout, no extraction or recursive copy, separate exact receipt-bound Apply token and separate rollback token.

V1.2.2 carries the already-tested V1.2.1 audio path-corrected readback code and 14-test suite unchanged. It does not declare the operator's 18-WAV readback PASS. Native PowerShell 5.1 AST and target direct Verify are still required on Windows.

## 8. Font warning disposition

The optional `PySide6/lib/fonts` warning is distinct from project assets. The pinned visual consumer registers and verifies `assets/fonts/Inter-Bold.otf` and `assets/fonts/NotoSansMono-Regular.ttf`, then checks QFont/QRawFont families and glyph coverage. The 18-QImage sample readback passed. Do not install replacement fonts or edit project font configuration without a new source-level font failure.

## 9. Family dispositions and next work

### Challenge — six rows
- CH001/002/005/006/007: `FRESH_REQUIRED` for final E6 A/V outputs.
- CH004: `REUSE_CONDITIONAL_ANCHOR_ONLY`; preserve the old 1,801/1,803 evidence. Human audio listening and E6 fixture consumption remain open.
- G2 no-media nested tests are closed; do not rerun. A D-owned six-selector execution/receipt seam remains to be built and qualified.

### Visual Loop — six rows
- Preserve LSEQ `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF` as TEST_ONLY evidence (3,990 source + 3,990 QImage); do not rerun or treat it as final outputs.
- Source branch selection and lineage remain unresolved for final E6.
- Operator decision remains required for color range, primaries, transfer, matrix and resampler qualification. Do not silently normalize `yuvj420p`/`pc` or infer a production resampler from LSEQ.

### Visual Drill — six rows
- Reuse only 30 existing native components (six E4C receipts, six gameplay MP4s, 18 family WAV A/B/C); never regenerate gameplay or music.
- PLAN_ONLY and sampled visual QImage fixture evidence are PASS as above.
- After V1.2.2 install, run the V1.2.1 versioned auditor once: 18 existing WAVs, PCM16 stereo 44.1 kHz, duration, level bounds, A/B identity and changed C seed/content; rehash 30 components and 11 pins pre/post.
- WAV readback is not playback, mix review, mux, full A/V execution or acceptance.

## 10. Next critical path

1. V1.2.2 native PowerShell 5.1 AST + direct active-checkout Verify; review 9 pins / 15 absent destinations and receipt.
2. Separate exact-SHA, receipt-bound direct Apply on the primary checkout.
3. Run `c11e_e6_drill_audio_source_readback_v1_2_1.py` once with Python 3.13.14.
4. Continue Drill full-frame silent composition; Challenge six-selector seam/CH004; Loop source branch, lineage, colorimetry and resampler decisions.
5. Reconcile all 18 row predicates, complete G3b/Matrix V4 review, prepare successor G4 and obtain independent G5 authorization.

## 11. Hard boundaries

No audio playback, generation or modification; no MP4 render, FFmpeg/FFprobe/Godot, encode, mux, batch ID or dispatch from this readback. G5 remains `NOT_AUTHORIZED`; release authority remains `NONE`.
