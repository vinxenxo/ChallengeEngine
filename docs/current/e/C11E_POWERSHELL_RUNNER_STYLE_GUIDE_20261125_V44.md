# C11-E PowerShell Runner Style Guide V44 — 2026-11-25

V44 retains the previous PowerShell 5.1 rules and codifies the LSEQ exporter pin-fix and Challenge/Drill preparation incidents.

## PowerShell 5.1 and AST

- Use Windows PowerShell 5.1 syntax, not PS7-only operators or APIs.
- Parse installer, approval gate and runner with `System.Management.Automation.Language.Parser::ParseFile`; stop before writes/processes on any AST error.
- Avoid `$Args` as a local variable because it collides with PowerShell's automatic `$args`; use `$PythonArgs`, `$GodotArgs` or a specific name.

## Native subprocesses

- For Python/Godot subprocesses that may emit stderr, capture stdout and stderr into distinct files using `Start-Process -Wait -PassThru -RedirectStandardOutput -RedirectStandardError`.
- Judge only the actual child `ExitCode` plus separately defined semantic checks. Do not let normal `unittest -v` stderr become a PowerShell terminating error.
- Preserve both logs on failure. Never use a second attempt to consume an existing one-shot authorization.

## Pin and manifest discipline

- Cross-check every wrapper's expected child hash against the package manifest's actual file hash as a regression test.
- Never hard-code malformed or truncated SHA literals. Require 64 lowercase hexadecimal characters and exact preimage/sidecar.
- A manifest may bind its own SHA externally in an authorization record; do not embed a self-referential manifest digest inside itself.
- Validate exact full argv, executable path/version/size/SHA, process counts, timeout, output allowlists and every input hash before creating authorization.

## Transaction and protected files

- Use ADD_ONLY unless an exact, hash-bound REPLACE_EXACT operation is indispensable.
- Never add/replace `AGENTS.md`, `CONTINUE.md` or `.continue/` paths. Place new continuity guidance under versioned `docs/master-prompts/` or `prompts/` files.
- Capture and rehash protected root files plus C11-C/D4.8 before and after installation.
- Stage and test outside checkout; do not write until package, Python compile/tests, destinations and preimages all pass.

## Governance

No Git checks/status/HEAD/branch; operator-managed commits. C11-C and D4.8 immutable. Renderer/dispatch/media OFF absent separately approved bounded governance and one-shot authority. `E6_ACCEPTED=0` until frozen Smoke18 row predicates and operator review pass.
