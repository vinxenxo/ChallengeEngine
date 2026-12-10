# V5 runner incident — Windows PowerShell 5.1 native stderr capture

**Date:** 9 December 2026  
**Run:** `SMOKE18LSEQEDITORIALV5_20261209T153405Z_3AFED837`  
**Disposition:** `FAILED_CLOSED_BEFORE_DOCUMENTATION_COMMIT`

## Observed evidence

- Native Windows PowerShell 5.1 `Parser.ParseFile`: PASS.
- Python 3.13.14: PASS.
- Package integrity: PASS, 42 payloads.
- Failure stage: `RUN_EVIDENCE_ROOT_AND_PACKAGE_TESTS`.
- `documentation_committed=false`; `added=0`; rollback scope `ONLY_EXACT_V5_POSTIMAGES`.
- The 479-byte run archive contains only `FAILURE_RECEIPT_V1.json`; its SHA-256 is `07757882192d4d65fe0f44959e6ba08a2ee967136822fbfb5a73062f82f07bc4`.

## Root cause

Python `unittest -v` writes its progress stream to stderr, not stdout. The V5 helper merged native stderr with `2>&1` while the PowerShell script-wide `$ErrorActionPreference` was `Stop`. Under Windows PowerShell 5.1, the first merged native stderr record (`test_absolute_path_rejected ... ok`) was promoted to a terminating PowerShell error. It was not a failing unit test. The captured function aborted before writing its combined test log, which is why the failure receipt retained that first benign line as its error text.

This interpretation is corroborated by the archived package: the failure receipt reports that same `... ok` line, while the same 39-test suite passes under Python in the build environment and the V5 package test source itself is intact.

## V5.1 correction

`Invoke-PythonCaptured` now sets a function-local `$ErrorActionPreference='Continue'` only around the native Python invocation and restores the previous local value in `finally`. It still merges stderr/stdout, writes the complete combined log, and returns the native process exit code. The script-wide `Stop` policy remains unchanged for PowerShell operations.

Three regression tests assert the local preference override, `finally` restoration and 18-file ADD_ONLY incident-document target. The target-host execution must then show the final unittest summary and `FOCUSED_TESTS=PASS` before any documentation installation begins.

## Scope and governance

V5 did not install its documentation and did not begin checkout source audits. V5.1 reuses the same six-row PNG/header and D-editorial read-only audit design, adding one incident document to the 17-document overlay. Installation remains ADD_ONLY. No renderer, pixel decode, QImage, audio processing, Godot, FFmpeg/FFprobe, mux, dispatch or release authority is introduced.

`E6_ACCEPTED=0/18`; `Matrix_V4=CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
