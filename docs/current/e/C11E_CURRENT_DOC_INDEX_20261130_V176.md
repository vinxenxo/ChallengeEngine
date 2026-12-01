# C11-E Current Document Index V176 — updated 2026-12-01

## Current direct-checkout installer candidate — V1.1.3
- Archive: `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip` with adjacent `.sha256` sidecar and build receipt.
- Installer: `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`; unique filename, exact archive-member identity check.
- Execution: opens ZIP directly. No full-checkout copy, clone, mirror, staging checkout, `robocopy`, `PackageRoot`, or archive extraction.
- `Verify`: read-only against sole primary checkout and writes only an external receipt/sidecar.
- `Apply`: writes 21 ADD_ONLY payloads directly into the primary checkout and requires separate authorization bound to archive SHA, exact root and preflight receipt SHA.
- `Rollback`: separate authorization bound to install receipt SHA and exact root.
- Native Windows PowerShell 5.1 AST and live direct Verify remain pending operator execution. No Apply has been performed.

## Superseded installers
- V1.1.1 staged rollback preflight blocked.
- V1.1.2 attempted a recursive full-checkout copy with `robocopy /E` and failed `ROBOCOPY_EXIT_9`. It violated the explicit no-copy rule. Do not run V1.1.2 or any earlier helper again.

## Current baseline and governance
- Latest operator snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`, SHA-256 `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`, 70,743,161 bytes, read-only.
- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
- Drill adapter remains PLAN_ONLY. Visual fixture consumption not proven; no frames composed.
- Media, Godot, renderer, FFmpeg, FFprobe, audio, mux and dispatch remain off.

## Continuity prompts
- `C11E_CONTINUATION_MASTER_PROMPT_20261130_V19.md`
- `C11E_FIRST_PROMPT_20261130_V19.md`
- `C11E_NEXT_WINDOW_START_PROMPT_20261130_V251.md`
