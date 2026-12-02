# C11-E Smoke18 Challenge six-row current-binding overlay — V1.4.2 — 2026-12-01

## V1.4.2 correction

V1.4.1 installed directly with 16/16 ADD_ONLY postimages and nine protected pins rehashed PASS. Its first helper invocation failed closed before writing outputs: `BINDING_SOURCE_COMPONENT_COUNTS_INVALID:files=108:optional_sidecars_absent=0`. All 54 mandatory content files and all 54 optional adjacent sidecars were present and valid. The prior helper erroneously counted both categories as mandatory source files. V1.4.2 adds a new V2 helper at a new destination and new regression tests, plus revised docs/prompts and its own versioned direct installer. It never overwrites or reruns the V1.4.1 helper. The V2 helper requires 54 mandatory contents plus 54 optional sidecar records; present sidecars must match, absent ones are recorded and never generated.

## Purpose

This ADD_ONLY overlay adds one D-owned, read-only PREPARE_ONLY reconciler for the six Smoke18 Challenge top-level rows. It binds the existing 19-Nov E6 editorial binding to the already-completed 26-Nov G2 runtime readback and Matrix V4 row identities. It does not create new E1 intents or D envelopes, repeat G2, or invoke Godot/MovieWriter/audio/media.

## Exact output

`PASS_SIX_CHALLENGE_ROWS_18_CURRENT_BINDINGS_RECONCILED_PREPARE_ONLY_TEST_ONLY`

Six top-level rows; three nested probes A/B_REPEAT/C_CHANGED_MUSIC_SEED per row; six logical visual-source slots; 18 current bound envelopes; 18 source E1 intents; 18 source D envelopes; 38 G2 stdout/stderr logs; 18 Matrix identities recomputed.

The reconciler preserves three distinct lineage layers. Matrix historical static E1/D hashes are not asserted equal to the current source E1/source D-envelope hashes. The current E6-bound envelope and embedded intent hash are compared to G2 runtime values. CH005 zero-width copy remains omitted and cannot fall back into GAME. CH004 remains `REUSE_CONDITIONAL_ANCHOR_ONLY` pending human audio listening and remaining E6 predicates.

## Important sidecar handling

All 54 source content files must be present and match exact SHA-256 values recorded in the binding/Matrix/runtime evidence. Adjacent sidecars for source intent, source D-envelope and E6-bound envelope are checked when present. A present mismatch blocks; an absent optional historical sidecar is recorded and never generated. Top-level binding manifest/receipt and G2 report/receipt sidecars remain required.

## Install: direct to the sole active checkout

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

Do not extract the ZIP over the checkout. The installer reads ZIP members directly. It does not clone, stage, mirror, use Robocopy or copy the checkout. Verify is read-only and writes its preflight receipt only to the external receipt directory. Apply, after a separate exact approval token, writes 16 ADD_ONLY files directly to the active checkout.

### Verify command

Download the ZIP and sidecar to `C:\Users\vinxe\Downloads`. Extract only the versioned installer member to Downloads using the PowerShell block supplied in the assistant response, then run:

```powershell
& $Installer -Mode Verify -ProjectRoot $ProjectRoot -ArchivePath $Archive -ReceiptDir $ReceiptDir -ExpectedArchiveSha256 $ExpectedSha256
```

Use native Windows PowerShell 5.1. The installer parses its own AST and independently validates the ZIP, sidecar, all member hashes, the 9 protected source pins, 16 unique destinations, direct-only contract, exact active root and 220-character temporary-path budget. It rejects any checkout-copy/stage/clone/robocopy capability.

Do not Apply until Verify passes and the operator issues the exact SHA/receipt-bound approval for this V1.4.2 package.

## After installation

Run once using Python 3.13.14 (do not create a bytecode cache):

```powershell
$ProjectRoot = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$PythonExe = 'C:\Users\vinxe\AppData\Local\Programs\Python\Python313\python.exe'
$Script = Join-Path $ProjectRoot 'tools\c11d\d9\c11e_e6_challenge_six_row_binding_prepare_only_v2.py'
$PreviousBytecode = $env:PYTHONDONTWRITEBYTECODE
try {
    $env:PYTHONDONTWRITEBYTECODE = '1'
    & $PythonExe $Script --project-root $ProjectRoot
    if ($LASTEXITCODE -ne 0) { throw "CHALLENGE_SIX_ROW_BINDING_EXIT=$LASTEXITCODE" }
}
finally {
    if ($null -eq $PreviousBytecode) { Remove-Item Env:\PYTHONDONTWRITEBYTECODE -ErrorAction SilentlyContinue }
    else { $env:PYTHONDONTWRITEBYTECODE = $PreviousBytecode }
}
```

The V2 helper writes only manifest/report/receipt JSON and SHA-256 sidecars below `artifacts/tests/c11e/e6_challenge_six_row_binding_prepare_only_v2/<run_id>/`. It rehashes static pins, 54 source content inputs and 38 G2 logs after writing. It does not change any source file. Do not rerun G2 or previously closed Drill/Loop evidence.

## What this does not prove

No Challenge viewport pixels or human visual review; no CH004 human audio listening; no Challenge music generation/playback/mix; no A/V sync; no output MP4/WAV; no E6 row acceptance. After this binding reconciliation, the next engineering item is the D-owned six-selector pixel consumer contract/no-media proof, then separately authorized execution. Loop's final source branch, colorimetry and resampler still require explicit values in the included all-null operator template. Drill's D+E music consumption/sync/human listening remains open.

Global status remains `E6_ACCEPTED=0/18`, Matrix V4 candidate/unfrozen, G3b incomplete, G4 blocked, G5 not authorized, release authority none.
