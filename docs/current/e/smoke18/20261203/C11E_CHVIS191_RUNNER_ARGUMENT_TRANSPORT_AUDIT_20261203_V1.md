# CHVIS191 V1.9.1 — runner argument transport correction and package audit

Date: 2026-12-03
Scope: Smoke18 Challenge visual route, static PREPARE_ONLY continuation only.

## Root cause established from the operator's Windows log

The CHVIS190 V1.9.0 active-checkout install completed successfully: 18/18 ADD_ONLY payloads, 18/18 postimages and 24/24 protected pins. Its external test guard was then created. Python 3.13 `unittest discover` did not import the test directory. Stderr reported `ImportError: Start directory is not importable` and showed the value passed to `-s` as the test directory followed by the closing quote and the complete `-p ... -v` tail. The stdout log was empty. Therefore the unit-test process failed before discovery and **zero test methods executed**. The CHVIS190 test guard is consumed; do not rerun it. The helper guard was not created and the helper was not launched.

## V1.9.1 correction

- Retains the installed CHVIS190 helper, test module and policy by exact SHA; no functional code is recopied.
- Installs only nine versioned documentation files at new ADD_ONLY destinations.
- The installer manifest declares 10 archive members (nine docs plus the installer), nine payloads and 24 protected source pins.
- The runner passes argument vectors (`string[]`) to a Windows CRT-compatible quoting serializer, constructs `.NET ProcessStartInfo.Arguments`, drains stdout/stderr asynchronously, persists each to a separate file and reports paths through `Write-Host`.
- Test gate, guard stage and output agree on 58: method count 58, guard stage `UNIT_TESTS_58`, required transcript `Ran 58 tests` plus `OK`, exit code 0, final marker `58/58_PASS`.
- Test guard name prefix `CHVIS191` and hash binding point to the V1.9.1 archive. Helper guard can only be created after the test gate passes.
- Bootstrap is Verify-only: it extracts the audited handoff kit to Downloads, runs PS 5.1 AST checks and starts the runner without `-Apply` or `-RunHelper`.

## Local checks completed in this build environment

- CHVIS190 source unit suite replay: 58/58 PASS under Python 3.13.5, 0.159 s. This is build-environment evidence only, not Windows active-checkout test evidence.
- Windows argument serializer algorithm compared against Python's `subprocess.list2cmdline` over a deterministic corpus including spaces, quotes, empty strings, trailing backslashes and pipe-delimited approval strings: PASS (see accompanying audit JSON).
- Original CHVIS190 archive was read in full; no corrupt ZIP member. Original manifest and all 24 protected pin declarations were inspected. The current snapshot archive SHA is the Library-recorded `71eed957d3a78a4c4be7830bb9333e2bb01fc5f97966d8b04e0c263a30b246c3`; the two immutable pins in that snapshot match the declared SHA values.
- V1.9.1 package and sidecars are rehashed and all ZIP entries are cross-checked against the manifest.

## Explicit audit limits

This build container is Linux and has no Windows PowerShell 5.1 / `powershell.exe`; native PS 5.1 AST parsing and execution of the exact Windows installer could not be performed here. The exact installer cannot be rehearsed against a synthetic checkout because it hard-locks `ProjectRoot` to the operator's active checkout. No clone, mirror or staging checkout was created. Therefore this is a **static package/manifest/argument audit**, not a claim that the active checkout's current pins/destinations were verified or that the installer was executed twice. The included bootstrap performs the native PS 5.1 AST check and a fresh live read-only Verify before any Apply. Do not Apply unless it reports 24/24 pins and 9/9 new destinations absent.

## Authority and state

The bootstrap is preflight-only. After reviewing its fresh preflight token, the operator may explicitly invoke the runner with `-Apply -RunHelper` to add the nine documentation files, run the 58-test suite once and then run the PREPARE_ONLY helper once. No Godot, renderer, pixels, D3, audio, media, FFmpeg/FFprobe, mux, encode, dispatch or production is authorized. Runtime requires a separate exact one-shot TEST_ONLY approval. `E6_ACCEPTED=0/18`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
