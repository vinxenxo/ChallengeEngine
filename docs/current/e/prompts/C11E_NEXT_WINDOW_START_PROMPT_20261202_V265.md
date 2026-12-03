# C11-E next-window start prompt — V265 — 2026-12-02

Continue from the V1.7.1 read-only install audit PASS and the diagnosed helper defect. Use only `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Work in Spanish. Do not repeat closed evidence, run Git/HEAD/status/branch, clone/stage/copy checkout, or extract an archive into the checkout. PowerShell 5.1 AST is required.

## Exact V1.7.1 disposition

- Direct ADD_ONLY install: 18/18 added, plan/receipt/postimage audit PASS, protected pins 24/24.
- 31/31 unit tests PASS.
- Helper exit 2: tuple/API positional order bug. Pin rows were `(path, bytes, SHA)` but calls used `(path, SHA, bytes)` at route precheck for both groups and route post-write check. It failed before internal marker or output evidence. External helper guard consumed; do not rerun.
- D1.1 is not shown to have drifted. Snapshot says 2260 bytes / SHA `7060e72c6b32c31a3f1eb9f7bd242e9dbb3c792aecc2728f67ee86403af06e84`. All 16 route source pins match that snapshot.

## V1.7.2 action

The new overlay adds helper `_prepare_only_v2.py`, its 33-test module, a versioned copy of the unchanged draft policy, and 15 current docs/source/prompt/readme payloads. New helper output root is `artifacts/tests/c11e/e6_challenge_visual_runtime_route_prepare_only_v2`; marker is `PREPARE_ONLY_CONSUMPTION_MARKER_V2.json`.

Run `AUDIT_INSTALL_AND_RUN_C11E_CHVIS172_PREPARE_ONLY_V1_20261202.ps1 -Apply -RunHelper` from Windows PowerShell 5.1. The script rehashes ZIP and installer sidecars/members, runs the installer Verify (24 pins/18 destinations), then applies ADD_ONLY directly to the single active checkout only under the explicit `-Apply` switch. It then audits the plan/receipt/preflight links, 18 exact postimages and 24 pins; creates one-shot external test/helper guards; runs 33 tests once; then runs the V2 helper once. Use Python 3.13. Preserve external logs/guards. Do not rerun after a guard is consumed.

A V1.7.2 helper PASS is static PREPARE_ONLY only; it does not authorize runtime, pixels, Godot, QImage, audio or media.

## After helper PASS

Design the D-owned successor consumer/coordinator. Resolve true D9.9 visibility windows and geometry before runtime; do not alias `hook/reveal/cta` to universal editorial fields. Keep `player_name`/`challenge_label` not drawn until geometry is approved; language metadata-only. Do not repeat G2, V1.6.0 geometry, LSEQ, Drill full-frame tests, audio readback or human reviews. Challenge fresh A/V still required for CH001/002/005/006/007. Drill uses current assets, no regeneration. Loop waits for explicit branch/colorimetry/resampler inputs.

State remains `E6_ACCEPTED=0/18`, `G4=BLOCKED`, `G5=NOT_AUTHORIZED`, `release_authority=NONE`.
