# C11-E E6 L4 — Source-pin repair and bounded Attempt 2 runbook V2

**Package:** `C11E_E6_L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2_20261123`  
**Target:** `C:\\Users\\vinxe\\Projects\\ChallengeEngineV01_STATELESS`  
**Runtime:** Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2  
**Install:** ADD_ONLY; 14 destinations; no replacement.

## 1. Why V2 exists

V1 reached runtime preflight, 9/9 immutable/predecessor pins, runner AST and `py_compile`, then terminated at the unittest process with `NativeCommandError`. Python `unittest -v` writes progress to stderr; with PowerShell 5.1 and `$ErrorActionPreference='Stop'`, native stderr can become a terminating PowerShell error record. The failure occurred before any project destination write. No install receipt was created. Preserve the V1 temporary staging directory and do not rerun V1.

V2 uses a .NET `System.Diagnostics.Process` wrapper for all Python subprocesses in the installer and runner. It redirects stdout/stderr directly, drains both asynchronously, waits for process completion and evaluates the real exit code. It does not use the PowerShell native-command pipeline to capture child output.

## 2. What the underlying L4 repair changes

The preparation V1.7 file contains one transposed expected SHA for `FractalBloomRenderer.gd`; the source itself is correct. The in-memory adapter repairs exactly that tuple after exact source hash/byte verification. It also adapts the exact SHA-pinned L3 receipt's nine structured negative-control rows to two legacy scalar counters in a copied object. It changes no source, receipt or policy file.

## 3. Install V2 once

Download ZIP and sidecar into Downloads. Verify the ZIP hash against the sidecar before extraction. Extract to a new folder in Downloads, not over the checkout. Then run in Windows PowerShell 5.1:

```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
$Package = Join-Path $env:USERPROFILE 'Downloads\\C11E_E6_L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2_20261123'
$Python = Join-Path $env:LOCALAPPDATA 'Programs\\Python\\Python313\\python.exe'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Package 'INSTALL_C11E_E6_L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2.ps1') -ProjectRoot $Project -PackageRoot $Package -PythonExe $Python
if ($LASTEXITCODE -ne 0) { throw 'L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2_INSTALL_FAILED' }
```

Require `POWERSHELL_5_1_AST_PARSE=PASS/INSTALLER`, runtime Python/PySide PASS, 9/9 predecessor pins, runner AST PASS, Python compilation PASS, `FOCUSED_TESTS=PASS/24_OF_24`, final source re-pins, and `INSTALL_STATUS=PASS_ADD_ONLY` with 14/14 postimages. The Python process stdout/stderr are separately captured under the install's temporary stage; stderr is not passed through PowerShell's error stream.

If V2 fails before `INSTALL_STATUS=PASS_ADD_ONLY`, preserve the complete transcript and the reported `%TEMP%` stage. Do not invoke the runner.

## 4. Prepare L4 only

```powershell
$Runner = Join-Path $Project 'tools\\c11d\\d9\\RUN_C11E_E6_L4_SOURCE_PIN_REPAIR_ATTEMPT2_V2.ps1'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $Runner -ProjectRoot $Project -PythonExe $Python -Mode Prepare
if ($LASTEXITCODE -ne 0) { throw 'L4_PREPARATION_BLOCKED; PRESERVE EVIDENCE; NO RETRY' }
```

Require native preparation `L4_AUDIT_CHECKS=PASS/17_OF_17`. Prepare starts no Godot and performs no QImage compositions.

## 5. Optional one-shot L4 execution

Only after Prepare PASS, and only under the existing separate exact L4 execution approvals, may `-Mode Execute` be considered. It requests acknowledgement of the previous stop, actual operator identity and fresh consent. Scope remains E6-L-01…06, frame index 0, at most two Godot processes, exactly six QImage compositions. No audio, FFmpeg, FFprobe, mux, dispatch, BatchId, full-duration media or Smoke18. A launched execution is one-shot; do not retry.

## 6. Smoke18 remains separate

Smoke18 is 18 rows (six Challenge, six Loop, six Drill) with 18 nested Challenge A/B/C probes. L4 is not Smoke18 and does not authorize it. Keep E6 accepted at zero until each row passes its independent predicates, evidence reconciliation, operator visual review and separate Smoke18 TEST_ONLY authorization.
