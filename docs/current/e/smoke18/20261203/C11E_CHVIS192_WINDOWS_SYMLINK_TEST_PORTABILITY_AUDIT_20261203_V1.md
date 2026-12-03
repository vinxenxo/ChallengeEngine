# CHVIS192 Windows symlink test portability audit — 2026-12-03

## Evidence

The operator-supplied CHVIS191 stderr log records `Ran 58 tests`, 57 `ok`, and one `ERROR` in `test_upstream_run_loader_rejects_symlink_run_directory`. `Path.symlink_to` raises `OSError: [WinError 1314]` before `H.load_unique_upstream_run` is called. Thus the product's symlink/reparse rejection behavior was not evaluated by that test on this workstation. The external CHVIS191 unit-test guard is consumed; the helper guard was never created.

## Corrective design

CHVIS192 adds a unique test module. The test creates a normal temporary run directory and supplies controlled `lstat` metadata for that directory in two cases: (1) `stat.S_IFLNK`; (2) directory mode plus `st_file_attributes=0x400`, which is the Windows reparse-point bit. It invokes the real helper loader and requires `RouteError` with the exact `CHVIS180_RUN_DIRECTORY_REPARSE_OR_SYMLINK_FORBIDDEN` reason in both cases. This tests the decision branch without requiring the OS to create a real symlink. It does not change helper code or Windows security configuration.

## Acceptance criteria

- 58 test methods in the versioned test module.
- New test passes on both symlink metadata and Windows reparse metadata cases.
- Full suite produces exit code 0, `Ran 58 tests`, `OK`; skips are not accepted.
- New test module installed by ADD_ONLY; original test module remains unchanged.
- PREPARE_ONLY helper guard is created only after full test PASS.
- Helper outputs exactly 18 descriptors and 18 pending authorization requests with linked hashes/sidecars.
- No Godot, QImage, pixel runtime, audio, media, FFmpeg/FFprobe, mux, encode or dispatch.

## Audit boundary

The build-time replay uses the packaged pinned helper and executes all 58 tests in the build environment. This is not a native Windows PowerShell 5.1 AST or active-checkout install rehearsal. The actual Windows runner must perform the live 24-pin/10-destination preflight and native PS5.1 AST before Apply. No claim is made that the active checkout was inspected or modified by this build.
