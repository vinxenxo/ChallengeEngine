# Operator runbook — Smoke18 H2/H3/H4 V3.4

## Inputs

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- V3.3 extraction: `Downloads\SMOKE18_H2_H3_H4_CONTINUE_V3_3_EXTRACT_20261220` (must retain its run receipt, H3 ValidateOnly receipt and H4 inventory receipt).
- V3.4 ZIP and SHA sidecar, extracted into a fresh Downloads folder.

Do not re-run V3.3. Do not reinstall V3.2/V3.3 documentation. V3.4 is a focused continuation and verification runner.

## Run

```powershell
$ErrorActionPreference = 'Stop'
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$V33 = Join-Path $env:USERPROFILE 'Downloads\SMOKE18_H2_H3_H4_CONTINUE_V3_3_EXTRACT_20261220'
$Bundle = Join-Path $env:USERPROFILE 'Downloads\SMOKE18_H2_H3_H4_CONTINUE_V3_4_OPERATOR_BUNDLE_20261220.zip'
$Sidecar = $Bundle + '.sha256'
$Expected = ((Get-Content -LiteralPath $Sidecar -Raw).Trim() -split '\s+')[0].ToLowerInvariant()
$Actual = (Get-FileHash -LiteralPath $Bundle -Algorithm SHA256).Hash.ToLowerInvariant()
if ($Actual -ne $Expected) { throw 'SMOKE18_V3_4_BUNDLE_SHA256_MISMATCH' }
$Extract = Join-Path $env:USERPROFILE 'Downloads\SMOKE18_H2_H3_H4_CONTINUE_V3_4_EXTRACT_20261220'
if (Test-Path -LiteralPath $Extract) { throw 'SMOKE18_V3_4_EXTRACT_ALREADY_EXISTS' }
Expand-Archive -LiteralPath $Bundle -DestinationPath $Extract
$Runner = Join-Path $Extract 'RUN_SMOKE18_H2_H3_H4_CONTINUE_V3_4_20261220.ps1'
& $Runner -ProjectRoot $Project -V33Root $V33 -OutputRoot $Extract
```

## Expected behavior

- Before any ADD_ONLY write, all 15 immutable/accepted anchors inherited from V3.3 are rehashed and their path chains are checked for reparse points. The same 15 anchors are rehashed again after the documentation transaction. The exact H1 base SHA is identical in both the protected-pin and prepare-source lists.

- Self AST is checked with native Windows PowerShell 5.1.
- V3.3 active preflights are reconciled from saved receipts; their processes are not rerun.
- L4 V1.8 existing child runs are inspected individually. Valid existing runs are reused. An empty aggregate root allows one guarded new L4 `--prepare-only` run. Any incomplete child blocks without overwrite.
- H3 is checked independently. The five non-CH004 request outputs are validated or prepared once; the L4 parent-folder existence does not suppress H3.
- H3's five requests must each contain exactly 14 metadata files and a hash-valid `PREPARE_RECEIPT_V1.json`. CH004 is skipped and the R4.2 canary is not rehashed by the batch.
- Separate stdout/stderr logs and `V34_ACTIVE_PREPARE_RECONCILIATION_RECEIPT_V1.json` plus its adjacent `.sha256` sidecar remain in the V3.4 extraction folder. The receipt and sidecar are created write-once and rehashed before terminal status; either existing path blocks replay.

## Stop conditions

Do not rerun V3.4 if its one-shot guard or final receipt exists. Do not remove guards or output directories. If L4 child outputs are incomplete, or H3 has one to four pre-existing request folders, stop and preserve all files for exact reconciliation.

## Meaning of PASS

`PASS_H3_L4_PREPARE_ONLY_RECONCILED` means only that L4 six-selector source preparation and five Challenge metadata preparations are complete or reused. It does not authorize Godot capture/QImage composition and does not count as any of the 18 final silent Smoke18 videos. G4 and the 306 PNG review remain closed. G5 D3/audio/mux remains separately gated.
