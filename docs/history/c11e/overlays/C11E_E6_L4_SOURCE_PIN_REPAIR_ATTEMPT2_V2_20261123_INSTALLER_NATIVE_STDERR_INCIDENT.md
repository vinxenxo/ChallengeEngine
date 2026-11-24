# C11-E L4 Attempt 2 V1 installer incident and V2 correction — 2026-11-23

## Observed failure

The operator's Windows PowerShell 5.1 transcript reached runtime preflight, all 9 frozen/L4 predecessor pins, runner AST and staged Python compilation. It then emitted `NativeCommandError` while invoking `python -m unittest discover -v`; the first visible test line was `test_01_project_root_is_exact_active_fixture ... ok`. The terminating record originated at the native process invocation in the V1 installer, before `FOCUSED_TESTS` summary, receipt creation or any project destination write.

## Root cause

The installer used PowerShell's native-command pipeline/redirection bridge while `$ErrorActionPreference='Stop'`. Python's `unittest -v` writes progress/results to standard error. Windows PowerShell 5.1 can surface native stderr as `NativeCommandError`, terminating the script despite a successful test process. The script's transaction writes begin only after the complete test summary and final source re-pins. Therefore this failure occurred before all 14 project destinations were written; no install receipt was created. The temporary stage/log directory was intentionally preserved because `$testExit` remained unset.

## V2 repair

The V2 installer and installed V2 runner use `System.Diagnostics.Process` with `UseShellExecute=false`, `RedirectStandardOutput=true`, `RedirectStandardError=true`, concurrent `ReadToEndAsync()` drains, `WaitForExit()`, and explicit `ExitCode` validation. Captured streams are written to evidence files and then inspected as text. This avoids mapping child stderr into the PowerShell error stream. The 24-test count, `Ran 24 tests`, `OK`, all source pins, destination collision checks and postimage checks remain mandatory.

The V2 runner applies the same mechanism to runtime, Prepare and Execute adapter invocations. All capture/Godot/QImage limits, explicit consent and no-retry-on-process-start rules remain unchanged.

## Recovery discipline

- Do not rerun V1 installer; it has been superseded.
- Do not delete or alter the preserved V1 `%TEMP%` stage; it is forensic evidence.
- V2 installer performs fresh staging and a complete preflight; the project payload paths are still ADD_ONLY.
- If V2 fails before `INSTALL_STATUS=PASS_ADD_ONLY`, preserve its new stage and transcript; do not invoke the runner.
- No Godot, QImage, FFmpeg, FFprobe, audio, mux, dispatch, BatchId or Smoke18 authorization is added by this installer fix.
