# C11-E Master Handover V39 — 2026-11-26

## Authority / operating method

Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; never extract evidence ZIPs over it. Windows PowerShell 5.1, Python 3.13.14, Godot 4.7.1 Mono. `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`. C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` immutable. Do not modify AGENTS.md, CONTINUE.md or `.continue/`.

## Current accepted gates

E4A/B/C accepted (E4C 20/20); E5 PASS_CLOSED_TEST_ONLY; Loop LSEQ full-timebase/review 6/6; Drill E4C six accepted A/V rows; Challenge static 18 envelopes/117 vectors/9 route dependencies. Do not rerun/regenerate accepted evidence without concrete regression.

## E6 current state

Runtime `E6CHALLENGERB_20261126T124713Z_DC4CA2DC`: editor import PASS; first `CHALLENGE_001_A` failed because five empty byte arrays reached `HashingContext.update()`. The envelope hashes are valid. Surgical source postimage is `c0fb83b941f0e2f4d69714cf34dcdd9d791ef7652ca66d23b68c47ca180638dc`; nonempty hashing and every field hash comparison remain intact.

V1 installer failed before writes due V232 ADD_ONLY collision. V2 staged nine regressions, then failed on `File.Replace` with `$null` backup path. The Consumer remains at preimage; V2 catch attempts rollback of the 16 exact ADD_ONLY writes, but a per-file rollback audit was not supplied. PREPARE `E6CDPREP_20261126T153314Z_FC3795F6` nevertheless ran after the install failure, used the preimage, and is retired. Never approve its policy or manifest `fe585fe6...`.

V3 package fixes the transaction with a unique same-directory backup and explicit restore/verify. **Use only `RUN_INSTALL_AND_PREPARE.ps1`**. It checks installer exit/receipt/source SHA, then executes fresh PREPARE_ONLY once and verifies manifest pins 12/12 including the Consumer postimage. Any install failure terminates the wrapper before PREPARE.

## Launch boundary after fresh PREPARE

Use only the newly emitted policy/manifest/report/receipt/ZIP and hashes. Build exact-hash approvals and a new one-shot TEST_ONLY authorization. The old authorization `CHALAUTH_20261126T124709Z_22DD98C1` is consumed permanently. Runtime is exactly one editor import +18 sequential Challenge no-media probes, max concurrency one, 300 seconds/process, stop first failure; validate actual child exit, report, receipt, logs and evidence ZIP.

## Destination

Smoke18 remains exactly 18 top-level rows: 6 Challenge / 6 Loop / 6 Drill; A/B/C Challenge are nested. After Challenge: G0 Loop compact evidence export, G1 Drill reuse qualification (no E4C rerun/media rehash), freeze exact matrix, separately authorize Smoke18 A/V. E7 99 provisional; CH_008/009 held 11s vs 12s; E8 later.

## Locks

E1 PREPARE_ONLY; renderer OFF; dispatch/media OFF; D9.10 PREPARE_ONLY; D9.14/D9.16 BLOCKED; D9.17 BLOCKED_NO_GO; D10 BLOCKED_FOR_PROMOTION; E6 accepted 0; Smoke18 false; release authority NONE. No sixth module, parallel Producer, binder or bypass.
