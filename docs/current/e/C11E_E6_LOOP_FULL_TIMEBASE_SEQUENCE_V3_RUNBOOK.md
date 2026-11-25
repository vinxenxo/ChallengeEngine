# C11-E E6 Loop full-timebase sequence consumer — V3 runbook

**Date:** 2026-11-24. **State:** corrected installer candidate; Windows installation/runtime NOT YET REPORTED.

## V1/V2 installer incident adjudication

LSEQV1 stopped on native Python unittest stderr under PowerShell 5.1 `ErrorActionPreference=Stop`, before destination preflight and writes.

LSEQV2 passed its package hashes, six protected anchors and all three PS1 AST checks. The operator's complete Python log shows 37/37 tests `ok`, `Ran 37 tests`, `OK`, and process exit 0. V2 nevertheless rejected that successful run because its summary regex contained literal U+0008 BACKSPACE in place of the intended regex word-boundary metacharacter. This is a deterministic installer parser defect. The two `System.Management.Automation.RemoteException` markers in the captured text do not invalidate the adjacent unittest summary. V2 stopped before write; no V2 payload or receipt exists.

## V3 correction

V3 retains the narrow temporary `ErrorActionPreference=Continue` around the one native Python process, captures `$LASTEXITCODE` immediately and restores `Stop` in `finally`. It now recognizes the summary using anchored regexes for exactly `Ran 39 tests` and a standalone `OK` line. The source is checked for control-character absence by a dedicated regression test. Two new tests also verify parser correctness and that the installation receipt records 39/39 at the matching V3 path. The receipt is uniquely located at `artifacts/tests/c11e/e6_loop_full_timebase_sequence_v1/installation_v3/INSTALL_RECEIPT_V3.json`; neither V1 nor V2 receipt destinations are reused.

## Install procedure

1. Download `LSEQV3.zip` and `LSEQV3.zip.sha256`.
2. Extract only to a fresh short path such as `%TEMP%\LSEQV3`; never over the active checkout.
3. Run `I.ps1` from Windows PowerShell 5.1 with `ProjectRoot`, `PackageRoot` and Python 3.13.14 executable.
4. Require installer/package/manifest pins, all three PS1 ASTs, `FOCUSED_PYTHON_TESTS=PASS/39_OF_39`, destination preflight and `INSTALL_STATUS=PASS_ADD_ONLY`.
5. On any failure, preserve full output and stop. Do not run the policy gate or sequence runner.

## Sequence implementation unchanged

The D-owned consumer drives each of the six existing C11-C Loop scenes using integer frame index, existing family renderer `set_frame()` and shared editorial `apply_render_model()`. Six rows produce 3,990 source PNGs and 3,990 QImage composites at 30 fps, time base `1/15360`, PTS step 512. The first frame per selector must reproduce exact accepted L4 source and composite RGB24 hashes.

The source closure is 59 members and must match the active checkout before Godot. Maximum two Godot processes: one headless import and one non-headless Windows GL Compatibility capture with Dummy audio, matching the accepted L4 launch context. Minimum free space 32 GiB. Colorimetry remains UNDECLARED; no color transform is applied or inferred.

## Authorization and prohibited operations

Installation does not authorize capture. Review the unarmed policy and exact manifest, then separately use the exact-hash approval gate; that gate creates one-shot authorization only. Run the separate sequence runner only after operator approval. Do not reuse a consumed authorization.

No historic MP4 decode, FFmpeg, FFprobe, audio/music generation, mux, MP4, dispatch, BatchId, renderer promotion, Smoke18 execution/acceptance or release. C11-C/D4.8 remain unchanged and blocked as before.
