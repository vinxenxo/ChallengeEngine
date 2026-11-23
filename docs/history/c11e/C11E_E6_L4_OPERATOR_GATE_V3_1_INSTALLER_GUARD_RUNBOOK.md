# One-shot Runbook — L4 Gate V3.1 Installer Receipt Guard

1. Put these files in `%USERPROFILE%\Downloads`: original V3.1 bootstrap and sidecar; corrected `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_BOOTSTRAP_V1.ps1` and sidecar; outer `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_HOTFIX_V3.ps1` and sidecar.
2. Open Windows PowerShell 5.1. Keep the active checkout at `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Do not extract any ZIP over it.
3. Verify the wrapper SHA against its sidecar. Run the wrapper once with `-ProjectRoot`. It checks native PS5.1 AST, original bootstrap source pin, corrected bootstrap pin, embedded archive and all expected PASS markers.
4. Required sequence: package CRC/inventory and manifest/payload pins; staged PS1 AST; Python 3.13.14/PySide6 6.11.2; `py_compile`; 91/91 staged tests; then installer. The installer then runs 13/13 source pins, 16/16 destination preflight and 7/7 atomic I/O before ADD_ONLY.
5. Require final `INSTALL_STATUS=PASS_ADD_ONLY; FILES=16/16; ADDED=16; REUSED=0`, plan/journal hashes and sidecars, receipt and sidecar, and all 16 installed payload hashes. Wrapper final marker must be present and child exit code zero.
6. If anything fails, preserve the wrapper TEMP root, installer stage, raw stdout/stderr, plan and journal. Do not rerun, delete, or repair evidence manually. Report the exact failure output.

No L4 approvals are entered or execution performed by this installer wrapper. No Godot/QImage, Smoke18, FFmpeg/FFprobe, audio, mux, dispatch or release operation is in scope.
