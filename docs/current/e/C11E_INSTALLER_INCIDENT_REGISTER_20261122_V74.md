# Installer and gate incident register — 2026-11-21 V73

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
