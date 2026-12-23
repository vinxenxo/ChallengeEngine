# Smoke18 G3 — accepted state, remaining gates and continuation order V1

**Date:** 22-12-2026  
**Baseline snapshot SHA-256:** `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`  
**Control-plane receipt SHA-256:** `3abfb1c88ebdfc173901801ec5589bfba99a384051512e9d9f8235037a422e3e`  
**Current release authority:** `NONE`.

## 1. Accepted work — do not repeat while pins remain unchanged

### H2 GUI/CLI wiring

- 2/2 narrow source replacements applied (`main.py`, `c11e_production_cli.py`).
- 8/8 ADD_ONLY documentation/tests/prompts installed.
- 13/13 post-pins passed.
- Apply receipt SHA: `605e877299dc23013d9338b099332634200719c39dde88d9d99877f0ecf1f7c6`.
- Recovery receipt SHA: `5398762a4c9524eb67dcdd69d108fa7e910374f29ddcc07fa30a9b7ba8329765`.
- GUI/CLI semantic route parity was accepted for Challenge, Loop and Drill. This does **not** prove that the dispatcher physically invoked the adapters; current `adapter_invoked=0` and `single_factory_runtime=false` in the H4 reconciliation.

### Challenge H1 R4.3

- PrepareOnly: 6/6 selectors; 72/72 payloads; 16 source pins; 48/48 even phase boundaries; 14/14 focused tests; 9/9 ADD_ONLY.
- Five accepted H3 prepare directories were reused without rerun; CH004 remained in-memory-only in that prepare stage.
- Master receipt SHA: `b24ece04b960812fc3e3b1ea92bb00c2767aea7c6fcdb242e34d8ebc8d794d1c`.
- Operator receipt SHA: `d7f26bce0f100bbb65de7bf8f51fbadc24181840bcf2ccb4eaaeb19ec04ac445`.
- The 48 even phase boundaries are accepted arithmetic. The proposed mapping `source_index = 2 * output_index` is not adopted.

### H2/H3/H4/L4 historical prepare reconciliation

- V3.4.3 HF1: `PASS_H2_H3_H4_L4_PREPARE_ONLY_RECONCILED`.
- H3 5/5 accepted directories reused; L4 3/3 accepted run directories reused; protected pins 15/15.
- Receipt SHA: `fa2a11e3371d1978727ee01609c51b0a92d1491a97a2c66517aaa63affccc200`.
- No Godot, QImage, FFmpeg, FFprobe, D3, audio, mux, encode, dispatch or media was created by this reconciliation.

### WAV and G4 evidence

- Loop source binding: 12/12 A/B WAV files previously rehashed and accepted. Do not rehash unless drift.
- Drill source binding: 18/18 A/B/C WAV files previously rehashed and accepted. Do not rehash unless drift.
- Full launch control reports 30/30 WAV source presence checks, not a new identity rehash.
- G4 visual evidence: 306 review PNGs preserved. Do not repeat G4 or regenerate those PNGs.

### G3 MovieWriter capability

- V1.1 operator probe completed successfully; receipt SHA `2c2eddc074ef39e3882d022c0b9f474b65c48bc1e11d0e0151d921f279f1c946`.
- Godot `MovieWriter` API surface confirmed from the pinned 4.7.1 executable. `_write_frame` accepts `Image` and `const void*`; `add_writer` is static.
- Native toolchain not detected in the locations searched: no compiler on PATH; no vswhere/Visual Studio installation found at standard locations; no SCons; no `godot-cpp` at eight searched paths.
- No extension compiled or loaded; no scene opened; no media/audio/PCM generated.

## 2. Full Smoke18 target — what the control plane means

| Scope | Target |
|---|---:|
| Top-level rows | 18 (6 Challenge + 6 Loop + 6 Drill) |
| Silent D9 MP4s | 18 |
| Silent visual frames | 10,170 total |
| Challenge frames | 1,800 |
| Loop frames | 3,990 |
| Drill frames | 4,380 |
| Challenge D3 request slots | 18 (A, B_REPEAT, C_CHANGED_MUSIC_SEED) |
| Loop preserved family music slots | 12 (A/B for six rows; no C) |
| Drill preserved family music slots | 18 (A/B/C for six rows) |
| Candidate final A/V slots | 48 — planning count only, not an output allowlist |
| Editorial fixture targets | 30 — TEST_ONLY, not production copy |
| Preserved G4 review PNGs | 306 |

The installed full launch control was `PASS_MANIFEST_RECONCILED_EXECUTION_GATES_BLOCKED`; its status is candidate/control-plane only. The output paths remain unbound/unmaterialized and no D9 or G5 authorization exists.

## 3. Family-specific unresolved work

### Challenge

- R4.3 prepared the six selector launch descriptors, but did not capture or write media.
- The historical E4A.6 Movie Maker AVI contained PCM S16LE stereo 48 kHz while audio export was disabled. Do not use that AVI route for the proposed silent D9 source.
- G3 API surface is now confirmed, but the custom writer is not implemented or compiled.
- `source_index = 2 * output_index` remains proposal-only; do not embed it in an encoder without a separately adopted policy.

### Loop

- Use `LSEQ_DIRECT_CAPTURE/source_frames`; no historical MP4 fallback and no `composited_frames` substitution.
- Recompose all 3,990 full-sequence frames and match each G4 frame-hash ledger exactly.
- Preserve QImage `SmoothTransformation`.
- Frame-zero visual acceptance 6/6 is not full-duration acceptance.
- Layout: 720x1280; content 504x896 at (108,192); header/footer 720x192 with black side gutters.
- Colorimetry `UNDECLARED`; full-timebase policy/manifest remain draft/unarmed. The H2 route points to L4 prep V1.8 while an older frame-zero executor pins V1.7; reconcile a versioned contract, do not rerun accepted L4.

### Drill

- Six native E4C MP4s are video-only inputs. Accepted QImage readback: 4,380 frames in memory (PRE_ROLL 540, GAME 3,300, END_CTA 540); no final MP4 written.
- Layout: 720x1280; header/footer 720x192; body 720x896 from y=192. PRE_ROLL title bridge, GAME native-body pixel exact, END_CTA full-frame pass-through.
- E4C A/V execution engine must not be used as a shortcut because it has an audio/mux execution surface. A dedicated silent visual output binding remains absent.

## 4. Music and editorial contract — planning, not authorization

- Challenge planned D3 V5: `c11d_music_engine_v5`, profile `challenge_8bit_v1`, 104 BPM, `variation_index=0`; A and B_REPEAT music seed 840001, C_CHANGED_MUSIC_SEED 840002; gameplay seed stays identical across variants for a selector. D3/mux still blocked.
- Loop: preserve existing C11-C Family Music V4 WAV A/B exactly; no D3, no regenerated WAV and no invented C.
- Drill: preserve existing Drill WAV A/B/C exactly; no D3 or WAV regeneration.
- Candidate mux plan (AAC 192 kb/s, 48 kHz stereo; video stream copy; A/V duration delta <=0.15 s) remains candidate-only pending E6-specific governance and final manifest.
- 30 editorial assignments are TEST_ONLY sentinel copy (including “EN PRUEBA”), not approved production copy. Pixel consumption/runtime editorial readback is not proven across all three families.

## 5. Remaining gates in order

1. **G3-B0 — toolchain decision:** choose one supported x64 native toolchain, pin compiler/linker, Windows SDK, SCons and the matching `godot-cpp` commit/ref; document official URLs, hashes and license/provenance. Do not install unpinned “latest” dependencies.
2. **G3-B1 — compile-only API prototype:** validate the exact `MovieWriter` C++ virtual binding, particularly `const void*`; build a minimal extension outside the checkout; do not load a scene or create media.
3. **G3-B2 — load/registration proof:** prepare an exact, separate approval for a load-only Godot invocation; prove initialization order and writer registration without `--write-movie` or scene capture.
4. **G3-B3 — writer/silent canary design:** bind byte format, IPC, FFmpeg argv, process count, order, timeout, fail-closed behavior and FFprobe assertions. A one-row test needs its own hash-bound authorization.
5. **H4 family binding:** versioned family adapter contract must resolve Challenge R4.3 without editing immutable H2 resolver/E1 service; reconcile Loop V1.7/V1.8 lanes and colorimetry; bind Drill to its visual-only QImage path, not its A/V executor.
6. **D9 policy and manifest:** resolve the E6-only visual exception without modifying D4.8 V2; freeze all 18 sources, argv, process caps, output paths and timeouts; obtain approvals bound to the exact manifest SHA.
7. **D9 one-shot:** only after every gate passes; concurrency 1, stop-first-failure, no same-run retry, no overwrite. Verify 18/18 silent MP4s, 10,170 frames, one video stream, zero audio streams and family frame identity.
8. **Final visual/editorial review:** preserve existing 306 G4 images; do not repeat that review. Review the new final MP4s by exact hash; replace TEST_ONLY copy with approved editorial before final acceptance.
9. **G5 separate one-shot:** exact 48-slot paths/allowlist, live tool pins, D3 only for Challenge, preserve Loop/Drill WAVs, verify streams/loudness/duration/sync/editorial/layout. Separate approval; not inherited from D9.
10. **Release/roadmap promotion:** separate governance after Smoke18 human acceptance; current authority NONE.

## 6. Non-repeat and non-go policy

Do not repeat H2 tests/apply, H1 R4.3 PrepareOnly, H2/H3/H4/L4 V3.4.3, accepted WAV rehashes, G4 or the 306 PNG review while their pins remain identical. Do not run CHVIS213 V1, Media Foundation, Phase B, built-in Movie Maker AVI, G5 V3 candidate, D3, mux, dispatch, release or promotion as shortcuts.

Do not modify C11-C freeze, D4.8 R1V V2, H2 resolver or E1 service under this task. Do not extract reference ZIPs over the checkout. No Git/HEAD/status/branch checks; commits remain operator-managed. PowerShell 5.1 AST required for every supplied runner. Keep paths <=220 characters. Separate documentation-only overlays from code/dependency overlays.

**Current truth:** `G3_API=PASS`; `G3_NATIVE_TOOLCHAIN=NOT_DETECTED`; `D9=NOT_AUTHORIZED_NOT_RUN`; `G5=NOT_AUTHORIZED_NOT_RUN`; `SMOKE18_FINAL_ACCEPTED=0/18`; `RELEASE=NONE`.
