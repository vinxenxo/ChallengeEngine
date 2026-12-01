# C11-E Continuation Master Handover V19 — Active-install contract separation

Continue ChallengeEngine C11-D/C11-E toward CLI-first Smoke18. Exactly 18 top-level rows remain: 6 Challenge + 6 Loop + 6 Drill. Preserve accepted evidence and do not restart old D/E baselines.

## Current authority and baseline

- Active implementation checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` (sole implementation authority).
- Latest available context snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, 70,743,161 bytes, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`; read-only. Verified CRC and 29,455 members. Never extract over active checkout.
- Current docs carried by this overlay: authority V245, roadmap V163, phase ledger V54, Drill editorial contract V4, active install authority contract V1.
- No Git checks; commits operator-managed; protected source hashes enforced.

## Exact V1.0.1 result (closed only in its own scope)

Operator verified external rehearsal receipt `C59765F461E947ABA68D02CC8EBA742A`, SHA `6b10a7dc39d5a3dbad1a778e6d86653f9095477119cb16f7022d1fb51cd23932`, for archive SHA `172dd77c719af41bff23f693bf6d53c86e6d944dba63e751e117bd4991f80f85`. It records ZIP/member hashes, 9/9 pins, 17 destinations, PS 5.1 AST, staged first ADD_ONLY, second idempotent zero-add, negative collision, rollback, injected-failure rollback and cleanup PASS. Live checkout unchanged; runtime/media 0. This is **not** active install permission and does not authorize V1.0.1 Apply. Do not reuse its receipt for V1.1.0.

## Installer history and current direct-checkout procedure

V1.1.0–V1.1.2 are historical and superseded. V1.1.1 failed the staged rollback confirmation check. V1.1.2 incorrectly attempted a recursive full-checkout copy with `robocopy /E` and failed with `ROBOCOPY_EXIT_9`, violating the operator's explicit no-copy requirement. Never run V1.1.0, V1.1.1, V1.1.2, or any of their staged/external helpers again. Do not inspect or recreate their temporary staging trees.

Current installer: `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` inside `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip`. It opens the ZIP directly and operates only against the single primary checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. There is no checkout copy, clone, mirror, staging checkout, robocopy, package extraction, or `PackageRoot`.

- `Verify`: direct, read-only inspection of the primary checkout; writes only its preflight receipt and sidecar to a pre-existing directory outside the checkout.
- `Apply`: streams only the 21 manifest-declared ADD_ONLY payloads directly from the ZIP into the primary checkout. It requires exact archive identity, revalidation of protected pins and destination preimages, the Verify receipt SHA/sidecar, and a separate approval token bound to archive SHA + primary root + receipt SHA.
- `Rollback`: separately requires an approval bound to the exact install receipt SHA and primary root; it removes only receipt-owned unchanged postimages and empty directories created by that transaction.

First run only native Windows PowerShell 5.1 `-Mode Verify` with the exact V1.1.3 ZIP, adjacent sidecar, and uniquely named installer file. Do not extract the ZIP. Verify the reported 9/9 pins, 21 destination checks, no collisions, `FULL_CHECKOUT_COPY=NOT_PERFORMED`, and `STAGED_CHECKOUT=NOT_CREATED`. Review the receipt. Apply is a separate direct write to the primary checkout and must only be invoked with the exact printed authorization token. The build process has not run Apply.

Current baseline: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, SHA-256 `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8` (70,743,161 bytes). No live Windows PowerShell 5.1 execution has been performed by the build host; installer self-parses with the native PowerShell AST before any mode action.

## Adapter and runtime boundary

The D-owned adapter remains `tools/c11d/d9/c11e_e6_smoke18_drill_editorial_consumer_v1.py`, CLI `--mode plan-only`. It uses receipt-backed existing-media historical plan construction and `validate_plan`; it does not invoke E4C full execution, `compose_frame()`, MP4 decode, subprocess, renderer, Godot, FFmpeg, FFprobe, audio generation, mux, dispatch or media. `visual_fixture_consumption=NOT_PROVEN_NO_FRAMES_COMPOSED` remains.

After any future separately authorized active installation, perform only the six-row target PLAN_ONLY readback under Python 3.13.14/PySide6 6.11.2; do not claim visual fixture consumption from plans. No runtime/media until the governance chain independently authorizes it.

## Protected pins and invariants

- C11-C manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- AGENTS: `3aec34fc0c19f985fff059900811e273d0bcd83563ec6ca71c07cf30f35970b5`.
- CONTINUE: `09d2433f64079f0db5f2d23d2f87377bd27384d4abbee7bb0d4f29ec2b911728`.
- E4C visual consumer/execution/requalifier, family fixture, Matrix V4 remain immutable source anchors. No C11-C generator/core audio/timeline/RNG canonical change.

## Family disposition and preserved gates

Challenge: five `FRESH_REQUIRED`; CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY`, audio listening and fixture consumption pending. Loop: six `BLOCKED`; colorimetry/resampler and final E6 source branch unresolved. Drill: six `REUSE_NATIVE_COMPONENTS_ONLY`; six receipts + six native gameplay MP4 + eighteen WAV are source components only; old E4C final MP4 not final E6 copy.

Preserve accepted G0 A.3, G1 LSEQ, G2 Challenge, E4C Drill and G3 CLI receipts; do not rerun without a specific regression. D9/C6 stay auxiliary and outside the critical path. Do not integrate D9→C6.

## State

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `LIVE_CHECKOUT_INSTALL=NOT_EXECUTED`; `ACTIVE_INSTALL=NOT_AUTHORIZED`; renderer/media/dispatch OFF; `release_authority=NONE`.


## Historical installer failures — do not rerun

V1.1.1 addressed a 220-character temporary-path overrun, but its external rehearsal later blocked at staged rollback. V1.1.2 attempted a full checkout copy using `robocopy /E` and failed with `ROBOCOPY_EXIT_9`; that design is explicitly prohibited. The old staged paths and helpers are not current procedures.


## 2026-12-01 continuation update — V1.1.3 direct-to-primary-checkout installer (supersedes V1.1.2)

V1.1.2 is BLOCKED and superseded: its helper recursively copied the complete checkout with `robocopy /E`, failed with `ROBOCOPY_EXIT_9`, and violated the operator's no-copy requirement. Never run V1.1.2 or its helper again. The V1.1.3 installer is `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`; it reads the ZIP directly and has no PackageRoot, extraction, robocopy, clone, mirror, staging checkout or rehearsal profile. `Verify` checks the exact active checkout read-only and writes only a receipt/sidecar outside the project. `Apply` requires the receipt SHA plus a separate approval bound to archive SHA + active root + receipt SHA, then streams only the 21 ADD_ONLY payloads directly into `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. `Rollback` is separately bound to the install receipt SHA and exact root.

Current baseline remains the operator snapshot `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`. First run only native Windows PowerShell 5.1 `-Mode Verify` with the exact V1.1.3 ZIP/sidecar. Confirm 9/9 pins, 21 destination checks, no collisions, read-only receipt and explicit `FULL_CHECKOUT_COPY=NOT_PERFORMED` / `STAGED_CHECKOUT=NOT_CREATED`. Review its receipt. Active Apply must be a deliberate separate operator action using the exact printed token form in the V1.1.3 README. Do not run any legacy staged helper. No active Apply was performed by the build process.

No change to family gates: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; adapter remains PLAN_ONLY; media/Godot/audio/mux/dispatch OFF; `release_authority=NONE`.
