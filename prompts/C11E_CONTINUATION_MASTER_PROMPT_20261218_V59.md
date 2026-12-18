

---

## ACTUALIZACIÓN AUTORITATIVA — 17-12-2026 — CHVIS193 P14 aprobado y ligado

**Aprobación del operador:** “tienes mi autorización adelante”. Recibida como respuesta directa a la solicitud de autorización del único lanzamiento visual G4 CHVIS193 con el alcance SMOKE18_G4_VISUAL_ONLY descrito en el mensaje inmediatamente anterior. Fecha registrada: 2026-12-17 (sin inferir hora).

**Identidad de ejecución:** run `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`; P13 `18/18`; Godot `4.7.1.stable.mono.official`, versión estructurada `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`, Git `a13da4feb`, ejecutable SHA-256 `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El probe headless devolvió `CHVIS193_ENGINE_VERSION_PROBE=PASS`, exit 0. No se recompila caché .NET: el proyecto no contiene `.cs`, `.csproj`, `.sln` o `.slnx` y el controlador es GDScript.

**Instalación CHVIS193 ya cerrada:** instalador V3 corregido, `ValidateOnly=PASS`; Apply 1 `180` archivos nuevos con journal durable; Apply 2 `0` nuevos / `180` idénticos; preparación `12/12`, identidad `20/20`, runner `5/5`, contrato instalador `8/8`; P13 preflight `18/18`. El fallo anterior al invocar el test del instalador era únicamente la llamada `unittest` y quedó resuelto con harness Python auxiliar; no se repitieron las otras suites.

**P14:** recibo `P14_G4_OPERATOR_APPROVAL_RECEIPT_V2.json`, ID `P14-SMOKE18-G4-ONE-SHOT-20261216-CHVIS193`. Manifiesto final `G4_EXECUTION_MANIFEST_FINAL_V1.json`, SHA-256 `ef57318d3f2403f05a1c118098a0bdae902c2aefaea7dcd0f77f882749e2b5e4`. Binding `P14_FINAL_MANIFEST_BINDING_V2.json`, SHA-256 `2dca11ccc71190161c32571e8fd5aaa8ad3d2479179359aa30fd3638aeb92de5`. Recibo fuente P14 SHA-256 `2f209a2452052c4f58e8ebb5776c8fd615bf2e00eb06a7bec7956760ebdc302e`. La autorización es exclusiva para ese manifiesto y ese run; no hereda ni reabre CHVIS192.

**Alcance autorizado:** 18 filas superiores (6 Challenge, 6 Loop, 6 Drill); 18 procesos Godot windowed Challenge, 180 s por proceso; Loop LSEQ directo 3.990 composiciones; Drill FFmpeg video-only RGB24/QImage 4.380 composiciones; total 8.370 composiciones y 306 PNG de revisión; orden Challenge → Loop → Drill; concurrencia 1; `STOP_FIRST_FAILURE`; sin reintentos.

**Límites:** sin audio decode/generation/playback, sin mutación WAV, sin FFprobe, mux, encode, D3, dispatch, G5 ni release. La música familiar, semillas, identidad A/B/C y mapeo editorial se preservan como metadata/inputs; G5 solo después de la revisión humana. `E6_ACCEPTED=0/18` hasta la revisión humana de las 306 imágenes.

**Estado de runtime:** la autorización P14 está ligada, pero todavía no se ha consumido el one-shot. No hay `G4_ONE_SHOT_STARTED.json`, no hay runtime authorization requests, no hay outputs de G4. Ejecutar primero `--preflight-only`; únicamente con `G4_PREFLIGHT=PASS; P13=18/18; P14=BOUND; DONLY=12/12; TOOLCHAIN=PINS_MATCH`, ejecutar una sola vez `--execute`. Tras cualquier fallo que aparezca después de crear el marcador, preservar logs/estado y no reintentar ese run.


---

## Historical prior version



---

## ACTUALIZACIÓN V46 — 16-12-2026 — sucesor CHVIS193

**Último estado autoritativo:** CHVIS192 G4 consumió su one-shot y terminó `FAILED_STOP_FIRST_FAILURE_NO_RETRY` por `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `completed_stages=[]`, 0/18, 0 capturas aceptables, Loop/Drill sin iniciar. Su marcador y logs son inmutables. No reintentar CHVIS192.

**Decisión del operador:** crear un sucesor limpio CHVIS193; no reconstruir Smoke18 ni repetir auditorías aceptadas. El objetivo sigue siendo 18 filas, 306 PNG de revisión, revisión humana y G5 posterior.

**Corrección de identidad:** el nuevo controlador `C11EChallengeVisualPixelCaptureController_CHVIS193.gd` valida `Engine.get_version_info()` por `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`; comprueba prefijo Git `a13da4feb` y SHA-256 de ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El campo `string` es diagnóstico, nunca comparación de autorización. Se añade probe headless de identidad sin escena Challenge ni composición.

**CHVIS193 actual:** run `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`; plan y 18 descriptores/candidatos regenerados conservando las seis filas, 18 variantes, seeds, sample frames, configs y sobres editoriales de la línea CHVIS180. P13 18/18 queda ligado al nuevo controller/scene/descriptors/argv y mantiene `runtime_authorized=false`. No se ha creado ninguna autorización runtime.

**P14:** NO APROBADO para el nuevo manifiesto. El permiso vigente autoriza crear el sucesor, no se hereda el one-shot P14 de CHVIS192. El paquete contiene un G4 manifest prepare-only y P14 pendiente; no contiene manifiesto final ni binding. No ejecutar `--execute`.

**Siguiente control:** instalar el overlay CHVIS193 mediante dos Apply directos en el checkout activo, ejecutar los tests nuevos y `c11e_smoke18_chvis193_p13_preflight.py`; después ejecutar una única prueba headless de identidad Godot sin render/scene, inspeccionar su resultado y vincular el nuevo P14 al hash final cuando exista aprobación explícita.

**Se mantiene:** G0/G1/G2/Drill E4C/G3, Matrix V5, D-only V3, D9.10, P08, QImage `SmoothTransformation`, Loop LSEQ directo y Drill video-only FFmpeg/RGB24. No repetir esas auditorías. G5/audio, WAV mutation, D3, FFprobe, mux, encode, dispatch y release siguen no autorizados. E6_ACCEPTED=0/18 hasta revisión humana.

# C11-E continuation master prompt — V45 — 16 December 2026

Continue the existing ChallengeEngine C11-D/C11-E project from the active Windows checkout only:

`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Do not restart the project, repeat accepted gates, use Git/HEAD/status, clone, create a full checkout copy or stage a second checkout. Operator explicitly clarified that D+E two-pass installer testing is performed directly on the real active checkout, as done for branch C. Snapshots are context only and must never be extracted over checkout.

## 1. Mission and roadmap

Close E6 Smoke18 (18 rows: six Challenge, six Loop, six Drill), then E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill), E8 full C11-C→D+E historical visual/audio/layout/editorial/GUI/CLI regression, and only then a separately approved cutover. C11-C remains production authority. `E6_ACCEPTED=0/18`.

Read the current versioned authority docs first:
- `docs/current/e/C11E_MASTER_HANDOVER_20261216_V51.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_PHASE_STATE_AND_NEXT_ACTIONS_20261216_V6.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_G4_INCIDENT_RCA_CHVIS192_20261215_V4.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_EVIDENCE_LEDGER_V27_20261216.md`
- `docs/current/e/smoke18/20261215/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V171_20261216.md`
- `docs/current/e/smoke18/20261215/C11E_SMOKE18_DE_HARNESS_COMPLIANCE_CHVIS192_V6.md`
- applicable current D+E harness source files.

## 2. CHVIS191 incident — never retry

CHVIS191 G4 manifest `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b` was P14-bound and run once. Challenge invocation 1 exited 2 before runtime capture because it compared the Godot banner (with short Git hash suffix) against `Engine.get_version_info().string`. The API returns Git hash separately. Preserve run state, consumed marker, first runtime authorization+sidecar and process log. Same-run retry prohibited; no captures/Loop/Drill/QImage/FFmpeg/audio happened.

## 3. CHVIS192 prepare-only candidate

Run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`; binding SHA `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`; controller SHA `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`; scene SHA `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`. Controller requires `string=4.7.1.stable.mono.official`, Git hash prefix `a13da4feb`, full executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. Actual scene is directly present in each P13 process argv. Eighteen P13 candidates pending; no fresh P13 approvals, P14 or runtime authorization.

## 4. APPLY V1/V2/V3 failures and V4 unified rebuild

- V1 `-ValidateOnly`: direct signed Int32→UInt32 cast overflow on ZIP `ExternalAttributes=-2119958528`; stopped before writes.
- V2 `-ValidateOnly`: bit-preserving cast correct, but constructed journal sidecar temporary as `.json.sha256.tmp`, absolute path length 222 > 220. Stopped before directory creation/journal/payload write. V2 was not applied.

- APPLY V3 `-ValidateOnly`: stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`, before any checkout write. The V3 package manifest and build test copied the 65-character `superseded_transcription` instead of `verified_sha256`; the test repeated that same wrong literal and was not an independent oracle. The correct verified SHA is `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 hex; 12,996 bytes), verified against the source-rebind expected and actual fields. No V3 Apply was run.
- V4: one unified rebuild (not a patch chain). It retains bit-preserving ZIP mode extraction and symlink rejection `0xA000`; defines six short same-directory control temps `.c192ctl_001.tmp` through `.c192ctl_004.tmp`, `.c192_123.tmp`, `.c192_124.tmp`; uses the same precomputed values in path preflight and writers; checks all target/temp/control paths <=220; includes 122 payloads and an installed-state audit test. Do not mix V1/V2/V3.

## 5. Mandatory direct active-checkout two-pass protocol

1. Keep exact V4 ZIP, its `.sha256`, installer and installer `.sha256` together in Downloads. Verify the supplied hashes. Run native Windows PowerShell 5.1 from the checkout root and execute `-ValidateOnly`. Require AST PASS, 125 ZIP members, 122 payloads, 32 live source pins, 2 immutable anchors, old incident preservation, ADD_ONLY/reparse/collision and 220-char path checks, `VALIDATE_ONLY_PREFLIGHT_PASS_NO_CHECKOUT_WRITES`.
2. Pass 1: same V4 installer, `-Apply`, actual active checkout. Expected `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`, 122 payloads and durable receipt/journal.
3. Pass 2: same V4 installer, same exact ZIP, same active checkout, `-Apply`. Expected `PASS_ALREADY_INSTALLED_IDENTICAL`, 0 new and 122 identical; receipt, journal, sidecars and all payloads rehashed. It must make no payload writes.
4. Do not run V1/V2. Do not change archives between passes. If journal exists without committed receipt, preserve all files/logs and stop; no same-run retry.

## 6. Tests and next gates

After pass 2, run:

```powershell
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_apply_installed_state_v1.py
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_version_identity.py
py -3.13 .\tools\c11d\e6\c11e_smoke18_chvis192_p13_preflight.py --project-root $Project
```

Review all 18 candidates and obtain fresh explicit P13 approvals; CHVIS191 approvals do not transfer. Then bind P13, independently audit final CHVIS192 G4 runner/manifest, obtain fresh P14 bound to exact manifest, install and execute once (STOP_FIRST_FAILURE/no retry), then human-review all 18 rows.

## 7. G4 boundary and E roadmap

Visual-only: 18 rows, 18 Challenge A/B/C invocations, 3,990 Loop LSEQ direct QImage `QImage_SmoothTransformation`, 4,380 Drill existing MP4 video-only FFmpeg RGB24 pipe/QImage; 8,370 compositions and 306 review PNG; concurrency 1; STOP_FIRST_FAILURE; 180s per Challenge. No audio decode/generation/playback/WAV mutation/D3/FFprobe/mux/encode/dispatch/G5/release. Loop colorimetry remains `UNDECLARED`. After E6: E7 Matrix101 → E8 full C→D+E regression → separately authorized cutover; C11-C remains production authority.


## Estado vigente 15-12-2026 — V4 cerrado; CHVIS192 G4 autorizado y hash-bound

El operador ya completó V4 en el checkout activo: `ValidateOnly` PASS; Apply pass 1 añadió 122 archivos con journal durable y recibo; Apply pass 2 reportó 0 nuevos / 122 idénticos. Tests: installed-state 21/21, version identity 12/12, P13 preflight PASS. No clones ni staging checkout; runtime no lanzado.

Aprobación explícita nueva recibida: “ya tenemos el pass verde, tienes aproved para continuar y lanzar smoke18 completo con godot”. Se generaron 18 registros P13 exactos para CHVIS192 y P14 nuevo, ligado al manifiesto final:
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json` SHA `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`.
- P14 binding: `artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/CH192_F1A69E6DDED9204903F32E07DCB8DE43/P14_FINAL_MANIFEST_BINDING_V1.json` SHA `5f514ccfdcecddee90f33e4410847b5e52af1d2d74592f7fd2fd5d74715b9f4f`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis192_v1.py` SHA `8deee8b8d3ab8fa9b3908c1f4afc529523293a1779ffed784fae27b7f36bb142`.
- `P13=18/18`; `P14=BOUND`; scope G4 visual only 18/18 rows, 8.370 composiciones y 306 PNG review.

Siguiente secuencia única: instalar el overlay autorizado con ValidateOnly + dos Apply directos en checkout activo; ejecutar test `test_c11e_smoke18_chvis192_g4_authorized_bundle_v1.py`; ejecutar runner `--preflight-only`; solo si PASS ejecutar `--execute` una vez. No reintentar tras marcador ni reutilizar CHVIS191.

G4 no procesa audio ni modifica WAV; no D3, FFprobe, mux/encode, dispatch, G5 o release. `E6_ACCEPTED=0/18` hasta revisión visual humana. Mantener anchors C11-C/D4.8 y D+E harness.


## 8. Current exact state — 16 December 2026, after APPLY V1 failure

Do not accept the previous `$ValidateOutput` shown in the console as a CHVIS192 V1 result. The V1 `-ValidateOnly` call threw at `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001` before assigning the variable; PowerShell retained the prior V4 value. The attempted V1 `-Apply` threw at the same P13 check and did not reach transaction creation or payload writes.

Root cause: package payload lookup keys use forward slashes. V1 appended a backslash when building the P13 approval key. Exact checks show all 18 P13 approval payload hashes, P13 register hashes, G4-manifest pins and sidecars match. This is a package-installer path separator defect, not source corruption. Do not reuse the V1 installer.

Use the corrective V2 pair only:
- ZIP: `SMOKE18_CHVIS192_G4_AUTHORIZED_EXECUTION_APPLY_20261216_V2.zip`.
- Installer: `INSTALL_SMOKE18_CHVIS192_G4_AUTHORIZED_EXECUTION_APPLY_V2.ps1`.
- V2 corrects the key to forward-slash form, checks the register filename and G4 approval path/SHA/sidecar, and distinguishes missing payload from bad hash.
- Latest incident record: `docs/current/e/smoke18/20261216/C11E_CHVIS192_AUTHORIZED_APPLY_V1_INCIDENT_AND_V2_CORRECTIVE_RECORD.md`.

The V2 target `-ValidateOnly` must pass natively on Windows PowerShell 5.1 before any Apply. The operator command must initialize `$ValidateOutput=@()` and catch the current installer exception; never inspect a value left over from V4 or V1. Then Apply pass 1 and pass 2 directly on the same active checkout, only after each preceding gate passes. No clone or full checkout copy.

CHVIS192 P13=18/18, P14 is bound to G4 manifest SHA `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`; G4 one-shot remains unconsumed and not launched. CHVIS191 remains consumed failure, never retry. No runtime until V2 install/test and fresh read-only G4 preflight pass. Scope and prohibitions are unchanged: visual-only Smoke18; no audio/WAV/D3/FFprobe/mux/encode/dispatch/G5/release.


## 2026-12-17 CHVIS194 latest continuation — do not repeat accepted work

CHVIS193 failed at its first Challenge invocation because the signed P13 `authorization_text` embedded the project root with Windows backslashes while the controller reconstructed the token after `ProjectSettings.globalize_path` using lowercase forward slashes. The first different character was 306. The engine identity probe had passed. CHVIS193 one-shot is consumed and must not be retried or cleared.

CHVIS194 is the fresh run `CH194_81E289B7E148B599720A766DADC9B875`. It has new invocation descriptors, P13 candidates/approvals, plan SHA, final G4 manifest, P14 ID `P14-SMOKE18-G4-ONE-SHOT-20261217-CHVIS194` and new output roots. The only candidate-text fix is to sign lowercase forward-slash project root; the JSON `project_root` and Godot `--path` remain Windows paths. Scenario identities, selectors, variants, seeds, frames, configs, editorial envelopes, Matrix V5, D-only V3, LSEQ Loop and Drill sources remain unchanged.

Do not repeat accepted G0/G1/G2/E4C/G3, D-only V3, CHVIS193 installer tests or CHVIS193 identity tests. Apply CHVIS194 only; run its final `--preflight-only`; launch its `--execute` once only after the preflight PASS. G4 scope: 18 rows, 8,370 compositions, 306 review PNGs; Challenge → Loop → Drill; max concurrency 1; `STOP_FIRST_FAILURE`; no retries. G5/audio and release remain outside G4.


## 2026-12-17 CHVIS195 continuation checkpoint

- CHVIS194 was consumed and failed at the first Godot invocation before any capture: controller `RuntimeOutputRootRel` still referenced `artifacts/tests/c11e/chvis193_runtime` while P13 output descriptors/candidates/authorization argv referenced `artifacts/tests/c11e/chvis194_runtime`. Do not retry CHVIS194.
- Approved corrective successor: CHVIS195, with a new run ID, P13 candidates/individual approvals, controller/scene/runner pins, final manifest and P14 binding. The controller constant and all 18 output paths must match exactly.
- CHVIS195 runner preflight adds the missing earliest gate: controller constant == manifest output root == all 18 descriptor/candidate/approval output roots and exact output argv entries. A mismatch must fail before one-shot marker or Godot.
- Keep accepted G0–G3, D-only V3, Loop, Drill and their audits closed. Do not repeat them for a localized runtime defect. Investigate only the first failing process log and its owning contract; add a focused regression test to preflight and continue.
- Scope remains Smoke18 visual G4 only: 18 rows, 8,370 compositions, 306 review PNGs, serial execution, STOP_FIRST_FAILURE; no audio/G5/mux/encode/FFprobe/dispatch/release.
- Immediate next action: install CHVIS195 ADD_ONLY overlay in active checkout with validate-only and two apply passes, then run only CHVIS195 `--preflight-only`. Do not execute until green.

## CHVIS197 runtime correction — 17 December 2026

CHVIS195 reached the first Godot invocation and stopped before capture with `CHVIS195_PRE_RUNTIME_BLOCK=INVOCATION_SAMPLE_FRAME_INVALID_OR_DUPLICATE`. The exact defect was the strict `typeof(frame_value) == TYPE_INT` check for values loaded through Godot JSON. Godot's JSON parser represents JSON numeric values as `TYPE_FLOAT`, including integer-valued JSON tokens. CHVIS197 accepts only numeric values that are finite-range, integral, nonnegative, within 2,147,483,647, and unique after integer conversion; it applies the same exact-integer rule to `sample_assertions.source_frame`. Fractional, negative, duplicate, non-numeric and mismatched assertions remain rejected.

CHVIS197 keeps all 18 sample-frame values, sample assertions, seeds, challenge definitions, editorial envelopes, and functional argument values unchanged. It uses a fresh run ID, fresh P13 candidates and individual approvals, fresh P14 final manifest binding, fresh controller/scene/runner pins and a fresh output root. Loop and Drill accepted input manifests remain unchanged.

CHVIS193, CHVIS194 and CHVIS195 one-shots are failed/consumed and immutable. Never retry or clear their markers. The new CHVIS197 overlay remains prepare-only/runtime-held until the operator starts its separate one-shot. The required short preflight must validate the JSON numeric contract for all 18 descriptors and statically verify the controller accepts Godot's integral float representation before launching Godot. Do not repeat G0–G3, D-only, Loop, Drill or previously accepted evidence.


## Latest Smoke18 continuation — CHVIS197
CHVIS196 failed before capture with `D_ENVELOPE_PATH_DIFFERS_FROM_INVOCATION_DESCRIPTOR`: the descriptor envelope path is project-relative but the CLI arg is `res://`. CHVIS197 normalizes the descriptor with the same `res://` prefix already used by the earlier authorization guard, and the runner checks the 18 envelope argv/descriptor pairs before one-shot start. Preserve CHVIS196 as consumed/failed; CHVIS197 remains held until its active-checkout validation and operator launch decision. Do not repeat G0–G3, D-only, Loop or Drill.


## CHVIS199 capture-resume status — 2026-12-17
- CHVIS197 completed all 18 windowed Godot invocations successfully: 117 sample pairs / 234 PNGs. The capture results and PNG hashes in the supplied V12 evidence ZIP pass; A/B/C native and composed pixel hashes are identical for every same-frame comparison.
- CHVIS197 then failed during Challenge row-receipt post-processing, not rendering: PySide6 6.11 `QImage.constBits()` returns `memoryview`; runner called legacy `ptr.setsize()` in `image_rgba_hash()` (line 487). The same legacy call existed in `qimage_format_raw()` (line 620), so both are fixed in CHVIS199.
- CHVIS197 one-shot remains consumed and must never be retried. CHVIS199 imports the 18 completed Challenge results read-only from `artifacts/tests/c11e/chvis197_runtime` and the V12 logs; it does not launch Godot again. It writes the six Challenge row receipts, then performs Loop 3,990 compositions and Drill 4,380 compositions, writing 306 review PNGs in a new V14 G4 root.
- New runner uses a `memoryview(...).cast('B').tobytes()` compatible buffer reader and validates `sizeInBytes()` before row-stride extraction. No `.setsize()` calls remain in the runner.
- No G0–G3, D-only, Loop source, Drill source, scenario, seed, sample, editorial, envelope, or composition logic is rebuilt. No audio, D3, FFprobe, mux, encoding, dispatch, G5, or release.
- Immediate gate: materialize CHVIS199 ADD_ONLY; validate and two-pass apply; run `--preflight-only`; then one `--execute` which imports captures (zero Godot relaunches) and executes Loop/Drill. If it fails, do not repeat the CHVIS199 one-shot; inspect its new first-failure evidence.


## CHVIS199 recovery note — 2026-12-17

CHVIS198 is preserved as a failed, consumed continuation. Its progress display indexed `data["invocation"]["path"]`, but the descriptor JSON does not contain `path`; the correct source is `data["candidate"]["invocation_descriptor_path"]`. The CHVIS198 apply materializer also had a `str`/`bytes` sidecar write mismatch. CHVIS199 fixes both without re-running CHVIS197 Godot captures. All 18 Challenge invocations and 234 PNGs remain the immutable source; CHVIS199 imports them and continues with Challenge receipts, Loop and Drill. The CHVIS198 partial apply control state and failed one-shot are preserved; CHVIS199 uses a distinct output root and apply-control directory.


## CHVIS200 update — 2026-12-18
CHVIS199 consumed and failed only at Loop's first frame: active D-only compositor V3 called `memoryview.setsize()` in `_alpha_is_opaque`. CHVIS197 Challenge capture remains complete and immutable (18 invocations, 117 pairs, 234 PNG). CHVIS200 performs an in-memory AST compatibility guard over all five direct `.setsize()` calls in the pinned compositor V3 module; the source file on disk and D9.10 pins remain unchanged. It imports the same CHVIS197 images, re-finalizes Challenge receipts under a new P14 manifest and continues Loop+Drill. Do not relaunch Godot.
RUN_ID `CH200_6F3C1A9D82B74E20A6D4F58C1B90E7A3`; P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS200`; output `artifacts/tests/c11e/e6_g4_smoke18_visual_v15`.

---

## Current state update — CHVIS201

Use active checkout `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. Never clone, copy or extract a full checkout; apply only ADD_ONLY overlay files in direct two-pass mode. Do not run Git/HEAD/status. Windows PowerShell 5.1, Python 3.13.14, PySide6 6.11.2.

CHVIS200 completed Challenge 18/18 reused invocations (117 sample pairs, 234 PNG) and Loop 6/6 rows (3,990 frames, 18 review PNG); its `v15` run then stopped at first Drill frame. The root cause is not FFmpeg input geometry: a full-frame-only `_qimage_rgb_bytes()` validator was reused for four cropped body/footer comparison images inside D-only `compose_drill_frame()`. CHVIS201 keeps D-only V3 source immutable and applies in-memory AST patch to exactly the four body/footer crop comparisons. It preserves the five QImage `.setsize()` guards and adds strict 720×1280 RGB888/2160 stride/2,764,800-byte source precondition.

Next: install CHVIS201 overlay ADD_ONLY validate/apply/apply2; run its ten focused tests; run runner `--preflight-only`; then execute once. CHVIS201 must verify and reuse Challenge + Loop row receipts and PNG evidence from v15 read-only; it must not rerun either family. Only six Drill rows / 4,380 frames / 54 review PNG are executed into `v16`. Stop first failure; never retry the same run. Preserve evidence and prepare a distinct successor only if needed. No new Godot Challenge, no Loop recomposition.

Keep all original limits: no FFprobe/audio decode/WAV mutation/mux/encode/dispatch/BatchId/G5/release. C11-C frozen manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` and D4.8 V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` remain immutable. Matrix V5 and P08 remain frozen. E6 acceptance 0/18 pending human visual review.


---

## Actualización autoritativa — 2026-12-18 — CHVIS203

### Causa del preflight CHVIS202 V1

La inspección de `compose_drill_frame()` (líneas 628–752 del fichero protegido) mostró seis comparaciones de recortes, no cuatro: PRE_ROLL compara body_before/body_after y footer_before/footer_after (4 llamadas); GAME compara body_before/body_after (2 llamadas). Los nombres body se repiten entre fases. CHVIS202 V1 pasó la validación AST de seis llamadas, pero falló al validar la primera imagen Challenge porque su helper aceptaba solo paths absolutos; el recibo almacena un path relativo. `--preflight-only` terminó antes de crear marcador; el one-shot CHVIS202 no se consumió.

### CHVIS203 preparado

- Run: `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`.
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis203_v1.py`.
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v18_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`.
- Output nuevo: `artifacts/tests/c11e/e6_g4_smoke18_visual_v18`.
- D-only V3 SHA pin: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- AST exacto: dos grupos de condiciones, PRE_ROLL=4 llamadas y GAME=2; se valida que todas y solo esas seis se transformen. Cualquier llamada candidata fuera de esos grupos provoca fallo cerrado.
- Se preservan las cinco protecciones `setsize`, el helper full-frame y las llamadas de fotograma completo. El compositor D-only V3 no se modifica en disco.

### Estado que se hereda

CHVIS200 completó y dejó reutilizables Challenge (18/18, 117 pares, 234 PNG) y Loop (6/6, 3.990 fotogramas, 18 PNG). CHVIS202 V1 materializador pasó en el checkout activo (24/24, Apply 1=24 nuevos, Apply 2=24 idénticos y 11/11 tests); el runner pasó la adaptación AST pero su preflight se detuvo por rutas relativas de Challenge tratadas erróneamente como externas. No se consumió el one-shot CHVIS202 ni se creó su raíz `visual_v17`. CHVIS203 corrige únicamente el resolvedor de recursos; reutilizará las evidencias en solo lectura y solo ejecutará Drill (4.380 composiciones, 54 PNG).

### Corrección CHVIS203 — rutas de recursos de recibos (2026-12-18)

El preflight CHVIS202 detectó que los recibos Challenge guardan rutas PNG relativas al checkout (`artifacts/tests/...`), mientras Loop conserva rutas absolutas dentro del checkout. El helper CHVIS202 exigía rutas absolutas para ambos. CHVIS203 acepta rutas relativas seguras mediante `safe_rel`, y acepta rutas absolutas solo si empiezan por la raíz activa del checkout. `safe_rel` sigue rechazando `..` y comprueba la contención tras resolver rutas. Añadidas pruebas positivas para ambos formatos y negativas para rutas externas, traversal y rutas drive-relative. CHVIS202 no consumió el one-shot; no se borró ni reutilizó su raíz `visual_v17`. Nuevo runner CHVIS203, P14 y raíz nueva `visual_v18`.

### Próximos pasos

Aplicar el paquete CHVIS203 con ValidateOnly + dos Apply directos al checkout activo; ejecutar su unittest discover; hacer `--preflight-only`; y ejecutar `--execute` una única vez solo tras preflight PASS. No limpiar v15/v16/v17 ni repetir CHVIS200/202. G5/audio, FFprobe, mux, encode, dispatch y release continúan no autorizados. E6 permanece 0/18 hasta revisión humana.


---

## Actualización autoritativa — 2026-12-18 — CHVIS203 V2 (corrección ADD_ONLY documental)

CHVIS203 V1 no instaló ningún payload: `--validate-only` y ambos intentos `--apply` se detuvieron durante el preflight de colisiones en `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V56.md`. El archivo ya existía en el checkout con bytes distintos. No se sobrescribió, eliminó ni modificó. Como el materializador valida todos los destinos antes de escribir, no hubo instalaciones parciales. El `unittest discover` posterior encontró cero pruebas porque el test CHVIS203 no llegó a instalarse; no representa un fallo de la suite ni una ejecución de pruebas con resultado cero.

CHVIS203 V2 conserva exactamente el mismo runner, D-only SHA pin, manifest de ejecución, P14, run ID, alcance y raíz `artifacts/tests/c11e/e6_g4_smoke18_visual_v18`. La corrección es exclusivamente documental y ADD_ONLY: crea nombres de versión nuevos para README, handover/AST correction y los cuatro prompts (`Continuation V57`, `First Prompt V49`, `Master Handover V63`, `Next Window Start V289`). No reutiliza el destino V56 ni los otros cuatro destinos de prompt versionados de V1. Los documentos previos permanecen inmutables.

Identidad runtime sin cambios: run `CH203_4D7B89A2C15E4F06B3D8C9A715E2F640`; P14 `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS203`; runner `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis203_v1.py`; nueva salida `visual_v18`. El preflight CHVIS203 aún no ha pasado y el one-shot sigue sin consumirse. No ejecutar `--execute` hasta que el materializador V2 valide/aplique, su suite descubra y pase las pruebas y el runner `--preflight-only` termine en PASS.

Estado heredado: Challenge 18/18 invocaciones, 117 pares y 234 PNG; Loop 6/6 filas, 3.990 fotogramas y 18 PNG; únicamente quedan Drill (6 filas, 4.380 composiciones y 54 PNG de revisión). No relanzar Challenge ni recomponer Loop. Mantener STOP_FIRST_FAILURE, sin reintentos. C11C Freeze, D4.8 V2 y D-only V3 siguen protegidos. Sin audio/WAV, FFprobe, mux, encode, dispatch, G5 ni release. `E6_ACCEPTED=0/18` hasta revisión humana de los 306 PNG.


## CHVIS204 current-state addendum — 18 December 2026

CHVIS203 V2 installed successfully (24/24 payloads; second pass 24 identical) and its 16 focused tests passed. The live preflight then failed closed at `G4_MANIFEST_ID_OR_SCOPE_INVALID`: the runner was comparing `manifest_id` with the execution `RUN_ID`, although those are distinct identifiers. CHVIS204 separates `RUN_ID` (`CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40`) from `MANIFEST_ID` (`SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH`), and adds a regression test for exact identity and scope validation. No one-shot marker was written and no runtime was launched by CHVIS203. The fresh CHVIS204 output root is `artifacts/tests/c11e/e6_g4_smoke18_visual_v19`; CHVIS200 Challenge/Loop evidence remains read-only. Drill-only scope remains 6 rows, 4,380 compositions, 54 review PNG; G5/audio/mux/encode/dispatch/release remain prohibited. The next gate is the active-checkout CHVIS204 preflight; do not execute until it passes.


## CHVIS204 current correction — 18 December 2026

CHVIS203 V2 active-checkout ValidateOnly, both Apply passes and 16 tests passed. Its preflight then failed closed at `G4_MANIFEST_ID_OR_SCOPE_INVALID`. Root cause: the runner compared `manifest_id` against its execution `RUN_ID`; the manifest identifier and execution identifier were different. CHVIS204 separates `RUN_ID=CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40` from `MANIFEST_ID=SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH` and tests both the positive binding and mismatch rejection. Fresh P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS204`. Fresh output root: `artifacts/tests/c11e/e6_g4_smoke18_visual_v19`. Challenge/Loop predecessor evidence remains CHVIS200 read-only; only six Drill rows will be executed. No one-shot marker or runtime output was created by CHVIS203. Do not execute CHVIS204 until its live preflight passes. G5/audio/mux/encode/dispatch/release remain prohibited.


## Actualización autoritativa — CHVIS204 V2: pin D4.8 corregido (2026-12-18)

CHVIS204 V1 no instaló payloads: su materializador detuvo ValidateOnly/Apply antes de operaciones porque el pin D4.8 estaba truncado a 63 caracteres. SHA-256 correcto, verificado por el operador en el checkout activo: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. No modificar el archivo protegido. El resultado `unittest discover: NO TESTS RAN` era consecuencia de que el archivo de prueba no se instaló, no una suite fallida.

CHVIS204 V2 cambia el materializador a `APPLY_SMOKE18_CHVIS204_SUCCESSOR_V2.py`, renueva el ZIP a `SMOKE18_CHVIS204_DRILL_REGION_MANIFEST_ID_FIX_20261218_V2.zip`, corrige el pin a 64 caracteres y valida que el pin D4.8 del manifiesto coincide. También corrige la errata de 65 caracteres en Master Handover V65. Run, Manifest ID, P14, runner y raíz `visual_v19` permanecen sin cambios. Primero ejecutar ValidateOnly, Apply 1, Apply 2 y tests; luego `--preflight-only`; nunca ejecutar antes de preflight PASS.

El trabajo técnico pendiente sigue siendo solo Drill: seis filas, 4.380 composiciones y 54 PNG. Challenge (18/18, 234 PNG) y Loop (6/6, 3.990 frames, 18 PNG) se reutilizan sin recomposición. Mantener STOP_FIRST_FAILURE, sin retry. C11C Freeze, D4.8 y D-only V3 intactos; no audio/G5, FFprobe, mux, encode, dispatch ni release.
