# C11-E Installer Incident Register V81 — 2026-11-25

## 1. LSEQ evidence exporter wrapper pin mismatch — repaired

The exporter wrapper's hard-coded Python helper digest disagreed with the exact helper SHA in the installer/manifest. The wrapper stopped before frame enumeration. V2 pin-fix installer was subsequently accepted by the operator: PowerShell 5.1 AST PASS, 4/4 tests, 12 additions, one exact wrapper replacement, Python helper unchanged and C11-C/D4.8/protected baseline hashes unchanged. Installation receipt SHA `e03f501c2e18d778087e80da5cd40375b257b679035b86bfbce63f458584e4a0`. Exporter execution remains pending; do not regenerate LSEQ.

## 2. PowerShell 5.1 native stderr handling — corrected pattern

Python `unittest -v` writes normal progress to stderr. In Windows PowerShell 5.1 with `$ErrorActionPreference='Stop'`, direct native invocation can become a terminating error despite child exit code 0. All installers/runners in this package capture stdout and stderr to separate files with `Start-Process -Wait -PassThru` and judge the actual process `ExitCode`; they do not infer success from stream text.

## 3. Challenge/Drill Next Gate V1 hardening

The preparation/runtime package now has an explicit import/class-cache process, 18 nested runtime probes, exact process/argv binding and external one-shot manifest binding. The package's Python tests assert the 19-process plan, the policy reference's actual run-specific relative path, the import-before-runtime ordering, `.godot` class-cache contract and derived native CTA owner counts. Windows PowerShell 5.1 AST/installer acceptance is still pending the operator's target-host execution.

## 4. Protected path rule

Never add or replace `AGENTS.md`, `CONTINUE.md`, `.continue/AGENTS.md`, `.continue/rules/CONTINUE.md` or `.continue/rules/AGENTS.md`. The prior V1 closeout overlay collided with an existing `.continue/rules/CONTINUE.md` and safely stopped before staging/writes. V2 moved the new continuity rules under `docs/master-prompts/` and passed exact five-path before/after SHA verification. All future installers must preserve this rule and C11-C/D4.8 frozen hashes.

## 5. Universal installer controls

- Windows PowerShell 5.1 AST parse before staging.
- ZIP member/path traversal/duplicate/protected-path validation.
- Exact SHA+byte pin for every payload and sidecar.
- Exact active checkout root; package root outside checkout.
- Staged Python compile/tests before checkout writes, with stdout/stderr captured separately.
- ADD_ONLY preflight and preimage/postimage verification; rollback only exact payloads created by this transaction.
- Rehash C11-C, D4.8 and protected path states before and after. No Git operations.
