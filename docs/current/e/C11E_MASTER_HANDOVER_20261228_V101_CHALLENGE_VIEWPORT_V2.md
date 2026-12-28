# C11E Master Handover V101 — Challenge Viewport Capture V2

**Fecha:** 28-12-2026  
**Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Baseline:** snapshot 2026-12-23 SHA `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`.

## Evidencia nueva

- H4 Challenge live static audit Windows: 19/19 source pins, 8/8 Python AST, 12/12 source assertions, 18/18 semantic assertions, receipt SHA `1e654aa1fa1e0b605543caa6bef9dfce0bafbd021e9333555eb6cbbaea2db2b2`; zero project writes/runtime/media.
- H4 closeout documentation runner: six new docs, four protected pins PASS, zero code/runtime/media writes as reported by operator.
- Viewport Capture V1: operator Windows Python 3.13.14 10/10 tests, 5/5 payload/inventory, 27/27 pins. Historical V1 pass remains valid as static structure only. It omitted `--c11e-editorial-envelope`, so do not use as complete visual route.
- V2 candidate: six payloads, 13/13 tests with builder Python 3.13.5; `PAYLOAD_HASHES=6/6`, inventory 6/6, 33/33 pins on synthetic reconstructed tree, six ADD_ONLY new, zero reused/replaced, ZIP CRC PASS. ZIP SHA `45e61243df0f49cf7b113f1c8788dac77a5af3e6129e8b2778dc1cb14ff46c79`. La validación del operador Windows Python 3.13.14 contra el checkout activo sigue pendiente.

## V2 corrections

V2 makes config, D envelope and capture manifest args mandatory exactly once; verifies file SHA values; binds intent and family binding hashes; requires E1 V2 viewport binding schema and single E1 process owner with OS inter-process exclusive lock; requires live D consumer enabled and one mount covering all frames; rejects unresolved `player_name` and `challenge_label` geometry.

The observer now also requires an external TEST_ONLY one-shot authorization, its exact E1 consumption receipt created before process start, and a D4.8 TEST_ONLY resolution SHA. This permission is distinct from the sealed E1 intent and does not change `family_adapter.status=NOT_CONNECTED_E1`, `execution_boundary.dispatch_authorized=false`, or `release_authority=NONE`. E1 must enforce single consumption under the OS inter-process lock; the observer is not the process owner.

## Proven blockers

- The six R4.3 D envelopes all mark `player_name` and `challenge_label` as `BLOCKED_GEOMETRY_UNRESOLVED`. V2 refuses them until geometry is resolved.
- R4.3 launcher remains Movie Maker/AVI/30fps candidate; do not use it for this route or adopt `2*k`.
- Installed E1 `0.5.0-E1B1` remains PREPARE_ONLY and binding V1 still points to old PowerShell launcher.
- GUI Challenge path still creates QProcess for PowerShell legacy route. CLI has no approved Challenge capture dispatcher.
- No coordinated E1+GUI+CLI+binding viewport successor exists. Do not add a parallel QProcess or dispatcher.

## Architecture decision

Main.tscn remains sole game scene; GeneradorMaestro.gd and the existing timeline remain sole simulation/render/temporal truth. The observer only reads Root Viewport after `frame_post_draw`. One sequence per selector: 540/600/900/420/540/600 = 3,600 native frames @60fps; no downsample, MovieWriter, audio, PCM, FFmpeg, FFprobe or mux.

E1 must become the only child-process lifecycle owner in a coordinated successor. GUI and CLI delegate and query state; they do not create or kill Godot. OS inter-process lock, concurrency 1, six sequential selector processes. H2 V1 unchanged.

## Next steps

1. Validate V2 ZIP SHA/sidecar in Downloads; extract to fresh directory outside project; run 13 tests using pinned Python 3.13.14; run V2 source/payload/destination validator against active checkout. Expected 33/33. Stop on any drift.
2. Resolve D geometry for all six envelopes; reissue hash-bound D envelopes with required field dispositions ready.
3. Implement H1 R4.4 PREPARE_ONLY and E1 binding V2; neither imports R4.3 PowerShell path nor emits 2*k/30fps.
4. Prepare one coordinated replacement candidate E1 service + GUI main.py + CLI + binding helper. E1 single lifecycle/process owner; GUI QProcess legacy path removed/guarded in the same successor; H2 V1 untouched.
5. Offline/synthetic tests and preflight only. No Godot process, capture, PNG, media or audio until distinct SHA-bound one-shot approval.

## Frozen / not reopened

C11C freeze, D4.8 V2, H2 V1, Matrix V5, accepted G4/306 PNG, accepted Loop/Drill source WAV and accepted prepare-only evidence remain protected. No Git. No C++, GDExtension, MSVC, SCons, Godot-cpp or MovieWriter extension.

`D9_RUNTIME=NOT_AUTHORIZED`; `G5=NOT_AUTHORIZED`; `E6=0/18`; `release_authority=NONE`.
