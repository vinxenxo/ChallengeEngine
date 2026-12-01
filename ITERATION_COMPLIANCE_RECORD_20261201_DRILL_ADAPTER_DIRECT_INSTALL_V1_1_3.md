# Iteration Compliance Record — Drill Adapter Direct Installer V1.1.3

**Date:** 2026-12-01  
**Package:** `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip`  
**Installer:** `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`

## Purpose

Replace the failed V1.1.2 full-checkout-clone rehearsal design with a direct-to-primary-checkout installer. The installer operates only on `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. It reads the ZIP as a stream; it does not unpack or copy a checkout.

## Failure superseded

The operator's V1.1.2 helper attempted `robocopy.exe $projectFull $checkoutRoot /E ...` and stopped with `ISOLATED_CHECKOUT_COPY_FAILED: ROBOCOPY_EXIT_9`. That recursive copy was contrary to the operator's repeated instruction and is prohibited in V1.1.3. V1.1.2 and its helper are superseded and must not be rerun.

## V1.1.3 design

- One unique entrypoint: `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`.
- `Verify`: reads the ZIP directly, validates adjacent sidecar and archive SHA, manifest/member sizes and SHA-256, nine protected source pins, all 21 ADD_ONLY destination preimages, reparse-point/path safety and 220-character destination/temp-path budget. It writes only an external preflight receipt/sidecar; it does not write under the checkout.
- `Apply`: requires an exact root confirmation, a V1 direct-read-only preflight receipt/sidecar and separate approval bound to archive SHA + root + preflight receipt SHA. It streams each payload from the ZIP directly into the corresponding path in the primary checkout; no `PackageRoot`, extraction, clone, mirror, staging checkout or `robocopy` exists.
- `Rollback`: requires a separate token bound to the install receipt SHA + exact active root; deletes only exact postimages created by that receipt and only empty transaction-owned directories.
- First-party installer code contains no full checkout copy, staged checkout, clone or rehearsal mode.

## Baseline and immutable controls

Latest operator snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261201_110132_595_da4a44a3.zip`; SHA-256 `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`; 70,743,161 bytes. C11-C manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 policy SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. The direct installer checks nine exact source pins before Verify and before/after Apply.

## Validation performed in build host

- Original V1.1.2 package: member hashes/CRC already validated; its installer/helper are not reused.
- New source payload hashes and sizes: build receipt will record exact counts.
- Installer static contract: no `robocopy`, `Copy-Item`, staged path, checkout clone, mirror or `PackageRoot`; single hard-coded active root; three explicit modes; receipt-bound Apply and Rollback approvals; ZIP streaming; 220-char temp-path check.
- Adapter-focused Python tests: rerun against the exact extracted package contents.
- Python syntax and ZIP CRC/member/payload identity: rerun for this package.
- Native Windows PowerShell 5.1 AST: NOT EXECUTED in build host.
- Live Windows Verify: NOT EXECUTED in build host; operator must run `Mode Verify`.
- Active Apply/Rollback: NOT EXECUTED and not authorized by build receipt.

## State and scope

Adapter remains PLAN_ONLY. No target Python execution, visual fixture consumption, frame composition, MP4 decode, Godot, renderer, FFmpeg, FFprobe, audio, mux, dispatch or media was invoked. `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
