# C11-E Smoke18 Drill E6 Adapter Overlay V1.1.3 — Direct active-checkout installer

**Date:** 2026-12-01  
**Archive:** `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip`  
**Installer:** `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`  
**Install target:** the single active checkout only  
**Operation:** ADD_ONLY  
**Adapter mode:** `plan-only`

## This version corrects the staging design

V1.1.2 is superseded. Its external helper attempted a recursive copy of the entire checkout (`robocopy /E`), which was explicitly prohibited and failed with `ROBOCOPY_EXIT_9`. Do not run V1.1.2 or any V1.1.2 helper again.

V1.1.3 has **no checkout-copy, clone, mirror, staging-checkout, robocopy, or staged-rehearsal code path**. The installer opens the ZIP directly, validates the archive manifest/member hashes, checks all nine protected pins and destination preimages in the active checkout, and streams only the 21 declared ADD_ONLY payloads directly into that same checkout when `Mode=Apply` is explicitly invoked. It does not extract the ZIP to a second project tree or require a `PackageRoot`.

The only external files are the ZIP, its SHA sidecar, this uniquely named installer script, and receipts in the separately selected receipt directory. The preflight receipt is written outside the checkout; `Verify` does not create or modify a project file or directory.

## Exact paths

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`
- Archive: `C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip`
- Installer: `C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1`
- Receipt directory: create outside the checkout, for example `C:\Users\vinxe\Projects\CE1_EXTERNAL_PREFLIGHT\DRILL_E6_DIRECT_V1_1_3`

Keep the ZIP, sidecar and installer outside the active checkout. Do not extract the ZIP over the checkout. The installer reads the ZIP without extraction and verifies that the running uniquely named `.ps1` is byte-identical to the installer member inside that ZIP.

## Step 1 — read-only Verify (native Windows PowerShell 5.1)

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Archive = 'C:\Users\vinxe\Downloads\C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.zip'
$Installer = 'C:\Users\vinxe\Downloads\C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1'
$ReceiptDir = 'C:\Users\vinxe\Projects\CE1_EXTERNAL_PREFLIGHT\DRILL_E6_DIRECT_V1_1_3'
$ExpectedSha256 = '<PASTE_THE_ARCHIVE_SHA256_FROM_THE_DELIVERY_MESSAGE>'

$Sidecar = (Get-Content -LiteralPath ($Archive + '.sha256') -Raw).Trim()
$ExpectedSidecar = $ExpectedSha256 + '  ' + [IO.Path]::GetFileName($Archive)
if ($Sidecar -cne $ExpectedSidecar) { throw 'ARCHIVE_SIDECAR_IDENTITY_MISMATCH' }
New-Item -ItemType Directory -Path $ReceiptDir -Force | Out-Null
Unblock-File -LiteralPath $Installer
& $Installer -Mode Verify -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir -ExpectedArchiveSha256 $ExpectedSha256
```

Expected output includes `INSTALLER_VERIFY=PASS_READ_ONLY`, `INSTALLER_SOURCE_PINS=9/9`, `INSTALLER_DESTINATIONS=21`, `INSTALLER_FULL_CHECKOUT_COPY=NOT_PERFORMED`, `INSTALLER_STAGED_CHECKOUT=NOT_CREATED`, and the path/SHA of a `DIRECT_ACTIVE_PREFLIGHT_*.json` receipt plus its sidecar. Verify must report no collisions and must not mutate the checkout.

## Step 2 — active Apply (direct to the primary checkout)

Review the Verify output and its receipt/sidecar first. The Apply command revalidates the ZIP, all member hashes, nine source pins, and all 21 destination preimages immediately before the first write. It requires an exact, separately entered authorization token bound to archive SHA, active root and preflight receipt SHA:

`AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ADD_ONLY_V1|<archive_sha256>|<active_project_root>|<preflight_receipt_sha256>`

```powershell
$PreflightReceipt = 'C:\Users\vinxe\Projects\CE1_EXTERNAL_PREFLIGHT\DRILL_E6_DIRECT_V1_1_3\DIRECT_ACTIVE_PREFLIGHT_<GUID>.json'
$PreflightSha256 = '<SHA256_PRINTED_BY_VERIFY>'
$ApprovalText = 'AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ADD_ONLY_V1|' + $ExpectedSha256 + '|' + $ProjectRoot + '|' + $PreflightSha256
& $Installer -Mode Apply -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir `
  -ExpectedArchiveSha256 $ExpectedSha256 -ExpectedActiveRoot $ProjectRoot `
  -PreflightReceiptPath $PreflightReceipt -PreflightReceiptSha256 $PreflightSha256 `
  -ApprovalText $ApprovalText
```

This is the actual installation: files are written directly to `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. There is no second checkout and no rehearsal copy. Apply emits a transaction plan, a receipt and sidecars outside the checkout. It creates only missing destination directories, uses same-directory temporary files and atomic moves, rehashes each postimage, and on failure removes only exact transaction-owned postimages and empty transaction-owned directories.

## Rollback

Rollback is a separate operation and needs a token bound to the install receipt SHA and active root:

`AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ROLLBACK_V1|<install_receipt_sha256>|<active_project_root>`

```powershell
$InstallReceipt = 'C:\Users\vinxe\Projects\CE1_EXTERNAL_PREFLIGHT\DRILL_E6_DIRECT_V1_1_3\DIRECT_INSTALL_RECEIPT_<GUID>.json'
$InstallReceiptSha = '<SHA256_OF_INSTALL_RECEIPT>'
$RollbackApproval = 'AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ROLLBACK_V1|' + $InstallReceiptSha + '|' + $ProjectRoot
& $Installer -Mode Rollback -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir `
  -ExpectedArchiveSha256 $ExpectedSha256 -InstallReceiptPath $InstallReceipt -ApprovalText $RollbackApproval
```

Rollback removes only files listed as created by that exact receipt whose current SHA still equals the recorded package postimage; it removes only empty directories created by that transaction. Any divergent postimage blocks deletion.

## Hard boundaries

- No full-checkout copy; no `robocopy`; no checkout clone, mirror or temporary project tree.
- No extraction into the active checkout.
- No overwrite: a destination must be absent or already equal to the exact package postimage.
- C11-C/D4.8 and all nine protected source pins remain unchanged.
- This overlay installs only the `PLAN_ONLY` Drill adapter and evidence/docs. It does not execute the adapter, compose frames, decode MP4, invoke E4C full execution, Godot, FFmpeg/FFprobe, audio, mux, dispatch or media.
- `E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Build/validation status

The package was built from the operator's 01-Dec snapshot baseline `6803ce37fac589b5586dd41dfbd10ef9b7a1f2bdb043a72673afa7f1fcb1c6c8`. Archive ZIP/member/payload hashes, path safety and nine protected pins were validated against that baseline. This host does not provide native Windows PowerShell 5.1, so native AST execution and the direct read-only Verify on the live Windows checkout remain operator-side checks. No active Apply was run by the build process.
