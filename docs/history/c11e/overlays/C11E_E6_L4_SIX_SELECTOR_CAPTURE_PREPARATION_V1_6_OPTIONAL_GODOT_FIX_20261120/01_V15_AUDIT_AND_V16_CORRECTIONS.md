# V1.5 launch failure audit and V1.6 correction

V1.5 was built with 128 source-contract tests, but the launcher declared `GodotExe` Mandatory. The Python auditor CLI already accepted `--godot-exe` as optional and `run(root, None)` already produced the explicit `NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION` state. The PowerShell launcher and read-only runner contradicted that interface, so an unset environment variable blocked parameter binding before script AST, archive checks, install or checkout writes.

V1.6 makes the parameter optional at both PowerShell layers. If a binary path is provided, the wrappers hash it only; otherwise they omit the CLI option and continue the 17-check read-only audit in the existing not-probed state. No Godot process is started and no QImage composition is made.

V1.6 preserves 24 ADD_ONLY destinations, 14 predecessor pins and 31 ZIP members. It adds five regressions (134 focused tests total) spanning launcher optionality, conditional hashing, runner binding, Python auditor behavior and runbook contract. It updates current authority, incident register, standard, roadmap, ledger, matrix, gate plan, index and both continuation prompts. The installer remains ADD_ONLY with self-AST, preflight, source pins and transaction/rollback guards.

A V1.6 preparation PASS does not authorize the six captures. The successor policy stays unapproved and the exact execution manifest stays DRAFT_UNARMED. No Godot, QImage, FFmpeg/FFprobe, audio/mux, dispatch or BatchId process is introduced by this overlay.
