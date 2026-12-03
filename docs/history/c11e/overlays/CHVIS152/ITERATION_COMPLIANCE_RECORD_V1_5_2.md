# CHVIS152 — Iteration compliance record V1.5.2 — 2026-12-02

## Scope

Only the lineage cardinality/counting defect after the V1.5.1 visual-consumer `PREPARE_ONLY` run is corrected. No C11-C, D4.8, V2 binding, G2, LSEQ, Drill, Matrix, source envelope or media source is changed.

## Changes

- New D-owned helper `c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1_0_2.py`.
- New versioned output root `...visual_consumer_contract_prepare_only_v1_0_2/`.
- New helper tests: four regression cases added; 23 total.
- Lineage content and sidecar checks have distinct counters and exact one-to-one SHA linkage checks.
- All 14 current/history documentation payloads are refreshed for V1.5.2 and this correction.

## Verified in package build

- Python compile PASS.
- 23/23 focused tests PASS.
- Synthetic lineage accounting: 36 source files + 36 matching sidecars = 72 verification records, with exactly 36 unique content identities.
- Duplicate source paths fail closed.
- Sidecar-to-content SHA mismatch fails closed.
- Optional absent sidecars remain explicit and are never synthesized.
- 24 protected-source pin constants unchanged.
- Package member hashes/sizes and ZIP CRC validated.

## Not claimed

No target Windows PowerShell AST, external Verify, live Apply, live helper run, Godot, QImage, pixel hash, human visual acceptance, A/V sync, media generation or E6 acceptance is claimed by this package build.

## No-repeat instruction

V1.5.0 and V1.5.1 failed helper versions are closed; do not rerun them. V2 binding, G2, LSEQ and Drill gates remain closed and are not repeated. The next helper invocation occurs only after direct ADD_ONLY installation and receipt-linked postimage/pin audit.
