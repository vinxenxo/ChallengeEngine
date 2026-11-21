# C11-E PowerShell 5.1 Installer Standard — V15 package/transaction/one-shot contract supplement

**Date:** 2026-11-20  
**Scope:** Mandatory supplement to the standing C11-E PowerShell installer guide. V15 incorporates the V1.6 one-shot package gate, end-to-end test binding, archive trust boundary, manifest/inventory consistency and transaction rollback requirements. It does not replace earlier standards or relax any safety condition.

## Non-negotiable path rules

1. Use a compact receipt root under the active checkout, e.g. `artifacts\tests\c11e\e6_l4sp`, and a short unique run ID. Use short receipt names (`r.json`, `r.json.sha256`) and fixed short same-directory temporary names (`r.tmp`, `s.tmp`).
2. Apply a conservative **220-character maximum** to every absolute checkout destination, every payload write-temp path, and every install receipt/sidecar/temp path. Do not substitute the Win32 259-character ceiling for the 220-character operating budget.
3. Check every path before the first directory creation or payload write. The complete plan includes source/package member paths, final destinations, destination write temporaries, receipt directory, final receipt, sidecar and both receipt temporaries.
4. Destination write-temp paths must be budgeted by replacing the destination leaf with the exact fixed-length temporary-name pattern used by the transaction. Do not append `.partial.<GUID>` to the destination filename.
5. Never place a path-length check for a planned path inside the write loop after transaction work has started. A runtime equality assertion may verify that a generated unique temp has the same length as the preflighted placeholder, but it must not be the first budget check.
6. The receipt directory must be created only after all preflight checks pass and before the first payload write. Receipt and sidecar writes use `CreateNew`, `Flush(true)`, post-write SHA/byte verification and same-directory no-overwrite `File.Move`.
7. A failed preflight must not create the receipt directory or any payload destination. Verify receipt/sidecar temp bytes and SHA before no-overwrite moves, then verify final receipt and sidecar bytes/SHA before reporting PASS. A post-write failure may remove only files explicitly owned by this invocation whose hashes still match; preserve nonmatching or foreign files. Preserve failure evidence and never rerun a failed transaction blindly.

## Required automated regressions for every installer

- Assert the exact operator checkout's planned final and temp paths are all <=220.
- Assert receipt directory/final/sidecar/temp paths are all <=220 using the maximum run-ID shape.
- Assert outer ZIP extraction paths are checked before extraction and fit the conservative extraction budget.
- Assert all destination temp paths are checked in the complete preflight before `INSTALL_PREFLIGHT=PASS`, `CreateDirectory`, and the first payload move.
- Assert no path-budget check is first performed inside the transaction loop.
- Assert receipt/sidecar temp and final postimages are SHA/byte-verified and rollback removes only explicitly owned exact receipt postimages.
- Exercise path calculation for the longest manifest destination and full actual project-root string, not a short synthetic repository path.

## V1.3 incident: exact root cause

V1.3 retained a verbose receipt root and verbose receipt filename. For the operator's active checkout, the first checked final receipt path measured 240 characters, but the installer used a 230-character guard. This violated the established 220-character receipt-path rule and failed after `INSTALL_PREFLIGHT=PASS`, although it still stopped before receipt-directory creation and before the first of 22 payload writes. V1.3 also calculated destination temp-path length inside the transaction loop, leaving a latent late-failure path.

## V1.4 correction

V1.4 uses `artifacts\tests\c11e\e6_l4sp\<short-run-id>\r.json`, caps all planned final/temp paths at 220 characters, and preflights each `.L4S<32-hex>.tmp` destination temporary before transaction start. The runbook uses a short `%TEMP%` extraction root and checks every expanded ZIP member before `Expand-Archive`.


## Inherited V1.5 consistency and transaction rules

8. The patch manifest's `transaction.path_budget_chars` must equal the installer's executable maximum exactly (220). The installer must reject disagreement; tests must parse the JSON manifest and compare it to the implementation value. A source-text assertion alone is insufficient.
9. Every payload temporary record must retain its exact expected SHA-256 and byte count from the pinned source. Rollback may remove a temp only if its current SHA and bytes still match; preserve mismatching/unverified temps and emit a warning.
10. Receipt-root and run-directory creation belongs inside the same `try/catch` transaction boundary as payload writes. Any newly created directories are tracked and rollback removes them only when empty. No filesystem mutation may occur between completed path preflight and entry into the protected transaction.
11. Use at least a 128-bit random run identifier. Check the patch predecessor count and transaction booleans at runtime, not only in package tests.
12. Archive extraction must preflight every entry before creating the extraction root: reject rooted names, both-separator traversal, empty/dot segments, ADS/illegal characters, reserved Windows device names, trailing dot/space, duplicates under case-insensitive comparison, file/directory prefix collisions and >220-character expanded paths. Prefer `CreateNew` extraction after preflight.
13. Provide one stop-on-first-error launcher that verifies its own sidecar and the package sidecar, package SHA, runtime identity and archive path plan before extraction; then invokes the installer, focused tests and read-only audit exactly once in that order. It must not invoke Godot or QImage.
14. Test inventory classification must account for every ZIP member exactly once: ADD_ONLY payload, pinned control file, package manifest or patch manifest. Assert exact member set, unique case-insensitive names, all hash/byte entries and current document counts.


## Inherited V1.5 one-shot launch and test-binding rules

15. The one-shot launcher must provide all three external test bindings: installed installer source, exact external launcher source and exact package ZIP source. It must preserve and restore any pre-existing process environment values in a `finally` block. Focused tests must fail closed when any binding is missing.
16. The launcher must verify its own SHA-256 and adjacent sidecar, the package ZIP SHA-256 and adjacent sidecar, and the Python/PySide6 identity before checkout writes. The package/launcher inputs must be outside the active checkout.
17. ZIP member names must be unique case-insensitively and preflighted for rooted paths, traversal, ADS/invalid names, reserved device names, trailing dot/space, file/directory prefix collisions and expanded full paths before extraction-root creation. Extraction uses `CreateNew` and `Flush(true)`; never use `Expand-Archive` for this gate.
18. The one-shot launcher must sequence installation, the focused suite and the read-only preparation auditor once each, stopping at the first nonzero exit. It may hash Godot but must never launch it; the preparation auditor may import the pinned QImage module but must never compose an image.
19. Tests must exercise the actual package ZIP members against both manifest inventories, verify all SHA-256/byte pins, and verify every inventory item is classified exactly once as ADD_ONLY payload, ZIP control member or package/patch manifest.
20. Runbook failure diagnostics must interpolate the actual exit code. Never publish a package when any automated test, manifest consistency check, ZIP byte/hash check, static source tripwire or generated sidecar verification fails.


## V1.6 optional executable identity rule

A preparation-only audit MUST NOT require a Godot executable path unless the requested read-only operation genuinely needs to inspect that binary. For the L4 six-selector preparation auditor, `--godot-exe` is explicitly optional: with a path, hash the binary and do not launch it; without a path, record `NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION` and continue. PowerShell launcher and runner parameters must match the Python CLI optionality. Never require an unrelated environment variable as a precondition when the downstream auditor supports the omitted input. Add tests for no-env/no-parameter invocation, optional runner binding, CLI omission and runbook consistency.
