# CHVIS172 output-path recovery evidence — V1 — 2026-12-02

## Operator-recorded result

The native Windows PowerShell 5.1 recovery auditor returned `PASS_EXISTING_OUTPUTS_RECONCILED_NO_RERUN`.

- PowerShell 5.1 AST: PASS.
- Installed helper, tests and policy pins: 3/3 PASS.
- Helper declaration: `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v1`.
- Runner expected: `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`.
- V1.7.2 external one-shot guards: 2/2 present and hashed; rerun forbidden.
- Captured unit-test log: 33/33 PASS.
- Helper run id: `CHVISROUTEPREP2_20261202T222146Z_319A6F35`; process exit recorded 0.
- Plan/report/receipt: 3/3 hashes, sidecars and cross-links PASS.
- Source evidence: 16/16; future consumer instances: 18; sample descriptors: 117.
- Governance: `release_authority=NONE`, G4 BLOCKED, G5 NOT_AUTHORIZED.
- Execution: zero Godot, QImage, pixels, FFmpeg, FFprobe, audio, mux, encode, media or dispatch.

## External recovery receipt

Path on operator machine: `Downloads\CE1_DIRECT_INSTALL_RECEIPTS\CHVIS172_OUTPUT_PATH_RECOVERY_AUDIT_CHVISROUTEPREP2_20261202T222146Z_319A6F35.json`.

Receipt SHA-256: `7c9429c8e4b5085a832b0c891c4c5ed89eefc1055d1c6629f8f27430e86a0684`. Sidecar file SHA-256: `feacdacfa3127e2f4c533ef32e8e81b8377a1b9a714a6cfabad8082ccb011754`.

The recovery auditor was read-only with respect to the checkout. It did not rerun tests/helper, move files, rename files, modify sources or write into the active checkout. The V1.7.2 helper and test guards remain consumed.
