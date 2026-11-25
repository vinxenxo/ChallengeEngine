# C11-E master handover — V31 — 2026-11-25

## Authority and invariants

- Sole active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Evidence ZIPs are read-only.
- `GIT_CHECKS=SKIPPED; COMMITS=OPERATOR_MANAGED; SOURCE_FILE_PINS=ENFORCED`.
- C11-C 2.19.12 frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`, immutable. D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`, BLOCKED/unchanged. Never modify `AGENTS.md`, `CONTINUE.md` or `.continue/`.

## Accepted work

- E4A/B/C and E5 bounded closeouts remain accepted within declared scope. E4C 20/20.
- L4 frame-zero review accepted.
- LSEQV8 install/full-timebase sequence PASS: six selectors, 3,990 source PNG, 3,990 QImage composites, three Godot processes. Operator confirmed full-sequence visual review PASS. Do not rerun.
- Closeout overlay V2 install: 18 ADD_ONLY, 0 replace, 7/7 tests. Five protected baseline files plus C11-C/D4.8 hashes unchanged. Receipt SHA `b746ee991977ae0e21f10b5ae6ea38c774aa9e0fd92ef3ce274081f18ac1e8c2`.

## Current incident

- Exporter wrapper originally pinned the wrong SHA (`19cd9b...`) for its Python exporter. Pin-fix V1 prepared the one-literal correction and exact package lineage.
- Pin-fix V1 installer invoked verbose unittest directly. PowerShell 5.1 converted normal native stderr progress into NativeCommandError under Stop preference. The log printed one `... ok` test line but did not prove suite completion. The installer transaction begins after tests; no project writes occurred.
- Pin-fix V2 changes installer test invocation to Start-Process with separate temporary stdout/stderr files, verifies process ExitCode and requires 4/4 tests. It retains the same wrapper preimage, one-literal postimage, exporter pin and protected authorities.

## Next sequence

1. Install `C11E_LSEQ_EXPORTER_PIN_FIX_V2_20261125.zip` using a fresh temp extraction directory. Require AST PASS, 4/4 tests, 12 ADD_ONLY + one REPLACE_EXACT and protected hashes unchanged.
2. Run exporter once. It reads six receipts, twelve JSONL manifests, hashes/PTS/timebase/RGB24 metadata and PNG existence. It must not copy PNGs.
3. Reconcile Loop and retain unresolved colorimetry as UNDECLARED.
4. Read-only Challenge and Drill evidence reconciliation; do not rerun accepted E4 outputs. Prepare separate runtime policies/manifests.
5. Smoke18 remains 18 rows; do not accept any E6 row until all A/V and human-review predicates meet the current acceptance contract.

Renderer/dispatch/media OFF; E1 PREPARE_ONLY; E6 accepted 0; Smoke18 false; release authority NONE.
