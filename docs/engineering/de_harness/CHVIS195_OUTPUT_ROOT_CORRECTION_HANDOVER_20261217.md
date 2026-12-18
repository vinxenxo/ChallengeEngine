# CHVIS195 — Smoke18 G4 output-root correction successor

Date: 2026-12-17
Status: PREPARE-ONLY PACKAGE BUILT; active-checkout install and focused preflight pending; one-shot not consumed.

## Why CHVIS195 exists

CHVIS193 failed before Challenge 1 because P13 authorization token path separators differed from the controller's canonicalized project root. CHVIS194 corrected the token. CHVIS194 then exposed a runner manifest-pin selection defect, fixed in its V2 runner. After that preflight passed, CHVIS194 runtime failed before capture because the versioned CHVIS194 controller constant `RuntimeOutputRootRel` still pointed to `artifacts/tests/c11e/chvis193_runtime`, while all 18 P13 descriptors, candidates, output argv values and generated authorization requests used `artifacts/tests/c11e/chvis194_runtime`.

## CHVIS195 correction

- New controller: `tools/c11d/e6/C11EChallengeVisualPixelCaptureController_CHVIS195.gd`; `RuntimeOutputRootRel` is exactly `artifacts/tests/c11e/chvis195_runtime`.
- New scene: `tools/c11d/e6/C11EChallengeVisualPixelCaptureMain_CHVIS195.tscn`.
- New Challenge run ID: `CH195_7D40CFE8610D42B9AC1E3948A022E44B`.
- New P13 directory: `artifacts/tests/c11e/chvis195_p13/CH195_7D40CFE8610D42B9AC1E3948A022E44B`.
- New runtime output root: `artifacts/tests/c11e/chvis195_runtime`.
- New G4 output root: `artifacts/tests/c11e/e6_g4_smoke18_visual_v10`.
- New final manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v10_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`.
- New P14 one-shot ID: `P14-SMOKE18-G4-ONE-SHOT-20261217-CHVIS195`.
- The runner V1 includes an explicit pre-Godot guard which parses the controller constant and compares it to the final manifest, then checks all 18 descriptors, candidate output roots, exact output argv values and approval bindings. A mismatch stops during preflight, before a marker, Godot, QImage, FFmpeg or output creation.

## Immutable inputs

The 18 selectors/variants, challenge definitions, seeds (including C_CHANGED_MUSIC_SEED), source frames, sample assertions, configs, editorial envelopes, policy pins, Godot path/hash/version, six exact user argv values other than the versioned descriptor/auth/plan/output/scene paths, Loop LSEQ direct captures, QImage interpolation and Drill source inputs are carried forward unchanged. Loop/Drill payloads and manifests are copied unchanged. Scope remains 18 rows, 8,370 pixel compositions, 306 review PNGs, serial CHALLENGE → LOOP → DRILL, max concurrency 1, STOP_FIRST_FAILURE, 180-second Challenge process timeout, and no G5/audio/mux/encode/FFprobe/dispatch/release.

## Fast continuation rule

Do not repeat G0–G3, D-only V3, Loop, Drill or prior accepted audits. For a new runtime error, inspect only the exact first-failure evidence, identify the single owning contract, patch that contract, and add a focused regression gate at the earliest preflight boundary. Do not rebuild unrelated packages or repeat installation audits. CHVIS193 and CHVIS194 remain failed/consumed and must never be retried. CHVIS195 remains unconsumed until explicit preflight PASS and a separate execution decision.

## Current package evidence

- CHVIS194 runtime evidence SHA-256: `af75ae225e1faf51db66541438e9f6fe38e524caac3edbbed504f75050a5b2bb`.
- CHVIS194 first log marker: `CHVIS194_PRE_RUNTIME_BLOCK=OUTPUT_PATH_OUTSIDE_EXACT_CHVIS190_ALLOWLIST`.
- Root-cause source: controller constant line 12 still had CHVIS193 runtime; P13 had CHVIS194 runtime.
- CHVIS195 regression suite: three focused tests cover the aligned root, controller drift and a single candidate drift.
- No active checkout writes, Godot invocations, QImage, FFmpeg, audio, output creation or one-shot marker creation were performed while building this package.
