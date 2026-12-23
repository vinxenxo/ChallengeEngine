# Smoke18 — Next-window start prompt: G3 MovieWriter toolchain, 22-12-2026

Resume work on the **active checkout**:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Reference snapshot (evidence/package only; never extract over checkout):

`ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip`  
SHA-256: `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`.

Read these installed handover documents first:

1. `docs/current/e/smoke18/20261222_g3_moviewriter/SMOKE18_G3_MOVIEWRITER_PROBE_RESULT_AND_TOOLCHAIN_DIAGNOSTIC_V1.md`
2. `docs/current/e/smoke18/20261222_g3_moviewriter/SMOKE18_G3_MOVIEWRITER_ARCHITECTURE_DECISION_RECORD_V1.md`
3. `docs/current/e/smoke18/20261222_g3_moviewriter/SMOKE18_G3_NEXT_GATES_AND_ACCEPTED_STATE_V1.md`
4. `docs/current/e/smoke18/20261222_full_launch_control/SMOKE18_FULL_LAUNCH_CONTROL_V1.md` and the H4 adapter reconciliation if present.

## Exact current checkpoint

The operator ran G3 MovieWriter Capability Probe V1.1 successfully:

- Python 3.13.14 pin PASS: `ef8f51028ac5329641985112f8efb1c2d4c47c86b8011ddf7e6fae21e2b4e5a1`.
- Godot 4.7.1 Mono pin PASS: 179,589,128 bytes; `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`.
- Real API dump: 6,965,431 bytes; GDExtension header: 142,425 bytes.
- `MovieWriter` inherits `Object`; `_write_frame(frame_image:Image,audio_frame_block:const void*) -> Error`; static `add_writer(writer:MovieWriter) -> void`; all required methods present.
- Probe receipt SHA-256: `2c2eddc074ef39e3882d022c0b9f474b65c48bc1e11d0e0151d921f279f1c946`.
- Four protected pins unchanged; no project runtime, scene, extension compilation, media, audio/PCM or checkout writes.

The subsequent operator diagnostic found no compiler on PATH, no `vswhere` at the two conventional Program Files locations, no Visual Studio installation discovered there, no SCons module/executable, and no `godot-cpp` at eight explicit locations. This is a bounded search, not an exhaustive whole-disk claim. Exact paths/results are documented in the G3 diagnostic document.

## Immediate task — do not restart old phases

Continue with **G3-B0 only**: design a single reproducible, version-pinned Windows x64 native build toolchain for Godot 4.7.1, then prepare a dependency/bootstrap package plan. Before proposing versions, inspect the pinned Godot 4.7.1 build requirements and the matching official `godot-cpp` source/tag. Establish exact compiler/linker, Windows SDK, SCons and `godot-cpp` versions/ref, URLs, hashes and licenses. Check whether generated `godot-cpp` bindings can expose `MovieWriter::_write_frame`'s `const void*` argument and static `add_writer`. Do not assume the API JSON alone proves compile compatibility.

Do not install/download dependencies or write C++ into the active checkout until the dependency provenance, path, hashes, license, ADD_ONLY scope and installation plan are explicit. Prefer a single, auditable toolchain overlay, not a chain of repair installers.

After B0, the next engineering artifact should be a minimal **compile-only** GDExtension prototype in a package/staging area outside the active checkout. It must prove inheritance, virtual callback signature, early registration and `add_writer` access. It must ignore `audio_frame_block` completely. No Godot scene or media at this stage.

A later load-only Godot invocation is runtime and requires its own exact approval. A media canary and D9 18-row run also require separate hash-bound approvals; do not infer them from general permission to continue.

## Architecture and prohibitions

- One C11-C factory/launcher/process boundary, enriched by existing D/E consumers. No second renderer, second capture pipeline, alternate factory or new dispatcher.
- Historical built-in Movie Maker AVI is prohibited for silent D9 because it leaked PCM S16LE stereo 48 kHz despite audio disabled.
- Candidate: custom `MovieWriter` GDExtension sends only image data to the existing, explicitly pinned FFmpeg sink; ignore audio pointer without dereferencing/copying/serializing it. IPC, argv, frame format, process order and counts are not yet bound.
- Godot may still perform an internal dummy audio mix before the callback. Prove a final MP4 with one video stream and zero audio streams; do not claim no internal mixing.
- No CHVIS213 V1, no Media Foundation, no Phase B, no per-frame PNG sequence, no AVI/WAV intermediate, no PCM sidecar.
- Keep D4.8 R1V V2 and C11-C freeze byte-identical. Do not edit the H2 resolver or E1 service in this task.
- Do not repeat H2 apply/tests, H1 R4.3 PrepareOnly, H2/H3/H4/L4 V3.4.3, accepted Loop WAV 12/12, Drill WAV 18/18 or G4/306 PNG work while hashes remain unchanged.
- No G5/D3/audio/mux/dispatch/release or promotion. D9 remains unauthorized.

## Full Smoke18 objective retained

18 rows: 6 Challenge (`001,002,004,005,006,007`), 6 Loop, 6 Drill. Silent output target: 18 MP4s and 10,170 frames. Music planning: 18 Challenge D3 request slots, 12 Loop A/B existing-family WAV slots, 18 Drill A/B/C existing-family WAV slots; 48 candidate A/V variants are planning only, not an output allowlist. There are 30 editorial fixture targets and all current sentinel copy is TEST_ONLY, not production-approved. The 306 G4 review PNGs remain preserved.

Continue in this order: G3-B0 toolchain; G3-B1 compile-only binding; separately approved B2 load-only registration; separately authorized B3 silent canary; H4 versioned family binding; exact D9 policy/manifest/approval; D9 once; final editorial/layout and visual review; separate G5 manifest/approval/one-shot; separate release governance.

Report concrete durable findings, update documentation in the next overlay and never ask the operator to repeat facts already present here. If a stage fails, preserve evidence and stop; no same-run retry.
