# C11-E Next Window Start Prompt V251 — 2026-12-01

Current candidate: V1.1.3 direct-primary-checkout installer `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` in `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip`. This supersedes all V1.1.0–V1.1.2 installers and helpers. Read current authority V245, roadmap V163, phase ledger V54, Drill Editorial Consumer Contract V4, standalone Active-Install Authorization Contract V1 and Master Handover V19.

## Current state

- Sole active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Never create a second checkout, clone, mirror, staging tree, or recursive copy.
- Latest read-only baseline snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, 70,743,161 bytes, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`.
- V1.1.2 failed with `ROBOCOPY_EXIT_9` because it attempted a full checkout copy. It and its helper are permanently superseded; do not rerun.
- V1.1.3 reads the ZIP directly. `Verify` is read-only against the primary checkout. `Apply` writes only the 21 ADD_ONLY payloads directly to that checkout after separate receipt-bound authorization.
- Adapter remains PLAN_ONLY and fixture visual consumption remains unproven.

## First operation

Run `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` with exact V1.1.3 ZIP and sidecar in native Windows PowerShell 5.1, `-Mode Verify` only. Do not extract the archive. Place receipts outside the project root. Require 9/9 protected pins, 21 destination checks, zero collisions, and explicit `FULL_CHECKOUT_COPY=NOT_PERFORMED` / `STAGED_CHECKOUT=NOT_CREATED`. Review the direct preflight receipt. Only a separate explicit operator approval may invoke `-Mode Apply` directly against the primary checkout.

## Active authorization

Active Apply token is bound to archive SHA + exact primary root + direct preflight receipt SHA. Active Rollback has a different token bound to install receipt SHA + exact primary root. No active approval is issued by the build.

## No-repeat / no-media boundaries

Preserve G0/G1/G2/E4C/G3 and closed tests. Challenge 5 fresh + CH004 conditional anchor; Loop 6 blocked; Drill 6 native-component reuse only. No Git, no C11-C/D4.8/AGENTS/CONTINUE/E4C source change; no Godot/renderer/FFmpeg/FFprobe/audio/mux/dispatch/BatchId/media. `E6_ACCEPTED=0/18`, Matrix candidate, G4 blocked, G5 not authorized, release authority NONE.


## 2026-12-01 continuation update — V1.1.3 direct-to-primary-checkout installer (supersedes V1.1.2)

V1.1.2 is BLOCKED and superseded: its helper recursively copied the complete checkout with `robocopy /E`, failed with `ROBOCOPY_EXIT_9`, and violated the operator's no-copy requirement. Never run V1.1.2 or its helper again. The V1.1.3 installer is `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`; it reads the ZIP directly and has no PackageRoot, extraction, robocopy, clone, mirror, staging checkout or rehearsal profile. `Verify` checks the exact active checkout read-only and writes only a receipt/sidecar outside the project. `Apply` requires the receipt SHA plus a separate approval bound to archive SHA + active root + receipt SHA, then streams only the 21 ADD_ONLY payloads directly into `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. `Rollback` is separately bound to the install receipt SHA and exact root.

Current baseline remains the operator snapshot `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`. First run only native Windows PowerShell 5.1 `-Mode Verify` with the exact V1.1.3 ZIP/sidecar. Confirm 9/9 pins, 21 destination checks, no collisions, read-only receipt and explicit `FULL_CHECKOUT_COPY=NOT_PERFORMED` / `STAGED_CHECKOUT=NOT_CREATED`. Review its receipt. Active Apply must be a deliberate separate operator action using the exact printed token form in the V1.1.3 README. Do not run any legacy staged helper. No active Apply was performed by the build process.

No change to family gates: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; adapter remains PLAN_ONLY; media/Godot/audio/mux/dispatch OFF; `release_authority=NONE`.
