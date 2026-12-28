# C11-D+E H4 — Candidate design: PCM-free Challenge frame readback V2

**Date:** 2026-12-28  
**Status:** `STATIC_DESIGN_CANDIDATE_ONLY; NOT_IMPLEMENTED; NOT_RUNTIME_AUTHORIZED`  
**Scope:** Challenge H4 / Smoke18  
**Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

## 1. Evidence baseline

The live H4 Challenge route audit passed 19/19 source pins, 8/8 Python AST checks, 12/12 source assertions and 18/18 semantic assertions. Its receipt reports zero project imports, execution, writes, subprocess attempts, Godot, FFmpeg, FFprobe, audio/PCM, mux and media. Receipt SHA-256 printed by the Windows runner: `1e654aa1fa1e0b605543caa6bef9dfce0bafbd021e9333555eb6cbbaea2db2b2`.

The audit also confirms the actual blocker: the historical C11-C Movie Maker AVI contained PCM S16LE 48 kHz stereo despite audio export being disabled. The later `-map 0:v:0 -an` MP4 step is downstream and does not prove a PCM-free raw source. The Movie Maker route is rejected for the CHVIS210 no-PCM scope.

## 2. Options rejected

The Godot 4.7 MovieWriter formats do not offer the required audio-free boundary:

- AVI MovieWriter: MJPEG video with uncompressed audio.
- OGV MovieWriter: Theora video with Vorbis audio.
- PNG MovieWriter: PNG image sequence plus a companion WAV.
- Custom MovieWriter: the Godot 4.7-stable implementation initializes an audio mix buffer and `MovieWriter::add_frame()` calls `AudioDriverDummy::mix_audio(...)` before dispatching the frame and audio buffer to the writer. A writer that drops the buffer might avoid serializing it, but it does not avoid this per-frame audio mixing path.

Do not replace AVI with OGV/PNG MovieWriter or write a custom MovieWriter as the PCM-free solution. Do not introduce C++, GDExtension, Godot-cpp or SCons.

## 3. Preferred candidate — read the rendered viewport after draw

Godot's documented viewport API allows reading the rendered image via `get_viewport().get_texture().get_image()`. The rendering documentation requires waiting for `RenderingServer.frame_post_draw` before reading the texture to ensure the current frame has been rendered.

Candidate flow:

1. E1 remains the only process and lifecycle owner and receives the already validated Challenge intent/envelope.
2. The existing scene (`Main.tscn`) and its existing `GeneradorMaestro.gd` composition/mechanics remain the sole game/rendering implementation.
3. A small ADD_ONLY capture driver observes `RenderingServer.frame_post_draw`; it does not reimplement gameplay, RNG, phase progression, music selection or D composition.
4. After the frame-post-draw signal, the driver reads the root viewport texture image and serializes that image as one PNG frame to an isolated, pre-authorized TEST_ONLY output directory.
5. The driver never invokes MovieWriter and never creates AVI, OGV, WAV, MP4 or audio. FFmpeg and FFprobe are out of scope for this acquisition stage.
6. Native 60 fps frames are preserved. No 60→30 reduction or even-index selection is performed.

This design avoids MovieWriter's explicit audio mix/write pipeline; it is **not** a claim that Godot performs no internal audio processing in a normal scene. The strict acceptance target is no audio/PCM stream or audio artifact at the raw capture boundary.

## 4. Canonical capture budget

| Selector | Native frames at 60 fps | Duration |
|---|---:|---:|
| `CHALLENGE_001` | 540 | 9 s |
| `CHALLENGE_002` | 600 | 10 s |
| `CHALLENGE_004` | 900 | 15 s |
| `CHALLENGE_005` | 420 | 7 s |
| `CHALLENGE_006` | 540 | 9 s |
| `CHALLENGE_007` | 600 | 10 s |
| **Total** | **3,600** | **60 s** |

The later target of 1,800 frames at 30 fps is a separate temporal policy. `source_index=2*k` remains unadopted. The A/B_REPEAT/C_CHANGED_MUSIC_SEED variants share one visual capture per selector; do not make 18 visual captures for music-only changes.

## 5. Static implementation prerequisites

Before a driver is implemented, a read-only source reconciliation must locate and prove:

- the actual scene startup and shutdown lifecycle;
- the exact point at which the selector, seed, D envelope and phase boundaries become authoritative;
- whether the scene advances deterministically under the intended clock without MovieWriter's fixed-fps integration;
- how `frame_post_draw` is observed without introducing a second lifecycle or process owner;
- that one capture callback corresponds to one new source frame and cannot duplicate or skip indices;
- that the viewport being read is exactly the required Challenge composition surface and dimensions;
- how the driver is activated and deactivated without modifying protected C11-C source files;
- how E1 owns the single process and enforces concurrency one / stop-first-failure.

If the current scene cannot satisfy deterministic cadence and exact frame completion without MovieWriter, stop and report the gap. Do not improvise a second renderer or replace existing mechanics.

## 6. Contract and test requirements (still future work)

A future ADD_ONLY implementation package must bind exact SHA pins and include static tests for:

- `frame_post_draw` ordering before every viewport image read;
- selector/frame budget exactness and monotonic indices with no gaps or duplicates;
- exact viewport dimensions, image format, row stride and byte count;
- one image write per accepted frame, deterministic path naming and per-frame SHA-256 ledger;
- isolated output root, absent-before-start check, no overwrite and no checkout writes;
- stop-first-failure, bounded timeout, concurrency one and exact E1 process ownership;
- explicit negative assertions for MovieWriter, `--write-movie`, AVI, OGV, WAV, MP4, audio, PCM, mux, FFmpeg and FFprobe in this raw acquisition stage;
- receipt completeness, expected-versus-actual cardinality and zero audio artifact enumeration.

Tests may use synthetic byte/image fixtures. They must not launch Godot or write real capture media without separate authorization.

## 7. Separate runtime authorization gate

A real viewport capture, even a one-selector smoke, is Godot runtime and PNG media creation. It requires a distinct written approval bound to the exact driver/launcher/manifest hashes, executable path and SHA, argv, selector, frame budget, timeout, concurrency, output root, output allowlist and prohibited artifacts. No such approval is included here.

Until that approval is provided, do not run Godot, launch GUI/CLI execution paths, read/write QImage pixels, capture frames, invoke FFmpeg/FFprobe, inspect audio/PCM or create media. Static design work is not execution permission.

## 8. Official technical references

- Godot 4.7 — Creating movies: https://docs.godotengine.org/en/4.7/tutorials/animation/creating_movies.html
- Godot 4.7 — MovieWriter API: https://docs.godotengine.org/en/4.7/classes/class_moviewriter.html
- Godot 4.7-stable — MovieWriter implementation: https://github.com/godotengine/godot/blob/4.7-stable/servers/movie_writer/movie_writer.cpp
- Godot 4.7 — Using Viewports: https://docs.godotengine.org/en/4.7/tutorials/rendering/viewports.html
- Godot 4.7 — Command-line tutorial: https://docs.godotengine.org/en/4.7/tutorials/editor/command_line_tutorial.html

## 9. Governance

C11-C freeze, D4.8 V2, H2 V1, E1 base contracts and Matrix V5 remain immutable. E1 owns lifecycle/process. No duplicate factory/renderer/dispatcher/process owner. No C++/GDExtension. Loop/Drill PREPARE_ONLY evidence is preserved and is not repeated here. G4 remains blocked, G5 unauthorized, E6 `0/18`, release authority `NONE`.
