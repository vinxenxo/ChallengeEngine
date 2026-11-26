# C11-E Installer Incident Register V85 — 2026-11-26

## Runtime incident: Challenge empty-value SHA

- Run `E6CHALLENGERB_20261126T124713Z_DC4CA2DC`; report SHA `52335fb6263aca8667fca4e09d8a9e5774da531d77a3e025171abfe271cf514b`; evidence ZIP SHA `3dec9c6c5a8e8da63560d9468e16873580e998f07fffb0857f4355562d8f363b`.
- Editor import PASS; first probe launched; five empty-buffer `HashingContext.update()` errors; 1/19 processes, 0/18 probes.
- Five empty envelope hashes are correct; source helper patch is limited to `_sha256_bytes()`.

## Installer incident V1: destination collision

- V1 SHA `eda0a0dde61a49520775b35a624526d73bb1d9246793b7c3f6917e116937344c`.
- Preflight reported `ADD_ONLY_COLLISION` at existing V232 authority document before staging/tests/writes. No V1 payload was installed.

## Installer incident V2: null backup path

- V2 SHA `17aa5dc95c7fd825d67bfefaac2cb646021791e512598b3536fd5e5958247a39`.
- Staged focused tests: 9/9 PASS. Transaction then failed at installer line 220: `[IO.File]::Replace($TempPath,$Row.destination,$null,$true)` with .NET `ArgumentException` “path format invalid”.
- The REPLACE_EXACT Consumer row is last after 16 ADD_ONLY rows. Catch attempts rollback of exact added postimages. Operator confirmed Consumer remained on preimage. The log did not provide an independent per-file rollback audit.
- The subsequent PREPARE `E6CDPREP_20261126T153314Z_FC3795F6` ran after install failure because the operator continued past interactive `throw` statements. It used the preimage; policy/manifest are retired and cannot be approved.

## Corrective control V3

- Non-null, unique same-directory backup path is passed to `File.Replace`.
- Installer verifies backup SHA/bytes against exact preimage; rollback restores backup and verifies restoration; success removes backup only after transaction/receipt verification.
- A single fail-fast wrapper checks child process exit, Consumer postimage and install receipt before launching PREPARE; then verifies fresh file hashes and 12 dependency pins. Any install error exits before PREPARE.
- The wrapper has line-based key extraction and never prints PASS after a failed child exit.

## Runner requirements carried forward

- PowerShell 5.1 AST all installers/wrappers/gates.
- Nested child process: `Start-Process -Wait -PassThru`, separate stdout/stderr, inspect actual `ExitCode`.
- A consumed one-shot authorization is terminal; never retry.
- No Git checks; operator-managed commits; source SHA pins enforced.
