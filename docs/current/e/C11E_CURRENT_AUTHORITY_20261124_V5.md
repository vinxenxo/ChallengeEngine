# C11-E current authority — V5, 2026-11-24

## Current checkpoint

- L4 visual review closeout: **PASS 6/6**. The operator accepted all six QImage frame-zero compositions. L4OK V3 installed 22/22 add-only; no replacement; C11-C and D4.8 unchanged. Do not repeat the accepted L4 review or evidence rehash absent regression.
- Loop Source Closure V2 remains historical 116 PASS / 2 PENDING / 0 FAIL; `L2_ready=false`; `colorimetry_complete=false`. Preserve its receipt.
- LSEQV1 installer attempt stopped before writes on the first Python unittest stderr line under Windows PowerShell 5.1 `ErrorActionPreference=Stop`; no test result was adjudicated by that attempt.
- LSEQV2 passed package validation, protected pins, and PS1 AST checks. The user's captured log shows all 37 tests `ok`, `Ran 37 tests`, and `OK`, with process exit code 0. V2 nevertheless rejected it because the test-summary regex contained an actual U+0008 BACKSPACE control character after `tests?`, instead of the intended regex word boundary. This was a package parser defect, not a Python test failure and not a source/test regression. V2 stopped before destination preflight/write; no LSEQV2 payload or receipt was installed.
- LSEQV3 corrects the summary parser, adds explicit anchored `Ran 39 tests` and `OK` checks, adds regression tests for the control-character defect and receipt consistency, and writes a distinct installation V3 receipt. The sequence consumer, policy and runtime scope are unchanged.

## Immediate operation

Use a fresh extraction directory `%TEMP%\LSEQV3` and install `LSEQV3.zip` with its own `I.ps1`. Require Windows PowerShell 5.1 self-AST, exact package hashes, six protected anchors, AST checks for all three packaged PS1 files, 39/39 Python tests, exact summary recognition and add-only destination postimages. If it fails, stop and preserve complete output; do not invoke the authorization gate or sequence runner.

After successful installation, review the unarmed policy and execution manifest. Separate exact-hash approvals, operator identity and final consent are required before the sequence runner. Installation grants no runtime authority.

## Sequence scope

Six Loop selectors; 3,990 source PNG frames and 3,990 D-owned QImage composite PNG frames; 30 fps; time base `1/15360`; PTS step 512; maximum two Godot processes. Use existing C11-C scenes, family renderers and shared editorial layer, driven by integer frame index. Reproduce all six accepted L4 frame-zero RGB24 hashes exactly. At least 32 GiB free is required.

No historical MP4 decode, FFmpeg, FFprobe, audio, mux, MP4 creation, dispatch, BatchId, Smoke18 acceptance, renderer promotion or release. Colorimetry remains UNDECLARED; no transform is claimed.

## Protected authority

- C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`, 796,318 bytes, immutable.
- D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`, 12,996 bytes, BLOCKED / immutable.
- QImage module SHA `850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1`, 6,483 bytes, unchanged.
- L4 visual acceptance SHA `140ff35c3aaa90c4995751700b93490a5f51bbd6cd5f2ae7bc5ebbea932c18e3`, frame-zero scope only.

`renderer=OFF`; `dispatch/media=OFF`; `D9.10=PREPARE_ONLY`; `D9.14/D9.16=BLOCKED`; `D9.17=BLOCKED_NO_GO`; `D10=BLOCKED_FOR_PROMOTION`; `E6_ACCEPTED=0`; `SMOKE18=FALSE`; `release_authority=NONE`.

## Operator workflow invariants

Active checkout only. Evidence ZIPs are reference artifacts, never extracted over checkout. `GIT_CHECKS=SKIPPED`; `COMMITS=OPERATOR_MANAGED`; source SHA-256 pins enforced. Windows PowerShell 5.1; Python 3.13.14; PySide6 6.11.2. Do not repeat accepted gates absent concrete regression.
