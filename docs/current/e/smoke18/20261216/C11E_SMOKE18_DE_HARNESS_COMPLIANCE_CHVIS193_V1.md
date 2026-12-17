# D+E iteration compliance — CHVIS193 successor prepare-only V1

Date: 2026-12-16. Status: `PREPARE_ONLY_PACKAGE_BUILT; TARGET_WINDOWS_VALIDATION_PENDING`.

## Active authority / paths

- Active checkout expected: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. No full checkout clone, no staging copy, no unzip-over-checkout.
- Apply profile: `ACTIVE_CHECKOUT_DIRECT_TWO_PASS`, with the same ZIP/installer on the same active checkout.
- Read-only reference snapshot: `ChallengeEngineV01_STATELESS_AI_WORK_20261214_210514_941_25490e5e.zip`, 72,255,294 bytes, SHA-256 `8705c58e28dd361f4d5ef2f45df6f6b124ef32ae4302a3efb1d5604b17bf1dca`; not extracted over checkout and not treated as active checkout.
- D+E harness manifest baseline: `71b18845426009eaeb07ad2360b1bd4ecedcb68d86fecd76ac7b0d980bcceefbc0e`; files 00–08 read. The harness's older rehearsal-copy note is superseded for this iteration by the operator's explicit active-checkout two-pass direction.
- PS 5.1 AST, active checkout source pins and protected anchor readbacks are NOT run from this build environment; the installer must validate them on Windows before any write.

## Evidence reviewed

- CHVIS192 G4 incident archive: `e6_g4_smoke18_visual_v7_and_control.zip`; SHA-256 `454e305e440d71befd49806d2a195fe7042fb317d72bbea5398903fcda09ba3d`; member count 10.
- CHVIS192 failed G4 manifest: `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`.
- CHVIS192 failure: `GODOT_EXIT_NONZERO:1:2`; `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `same_run_retry=PROHIBITED`; 0 completed stages.
- CHVIS192 authorized Apply V2 receipt SHA: `4d5cd991d2893cb709f8acbd46c8a063281fb579dfed31754658f9bf48636475`; journal SHA: `e78dd04f35fc02c86beada355bbb40d818e922ec6e4d1d60ba0bdb35d0dfb083`; transaction committed, 63 new payloads.
- Immutable anchors expected: C11C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 policy V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- 32 live source pins will be checked against the active checkout by the installer.

## CHVIS193 changes

- New controller/scene/runner and random 128-bit run ID `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`.
- Typed Godot identity: `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`, Git prefix `a13da4feb`, full executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. `Engine.get_version_info().string` is diagnostic only.
- New tests cover accepted typed identity, wrong/missing components, hash and binary pin, and prohibit the earlier string/banner comparison.
- 18 P13 records bind to fresh candidate, descriptor, controller, scene, plan and argv hashes; `runtime_authorized=false`.
- P14 final one-shot approval is deliberately pending; no final manifest, activation binding, runtime authorization file or output root is packaged.

## D+E controls

- ZIP member set, CRC, package manifest SHA and all payload SHA-256 are checked by installer before writes.
- Source pins: 32; protected anchors: 2; exact ADD_ONLY path plan.
- Max absolute path target: 220 characters. Installer temp-name map uses short deterministic temp files.
- Transaction: durable precommit journal; create-new + flush + SHA; same-directory atomic move; rollback removes only exact postimages.
- Negative controls and PS5.1 parser are required operator-side; no unsupported PASS claimed here.
- Two Apply passes must run directly on active checkout; second pass expected `ADD_ONLY_NEW_FILES=0`, `IDENTICAL_FILES_UNCHANGED=N`.

## No runtime actions

`GODOT_LAUNCHED=0` in build environment; `QIMAGE=0`; `FFMPEG=0`; `AUDIO=0`; no render/media/audio/mux/encode/FFprobe/D3/dispatch/G5/release.

## Exit conditions before G4

1. Windows PS 5.1 `ValidateOnly` returns the exact no-write PASS.
2. Apply pass 1 and pass 2 pass on the same active checkout.
3. New bundle and installer contract tests pass.
4. P13 preflight returns 18/18 with runtime held.
5. Headless identity probe passes on the exact pinned Godot executable.
6. New P14 one-shot approval is explicitly received and bound to the exact final G4 manifest SHA.
