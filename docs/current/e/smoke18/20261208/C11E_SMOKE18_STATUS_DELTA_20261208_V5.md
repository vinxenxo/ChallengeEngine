# C11-E Smoke18 status delta V5.1 — 9 December 2026

## V4 terminal evidence preserved

`SMOKE18VISUALEDITMUSICV4_20261208T221917Z_7F09D631` completed with `PASS_V4_DOCUMENTATION_INSTALL_AND_SOURCE_AUDITS`.

- V4 added 15 documentation files ADD_ONLY; 0 replacements.
- Base harness 12/12 and protected anchors 2/2 pre/post.
- R1V L01–L05: 10/10 WAV assets, 5/5 byte-identical A/B pairs, 12/12 source pins.
- L06: explicit LOOP22 run-manifest/AV-report source link, native WAV A/B hash and RIFF header 2/2.
- LSEQ source manifest pins 6/6; font and D proposal pins 7/7.

## V5 first attempt — failed closed before installation

Run `SMOKE18LSEQEDITORIALV5_20261209T153405Z_3AFED837` passed native PS 5.1 ParseFile, Python 3.13.14 and package integrity, then stopped at `RUN_EVIDENCE_ROOT_AND_PACKAGE_TESTS`. Root cause: Python `unittest -v` emits progress on stderr; the V5 capture function merged native stderr with `2>&1` under script-wide PowerShell `ErrorActionPreference=Stop`. The first benign `... ok` line became a terminating PowerShell error. It was not a failed test.

Evidence ZIP SHA-256: `07757882192d4d65fe0f44959e6ba08a2ee967136822fbfb5a73062f82f07bc4` (479 bytes; contains failure receipt only). Receipt: `documentation_committed=false`; `added=0`; rollback was restricted to exact V5 postimages. No V5 docs were installed and no checkout audits began.

V5.1 fixes the capture helper locally: native stdout/stderr are collected while local ErrorActionPreference is `Continue`, the prior value is restored in `finally`, the combined output is logged, and the true process exit code governs the gate. The new incident record is added to the overlay.

## V5.1 target

- Add 18 documentation/prompt/handover files using ADD_ONLY (the original 17 plus this incident report).
- Revalidate base harness, two anchors and all V4 installed docs/receipt.
- Run package unit tests and self-checks with reliable stdout/stderr capture.
- Inspect 3,990 LSEQ source PNG paths and PNG signature/IHDR/required-chunk framing without IDAT reads, pixel decode or full-PNG SHA.
- Rehash the 14 D/editorial/bridge/font/region-policy pins pre/post and run existing D9.11 contract tests.

## Governance unchanged

`E6_ACCEPTED=0/18`; `Matrix_V4=CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
