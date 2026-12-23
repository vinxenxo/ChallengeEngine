# Smoke18 G3 — Architecture decision record: video-only MovieWriter GDExtension V1

**Decision status:** `CANDIDATE_ONLY_API_CONFIRMED_TOOLCHAIN_NOT_DETECTED`  
**Scope:** only the Challenge visual-capture PCM-free gate, with a possible shared visual sink contract for Loop and Drill.  
**Authority:** no capture, media, D9, G5 or release authority is created by this record.

## Context

The Smoke18 control plane requires 18 silent visual MP4s (6 Challenge, 6 Loop, 6 Drill) before its independent G5 A/V stage. The previous built-in Movie Maker AVI route is not acceptable because historical output contained PCM S16LE stereo 48 kHz even with audio export disabled. The CHVIS212 builder is PREPARE_ONLY and has no process-launch API or media executor.

The pinned Godot 4.7.1 executable's real `extension_api.json` confirms a `MovieWriter` class inheriting `Object`, with the callback surface recorded in `SMOKE18_G3_MOVIEWRITER_PROBE_RESULT_AND_TOOLCHAIN_DIAGNOSTIC_V1.md`. Its `_write_frame` callback takes `Image` plus `const void* audio_frame_block`; `add_writer(writer:MovieWriter)` is static.

## Candidate decision

Retain the C11-C production backend, existing Godot scene and current C11-C launcher/process ownership. Investigate one narrow GDExtension `MovieWriter` as an output sink. The candidate must not introduce another renderer, scene-capture loop, family factory, dispatcher or parallel process orchestrator.

The intended division of responsibility is:

- Existing C11-C launcher: owns the one Godot process and the already-declared FFmpeg process boundary; it is not replaced.
- Custom MovieWriter: receives Godot frame images and forwards only video pixels to a controlled sink.
- FFmpeg: writes the exact silent MP4 using a future, explicitly pinned raw-video input contract.
- Existing D/E consumers: retain their current editorial/layout/composition responsibilities; they are not replaced by a new renderer.

This is a candidate contract, not yet adopted implementation detail. The IPC transport, writer/FFmpeg startup order, byte format, process count and argv must be designed and pinned before code is authorized.

## Mandatory fail-closed requirements

1. `_write_frame` must ignore `audio_frame_block` completely. No dereference, read, copy, queue, encoding, sidecar, WAV, AVI or PCM persistence.
2. Only a pinned image pixel format/dimension/fps set is accepted. Unknown formats, strides, sizes or callbacks return an error and terminate the one-shot; no implicit conversion.
3. Writer registration must occur early enough that the custom writer is selected before MovieWriter format selection. Validate the real 4.7.1 initialization path and GDExtension initialization level.
4. The generated `godot-cpp` API must be inspected for `const void*` callback compatibility. If its generated wrapper cannot represent the argument, investigate a narrowly scoped low-level GDExtension virtual binding within the same extension. Do not create another capture pipeline.
5. The sink must have one explicit producer/consumer lifecycle, bounded buffering, back-pressure, deterministic frame order and a stop-first-failure rule. No unbounded memory queue.
6. The eventual MP4 must pass FFprobe with exactly one video stream, zero audio streams, expected frame count/fps/duration, H.264 High, yuv420p and declared color range/matrix. Verify frame identity against the accepted source/G4 ledger.
7. No AVI intermediate, WAV, image sequence, PNG-per-frame or PCM sidecar.
8. The engine may still perform internal dummy audio mixing before the callback. The test target is silent artifact output; do not claim “Godot never mixes audio”.

## Build and verification sequence

### B0 — toolchain decision and pinning (current next task)

The operator's 22-12-2026 inventory found no compiler on PATH, no `vswhere` at the two conventional Program Files locations, no SCons module/executable, and no `godot-cpp` at eight searched paths. Create one controlled toolchain plan with:

- an explicit Windows x64 compiler and linker distribution, version and component/workload selection;
- Windows SDK version and exact headers/libraries required;
- a pinned SCons version and install location;
- a pinned `godot-cpp` source ref/commit that matches the exact Godot 4.7.1 API dump;
- official source URLs, downloaded artifact hashes, license notices and a reproducible environment activation script;
- exact build commands and environment variables.

Do not install “latest” dependencies without a version/hash plan. Do not place external dependencies into the checkout until the package's path, licensing, provenance and ADD_ONLY policy are reviewed.

### B1 — API compatibility and compile-only prototype

- Generate bindings from this exact `extension_api.json` using the pinned dependency.
- Verify how `MovieWriter` is exposed, whether it can be subclassed/registered, how `_write_frame(const void*)` maps, and how static `add_writer` is reached.
- Build the minimal extension and produce the DLL plus `.gdextension` manifest outside the active checkout first.
- Record compiler, linker, SDK, SCons, godot-cpp, API dump and generated source hashes.
- Do not open the production project scene and do not write media.

### B2 — extension load/registration test (separate authority)

A load-only Godot invocation is runtime, even if it opens no production scene and emits no media. Prepare an exact SHA-bound test plan and obtain separate operator approval before invoking it. Verify the extension loads, registers at the expected initialization level, the custom writer is discoverable for its test suffix, and shutdown is clean. No `--write-movie` or capture in this stage.

### B3 — isolated writer contract canary (separate authority)

Prepare a bounded, one-row visual-only test with an exact source/frame count, test output path, argv, process count, timeout, FFprobe assertions and authorization hash. It must prove zero audio streams and no PCM side effects. Do not silently expand that canary to 18 rows.

## Cross-family integration constraints

- Challenge: six selectors `001,002,004,005,006,007`; R4.3 prepares 6/6 and 72 payloads, but it does not capture or write media. `source_index = 2 * output_index` remains proposal-only/not adopted.
- Loop: six rows; 3,990 full-sequence frames; use `LSEQ_DIRECT_CAPTURE/source_frames`, preserve `QImage_SmoothTransformation`, no historical MP4 fallback and no `composited_frames`. Colorimetry remains undeclared; full-timebase lane is unarmed.
- Drill: six rows; 4,380 accepted in-memory QImage compositions; native inputs are video-only. The E4C A/V execution engine is not an allowed shortcut because it has audio/mux surface. A dedicated silent visual output binding is still missing.
- Three family layout profiles remain distinct. The 30 editorial fixture assignments are TEST_ONLY sentinel copy, not approved production copy.
- Existing C11-C music remains separate from the silent visual source: Challenge has 18 D3 request slots (A/B repeat seed 840001, C changed seed 840002); Loop preserves 12 A/B family WAVs; Drill preserves 18 A/B/C WAVs. Do not regenerate Loop/Drill music or invoke D3 during D9.

## Rejected or prohibited alternatives

- Repairing/installing CHVIS213 V1 as a new viewport/PNG full-sequence capture controller: rejected by the current single-factory architecture and stale-baseline binding.
- Built-in Movie Maker AVI as a D9 visual source: rejected because of PCM leakage.
- Media Foundation or Phase B acquisition: rejected by prior operator direction.
- A second renderer, alternate capture pipeline, new process factory, per-frame PNG files or audio-bearing intermediate: rejected.
- Re-running G4 or regenerating the 306 review PNGs: rejected.

## Approval boundary

This ADR authorizes documentation and compile-only design work only. It does not authorize dependency installation, extension loading, project runtime, `--write-movie`, capture, FFmpeg/FFprobe execution, audio/PCM, mux, D9, G5, dispatch, release or roadmap promotion. Each effectful stage needs its own exact scope and hash-bound authorization.
