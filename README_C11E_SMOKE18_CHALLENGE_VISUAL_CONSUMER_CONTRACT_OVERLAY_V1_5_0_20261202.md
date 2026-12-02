# C11-E Smoke18 Challenge visual-consumer contract overlay V1.5.0 — 2026-12-02

## Purpose

This add-only overlay packages the next D-owned Challenge PREPARE_ONLY unit after the operator's V1.4.2 current-binding reconciler PASS. It creates a deterministic six-row / eighteen-probe visual-consumer contract and sample-frame plan. It does not invoke Godot or render pixels.

## First action: read-only Verify only

Copy the ZIP, adjacent `.sha256` and standalone installer into Downloads. Do not extract the ZIP. Create/confirm the external receipt folder:

`%USERPROFILE%\Downloads\CE1_DIRECT_INSTALL_RECEIPTS`

Run the installer using native Windows PowerShell 5.1 with `-Mode Verify`, exact active root and ZIP SHA. Verify performs the installer self AST parse, exact archive/sidecar/member and manifest validation, 24 source-pin rehashes, and 16 destination/path/collision checks. It writes one external preflight receipt and sidecar; it must not write the project checkout.

Expected terminal controls:

- `INSTALLER_SOURCE_PINS=24/24`
- `INSTALLER_DESTINATIONS=16`
- `INSTALLER_DESTINATION_ABSENT=16` (or an exact postimage only if a byte-identical installation already exists)
- `INSTALLER_DESTINATION_EXACT_POSTIMAGE=0` for a fresh target
- `INSTALLER_TARGET_PROFILE=ACTIVE_CHECKOUT_DIRECT`
- `INSTALLER_FULL_CHECKOUT_COPY=NOT_PERFORMED`
- `INSTALLER_STAGED_CHECKOUT=NOT_CREATED`
- `INSTALLER_PROJECT_MUTATION=NONE`
- `INSTALLER_VERIFY=PASS_READ_ONLY`

A pin mismatch, destination collision, parent/path/reparse problem, sidecar mismatch or missing receipt is STOP. Do not change expected pins or use another checkout.

## Apply is not included in this instruction

The V1.5.0 Apply is a separate operator approval after successful Verify and external receipt review. Do not run Apply yet and do not extract files manually. The exact approval token is generated only for a separately approved operation and binds archive SHA, exact active root and preflight receipt SHA.

## After a future approved Apply

Independently verify all 16 postimages and 24 pins against the installation receipt. Then invoke exactly once under target Python 3.13.14:

```powershell
$ErrorActionPreference = 'Stop'
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Python = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Helper = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_challenge_six_selector_visual_consumer_contract_prepare_only_v1.py'
if (-not (Test-Path -LiteralPath $Helper -PathType Leaf)) { throw "HELPER_NOT_FOUND: $Helper" }
& $Python $Helper --project-root $ProjectRoot
if ($LASTEXITCODE -ne 0) { throw "CHALLENGE_VISUAL_CONSUMER_PREPARE_ONLY_FAILED: exit=$LASTEXITCODE" }
```

This helper consumes only the V2 run `CHALLE6ROWBIND_20261201T230115Z_BAE38A63`. It emits JSON contract/report/receipt and SHA-256 sidecars only. It does not run Godot, renderer, QImage, FFmpeg/FFprobe, audio, mux, encode, media, BatchId or dispatch. A future pixel readback requires a new and separate one-shot authorization.
