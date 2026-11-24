# Attempt 4 build validation — 2026-11-23

## Evidence used

- Runtime diagnostic archive: `C11E_ATTEMPT3_RUNTIME_DIAGNOSTICS_20261123.zip`, SHA-256 `fbc1ff24701e0130f20a3e8683d10852938533c73ebb6582725f29f8eaf7eac4`.
- Attempt 3 preparation: exact receipt/report/49-member closure hashes pinned in the adapter and installer.
- Frozen C11-C manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.

## Local build QA

- Focused Attempt 4 adapter unit tests: **23/23 PASS**.
- Static reference closure: 49 predecessor + 9 C11-C transitive + 1 E6 harness = **59 pinned source members**.
- Graph scan: **37 static `res://` references; 0 unresolved**. Five dynamic authoring outputs are excluded by explicit rule.
- Nine added dependencies independently matched exact frozen C11-C manifest byte counts and SHA-256 values.
- Package manifest: 24 payload entries, 24 unique targets; every file hash and byte count matched.
- ZIP CRC: PASS; no `.pyc` or `__pycache__` members.

## Not claimed

This Linux-side package build has not executed Windows PowerShell 5.1 AST parsing, Python 3.13.14/PySide6 6.11.2 runtime checks, Godot 4.7.1 import, GL Compatibility capture, or QImage on the operator's machine. The ADD_ONLY installer performs the native PowerShell/runtime and focused-test checks. Actual Attempt 4 execution remains unapproved until the runner records separate exact-hash policy/manifest approvals and fresh scoped consent.
