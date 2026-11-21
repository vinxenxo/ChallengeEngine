# C11-E Installer Incident Register — V72 (2026-11-20)

## INC-L4-SIXPREP-PS51-001 — PowerShell expandable-variable colon parse failure

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_20261120.zip`  
**Observed:** 2026-11-20, operator Windows PowerShell 5.1.  
**Disposition:** Corrected by V1.1; preserve V1 extraction.

The initial installer failed to parse three expandable strings using `$rel:`. PowerShell rejected the script before AST marker, package/predecessor preflight, receipt creation or writes. The three diagnostics now use `-f` expressions.

## INC-L4-SIXPREP-PS51-002 — Sidecar whitespace regex over-escaped

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_1_PS51_INTERPOLATION_FIX_20261120.zip`  
**Observed:** 2026-11-20, operator Windows PowerShell 5.1.  
**Disposition:** Corrective overlay V1.2 prepared; V1.1 extraction preserved.

### Symptom and root cause
V1.1 printed `POWERSHELL_5_1_AST_PARSE=PASS/INSTALLER_V1_1_PS51_INTERPOLATION_FIX`, then threw `PACKAGE_SIDECAR_MISMATCH`. Both the package-sidecar and predecessor-sidecar tokenizers used `-split '\\s+'`. In PowerShell, regex parsing treats two backslashes as a literal backslash followed by `s`; it is not the whitespace class. The complete sidecar stayed one token, violating the expected two-field shape.

### Safety impact
The exception occurred at the package-sidecar check (installer line 129), before ZIP inventory/member validation, predecessor checks, destination preflight, receipt-directory creation or payload writes. No active-checkout payload write was reached; no rollback is required from this invocation. Preserve its extraction as failed evidence.

### Corrective action
V1.2 uses `[regex]::Split(text, '\s+')` at both package and predecessor call sites and executes a native PowerShell 5.1 probe before package preflight. Expected marker: `SIDECAR_WHITESPACE_REGEX=PASS/NET_REGEX_SPLIT`. Nine regression tests (85–93) verify call sites, probe presence, call count, absence of the defective `\\s+` expression and whitespace tokenization.

### Re-entry criteria
Use V1.2 only, fresh extraction, exact ZIP SHA/sidecar, native PS 5.1 AST and regex-probe PASS, 28/28 members, all 14 predecessor pins, 22/22 ADD_ONLY destinations, receipt before writes, 93/93 tests, then one read-only preparation auditor. Stop immediately on any mismatch; do not hand-edit installer or sidecar.


## INC-L4-SIXPREP-PS51-003 — L3 predecessor receipt filename omitted `_L3_`

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_2_PS51_SIDECAR_SPLIT_FIX_20261120.zip`
**Observed:** 2026-11-20, operator Windows PowerShell 5.1.
**Disposition:** Corrected in V1.4; preserve V1.2 extraction.

### Symptom and root cause
V1.2 passed AST, native whitespace-regex probe, ZIP SHA/sidecar, all 28 ZIP members, all payload hashes, four control members and exact manifest/installer ZIP identity. It then stopped at predecessor 9 with `PATH_MISSING` for a leaf named `C11E_E6_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json`. The hash-pinned L3 runner source (`d21442839de01dde8fe1acf94869b2584b327558ed8c1200cf387456613a2e7e`) writes `C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json`; the V1.2 predecessor pin had omitted `_L3_`. The previous diagnostic query repeated the wrong leaf, and its separated `else` was not executed; it did not establish that the actual L3 receipt was absent.

### Safety impact
V1.2 stopped during the all-predecessor preflight, before the install receipt directory is created and before any of the 22 ADD_ONLY payload writes. No rollback is required.

### Corrective action
V1.4 changes only the predecessor receipt leaf to the exact source-emitted filename and advances package/patch schema guards. Regression test 94 checks the manifest leaf against the writer source and its exact SHA-256. Existing PS5.1 interpolation and sidecar-regex corrections remain intact.

### Re-entry criteria
Use V1.4 only, freshly extracted outside checkout. Require AST and sidecar-probe PASS, package integrity, 14/14 predecessors, 23/23 ADD_ONLY preflight, receipt-before-write, install receipt, 104/104 tests and one read-only preparation audit. No manual file rename, fabricated receipt, pin relaxation or same-package retry.


## INC-L4-SIXPREP-PS51-004 — receipt path budget and late destination-temp check

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_3_L3_RECEIPT_FILENAME_FIX_20261120.zip`  
**Observed:** 2026-11-20, operator Windows PowerShell 5.1.  
**Disposition:** Corrected in V1.4; preserve V1.3 extraction.

### Symptom and root cause
V1.3 passed AST, native sidecar regex, ZIP SHA/sidecar, 28/28 package members, 14/14 predecessor pins and all 22 destination collision/payload checks. It then rejected the first final receipt path at 240 characters because the installer imposed a 230-character limit. This contradicted the standing 220-character receipt-path requirement. The path was long because both the receipt root and receipt filename were verbose. The failure occurred before receipt-directory creation and before the first payload write.

Source review found a latent second defect: each payload temporary path was first measured inside the write loop, after transaction directory creation and potentially after earlier payload moves. The full plan therefore did not cover all path failures before writes.

### Corrective action
V1.4 moves the receipt to `artifacts\tests\c11e\e6_l4sp\<short-run-id>\r.json`, uses `r.json.sha256`, `r.tmp` and `s.tmp`, and enforces 220 characters. It preflights every source path, final destination and exact-shape same-directory destination temp path before the transaction. No path-budget check is first performed inside the write loop. The V1.4 standard supplement adds mandatory regressions for those requirements.

### Safety impact
The operator's V1.3 log stops at `RECEIPT_PATH_BUDGET_EXCEEDED:240`. The receipt-directory creation statement follows that guard; the transaction try/write loop follows receipt-directory creation. Therefore V1.3 did not create its receipt directory or write any of the 22 destinations. No rollback is required.

### Re-entry criteria
Use V1.4 only, freshly extracted under the short `%TEMP%` root specified in its runbook. Require AST and regex probe PASS, package SHA/sidecar, 29/29 ZIP members, 14/14 predecessors, 23/23 ADD_ONLY preflight, all source/destination/temporary/receipt path budgets <=220, receipt directory before writes, install receipt and 104/104 tests. Do not rerun V1/V1.1/V1.2/V1.3 or hand-edit any path or package.


## INC-L4-SIXPREP-BUILDER-005 — V1.4 manifest/runtime path-budget mismatch

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_4_PS51_PATH_BUDGET_FIX_20261120.zip`  
**Disposition:** Corrected in V1.5; V1.4 was not run by the operator.

The installer enforced `$MaxInstallPathChars = 220`, and Standard V12 specified 220, but `PATCH_MANIFEST_V1.json` retained `transaction.path_budget_chars = 230`. The V1.4 tests asserted the installer text but did not compare the manifest declaration to the runtime guard. V1.5 sets the manifest to 220, makes the installer reject any mismatch, and adds regression tests.

## INC-L4-SIXPREP-BUILDER-006 — payload temporary rollback lacked postimage verification

**Package:** V1.4.  
**Disposition:** Corrected in V1.5; V1.4 was not run by the operator.

V1.4 tracked payload temp paths but removed them unconditionally in the catch block. This did not meet the exact-postimage cleanup rule in Standard V12. V1.5 records each temp's expected SHA-256 and bytes and removes it only when both still match; otherwise it preserves the file and emits a warning. New regression tests cover the owned-temp contract.

## INC-L4-SIXPREP-BUILDER-007 — receipt directory creation outside transaction boundary

**Package:** V1.4.  
**Disposition:** Corrected in V1.5; V1.4 was not run by the operator.

V1.4 created the receipt directory immediately before entering `try/catch`, so a failure at that boundary could leave an untracked empty directory. V1.5 performs receipt-root/run-directory creation inside the protected transaction and tracks newly created directories for empty-only rollback.

## INC-L4-SIXPREP-BUILDER-008 — V1.4 test/docs inventory drift

**Package:** V1.4.  
**Disposition:** Corrected in V1.5; V1.4 was not run by the operator.

V1.4's current documents retained stale 22-destination/94-test counts while the package actually contained 23 destinations/104 tests. V1.5 updates all current authority documents, ledger, acceptance matrix, incident register, prompts, README and runbook to 24/128 and makes the one-shot sequence explicit.


## INC-L4-SIXPREP-BUILDER-009 — V1.5 one-shot focused-test ZIP binding omitted

**Package:** `C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_V1_5_TRANSACTION_AND_MANIFEST_FIX_20261120.zip`
**Disposition:** Corrected in the final V1.5 package build. The operator invoked V1.5, but PowerShell parameter binding failed before the launcher body, installer or tests ran.

The V1.5 regression suite requires three inputs: the exact installed installer, the exact launcher and the exact package ZIP. The one-shot launcher initially exported only the first two variables, which would have made the package inventory/hash tests fail at test setup. The final package now exports `C11E_L4_SIX_SELECTOR_PACKAGE_ZIP_SOURCE` from the exact ZIP path and restores the prior value in the same `finally` block. The suite includes an explicit assertion for the set/restore contract.

The same final audit made the PowerShell control-member array explicit, added reparse-safe empty-directory cleanup, corrected the runbook's actual-exit-code interpolation and replaced two V1.4-only regression assertions with V1.5 transaction/128-bit run-ID contracts. These are build-time corrections; no V1.5 operator execution is claimed.


## INC-L4-SIXPREP-BUILDER-010 — V1.5 launcher incorrectly required GodotExe

**Date:** 2026-11-20  
**Package:** V1.5 one-shot launcher  
**Observed:** Operator did not have `C11D_GODOT_EXECUTABLE` set. The shell guard reported `C11D_GODOT_EXECUTABLE_NOT_SET`; a subsequent invocation failed parameter binding because `[Parameter(Mandatory=$true)][string]$GodotExe` was declared on the launcher. No launcher body, PS5.1 AST, package extraction, installer, focused test or checkout write occurred.  
**Root cause:** The Python preparation auditor declares `--godot-exe` optional and explicitly supports `None`, but both PowerShell layers elevated an optional binary identity probe into a mandatory prerequisite.  
**Correction V1.6:** GodotExe is optional on the one-shot launcher and read-only PowerShell runner. If supplied, the binary is SHA-256 hashed without launch; if absent, both wrappers omit `--godot-exe` and the auditor emits `NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION`. Added regression tests for launcher, runner, auditor and runbook optionality.  
**Disposition:** No recovery or rollback is required for the V1.5 parameter-binding failure. V1.6 is the only next candidate; do not rerun V1.5.
