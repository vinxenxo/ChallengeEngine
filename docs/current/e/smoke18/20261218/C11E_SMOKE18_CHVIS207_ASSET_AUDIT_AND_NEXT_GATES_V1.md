# C11-E Smoke18 — CHVIS207 asset-path and toolchain reconciliation — 18-12-2026

## Current baseline and accepted gates

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
Latest baseline: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`.

CHVIS205 and CHVIS206 installation results are operator-verified: CHVIS205 19/19 installed, 16/16 tests, static preflight PASS; CHVIS206 10/10 installed, idempotent second Apply, 12/12 tests. CHVIS206 active preflight passed decision, Challenge request matrix, historical D evidence, G4 receipts, protected pins and Drill WAV bytes. Its three remaining blockers were Challenge silent MP4 input bindings, Loop WAV paths, and FFprobe exact path/version/SHA.

Do not repeat G4, re-review the accepted 306 PNG, reinstall CHVIS205/206, or rerun prior one-shots.

## Finding A — Loop WAV paths were recoverable from the pinned V5 matrix

The CHVIS206 preflight checked only the six-row music provenance ledger, which stores the A/B hashes and byte counts but omits their source paths. The pinned V5 row identity candidate (`docs/current/e/smoke18/20261210/C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V5_CANDIDATE_20261210.json`, SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`) stores exact paths for all twelve A/B WAV sources. CHVIS207 adds a separate path-binding register without altering the historical source or the CHVIS206 manifest.

Register: `docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json`.

Its paths are historical bindings only until the active checkout audit confirms all 12 byte counts and SHA-256 values. The audit never decodes, transforms, copies, rewrites or opens WAVs for writing. The V2 candidate manifest reflects the recovered paths but leaves `source_path_binding=HISTORICAL_PATHS_BOUND_LIVE_REHASH_PENDING` until the audit passes.

## Finding B — G4 did not encode Challenge MP4s

The pinned G4 receipt is `artifacts/tests/c11e/e6_g4_smoke18_visual_v19/G4_RUN_RECEIPT_V1.json`, SHA `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`. It records `video_encode_invoked=false`; its 18 Challenge invocation results carry sampled PNG records. It does not bind six D-composited silent MP4 outputs. The PNG captures are review evidence, not substitute video inputs for mux.

There is one conditional historical CH004 silent anchor from E4A6 recovery:
`artifacts/tests/c11e/e4a6_reserved_bands_black/RECOVERY_V1_2/CHALLENGE_004_D_BLACK_BANDS_720x1280_30FPS_SILENT.mp4`, SHA `841b03531301c7e70c0e09ce3e9f536241d2072a87792e099ed7a955bef8c52f`.
It remains `CONDITIONAL_HISTORICAL_ANCHOR_ONLY_NOT_AUTO_ACCEPTED_AS_CURRENT_E6_SILENT_INPUT`. The previous E4A.7 A/V test receipt does not promote that base silent MP4 to current E6 authority. Five other selectors still need their own exact D-composited silent input path/hash. CHVIS207 inventories selector-named MP4 candidates and reports their hashes only; it does not infer a file is silent or acceptable without an authoritative per-file stream receipt.

## Finding C — FFprobe sibling discovery without invocation

The candidate pins FFmpeg 9.0 at the WinGet `...\bin\ffmpeg.exe` path and SHA `05f4251bce9293c2ab492cb17ca7724a0ffd0d06c881ba2ee83b82a89c2fc740`. CHVIS207 derives the sibling `ffprobe.exe` path, hashes the binary and reads Windows file-version resource metadata. It does not launch FFprobe or FFmpeg. The final manifest still needs exact FFprobe path, byte count, SHA-256 and version attestation; a directory name or historic version banner alone is not a binary hash.

## CHVIS207 files and commands

- Loop source binding register: `docs/current/e/smoke18/20261218/C11E_SMOKE18_LOOP_AUDIO_SOURCE_PATH_BINDINGS_CHVIS207_V1.json`.
- Successor blocked candidate manifest V2: `docs/current/e/smoke18/20261218/C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V2.json`.
- Read-only PowerShell asset/toolchain audit: `tools/c11d/e6/c11e_smoke18_asset_toolchain_audit_chvis207_v1.ps1`.
- Independent read-only candidate preflight: `tools/c11d/e6/c11e_smoke18_g5_candidate_preflight_chvis207_v1.py`.

Run PS 5.1 AST parse, installer ValidateOnly + Apply + idempotent Apply, then:
```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location $Project
$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
& $Python tests\c11d\e6\test_smoke18_g5_candidate_chvis207_v1.py -v
& $Python tools\c11d\e6\c11e_smoke18_g5_candidate_preflight_chvis207_v1.py --project-root $Project
& .\tools\c11d\e6\c11e_smoke18_asset_toolchain_audit_chvis207_v1.ps1 -ProjectRoot $Project
```

All three checks are read-only with respect to the project. The PS audit computes hashes and enumerates candidate MP4s; it never invokes media executables. The Python preflight rehashes the 12 Loop assets and 18 Drill assets and rechecks the G4 receipt. It must leave the Challenge visual input fields null and must not change the execution boundary.

## Current expected gate

CHVIS207 should resolve the Loop path-binding blocker if all twelve historical paths and hashes still match. It may discover the FFprobe binary identity, but the manifest remains blocked until its exact version is supportably attested. Challenge stays blocked until all six per-selector D-composited silent video inputs are independently bound and confirmed to have exactly zero audio streams and their expected geometry/timebase. CH004 is conditional only; never silently promote it.

No G5, D3, audio generation/playback, FFmpeg mux/encode, FFprobe media inspection, Godot, dispatcher, production or release is authorized. The final G5 manifest must be a new version, pass an independent read-only preflight, and be explicitly approved by its exact SHA-256 before any one-shot execution.

## Protected controls

Strict ADD_ONLY on the active checkout. No Git/HEAD/status/branch, clones or snapshot extraction over the project. Preserve C11-C freeze, D4.8 V2, Matrix V5, D9.10, D-only compositor V3, gameplay seeds, timeline/RNG and all source WAV bytes. C11-C remains production-authoritative until E8 and separate cutover/rollback approval.
