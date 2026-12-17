# CHVIS194 — runner pin-guard correction and handover

Date: 2026-12-17
Status: **runner correction packaged; active-checkout preflight still required; one-shot remains unconsumed**.

## Verified checkpoint

- CHVIS193 remains preserved as a failed, consumed one-shot. Its first failure was the P13 authorization token's Windows backslash versus the controller's normalized forward-slash root.
- CHVIS194 replaced that defect: P13 canonical tokens match 18/18. The operator's active checkout installed the 168-file CHVIS194 successor overlay twice: pass 1 added 168; pass 2 found 168 identical.
- The active checkout's runner, controller, and scene SHA-256 values matched the V1 CHVIS194 P14/plan values exactly:
  - runner V1: `3bd5b2648f99082a9ff699c37c9f491e5d4e35813e697a3cb49a6172010bbdb9`
  - controller: `6a6529bd7b5bee6513e6c4806d91e1bfd8d9753a782df3407aa5c7812c4cfa68`
  - scene: `61d3d7f93caa62244a18abf0bd5809ef2d5c9a3910975a13674907be3e6b3065`
- The V9 final manifest has both historical `chvis193_controller_sha256` / `chvis193_scene_sha256` fields and current `controller_sha256` / `scene_sha256` fields. Runner V1 incorrectly compared the CHVIS194 files to the historical CHVIS193 fields at its former lines 917–918. This was a runner guard defect, not a live-file or installation mismatch.

## Correction

- Runner V2 compares CHVIS194 controller and scene files to `challenge.controller_sha256` and `challenge.scene_sha256`.
- Historical `chvis193_*` hashes remain unchanged as predecessor audit pins.
- V1 runner, V1 final manifest, V1 P14 receipt and V1 activation binding remain untouched. V2 adds new runner, final manifest, P14 receipt and activation binding, with refreshed SHA-256 links. P13's 18 candidates, 18 individual approvals, descriptors, plan, scenario inputs and scope are unchanged.
- P14 approval ID and one-shot scope remain the same; only the runner and manifest binding identities are re-bound. No Godot, QImage, FFmpeg, audio, output generation or one-shot marker creation is performed by the correction package.

## Exact next step

1. Run the V2 ADD_ONLY materializer `--validate-only` from the active checkout.
2. Apply it twice; require first pass ADD_ONLY and second pass IDENTICAL.
3. Run only `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis194_v2.py --project-root <active checkout> --preflight-only`.
4. Stop after preflight. Do not use `--execute` until that preflight is `PASS`.

Do not rerun G0–G3, D-only V3, Loop, Drill or previously accepted audits. Do not retry CHVIS193. Preserve protected C11-C and D4.8 anchors, existing WAV bytes, and the approved visual-only scope: 18 rows, 8,370 compositions, 306 review PNGs, serial CHALLENGE → LOOP → DRILL, STOP_FIRST_FAILURE, no G5/audio/mux/encode/FFprobe/dispatch/release.

## Immutable protected anchors

- `release/C11C_FREEZE_PACKAGE_MANIFEST.json`: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`
- `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json`: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`
