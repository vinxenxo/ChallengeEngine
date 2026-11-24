# Attempt 5 Build Validation — Consolidated V2 — 2026-11-23

## Original installer defect

The first Attempt 5 installer failed before the ADD_ONLY copy phase with `PREDECESSOR_SHA256_MISMATCH` on `artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_v1/E6L4EXECV1_20261123T212245Z_44A510BA/godot_capture.stdout.log`. The library evidence archive's copy has SHA-256 `9a7f34a8bd16608418dfc34a543afc6d706dc5ecc741cc7c1fa9d624e94dc414` / 3153 bytes, but the active checkout's local log did not match the literal hash at install time. This is a variable Godot process output, not an immutable source or stable receipt. A full-log raw SHA gate was the wrong integrity primitive.

## Consolidated correction

The superseded installer is not to be rerun. The consolidated installer now:

- Retains exact SHA-256 pins for 17 immutable sources, authorizations, preparation/evidence receipts, reports, closure manifests and the accepted L01 PNG.
- Validates eight Attempt 3/Attempt 4 runtime log and launch artifacts semantically: file presence, exact diagnostic markers, parsed windowed Windows DisplayServer + GL Compatibility + Dummy-audio launch mode, expected predecessor output namespace, and bounded frame-zero scope.
- Leaves the Attempt 5 namespace guard, Policy V4 SHA `1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535`, Manifest V4 SHA `9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e`, nine frozen C11-C dependencies, source closure and runner unchanged.
- Executes 33 focused tests. Installation remains ADD_ONLY, verifies every package payload hash before copying, stops on destination conflicts, and never deletes or overwrites.

## Evidence and governance

Original installer failure occurred during predecessor preflight, before payload copies. No Attempt 5 payload was installed and no Attempt 5 authorization was created. The corrected installer asks no questions and does not launch Godot. Runtime approvals and fresh consent remain separate and are required only when the Attempt 5 runner starts.

No Git checks. Frozen C11-C and D4.8 V2 remain unchanged. `E6_ACCEPTED=0`; `release_authority=NONE`; Smoke18 remains unauthorized.
