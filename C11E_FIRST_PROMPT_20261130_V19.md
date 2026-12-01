# C11-E First Prompt V19 — V1.1.0 Active Install Contract

Continue ChallengeEngine from the active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` and latest available snapshot `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip` (SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`, read-only). Read current authority V245, roadmap V163, phase ledger V54, Drill contract V4, standalone active-install contract V1 and Master Handover V19.

V1.0.1 external rehearsal is PASS only for its own staged clone and receipt SHA `6b10a7dc39d5a3dbad1a778e6d86653f9095477119cb16f7022d1fb51cd23932`; it did not install to the active checkout. Do not reuse it.

Current next action: use `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1` with the exact V1.1.3 ZIP and sidecar. Run only `-Mode Verify` first in native Windows PowerShell 5.1. It reads the primary checkout directly and is read-only; no ZIP extraction or checkout copy. Review its receipt before a separately authorized direct Apply.

Never run active Apply or Rollback without distinct exact approval. Never mutate the checkout in this task. Adapter remains `--mode plan-only`; no Godot, frame decode/composition, FFmpeg, FFprobe, audio, mux, dispatch or media. Preserve C11-C/D4.8/AGENTS/CONTINUE/E4C anchors, accepted gates and `E6_ACCEPTED=0/18`; `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`.


## Historical installer failures — do not rerun

V1.1.1 staged rollback was blocked. V1.1.2 used `robocopy /E` to copy the checkout, failed with `ROBOCOPY_EXIT_9`, and violated the operator's explicit no-copy requirement. Do not run either package or any earlier helper.


## 2026-12-01 continuation update — V1.1.3 direct-to-primary-checkout installer (supersedes V1.1.2)

V1.1.2 is BLOCKED and superseded: its helper recursively copied the complete checkout with `robocopy /E`, failed with `ROBOCOPY_EXIT_9`, and violated the operator's no-copy requirement. Never run V1.1.2 or its helper again. The V1.1.3 installer is `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`; it reads the ZIP directly and has no PackageRoot, extraction, robocopy, clone, mirror, staging checkout or rehearsal profile. `Verify` checks the exact active checkout read-only and writes only a receipt/sidecar outside the project. `Apply` requires the receipt SHA plus a separate approval bound to archive SHA + active root + receipt SHA, then streams only the 21 ADD_ONLY payloads directly into `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. `Rollback` is separately bound to the install receipt SHA and exact root.

Current baseline remains the operator snapshot `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, SHA `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`. First run only native Windows PowerShell 5.1 `-Mode Verify` with the exact V1.1.3 ZIP/sidecar. Confirm 9/9 pins, 21 destination checks, no collisions, read-only receipt and explicit `FULL_CHECKOUT_COPY=NOT_PERFORMED` / `STAGED_CHECKOUT=NOT_CREATED`. Review its receipt. Active Apply must be a deliberate separate operator action using the exact printed token form in the V1.1.3 README. Do not run any legacy staged helper. No active Apply was performed by the build process.

No change to family gates: `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; adapter remains PLAN_ONLY; media/Godot/audio/mux/dispatch OFF; `release_authority=NONE`.
