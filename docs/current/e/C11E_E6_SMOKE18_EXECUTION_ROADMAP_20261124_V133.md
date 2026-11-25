# Smoke18 Execution Roadmap V133 — 2026-11-24

## Immediate gate: close the V6 package defect
1. Extract the V6 Package Closure V1 ZIP to a separate temporary folder.
2. Verify its SHA-256 sidecar and run its own PowerShell 5.1 ADD_ONLY installer.
3. Require: 10/10 predecessor pins; 16/16 manifest entries; six-frame read-only audit; 24/24 focused tests. The extra compositor entry must be `IDENTICAL` to the pre-pinned checkout file. No file is copied until every gate passes.
4. Only after the installer reports `PASS_ADD_ONLY`, run the installed V6 QImage-only runner with its exact approvals and fresh consent. It reuses the six existing V5 frames; Godot=0.
5. Review the six source and six composite images manually. L4 is not closed merely by an installer PASS or a QImage process PASS.

## Subsequent gates
- G0 Loop lineage reconciliation and source/receipt ordering.
- G1 D-owned Option C Loop consumer for the six Loop identities after L4 evidence/review.
- G2 Challenge runtime/editorial readback and A/B/C probes.
- G3 Drill row-level editorial readback and reuse qualification.
- Freeze the exact 18-row matrix only when row predicates pass.
- G4 Smoke18-only successor policy, exact manifest, process allowlist, independent hash approvals and operator authorization.
- G5 bounded visual then A/V qualification with row receipts and human visual/audio review.

No C11-C/D4.8 mutation, production renderer/dispatch, full-duration Smoke18, FFmpeg/FFprobe/audio/mux/BatchId or release. CH008/009 remain held due the 11s-versus-12s discrepancy. `E6_ACCEPTED=0`; `release_authority=NONE`.
