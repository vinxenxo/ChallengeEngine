# D+E Incident Lessons Register — Harness V1

This register consolidates repeated, evidenced failure patterns from the D/E installer incident registers, PowerShell style/playbooks, execution hygiene log, and the documented 2026-11-29 overlay work. It does not replace the original incident reports; those remain immutable historical evidence.

| ID | Observed failure | Mandatory prevention / correction |
|---|---|---|
| DH-001 | `$rel:` in expandable PowerShell strings caused PS5.1 parse errors. | Use `-f` formatting or `${rel}`. Parse the entire `.ps1` with native PS5.1 AST before execution. |
| DH-002 | Over-escaped `\\s+` treated as literal backslash/s rather than whitespace. | Use exact .NET regex `\s+`; run native regex probe and tests against real sidecar text. |
| DH-003 | A predecessor receipt filename omitted `_L3_`; an auditor later regressed to the same wrong leaf. | Derive the exact filename from the pinned writer source. Test manifest AND runtime constant against the writer. Never hand-rename or fabricate a receipt. |
| DH-004 | Source/destination/temp/receipt path limits were checked late or manifest and runtime budgets disagreed. | One declared budget (default 220 chars); validate every full path—including temp, backup, receipt and rollback—before first write; test manifest/runtime agreement. |
| DH-005 | Rollback removed temporary files unconditionally. | Track transaction ownership and expected SHA/bytes. Remove only an exact matching owned postimage; preserve mismatches. |
| DH-006 | Receipt directory was created outside the transaction boundary. | Preflight receipt paths before mutation; directory/receipt lifecycle must be transaction-tracked. Never leave a partial install with no failure/transaction evidence. |
| DH-007 | Package, test and documentation inventories drifted; a launcher omitted the exact package ZIP variable. | Generate manifest from final staged inventory; compare exact expected member sets; test every launcher environment input/set/restore contract. |
| DH-008 | An optional Godot executable was made mandatory by a wrapper although the auditor accepted omission. | Preserve source schema optionality through every wrapper. Never invent a mandatory dependency. |
| DH-009 | Python `-c`/`py -3.13` argument quoting routed interpreter flags incorrectly. | Resolve concrete `python.exe`; pass arguments through a tested array/splat or tested process-argument serializer; test the child's received argv. |
| DH-010 | `unittest` stderr was treated as process failure under PowerShell 5.1. | Capture stdout/stderr separately with real process exit code. Apply the documented stderr contract; don't treat stderr alone as universal failure. |
| DH-011 | `File.Replace` with null backup path failed after staged tests and triggered rollback. | Do not use null backup. For exact replacement require a unique same-directory backup and pre/post/backup/restore hash tests; otherwise use ADD_ONLY. |
| DH-012 | Generic `List[object]` wrapped in `@(...)` caused PowerShell type mismatch while writing receipt. | Use real arrays or `.ToArray()` explicitly. Test JSON shape, cardinality and error path on target PS5.1. |
| DH-013 | CRLF redirected stdout failed strict multiline `$` patterns even though the value was correct. | Preserve raw logs; normalize a separate parsing copy or `.Trim()` a single token; test CRLF and LF. |
| DH-014 | Bootstrap was missing from test stage; 10 tests errored because the suite expected a root-level file. | Stage every exact fixture/bootstrap at the actual path expected by tests; validate stage inventory before running tests. |
| DH-015 | `Test-Path ... -or Test-Path ...` was parsed as duplicate parameter binding. | Parenthesize each command invocation: `((Test-Path ...) -or (Test-Path ...))`; regression test both operands. |
| DH-016 | Payload path was joined/probed before canonical containment and reparse-chain checks. | Canonicalize and prove containment before probing or reading any package member; validate every ancestor. |
| DH-017 | A generic root destination already existed and collided with user data. | Use versioned/project-scoped paths. Aggregate all collisions before transaction. Never rename/delete/adopt existing user files. |
| DH-018 | Compile/tests were run after a package had already been installed. | Run exact compile and focused suite in staging before installer invocation. No write can precede test PASS. |
| DH-019 | Operator continued manually after a `throw`; downstream PREPARE ran after install failure. | One phase per complete script invocation. Nonzero exit stops all dependent work. Preserve evidence and reconcile before any re-entry. |
| DH-020 | Separate console submissions of `if`, `elseif`, `else` caused invalid commands. | Compound control flow belongs in a complete `.ps1` invoked via `-File`; never provide continuation fragments. |
| DH-021 | Auditor expected a JSON wrapper/schema absent from the actual report. | Inspect real JSON; pin each report independently; assert its real root schema and fields. Never transfer one report's schema to another. |
| DH-022 | Historical service/resolver pins were treated as live after accepted source drift. | Current pins must come from an accepted current read-only receipt/audit. Preserve old-vs-current drift with no-auto-waiver; never copy old hashes forward blindly. |
| DH-023 | Rehearsal package was assumed to live under `package/payload`; actual ZIP layout differed. | Inspect actual ZIP member roots and validate exact package layout. Do not invent extraction paths or assume a wrapper folder. |
| DH-024 | A PowerShell optional argument was passed as an empty string; PS5.1 omitted it and Python argparse reported `expected one argument`. | Append optional CLI options only when nonblank. Validate received argv before invoking package logic. |
| DH-025 | A separate trailing command printed `PASS_INSTALLED` after Verify and Apply had both failed and rolled back. | No independent trailing PASS command. Success marker is emitted only inside a branch after exit code, receipts, postimages and all conditions pass. |
| DH-026 | An inbound-reference scanner stopped after the first match in a text file and undercounted references. | Scan every candidate occurrence in every eligible file; report all hits and distinct files. Never `break` after the first match when auditing the complete reference set. |
| DH-027 | A package builder's expected extraction path was wrong, causing a patcher to fail closed. | Build/patch tests must use the exact archive layout and test the patcher against the final package, not an imagined extracted tree. |
| DH-028 | A documentation or package report claimed target Windows validation not performed in the build environment. | Label local/static/sandbox results precisely. Target PS5.1 AST, target install, operator checkout and runtime evidence are separate. |
| DH-029 | A snapshot omitted long paths and stored media as inventory-only, but might be misread as a full mirror. | Record snapshot omissions/counts; inspect live checkout for omitted paths and media when relevant. Absence from ZIP is not proof of absence from checkout. |
| DH-030 | GUI-origin requirements were added to a CLI-first Smoke18 phase. | Read current operator intent and current authority. Smoke18 remains CLI-first; do not introduce GUI as a prerequisite. |
| DH-031 | A supporting exporter/ZIP or partial test result was described as a phase gate PASS. | Map every result to its exact gate. Artifact creation is not a gate unless the gate definition says so; keep execution, review and release layers separate. |
| DH-032 | A test assumed an implementation marker stayed in a source file after behavior moved to a shared validator. | Test observable architecture/behavior and delegation contract; update assertions when a valid refactor moves enforcement, without weakening semantic coverage. |

## 2026-11-29 harness-authoring incidents included

These are included because they occurred while preparing the preceding Smoke18 overlays and must not recur:

- Wrong assumed `package\payload` extraction path in a patcher: prevented by DH-023/DH-027.
- Empty optional `--approved-archive-sha256` passed during Verify: prevented by DH-024.
- Unconditional success lines after a failed Verify/Apply: prevented by DH-025.
- An early document reference scan reported one hit because it stopped after the first occurrence; the exhaustive scan found five references in one historical receipt: prevented by DH-026.
- Assistant asked for already available library files instead of recovering exact files from the Library: future work must search/reuse the existing exact file references before asking the operator to upload again.

## Incident handling rule

A new failure becomes a permanent lesson only after its exact cause, stage reached, write count, rollback outcome, preserved evidence, corrected control, and regression test are recorded. Do not label a suspected cause as root cause without evidence. Preserve original incident files unchanged.
