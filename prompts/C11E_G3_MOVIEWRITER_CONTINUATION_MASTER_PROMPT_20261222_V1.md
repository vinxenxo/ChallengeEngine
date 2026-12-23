# C11-E Continuation Master — G3 MovieWriter and Smoke18 handover V1

## Authority and working rules

The active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` is the only project source of truth. The reference ZIP `ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip` (SHA-256 `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`) is evidence/reference only; never extract it over the checkout. No Git/HEAD/status/branch checks. Commits operator-managed. Windows PowerShell 5.1, Python 3.13.14. Source pins enforced. Path budget <=220 characters. Every supplied PS1 must pass native PS5.1 AST before execution. Use ADD_ONLY documentation overlays separately from code/dependency overlays.

## Current objective

Reach one successful full Smoke18 (18 visual rows with correct family-specific layout/editorial and music) while preserving the single C11-C factory and existing D/E consumers. Current checkpoint is G3 API confirmed, native toolchain not detected; no extension has been built and no D9/G5 execution is authorized.

## Accepted checkpoints — never repeat while their source pins remain equal

- H2 GUI/CLI route wiring applied: 2 source replacements, 8 ADD_ONLY, 13 post-pins; apply receipt `605e877299dc23013d9338b099332634200719c39dde88d9d99877f0ecf1f7c6`, recovery receipt `5398762a4c9524eb67dcdd69d108fa7e910374f29ddcc07fa30a9b7ba8329765`. GUI/CLI semantic parity accepted; it does not prove physical adapter invocation.
- H1 R4.3 PrepareOnly: 6/6 selectors, 72 payloads, 16 source pins, 48 even phase boundaries, 14 tests, 9 ADD_ONLY; master receipt `b24ece04b960812fc3e3b1ea92bb00c2767aea7c6fcdb242e34d8ebc8d794d1c`, operator receipt `d7f26bce0f100bbb65de7bf8f51fbadc24181840bcf2ccb4eaaeb19ec04ac445`. Timebase mapping `source_index=2*k` remains proposal-only/not adopted.
- V3.4.3 HF1 H2/H3/H4/L4 reconciliation: PASS; H3 5/5 and L4 3/3 reused, protected pins 15/15; receipt `fa2a11e3371d1978727ee01609c51b0a92d1491a97a2c66517aaa63affccc200`.
- Loop WAV 12/12 and Drill WAV 18/18 previously rehashed and accepted. Do not rehash without drift.
- G4 306 PNG review evidence preserved. Do not rerun G4 or regenerate/review the same PNGs.
- Full launch control receipt `3abfb1c88ebdfc173901801ec5589bfba99a384051512e9d9f8235037a422e3e`: 82 checks passed, 10 ADD_ONLY docs/control assets installed, 18 output targets absent, 30/30 WAV presence-only checks; execution gates blocked.
- G3 V1.1 probe receipt `2c2eddc074ef39e3882d022c0b9f474b65c48bc1e11d0e0151d921f279f1c946`: exact Godot 4.7.1 MovieWriter API surface PASS; native build prerequisites not detected.

## Immediate G3 work

1. Complete B0: a version-pinned x64 Windows native toolchain plan (compiler/linker, SDK, SCons, `godot-cpp` ref/version, hashes, URLs and licenses).
2. Verify exact binding compatibility for `MovieWriter` and the `const void*` audio-frame parameter. API dump visibility is not proof of C++ wrapper compatibility.
3. Prepare one minimal compile-only extension prototype outside the project. No scene/media.
4. Any extension load/registration test is runtime; prepare exact scope and request separate hash-bound approval first.
5. Any visual-only output canary needs separately pinned IPC, pixel format, FFmpeg argv/process count, timeout and FFprobe assertions plus exact approval.

## Architectural boundary

One C11-C production factory and launcher, with existing D/E adapters and composition. No new renderer, alternate capture pipeline, second factory or dispatcher. A custom MovieWriter is only a candidate sink inside this architecture. It must ignore `audio_frame_block` completely, never persist audio/PCM, and only pass image bytes. Godot may still mix dummy audio in memory before the callback; only the silent output artifact can be asserted. The built-in AVI Movie Maker is prohibited for D9 because prior AVI contained PCM S16LE stereo 48 kHz despite audio disabled.

## Remaining integration and release gates

- Challenge route version binding: immutable H2 resolver still references an R4.2-era entry; current R4.3 PrepareOnly is not yet unified through a versioned successor contract.
- Loop: 3,990 full-sequence frames, direct source-frame path, QImage SmoothTransformation, exact G4 frame-hash parity; colorimetry undeclared and full-timebase execution unarmed; prep V1.7/V1.8 dependency mismatch must be resolved without rerunning accepted L4.
- Drill: 4,380 accepted in-memory QImage frames; no silent output writer. E4C AV execution path is not a substitute because it has audio/mux surface.
- 30 editorial fixtures are TEST_ONLY, not production-approved. Keep family layout profiles distinct.
- D9: no final 18-row allowlist/manifest/authorization; target 18 silent MP4s, 10,170 frames.
- G5: 48 candidate A/V slots only; no final allowlist or independent authorization. D3 only for Challenge; preserve Loop A/B and Drill A/B/C family WAVs.
- Release authority NONE.

Do not modify D4.8 V2 or C11-C freeze. No CHVIS213 V1, Media Foundation, Phase B, audio/PCM sidecar, D3, mux, dispatch, production delivery, roadmap promotion or release without separate approvals. Stop-first-failure, concurrency 1, no same-run retry, no overwrite, preserve evidence and receipts.

## Deliverable discipline

Document every decision and completed gate in the next overlay. Keep documentation-only overlays separate from code/dependency overlays. Do not create installer patch chains; build one coherent package per scope with full manifest, PS51 AST validation, hashes, preflight, idempotent ADD_ONLY behavior, postimage verification and operator receipt. Never claim a gate is closed unless the exact evidence and hashes support it.
