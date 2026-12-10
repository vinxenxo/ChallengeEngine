# D+E harness compliance record — V5 LSEQ source and editorial window

**Iteration:** `C11E-SMOKE18-LSEQ-SOURCE-AND-EDITORIAL-WINDOW-V5-20261208`  
**Status before operator run:** `PACKAGE_PREPARED_NOT_RUN`  
**Task:** `READ_ONLY_SOURCE_AUDIT + ADD_ONLY_DOCUMENTATION`

## Required operator evidence

- Native PowerShell 5.1; script parsed with `System.Management.Automation.Language.Parser::ParseFile`.
- Python exactly 3.13.14; `PYTHONDONTWRITEBYTECODE=1`; `-B` on every Python invocation.
- Bundle manifest and all payload SHA/byte rows PASS.
- Existing V4 install payloads verified; base harness 12/12 and exactly two protected anchors 2/2 pre/post.
- V5 documentation installed ADD_ONLY; `ADDED=15`, `IDENTICAL_SKIPPED=0`, `REPLACED=0` is expected for a clean baseline.
- Six LSEQ source manifests PASS; target frame count `3,990`; PNG signature/IHDR/IDAT/IEND header inventory `3,990/3,990` expected.
- D9.11 proposal contract tests pass; pinned D bridge/editorial sources 14/14 pre/post.
- Run ZIP and sidecars stored under Downloads; installation and audit reports stored under their run-specific paths.

## Evidence boundaries

The PNG audit reads file metadata and small PNG chunk headers, but does not read IDAT payloads, decode pixels, recompute RGB24 pixel hashes, or produce images. D field windows are proposed review metadata only. Music provenance for all six Loop rows is now cross-linked by the V4 R1V and separate L06 audits, but no new audio review, decode, mix, encode or mux occurs in V5.

## Final status fields to carry forward

`E6_ACCEPTED=0/18`; `Matrix_V4=CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
