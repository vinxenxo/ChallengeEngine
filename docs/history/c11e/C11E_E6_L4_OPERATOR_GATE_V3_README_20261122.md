# C11-E E6 L4 Operator Authorization Gate V3

**Disposition:** `ADD_ONLY_INSTALL_AND_CONTRACT_TESTS_ONLY`; no Godot/QImage at installation time.

This version replaces the unused Gate V2 candidate after static review against the snapshot's PowerShell Runner Style Guide V38. It does not reinstall the accepted L4 executor or repeat its 48 tests.

## What V3 does

- One self-contained PowerShell 5.1 bootstrap (the installer is embedded in it).
- Verifies and stages the package outside the active checkout.
- Parses every included `.ps1` with native Windows PowerShell 5.1 AST before checkout mutation.
- Runs `py_compile` and all focused contract tests from the staging tree before installer invocation.
- Pins the installed L4 executor, unarmed policy/manifest/template, C11-C, D4.8 V2, L4 install receipt, PowerShell Style V38 and installer standard.
- Uses only versioned destinations directly under existing parent directories; no generic root-level destination and no new repository directories.
- Aggregates all destination collisions and validates ancestor/reparse/path-budget constraints before the transaction.
- Writes one immutable pre-commit plan and journal, then ADD_ONLY payloads with `CreateNew`, `Flush(true)`, hash verification and non-overwriting `File.Move`.
- Verifies the final installation receipt and sidecar in the bootstrap before PASS.

## What V3 does not do

No operator authorization record is created by the installer. No Godot, QImage, audio, music, FFmpeg, FFprobe, mux, dispatch, BatchId, Smoke18, production renderer or release action occurs in the installation step.

The separate installed gate runner asks for exact independent policy/manifest approvals and final L4-only consent. L4 itself remains six frame-zero Loop captures/QImage compositions, not full-duration video or Smoke18.

See the V3 runbook, V2 withdrawal record, current authority V213, gates matrix V192 and the current Smoke18 roadmap V143 before continuing.
