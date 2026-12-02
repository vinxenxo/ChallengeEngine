# Iteration compliance record — Challenge visual consumer V1.5.0 — 2026-12-02

## Package contents

16 ADD_ONLY payloads: new D-owned PREPARE_ONLY helper and tests; current authority, roadmap, index, phase ledger and executor-gap matrix; visual consumer contract plus contract/sample schemas; compliance record, README, first/master/next-window prompts and direct-install contract. Installer is a separately declared ZIP member and is not an active-checkout payload.

## Source and governance pins

24 protected live source pins are embedded in the helper and overlay manifest. They include C11-C freeze, D4.8 V2, AGENTS/CONTINUE, the live Challenge D consumer and its adapter, presentation/typography dependencies, Matrix V4, family fixture, D3 metadata contracts and the V1.4.2 helper. Pins are not rewritten to match a different target: a mismatch blocks Verify.

## Static validation

- `py_compile`: PASS.
- Focused unit test suite: 15/15 PASS, Python 3.13.5/Linux.
- Package ZIP member/size/hash/path/manifest checks: performed by package builder.
- 24 protected source file identities: checked against the verified 2026-12-01 11:01 read-only snapshot while building.
- Native PowerShell 5.1 AST: NOT RUN in this build environment. The installer self-parses with PowerShell's native `Parser.ParseFile` when `Verify` is run on the Windows target.
- Live active-checkout Verify: NOT RUN by package builder.
- V1.5.0 helper integration run against the operator's latest live V2 output: NOT RUN here; that run's full output tree is on the operator's Windows checkout, not in this package workspace.

## Operation boundaries

Installer supports only `Verify`, `Apply`, and owned-postimage `Rollback` against the exact active checkout root. Verify writes a preflight receipt and sidecar only outside the checkout. Apply is ADD_ONLY to 16 new paths after an exact matching preflight receipt and approval string. No checkout clone, mirror, stage, full copy, Robocopy or extraction is used or allowed. Max absolute path budget: 220 characters.

The helper reads only existing inputs and writes contract/report/receipt JSON plus sidecars in its dedicated test evidence subtree. It has no subprocess, Godot, renderer, FFmpeg, FFprobe, audio, mux, encoder, media or dispatch path.

## Known limits

The package does not prove a viewport pixel, screenshot, pixel hash, QImage composition or human visual review. It does not create a six-selector media orchestrator. Each future consumer process accepts one envelope. Native CTA owner total remains unresolved until it is measured by a distinct future run. A separate exact one-shot authorization is mandatory for any Godot visual readback; the old G2 authorization is consumed.

Global status remains `E6_ACCEPTED=0/18`, Matrix V4 unfrozen, G3b incomplete, G4 blocked, G5 not authorized and release authority NONE.
