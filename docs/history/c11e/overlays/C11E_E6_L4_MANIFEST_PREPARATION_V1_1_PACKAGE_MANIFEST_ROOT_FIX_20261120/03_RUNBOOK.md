# Runbook — C11-E E6 L4 Manifest Preparation V1.1

## 1. Download and verify

Download the ZIP and its `.sha256` sidecar to `Downloads`. Extract only into a new short `%TEMP%` folder. Never extract over the active checkout.

## 2. Install in Windows PowerShell 5.1

Run `INSTALL_C11E_E6_L4_MANIFEST_PREPARATION_V1_1.ps1` with `-ProjectRoot`, `-PackageRoot`, `-PackageZip` and `-ExpectedPackageZipSha256`. Require self-AST PASS, ZIP/sidecar/manifest/installer identity PASS, exact package payload pins, all predecessor/source pins, `REPLACEMENTS=1/1 VERIFIED`, `ADDITIONS=4/4 VERIFIED`, and `INSTALL_STATUS=PASS_GUARDED_REPLACEMENT_PLUS_ADD_ONLY`. Preserve the backup and receipt.

## 3. Run exactly 43 tests against the ACTIVE CHECKOUT

Keep `$Installer` pointing to the V1.1 installer inside the extracted package directory. Do not point it to the installed checkout.

```powershell
$PythonExe = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$TestDir = Join-Path $ProjectRoot 'tests\c11e\e6_l4_manifest_preparation_v1'
$env:C11E_L4_MANIFEST_PREPARATION_INSTALLER_SOURCE = $Installer
try {
    & $PythonExe -B -m unittest discover -s $TestDir -p 'test_*.py' -v
    $TestExit = $LASTEXITCODE
    if ($TestExit -ne 0) { throw "L4_MANIFEST_PREPARATION_V1_1_TESTS_BLOCKED:$TestExit" }
} finally {
    Remove-Item Env:\C11E_L4_MANIFEST_PREPARATION_INSTALLER_SOURCE -ErrorAction SilentlyContinue
}
```

The test source resolves the checkout via its own path, but reads `PACKAGE_MANIFEST_V1.json` from `$Installer`'s parent directory. Keep the extracted package intact until tests complete. Expected: `Ran 43 tests` / `OK`.

## 4. Run read-only auditor once

Only after the 43 tests pass, run the existing `tools\c11d\d9\RUN_C11E_E6_L4_MANIFEST_PREPARATION_V1.ps1` with the pinned Python 3.13.14. Preserve the report, receipt and sidecar. This runner is read-only and remains separate from the installer.

## 5. Scope remains blocked for execution

This corrective overlay does not launch Godot or QImage. `L4_EXECUTION_MANIFEST=DRAFT_UNARMED`; successor policy remains unapproved; `E6_ACCEPTED=0`; `RELEASE_AUTHORITY=NONE`. Do not arm or execute the six-selector manifest from this package.
