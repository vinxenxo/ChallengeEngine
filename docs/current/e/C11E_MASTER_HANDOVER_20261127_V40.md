# C11-E Master Handover V40 — 2026-11-27

## Authority / operating method

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; active checkout alone is implementation authority. Never extract ZIP evidence over it. PowerShell 5.1 AST mandatory; Python 3.13.14; Godot 4.7.1 Mono. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. C11-C SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable. Do not modify AGENTS.md, CONTINUE.md or `.continue/`.

## Accepted evidence — do not repeat

E4A/B/C accepted (E4C 20/20), E5 `PASS_CLOSED_TEST_ONLY`; G1 LSEQ 6/6 + operator review 6/6; G2 Challenge E6 no-media nested readback 18/18 with one-shot authorization consumed; six E4C Drill media closeouts/operator reviews are reuse candidates. No recapture, E4C re-execution, Challenge replay or media rehash.

## G0 is closed

Active checkout G0 A.3 receipt `G0A3_20261127T164951Z_CE264929`, status `PASS_CURRENT_ACTIVE_LINEAGE_REHASHED`, 94/94, 14/14, 25/25; SHA `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4`. Preserve. Do not rerun G0 absent concrete regression.

## Current blocker and immediate next action

G3: six Drill E4C receipt-to-row links (already statically reconciled with 91 source pins/1,680 historic checks) plus one current no-media CLI plan/readback per family through the existing D9 CLI and E1 shared service. Run only `INSTALL_G3_CLI_PLAN_READBACK_V1.ps1` via the one-shot package launcher, then the one G3 runner invocation. Verify output receipt and logs. If any failure or drift occurs, preserve all outputs; no retry until exact failure adjudicated.

G3's three requests: Challenge `key/CHALLENGE_001`, seeds 193847/840001; Loop `c11c_fractal_bloom_v1/radial_bloom`, seeds 100006/500006; Drill `tracking/tier-2`, seeds 12345/840001. The G3 script verifies 11 source pins, all historic gate receipts and Drill links before running six sequential CLI children. No execute/renderer switch, media rehash, Godot, FFmpeg, FFprobe, audio, mux, render, dispatch or GUI.

## Roadmap after G3

G3 PASS → independently review/freeze exact Smoke18 matrix 6/6/6 (CH004 conditional, CH003 excluded for seed collision with CH004, CH008/009 held 11s/12s) → G4 separate Smoke18 authority and fresh one-shot approval → G5 CLI Smoke18 visual then family-native A/V and QA/review → E7 Matrix101 → E8 C→E regression/independent acceptance/freeze/separate D+E cutover. New GUI is deferred until the CLI branch is closed through E6/E7/E8.

## Locks

E1 PREPARE_ONLY, D9.10 PREPARE_ONLY; D4.8 BLOCKED; renderer OFF; dispatch OFF; media OFF; `E6_ACCEPTED=0/18`; matrix not frozen; `release_authority=NONE`. No second Producer, new CLI, binder, adapter or bypass.


## G3 delivery correction — 2026-11-27 V1.2

The first G3 V1 delivery is retired. Its installer had a malformed D4.8 V2 SHA-256 literal (65 hex characters); the actual protected policy remains at the immutable 64-character SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. A forensic check established the typo in the package literal, not drift in the active policy. The V1 launch stopped at installer hard-pin validation before the ADD_ONLY transaction, before installation writes and before the G3 runner; no G3 one-shot runner lock was consumed. Preserve TEMP root `G3LAUNCH_20261127_204519_582FDCF4` and its logs.

The V1.1 correction build is also retired before installation: its outer launcher retained a stale `Ran 25 tests` receipt predicate after the package suite had been raised to 26. That defect would have caused a launch failure after the one-shot G3 runner had already completed, so V1.1 must not be run. V1.2 (`C11E_E6_G3_CLI_PLAN_READBACK_V1_2_20261127`) now takes the required test count from `PACKAGE_MANIFEST.json` in both installer and launcher, and includes regression coverage for the manifest count, the exact D9/E1 plan-only argv contract and package-root log immutability; the external PowerShell harness separately tests the installer rehearsal boundary. Its isolated rehearsal mode is restricted to a dedicated `%LOCALAPPDATA%\Temp\G3_INSTALL_REHEARSAL_*` tree, copies only the two protected pin files, exercises the exact 22-file ADD_ONLY transaction twice, and deliberately skips the active-checkout preflight and G3 runner. The suite contains 34 tests, including mode/request-binding, strict boolean-false side-effect flags and batch-ID non-consumption regressions. The external distribution preflight separately validates installer manifest-row SHA/size constraints, the exact 22-destination allowlist, launcher self-path identity and authority checks, and active-preflight-before-write ordering; the external native rehearsal harness validates collision rejection, exact isolated file-set cardinality, first-install postimages, second-pass idempotency and receipt/sidecar readback and an exact 24-file temporary checkout set (two copied immutable pins plus the 22 add-only outputs). The native rehearsal receipt also embeds all 22 postimage paths and SHA-256 values and the exact 24-file path set; the outer launcher compares both sets with the final ZIP manifest and binds the rehearsed installer SHA to its manifest row. Installer test/preflight logs are kept outside the immutable package root so both installation passes retain the exact 25-file inventory. The external rehearsal harness adds an independent negative-control checkout: a deliberate conflicting preimage must be rejected before other destinations are written, with the conflicting bytes preserved. It then verifies first-pass creation, second-pass idempotency, all 22 postimages and cleanup. Python/archive validation is build-side only; native Windows PowerShell 5.1 AST and execution of that harness remain outstanding. Do not install V1.2 into the active checkout until those native checks and both rehearsal passes succeed. G3 remains NOT RUN; G3b/G4/G5 remain held; `E6_ACCEPTED=0/18`, `release_authority=NONE`, renderer/dispatch/media OFF.
