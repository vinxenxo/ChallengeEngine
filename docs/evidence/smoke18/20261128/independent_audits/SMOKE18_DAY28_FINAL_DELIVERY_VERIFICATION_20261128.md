# C11-E Smoke18 Day28 Overlay V2 — final delivery verification

**Date:** 2026-11-28  
**Package:** `C11E_SMOKE18_DAY28_OVERLAY_V2_20261128.zip`  
**SHA-256:** `a572d9756bc53e8179976ee3645fb223a31e56e27a9cf59a66007ab54ce2324b`  
**Manifest SHA-256:** `5336d42e738f3599b84b9d66a78e1698453864ebb63f1194e4d09a6674503d92`

## Package integrity

- ZIP members: 140 (136 repository payloads + README, manifest, PowerShell launcher and Python helper).
- Sidecar exact match: PASS.
- ZIP CRC: PASS.
- Manifest payload records: 136/136.
- Payload byte lengths and SHA-256: 136/136 PASS.
- Duplicate/case-fold collisions and unsafe members: none.
- `__pycache__`, `.pytest_cache`, `.pyc`, `.pyo`: zero in package.
- Longest destination plus the supplied checkout root: 211 characters; no payload exceeds 240 or 259 characters.

## Code and integration tests

- Python compile: 15/15 source/test files PASS (Python 3.13.5, Linux build environment).
- Integrated suite on a temporary checkout clone after Apply: 57/57 PASS, two independent interpreter processes.
- Suite includes media audit V2, E4C receipt schema mapping, global row fail-closed, Challenge seed bindings, orchestrator READINESS/EXECUTE fail-closed behavior, and installer transaction tests.

## Installer harness on an isolated checkout clone

Two independent `Verify` processes each reported:

`PASS_PREFLIGHT_AND_HARNESS_ONLY_NOT_INSTALLED`

- Payload preflight: 136/136.
- Harness first transaction: 135 created + 1 identical NOOP.
- Second pass: 0 created + 136 identical NOOP.
- ADD_ONLY divergent-collision control: refused before partial write.
- Negative rollback control: refused without partial deletion.
- Exact rollback: 135 transaction-created files removed; the pre-existing identical NOOP preserved.
- Live checkout writes: 0; external processes/media: 0.

A separate sandbox Apply then installed 136/136 payloads. After the 57-test suite, the automatic rollback discovered its own valid Apply receipt, removed 136/136 files, and left only the two immutable anchor files in the sandbox. The real operator checkout was not modified.

## Native Windows PowerShell limitation

The build environment does not contain Windows PowerShell 5.1, so this report does **not** claim a native AST PASS. The packaged `.ps1` launcher invokes the Windows PowerShell 5.1 parser on itself before invoking the helper or doing preflight. The first operator `-Mode Verify` is the required native check; it must report `POWERSHELL_51_AST_PARSE=PASS/INSTALLER`.

## Project state (not Smoke18 production acceptance)

- Challenge G2, Loop LSEQ and Drill E4C historical terminal runs are preserved and must not be repeated without an objective regression.
- The operator-provided Windows transcript revalidated 6 Loop MP4 + 12 manifests + 7,980 PNG, and 6 Drill gameplay MP4 + 18 WAV; status `PASS_SOURCE_MEDIA_REVALIDATION`, exit 0, blockers empty.
- The E4C receipt-field mismatch has been corrected in the V2 media auditor.
- The overlay installs the READINESS orchestrator and family planning/audit modules. It does not complete the audiovisual family adapters.
- E6 accepted remains 0/18, matrix V4 remains a candidate and is not frozen, G4 remains BLOCKED, G5 remains NOT_AUTHORIZED, and `release_authority=NONE`.
- No Godot, renderer, FFmpeg, FFprobe, audio, mux or dispatch process was invoked by this final package validation.
