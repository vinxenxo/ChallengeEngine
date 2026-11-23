# C11-E Installer and Gate Incident Register — V78 — 2026-11-22

## INC-L4-PREP-V16-001 — L3 receipt filename regressed in V1.6 auditor

**Observed:** 2026-11-21, active Windows PowerShell 5.1 output.  
**Symptom:** V1.6 preparation auditor reported `PINNED_FILE_MISSING_OR_SYMLINK` for the leaf without `_L3_`.  
**Actual writer contract:** Hash-pinned L3 source SHA `d21442839de01dde8fe1acf94869b2584b327558ed8c1200cf387456613a2e7e` writes `C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json`; receipt SHA `da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52`.  
**Root cause:** V1.6 restored an obsolete filename constant. V1.6 test 94 checked the patch-manifest filename against the writer source but did not check the auditor's runtime path constant.  
**Safety impact:** The read-only auditor stopped before Godot/QImage. The user's later `Write-Host ... PASS` lines were emitted after a thrown error and are not audit evidence. No L4 capture ran.  
**Correction:** V1.7 restores the exact `_L3_` leaf; executor tests verify both the old incorrect token is absent and the corrected token is present.  
**Disposition:** Preserve V1.6 and its failure evidence. Do not hand-rename the receipt, edit a manifest or rerun V1.6. Install the V1 executor overlay only.

## INC-L4-EXEC-V1-001 — QImage call compatibility

**Risk:** The QImage module is a separate source-pinned installed dependency. Its runtime signature is not copied into the executor package.  
**Control:** At runtime, inspect the pinned `compose_rgb24_image` signature and map only recognized buffer/dimension/stride parameter names. Any unknown required parameter stops before QImage composition, leaving six captured raw source frames and a failure receipt. Do not guess a positional call or silently adapt unknown result types.

## V1 installer safeguards

The installer verifies ZIP and sidecars, both manifests, archive member inventory, all payload hashes and byte counts, predecessor pins, C11-C/D4.8 invariants and a 220-character path budget before writes. ADD_ONLY files use same-directory `CreateNew` temp files, `Flush(true)`, atomic moves and owned-postimage-only rollback. Git bookkeeping is skipped.


## INC-L4-EXEC-V1 — package source containment before reads

During final installer review, the package payload was originally joined to `PackageRoot` before its containment check. The final installer now enforces canonical relative-path containment, 220-character budget and parent reparse-chain rejection before any package payload path is probed or read. Focused regression tests 40–44 cover this and transaction rollback/preflight invariants.


Final hardening adds reparse-chain verification to protected predecessor and immutable governance pins before both preflight and post-write rehash. Rollback revalidates links before inspecting or removing an owned file, temporary or directory; ambiguous objects are preserved with a warning. Tests 45–48 cover the additional checks.


## INC-L4-GATE-V1-001 — root-level build-validation destination collision

**Observed:** 2026-11-22, operator Windows PowerShell 5.1.  
**Package:** L4 operator authorization Gate V1.  
**Disposition:** V1 withdrawn; never rerun.

The destination `BUILD_VALIDATION.txt` already existed in the active checkout with different bytes. The installer's aggregated collision preflight rejected it before the transaction. No payload writes were performed. The existing file is user/project data and must not be deleted, renamed, replaced or adopted as an overlay artifact. Corrective packages must use versioned, project-scoped paths and reconcile every destination against the supplied LATEST snapshot.

## INC-L4-GATE-V2-001 — package validation occurred after checkout installation

**Observed:** static review against `C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261119_V38.md`; the operator did not execute Gate V2.  
**Disposition:** V2 withdrawn before use; no checkout impact.

The V2 bootstrap invoked its ADD_ONLY installer before `py_compile` and its 42-test suite. A failing test could therefore leave a completed installation while the bootstrap reports failure. V2 also read child process logs before capturing the `Start-Process` exit code and combined `-NoNewWindow` with redirected logs without a target-verified parameter contract. Its installer created new destination subdirectories during the transaction rather than requiring all planned destination parents to exist before the first write. No V2 installation/test result is claimed.

## INC-L4-GATE-V3-001 — V3 package controls

Gate V3 moves `py_compile` and the exact focused unittest suite into the TEMP staging phase before installer invocation. Bootstrap, installer and authorization runner are parsed with native Windows PowerShell 5.1 before checkout writes or approval prompts. Child processes use separate real stdout/stderr paths and capture `[int]$process.ExitCode` immediately after `Start-Process` returns; no `-NoNewWindow` is combined with redirection. The ADD_ONLY installer requires existing parent directories, checks the full ancestor/reparse chain, aggregates collisions before the transaction, writes a pre-commit plan/journal once, then commits same-directory `CreateNew`/flush/verify/no-overwrite moves. Rollback removes only exact postimages created by that invocation; directories are never created or deleted.

## Accepted L4 predecessor evidence

L4 executor V1 installation 20/20 receipt SHA `fdb5874c15d9d6c48c6704e5750ccf98294e9c6890aeca3c773d11b05c6505a5`; target tests 48/48 PASS. These are accepted and must not be repeated.

---

# C11-E Installer Incident Register — V75 (2026-11-22)

## INC-L4-GATE-V3-BOOTSTRAP-001 — CRLF-sensitive PySide6 version predicate

**Artifact:** `RUN_C11E_E6_L4_OPERATOR_GATE_V3_INSTALL_AND_TESTS_20261122.ps1`  
**Observed:** 2026-11-22, Windows PowerShell 5.1.  
**Disposition:** corrected by `RUN_C11E_E6_L4_OPERATOR_GATE_V3_CRLF_CAPTURE_HOTFIX_V1.ps1`; original V3 bootstrap remains immutable.

### Symptom

The target-host bootstrap logged `Python 3.13.14` and `PYSIDE6=6.11.2`, but then failed with `PYSIDE6_VERSION_MISMATCH`.

### Root cause

The bootstrap matched captured stdout with the multiline regex `(?m)^PYSIDE6=6\.11\.2$`. `Start-Process` redirected Windows output with CRLF line endings. The strict line-end assertion did not allow the carriage return before `\n`, even though the captured value was correct. The Python version check did not reproduce this because it used an unanchored substring match.

### Safety impact

The exception occurred before ZIP extraction, staged compile/tests, installer launch, destination preflight/transaction, receipt creation and checkout writes. Only the Python probe and small stdout/stderr captures were created under `%TEMP%`. No L4 executor or accepted evidence was changed.

### Corrective action

The one-shot hotfix verifies the original bootstrap SHA/bytes/sidecar, replaces exactly the defective predicate in a TEMP-only copy, compares `.Trim()` output ordinally with the exact expected token, validates the exact one-line patch round-trip, parses the patched script using native Windows PowerShell 5.1 AST, and runs the original V3 flow once with separate logs and immediate child exit-code capture. Embedded ZIP and installer bytes remain unchanged.

### Re-entry criteria

Require the hotfix self-AST PASS, original bootstrap pin/sidecar PASS, patched bootstrap AST PASS, staged suite 72/72 before checkout writes, installer `PASS_ADD_ONLY` 16/16, exact installation receipt/sidecar and all 16 postimage hashes. No re-run of accepted L4 executor install/tests. No Godot/QImage until L4 exact approvals and final consent are independently entered.

## Build revalidation

The exact V3 focused suite was rerun with `C11E_L4_GATE_V3_BOOTSTRAP_SOURCE` pointing to the patched bootstrap copy: 72/72 PASS. The dedicated hotfix contract suite passed 8/8. These are build-environment results; target PowerShell 5.1 AST and installation remain pending.

## INC-L4-GATE-V3-RUNNER-002 — CRLF-sensitive redirected stdout in installed authorization runner

**Observed:** 2026-11-22, static review after the operator confirmed Gate V3 install and tests PASS.  
**Disposition:** V3 runner is retained unchanged for historical evidence; use V3.1 successor only.

The one-shot V3 bootstrap CRLF hotfix corrected the bootstrap's PySide6 predicate but did not patch the installed `RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3.ps1`. That runner reads `Start-Process` redirected Python stdout and executor stdout with `File.ReadAllText`, then uses multiline `$`-anchored patterns for `PYTHON`, `PYSIDE6`, `L4_EXECUTOR_STATUS` and `OUTPUT_ROOT`. On CRLF streams, those patterns can fail on the carriage return. Critically, the executor could already have run after the operator enters both exact approvals and final consent before the post-run status marker is parsed.

No runner invocation occurred. No authorization record was created; Godot/QImage remain unexecuted. The corrective V3.1 runner is a distinct ADD_ONLY file that preserves all source pins and exact L4 scope and normalizes decoded child text in memory before any anchored comparisons. Raw stdout/stderr files and SHA-256 identities are preserved unchanged. Regression tests cover CRLF and LF probe/status/output-root tokens and verify normalization occurs before every anchored check.

## V3.1 re-entry criteria

Require Gate V3.1 package SHA/manifest/sidecars, native PS5.1 AST for bootstrap/installer/runner, pre-write staged `py_compile` and focused tests, 13 exact source pins including the installed Gate V3 runner preimage and receipt, existing parents only, collision aggregation, reparse/path budget, atomic I/O 7/7, ADD_ONLY receipt plus sidecar, and all postimage hashes. Do not rerun the V3 install or its 72 tests. After V3.1 is installed, only its versioned runner may be launched.


## INC-L4-GATE-V3_1-BOOTSTRAP-STAGE-SELF-001 — omitted external bootstrap in test stage

**Observed:** 2026-11-22, Windows PowerShell 5.1 operator run of `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_BASE64_WRAPPER_HOTFIX_V1.ps1`.

**Artifacts:** original V3.1 bootstrap SHA-256 `c1b262239c2a1b017c2c09094436052cefe224d530b1ab7bb9454e0b198499c4` (127,635 bytes); embedded V3.1 ZIP SHA-256 `3ca29b2639b7510c91ba9b5c8134e67ae4b0ac6200c50f3432731deda5140bc2` (77,039 bytes); V2 correction wrapper SHA-256 `3cfa529af2bb88ef076db2e3a28cdf6efdabfc810d71dfa64a289893bb063174` (18,321 bytes).

### Symptom and exact failures

The Base64 quote-normalization hotfix succeeded: the embedded archive decoded to the pinned ZIP, ZIP preflight/staging passed (21 members, 16 payloads, CRC pass), both staged PowerShell files passed native AST parsing, Python/PySide6 probes passed (`3.13.14` / `6.11.2`), and `py_compile` passed. The focused suite executed all 90 test cases; 10 errored: `test_52`–`test_55`, `test_76`–`test_77`, `test_80`–`test_81`, `test_85` and `test_88`. Each traceback is `FileNotFoundError` for `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1` at the root of `C11E_G31_STAGE_ROOT`. The other 80 tests reported `ok`.

### Root cause

The bootstrap extracted package members below `StageRoot\payload` and set `C11E_G31_STAGE_ROOT`, but the bootstrap is an external launcher, not a ZIP member. The tests deliberately inspect the exact bootstrap from `STAGE_ROOT` and expect it at the root under its canonical filename. The staging code did not copy it there. This is a bootstrap/test fixture contract mismatch, not a runner, L4 executor or installer defect.

### Safety impact

The Python suite returned non-zero. The bootstrap stopped before invoking `INSTALL_C11E_E6_L4_OPERATOR_GATE_V3_1.ps1`; therefore the V3.1 installer did not begin, no V3.1 install receipt/plan/journal was created, and no V3.1 checkout write was performed. No Godot, QImage, L4 frame-zero capture, Smoke18, FFmpeg, FFprobe, audio or mux operation ran. Preserve the failed TEMP stage and raw test logs; do not infer success from any later manually printed marker.

### Correction and reproduced check

The one-shot V2 wrapper retains the V1 Base64 decoder correction and adds exactly one bootstrap-stage self-copy patch. It copies the exact running, patched `$PSCommandPath` into `StageRoot` using `CreateNew`, exclusive sharing, `Flush(true)`, then checks file length and SHA-256. The expected patched bootstrap postimage is 128,793 bytes / SHA-256 `d1473f0f1849f481a15def10a1b98bc2abc1b0be416f16466ca9d7cdb726675f`. The package ZIP, installer and 16 payload bytes are unchanged. A local replay with this exact patched bootstrap staged at the root completed the full suite **90/90 PASS**. This is a local staging-contract reproduction, not a target-host PowerShell AST result or a V3.1 installation result.

### Re-entry criteria

Run only `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_STAGE_COPY_HOTFIX_V2.ps1` with its exact SHA sidecar and the pinned original V3.1 bootstrap/sidecar in Downloads. Require native Windows PowerShell 5.1 AST checks, `STAGED_BOOTSTRAP_SELF_COPY=PASS` with the expected exact hash, staged compile and 90/90 before installer launch, then exact `PASS_ADD_ONLY 16/16`, plan/journal/sidecars, install receipt and all 16 postimages. This wrapper permits one child attempt only, preserves TEMP on failure and emits no PASS on any incomplete path. Never rerun accepted Gate V3 or L4 executor installation/tests.


---

# INC-L4-GATE-V3_1-INSTALLER-RECEIPT-COLLISION-001 — ambiguous Test-Path invocation in final receipt guard

**Observed:** 2026-11-22, operator Windows PowerShell 5.1 run of `RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_STAGE_COPY_HOTFIX_V2.ps1`.

**Target evidence:** Stage Copy Hotfix V2 passed its native PS5.1 AST. The pinned original bootstrap and 77,039-byte/`3ca29b...` ZIP were verified. The corrected bootstrap self-copy passed at 128,793 bytes / SHA-256 `d1473f0f1849f481a15def10a1b98bc2abc1b0be416f16466ca9d7cdb726675f`. ZIP preflight passed 21/21, staged PS1 AST passed, Python 3.13.14/PySide6 6.11.2 passed, `py_compile` passed and the full staged suite passed 90/90.

**Installer preflight:** 13/13 source pins; 16/16 ADD_ONLY destinations; 16 added/0 reused; all parents pre-existing; zero collisions; reparse checks and 220-character path budget PASS; atomic I/O 7/7. Precommit plan SHA `2a73f6220aeb293b53cc8fb43e9633cd58b3c178cbc5956368c4e206d5d7808b`; journal SHA `e9603d200a59274e95589d8f435d4449a8c87af65a1159cd9267758f7b6b040c`. The installer then committed 16 payload postimages.

**Symptom:** At installer line 301, PowerShell raised `ParameterBindingException`: duplicate parameter `LiteralPath` in `Test-Path`. The source condition was `if (Test-Path -LiteralPath $ReceiptPath -or Test-Path -LiteralPath $ReceiptSidecar)`. In command argument mode, `-or` was interpreted as a command argument/parameter token instead of a boolean operator separating two command invocations. The final receipt and sidecar were not created; the bootstrap emitted no PASS.

**Rollback:** Installer catch block reported `ROLLBACK_STATUS=PASS; EXACT_OWNED_POSTIMAGES_ONLY`. This is an installer transaction attempt with a successful exact-owned-postimage rollback, not a pre-install test failure. No Gate V3.1 success receipt was minted. Preserve the failed TEMP stage, stdout/stderr, and precommit plan/journal. Do not manually clean evidence or assume that the installer transaction succeeded.

**Correction:** Parenthesize both command invocations: `if ((Test-Path -LiteralPath $ReceiptPath) -or (Test-Path -LiteralPath $ReceiptSidecar))`. No changes to destination planning, source pins, transaction mode, atomic move or rollback semantics.

**Regression prevention:** Add staged test 91 to assert the exact parenthesized expression and reject the previous unparenthesized form. The revised full suite is 91 tests; no installer invocation is allowed unless 91/91 and native PS5.1 AST pass. The correction package changes only the installer guard plus versioned docs/prompts/test fixture and exact package controls.

**Re-entry criteria:** One corrected target attempt. Require PS5.1 AST; 91/91; 13/13 source pins; destination preflight 16/16; atomic I/O 7/7; `PASS_ADD_ONLY 16/16`; receipt and sidecar; plan/journal hashes and sidecars; 16 postimage hashes; wrapper final PASS. No retry after a new failure. Do not repeat accepted Gate V3 or L4 executor tests.
