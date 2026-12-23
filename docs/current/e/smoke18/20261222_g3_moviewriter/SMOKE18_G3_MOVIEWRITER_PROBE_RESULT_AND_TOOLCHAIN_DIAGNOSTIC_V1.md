# Smoke18 G3 — MovieWriter probe result and native toolchain diagnostic V1

**Date:** 22-12-2026  
**Status:** `API_CONFIRMED_NATIVE_BUILD_TOOLCHAIN_NOT_DETECTED`  
**Active checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Reference snapshot:** `ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip`  
**Reference snapshot SHA-256:** `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`  
**Reference snapshot size:** 77,493,037 bytes; 32,164 entries; ZIP integrity `testzip() = None` (per the 20-12-2026 checkout reconciliation).

## 1. Executive result

The operator successfully completed `SMOKE18_G3_MOVIEWRITER_CAPABILITY_PROBE_V1_1`.

- PowerShell 5.1 runner AST: PASS.
- Python 3.13.14 binary pin: PASS; SHA-256 `ef8f51028ac5329641985112f8efb1c2d4c47c86b8011ddf7e6fae21e2b4e5a1`.
- Godot 4.7.1 Mono official pin: PASS; 179,589,128 bytes; SHA-256 `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`.
- Python parser tests: exit 0.
- `--dump-extension-api`: exit 0; `extension_api.json` 6,965,431 bytes.
- `--dump-gdextension-interface`: exit 0; `gdextension_interface.h` 142,425 bytes.
- MovieWriter API surface: PASS.
- Native extension build prerequisites: BLOCKED; none of the required components was detected in the locations searched.
- Protected source pins: 4/4 unchanged.
- Runtime, scene, media, audio/PCM, compilation and checkout writes: all zero.

The API question is now answered. The remaining G3 blocker is the native C++ build environment and the proof that the generated bindings can represent this exact `MovieWriter` virtual signature. This is not a Godot API failure and not a failed media run.

## 2. Exact MovieWriter API exported by the pinned Godot executable

The operator inspected the actual `extension_api.json` produced by the pinned executable. It reports `MovieWriter` inheriting `Object` and these signatures:

| Method | Return | Arguments | Virtual / static |
|---|---|---|---|
| `_get_audio_mix_rate` | `int` | none | virtual |
| `_get_audio_speaker_mode` | `enum::AudioServer.SpeakerMode` | none | virtual |
| `_handles_file` | `bool` | `path:String` | virtual |
| `_get_supported_extensions` | `PackedStringArray` | none | virtual |
| `_write_begin` | `enum::Error` | `movie_size:Vector2i, fps:int, base_path:String` | virtual |
| `_write_frame` | `enum::Error` | `frame_image:Image, audio_frame_block:const void*` | virtual |
| `_write_end` | `void` | none | virtual |
| `add_writer` | `void` | `writer:MovieWriter` | static |

**Important boundary:** this confirms the engine metadata API surface only. It does not prove that the matching `godot-cpp` generator emits a directly usable C++ virtual binding for `const void*`, that the class can be subclassed/registered as expected, or that `add_writer()` can be called at the required initialization stage from the selected extension binding. Those are mandatory compile-time/API compatibility checks before writing a production writer.

## 3. Toolchain discovery result supplied by the operator

The V1.1 receipt had the following fields:

```text
build_prerequisites_status    = BLOCKED_NATIVE_EXTENSION_BUILD_PREREQUISITES_INCOMPLETE
compiler_available_on_path    = false
cl, clang++, cmake, g++, ninja, scons, vswhere = not found on PATH
python_scons_module_available = false
scons_available               = false
godot_cpp_dependency_present  = false
godot_cpp_paths                = empty
vswhere_candidate_paths       = empty
```

The additional PowerShell diagnostic established:

| Discovery | Result |
|---|---|
| `cl.exe`, `clang++.exe`, `g++.exe` | not on PATH |
| `cmake.exe`, `ninja.exe`, `scons.exe`, `vswhere.exe` | not on PATH |
| Visual Studio `vswhere.exe` in the two standard Program Files installer locations | not found |
| Visual Studio installation path returned by vswhere | none |
| MSVC x64 compiler / `vcvarsall.bat` | no installation discovered, so neither path was emitted |
| Python 3.13 `SCons` module | `False` |
| Python 3.13 `Scripts\scons.exe` | absent |
| `godot-cpp` with both `SConstruct` and `include\godot_cpp` | absent at all eight explicit candidate paths |

The eight `godot-cpp` locations checked were the active checkout's `godot-cpp`, `third_party\godot-cpp`, `vendor\godot-cpp`, `native\godot-cpp`, and the user's `Projects\godot-cpp`, `Downloads\godot-cpp`, home-root `godot-cpp`, and `source\repos\godot-cpp`.

**Interpretation:** no usable native toolchain/dependency was found by the recorded search. This was not an exhaustive whole-disk inventory; do not claim that every possible compiler installation is absent. A later discovery must report its exact path, version and binary SHA before it is accepted.

## 4. Evidence identity and protected pins

V1.1 operator receipt:

`G3_MOVIEWRITER_CAPABILITY_PROBE_RECEIPT_V1_1.json`  
SHA-256: `2c2eddc074ef39e3882d022c0b9f474b65c48bc1e11d0e0151d921f279f1c946`

Evidence folder:

`Downloads\SMOKE18_G3_MOVIEWRITER_CAPABILITY_PROBE_V1_1\operator_evidence\G3_MOVIEWRITER_API_PROBE_V1_1`

Protected hashes verified unchanged by the probe:

| File | SHA-256 |
|---|---|
| `c11c-suite\c11c-producer\main.py` | `b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4` |
| `c11c-suite\c11c-producer\c11e_production_cli.py` | `5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64` |
| `release\C11C_FREEZE_PACKAGE_MANIFEST.json` | `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` |
| `definitions\c11d\production\C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json` | `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` |

The operator also confirmed that no checkout writes occurred. The API dump and header live in the Downloads evidence folder, not in the project.

## 5. Runtime and media boundary

```text
GODOT_METADATA_INVOCATIONS=2
PROJECT_RUNTIME=0
SCENE=0
GDEXTENSION_COMPILE=0
FFMPEG=0
FFPROBE=0
D3=0
AUDIO_WRITTEN=0
PCM_ARTIFACT=0
MEDIA_CREATED=0
CHECKOUT_WRITES=0
RELEASE=NONE
```

The two Godot calls were metadata-only: `--dump-extension-api` and `--dump-gdextension-interface`. No project scene was opened. No GDExtension was compiled or loaded.

## 6. Required technical caveats

1. Godot's `MovieWriter` callback receives an `Image` and an opaque `const void*` audio-frame block. A candidate writer must ignore that pointer completely: no reads, copies, buffering, serialization, sidecar or PCM/WAV/AVI output.
2. The engine's MovieWriter path may still perform an in-memory dummy audio mix before the callback. The correct claim to prove is **a final silent MP4 with zero audio streams**, not that the engine performs no internal audio-related work.
3. The extension API JSON method list is not a C++ compile proof. The first dependency task must validate the exact `godot-cpp` generated signature, virtual override path, class registration and static `add_writer` call for Godot 4.7.1.
4. Exact frame byte format, image lock/readback cost, IPC/pipe/socket handoff, FFmpeg argv, process ownership/count, failure semantics and timing are all still unbound. Do not invent them in the launcher.
5. The built-in historical AVI route is inadmissible for this no-PCM D9 requirement because the earlier E4A.6 AVI contained PCM S16LE stereo 48 kHz even with audio export disabled.

## 7. Immediate engineering disposition

Do not repeat V1.1. Preserve its evidence. Next work is to produce a single, documented, version-pinned native build toolchain plan, then obtain the matching `godot-cpp` source/version and build a **minimal compile-only extension prototype**. Do not install unpinned software or modify C11-C source to make the probe green. No scene/media test is authorized by this probe.

Official references for the next window:

- Godot 4.7 MovieWriter class: https://docs.godotengine.org/en/4.7/classes/class_moviewriter.html
- Godot 4.7 SCons / godot-cpp build system: https://docs.godotengine.org/en/4.7/tutorials/scripting/cpp/build_system/scons.html
- Godot 4.7.1-stable source `main.cpp`: https://github.com/godotengine/godot/blob/4.7.1-stable/main/main.cpp
- Godot 4.7.1-stable source `movie_writer.cpp`: https://github.com/godotengine/godot/blob/4.7.1-stable/servers/movie_writer/movie_writer.cpp

**Conclusion:** G3 API surface is confirmed; native compilation is blocked by the build toolchain not being detected. Continue from this evidence, not from another generic G3 audit.
