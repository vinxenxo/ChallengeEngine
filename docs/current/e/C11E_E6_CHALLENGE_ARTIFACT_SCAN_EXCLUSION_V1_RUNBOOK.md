# C11-E E6 Challenge Artifact Scan Exclusion V1 — Runbook

## Purpose

Resolve the demonstrated first-process bottleneck in Challenge runtime readback without changing the 300-second limit, relaxing stderr requirements, modifying Challenge envelopes or repeating previously accepted E4 work.

## Evidence basis

The first Challenge runtime attempt (`E6CHALLENGERB_20261125T222517Z_C84328B3`) started one Godot editor import and was killed at 300 seconds. The last stdout showed the reimport stage still processing `frame_00000618.png`; Godot announced 8,230 scan/reimport steps. The operator inventory later found >10,000 PNG and hundreds of WAV/JPG files under `artifacts`, and no `.gdignore`. The 18 nested probes never started.

## Corrective contract

- Add empty `artifacts/.gdignore` (exact size 0, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
- This excludes the entire `artifacts` subtree from Godot import/filesystem resource scanning. It does not delete or move any file.
- The bound Challenge consumer opens envelope and sidecar via `FileAccess.file_exists()` and `FileAccess.open()` using absolute OS paths. These files remain directly readable by `FileAccess`; they are not loaded with `ResourceLoader`, `load()` or `preload()`.
- The helper scans active `.gd`, `.tscn`, `.tres`, `.godot`, `.gdshader` and `.cs` resource/source files (excluding the generated `artifacts`, `.godot`, `.git`, venv/cache trees) and rejects static `res://artifacts` references.
- Policy, execution manifest and new one-shot authorization all bind the exact `.gdignore` path, zero bytes, hash and mechanism. The approval gate and executor revalidate it before authorization and before consumption.

## Install

1. Extract the package to a new temporary folder outside the checkout.
2. Run `INSTALL.ps1` with `ProjectRoot`, `PackageRoot` and Python 3.13.14.
3. Require PS5.1 AST PASS, exact package manifest/sidecars, three exact source preimages, 27/27 preparation tests, 6/6 preserved argv-comparator tests, 10/10 new scan-exclusion tests, Python in-memory compile and protected baseline unchanged.
4. Require 3 `REPLACE_EXACT`, 14 `ADD_ONLY`, no Godot/audio/video/FFmpeg/FFprobe, no Git checks.
5. Preserve install receipt and hash.

## Prepare and approve

Run `RUN_C11E_E6_CHALLENGE_DRILL_NEXT_GATE_PREPARE_V1.ps1` once after installation. The output must include `ARTIFACT_SCAN_EXCLUSION=PASS/EMPTY_GDIGNORE` and new run-specific policy/manifest SHA values. Review those exact documents. Never reuse the old hashes or `CHALAUTH_20261125T222002Z_067381FE` authorization.

Run the updated approval gate; it checks exact policy, manifest, C11-C, D4.8, source and runtime-support pins, `.gdignore`, and operator approvals. Create one new one-shot record.

## Execute once

Invoke the runtime wrapper using the new run's policy/manifest and new authorization record paths. Exact scope: one editor import plus 18 sequential Challenge probes (19 total), one concurrent Godot process, 300 seconds per process, stop on first failure. A consumed authorization is terminal; preserve logs and evidence; never retry.

## Out of scope

No Drill rerun, Loop regeneration, Challenge envelope changes, source Challenge canonical edits, media generation, renderer input, FFmpeg, FFprobe, audio, mux, dispatch, BatchId or Smoke18 acceptance. The `.gdignore` makes artifacts unavailable through Godot ResourceLoader/load/preload and hides them from FileSystem dock; do not place live game resources in `artifacts`.

Official Godot docs: <https://docs.godotengine.org/en/4.7/tutorials/best_practices/project_organization.html> and <https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/import_process.html>.
