# Windows PowerShell 5.1 — Mandatory Construction and Execution Rules (V1)

**Target:** Windows PowerShell 5.1 only, unless a separately approved branch policy says otherwise. Do not silently substitute PowerShell 7.

## 1. Parse before execution

- Every delivered `.ps1` bootstrap, installer, runner, rollback tool, maintenance tool, and test launcher must parse in the target Windows PowerShell 5.1 runtime with `System.Management.Automation.Language.Parser::ParseFile()` before it performs any mutation or launches a child process.
- The complete file must parse. A successful parse of a fragment or the build machine's PowerShell version is not target AST evidence.
- On non-Windows build hosts, report `TARGET_PS51_AST=NOT_EXECUTED`; never claim native AST PASS.
- Keep compound `if / elseif / else`, `try / catch / finally`, functions, and multiline arrays in a complete `.ps1` file invoked with `powershell.exe -NoProfile -ExecutionPolicy Bypass -File ...`. Do not send continuation fragments as separate console submissions.

## 2. Syntax and interpolation traps

- For variable names next to a colon, do not write an ambiguous expandable string such as `"$rel: ..."`. Use `('{0}: ...' -f $rel)` or `${rel}: ...`.
- Use PowerShell 5.1-compatible syntax. Do not use PowerShell 7-only null coalescing, null conditional, ternary, or other unverified syntax.
- Do not use `$args` as an ordinary variable; it is an automatic variable. Prefer names such as `$PythonArgs`, `$ChildArguments`, and `$ProcessResult`.
- In command argument mode, boolean operators must join completed expressions. Write `if ((Test-Path -LiteralPath $A) -or (Test-Path -LiteralPath $B))`, never `if (Test-Path -LiteralPath $A -or Test-Path -LiteralPath $B)`.
- Avoid generic collection conversion traps. Do not assume `@($genericList)` is safe in Windows PowerShell 5.1. Use a typed array or the collection's explicit `.ToArray()` and regression-test serialized cardinality.

## 3. Native argument construction

- Resolve the concrete executable path first (for example the installed Python 3.13 `python.exe`). Do not pass the Python Launcher selector `-3.13` to `python.exe`; that option belongs to `py.exe`.
- Prefer a structured argument array and splatting for direct invocation: `& $PythonExe $Helper @PythonArgs`.
- Add optional switches only when their values are nonblank. Never pass `--option` with an empty value. Windows PowerShell 5.1 may omit an empty native argument, leaving Python `argparse` with `--option: expected one argument`.
- Validate required values before constructing the argument list. For paths with spaces, use the exact API/quoting approach tested on Windows PowerShell 5.1; do not invent manual quote concatenation.
- A test must cover both the argument list actually received by the child and omitted optional values.

## 4. Child processes and exit codes

- When reliable stream capture is required, use `Start-Process -Wait -PassThru` with unique, real stdout and stderr file paths. Do not combine redirected streams with `-NoNewWindow` unless that exact combination has been separately target-tested.
- Capture `$Process.ExitCode` immediately after process completion, before `Get-Content`, `Write-Host`, hashing, or any other command.
- For direct native invocation, capture `$LASTEXITCODE` on the very next statement. Do not read it after another command. Do not use `$?` as the authoritative child exit code.
- Keep stdout and stderr distinct. Preserve both raw files and their SHA-256 values. Non-empty stderr alone is not automatically failure for tools whose normal output uses stderr; enforce the documented exit code and exact summary contract.
- If a child exits nonzero, stop. Do not proceed to hash outputs that may not exist, run the next gate, install, prepare, or create a success receipt.
- Print PASS only inside the branch after the real child exit, expected logs, exact result/count, and postconditions have all passed.

## 5. Text, regex and CRLF

- PowerShell regex strings are .NET regexes. For whitespace splitting use the literal pattern `\s+` once, e.g. `[regex]::Split($Text, '\s+')`; do not over-escape it as `\\s+`.
- Add a native PS5.1 probe and tests for parsing the exact sidecar form; don't rely on visual inspection of a console line.
- Redirected Windows output may be CRLF. Preserve raw stdout/stderr unchanged. For parsing, normalize a separate in-memory copy (`CRLF` to `LF`) or trim a single-value token before ordinal comparison. Do not mutate evidence logs.
- Prefer exact `KEY=value` line parsing over fragile multiline regexes. If regex is necessary, escape dynamic tokens and prove CRLF and LF cases.
- Never infer a value from a partial console transcript when the raw log is available.

## 6. Python / test-runner integration

- Use the exact configured Python interpreter path and record its full version. Do not use ambiguous `py.exe -3.13 -c ...` quoting as an ad-hoc substitute for a concrete executable.
- For Python tests whose unittest output is written to stderr, capture stdout/stderr to files and judge by actual exit code plus exact expected test summary. Do not let PowerShell's native stderr stream conversion create a false failure, but also never ignore a real nonzero exit.
- A success check must validate the exact test count, `OK`/expected summary, and exit code. The marker is emitted only after all conditions.
- Record `py_compile` and test suite results separately.

## 7. File operations and rollback

- Never call `[IO.File]::Replace(..., $null, ...)`. A replace requires a unique, non-null same-directory backup path, exact preimage verification, backup verification, restoration verification, and failure-injected rollback tests.
- For ADD_ONLY, use a same-directory temporary opened with `CreateNew`, write exact bytes, `Flush(true)`, verify size/SHA, then move atomically without overwrite.
- Remove a temporary, installed postimage, backup or directory only when it is demonstrably owned by the current transaction and still matches its expected exact postimage. Preserve mismatching or ambiguous content.
- Check the entire path/reparse chain before reading or writing a path. Canonicalize package member paths and prove containment before joining/probing/reading payload paths.
- Preflight every source, destination, temporary, backup, receipt and rollback path before the first mutation. No first-time path-budget check belongs inside the write loop.

## 8. Required PS5.1 regression fixtures

For every new PowerShell helper/launcher that uses these features, add focused tests for the applicable items: colon interpolation, regex split, optional native argument omission, spaces in paths, CRLF/LF parsing, immediate exit capture, stderr behavior, `Test-Path` boolean grouping, array/JSON cardinality, null backup refusal, long path budget, package containment, and exact owned-postimage rollback.
