# C11-E L4 Gate V3.1 — Installer Receipt Guard Correction

## Purpose

This is a narrowly scoped correction to the V3.1 ADD_ONLY installer's final receipt collision predicate. The previous Stage Copy V2 attempt passed 90/90 tests and all package/source/atomic-I/O preflight, then rolled back because PowerShell 5.1 interpreted two unparenthesized `Test-Path` calls as one command invocation with duplicate `LiteralPath`.

## Exact correction

Old: `if (Test-Path -LiteralPath $ReceiptPath -or Test-Path -LiteralPath $ReceiptSidecar)`

New: `if ((Test-Path -LiteralPath $ReceiptPath) -or (Test-Path -LiteralPath $ReceiptSidecar))`

The package adds test 91 to guard this exact command expression. Existing 16-payload ADD_ONLY transaction, 13 source pins, precommit plan/journal, atomic I/O and rollback rules are unchanged.

## Execution

Use the one-shot outer `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_HOTFIX_V3.ps1` with its sidecar, the corrected embedded bootstrap and its sidecar, and the original V3.1 bootstrap plus sidecar in `%USERPROFILE%\Downloads`. Do not run either old bootstrap or Stage Copy V2 again. The wrapper requires Windows PowerShell 5.1 and validates all hashes/AST before launching the corrected bootstrap once.

Require 91/91 staged tests before any installer call, then exact 16/16 ADD_ONLY, receipt/sidecar, plan/journal and 16 postimage verification. Preserve TEMP on any failure; no automatic retry.

## Governance

This install does not authorize L4 frame-zero execution. Two separate exact-hash approvals, operator identity and final `CREATE_AND_RUN_L4_FRAME_ZERO_ONLY` consent remain required. It does not authorize Smoke18.
