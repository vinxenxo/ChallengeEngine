

---

## ACTUALIZACIÓN V2 — 17-12-2026 — P14 CHVIS193 aprobado y ligado

P14 operator statement: `tienes mi autorización adelante`. Approval received in direct response to the exact request for the single `SMOKE18_G4_VISUAL_ONLY` launch scope.

- P14 ID: `P14-SMOKE18-G4-ONE-SHOT-20261216-CHVIS193`
- Runtime run: `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`
- Final manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v8_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`
- Final manifest SHA-256: `ef57318d3f2403f05a1c118098a0bdae902c2aefaea7dcd0f77f882749e2b5e4`
- P14 source receipt: `artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_G4_OPERATOR_APPROVAL_RECEIPT_V2.json`
- P14 source receipt SHA-256: `2f209a2452052c4f58e8ebb5776c8fd615bf2e00eb06a7bec7956760ebdc302e`
- Final activation binding: `artifacts/tests/c11e/chvis193_p13/CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5/P14_FINAL_MANIFEST_BINDING_V2.json`
- Activation binding SHA-256: `2dca11ccc71190161c32571e8fd5aaa8ad3d2479179359aa30fd3638aeb92de5`

The binding is specific to the complete 18-row visual scope: 18 windowed Challenge Godot processes (180 s each), 3,990 LSEQ Loop compositions, 4,380 video-only Drill compositions; 8,370 total pixel compositions; 306 review PNG; CHALLENGE → LOOP → DRILL; concurrency 1; STOP_FIRST_FAILURE; no retry. Existing music/editorial identities remain pinned.

**Not authorized:** audio decode/generation/playback, WAV modification, FFprobe, D3 audio, mux, video encode, dispatch, G5 or release. `E6_ACCEPTED=0/18` until human review.

### Launch gates

Apply the P14 binding package twice directly against the active checkout. Then run:

`py -3.13 .\tools\c11d\e6\c11e_smoke18_g4_one_shot_runner_chvis193_v1.py --project-root $Project --preflight-only`

Only when the full G4 preflight returns PASS may the operator execute once:

`py -3.13 .\tools\c11d\e6\c11e_smoke18_g4_one_shot_runner_chvis193_v1.py --project-root $Project --execute`

`--execute` creates the irreversible one-shot marker before execution. If any failure occurs after that marker, preserve evidence and do not retry. CHVIS192's consumed marker remains untouched.


---

## Historical CHVIS193 prepare-only plan V1



---

## ACTUALIZACIÓN V1 — 16-12-2026 — sucesor CHVIS193

**Último estado autoritativo:** CHVIS192 G4 consumió su one-shot y terminó `FAILED_STOP_FIRST_FAILURE_NO_RETRY` por `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `completed_stages=[]`, 0/18, 0 capturas aceptables, Loop/Drill sin iniciar. Su marcador y logs son inmutables. No reintentar CHVIS192.

**Decisión del operador:** crear un sucesor limpio CHVIS193; no reconstruir Smoke18 ni repetir auditorías aceptadas. El objetivo sigue siendo 18 filas, 306 PNG de revisión, revisión humana y G5 posterior.

**Corrección de identidad:** el nuevo controlador `C11EChallengeVisualPixelCaptureController_CHVIS193.gd` valida `Engine.get_version_info()` por `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`; comprueba prefijo Git `a13da4feb` y SHA-256 de ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El campo `string` es diagnóstico, nunca comparación de autorización. Se añade probe headless de identidad sin escena Challenge ni composición.

**CHVIS193 actual:** run `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`; plan y 18 descriptores/candidatos regenerados conservando las seis filas, 18 variantes, seeds, sample frames, configs y sobres editoriales de la línea CHVIS180. P13 18/18 queda ligado al nuevo controller/scene/descriptors/argv y mantiene `runtime_authorized=false`. No se ha creado ninguna autorización runtime.

**P14:** NO APROBADO para el nuevo manifiesto. El permiso vigente autoriza crear el sucesor, no se hereda el one-shot P14 de CHVIS192. El paquete contiene un G4 manifest prepare-only y P14 pendiente; no contiene manifiesto final ni binding. No ejecutar `--execute`.

**Siguiente control:** instalar el overlay CHVIS193 mediante dos Apply directos en el checkout activo, ejecutar los tests nuevos y `c11e_smoke18_chvis193_p13_preflight.py`; después ejecutar una única prueba headless de identidad Godot sin render/scene, inspeccionar su resultado y vincular el nuevo P14 al hash final cuando exista aprobación explícita.

**Se mantiene:** G0/G1/G2/Drill E4C/G3, Matrix V5, D-only V3, D9.10, P08, QImage `SmoothTransformation`, Loop LSEQ directo y Drill video-only FFmpeg/RGB24. No repetir esas auditorías. G5/audio, WAV mutation, D3, FFprobe, mux, encode, dispatch y release siguen no autorizados. E6_ACCEPTED=0/18 hasta revisión humana.

# CHVIS192 — G4 autorización y ejecución visual Smoke18 V2

**Fecha:** 15-12-2026. **Run:** `CH192_F1A69E6DDED9204903F32E07DCB8DE43`. **Estado:** autorización P13/P14 recibida y ligada al manifiesto final; instalación/runtime aún no ejecutados en el target para este bundle.

## Evidencia previa cerrada

V4 quedó aplicado directamente sobre `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`: ValidateOnly PASS, 122 payloads, primera aplicación 122 nuevos con journal precommit durable, segunda aplicación 0 nuevos/122 idénticos. El operador ejecutó installed-state 21/21, version identity 12/12 y P13 readonly preflight PASS.

## Autorización nueva

Declaración del operador: “ya tenemos el pass verde, tienes aproved para continuar y lanzar smoke18 completo con godot”. Se materializa en 18 records `P13-CHVIS192-001..018`, cada uno ligado a su candidate SHA, descriptor SHA, plan/binding SHA y seis argumentos exactos de usuario. Los candidate files siguen en `runtime_authorized=false`; el runner crea cada `AUTHORIZATION_REQUEST_NNN.json` justo antes de su invocación Godot y lo enlaza al P13 y al P14.

P14 ID: `P14-SMOKE18-G4-ONE-SHOT-20261215-CHVIS192`. P14 receipt: `artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/CH192_F1A69E6DDED9204903F32E07DCB8DE43/P14_G4_OPERATOR_APPROVAL_RECEIPT_V1.json` SHA `d8bc66facbdcb3299400d25515ea130755c5537b113e3f3271784fbb8042fb9d`. Final binding: `artifacts/tests/c11e/e6_challenge_visual_pixel_capture_route_prepare_only_v3/CH192_F1A69E6DDED9204903F32E07DCB8DE43/P14_FINAL_MANIFEST_BINDING_V1.json` SHA `5f514ccfdcecddee90f33e4410847b5e52af1d2d74592f7fd2fd5d74715b9f4f`.

G4 manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json` SHA-256 `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`. Runner: `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis192_v1.py` SHA-256 `8deee8b8d3ab8fa9b3908c1f4afc529523293a1779ffed784fae27b7f36bb142`. El runner no reescribe argv: la escena CHVIS192 ya forma parte del prefijo aprobado.

## Scope exacto

| Familia | Filas | Operación | Resultado esperado |
|---|---:|---|---:|
| Challenge | 6 | 18 procesos Godot windowed (A/B_REPEAT/C_CHANGED_MUSIC_SEED), 180 s por proceso | 117 sample pairs / 234 PNG |
| Loop | 6 | LSEQ direct source_frames; QImage SmoothTransformation | 3.990 composiciones / 18 PNG review |
| Drill | 6 | MP4 nativo existente; FFmpeg video-only RGB24 stdout pipe; QImage | 4.380 composiciones / 54 PNG review |
| Total | 18 | Challenge → Loop → Drill; concurrency 1; STOP_FIRST_FAILURE; no retry | 8.370 composiciones / 306 PNG review / 18 recibos |

Loop colorimetry `UNDECLARED_NO_TRANSFORM`. No usar MP4 histórico para Loop ni `composited_frames` como input.

## Instalación y ejecución

1. Verificar ZIP, sidecar, installer y sidecar con los hashes publicados en el paquete. Ejecutar `-ValidateOnly`; no seguir si falla.
2. Ejecutar `-Apply` pass 1 directamente en el checkout activo. Exigir `PASS_INSTALLED_G4_AUTHORIZED_BUNDLE_NOT_STARTED`.
3. Ejecutar el mismo installer/ZIP con `-Apply` pass 2 sobre el mismo checkout. Exigir `PASS_ALREADY_INSTALLED_IDENTICAL`, `ADD_ONLY_NEW_FILES=0`, `IDENTICAL_FILES_UNCHANGED=N`.
4. Ejecutar `py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_g4_authorized_bundle_v1.py`.
5. Ejecutar `py -3.13 .\tools\c11d\e6\c11e_smoke18_g4_one_shot_runner_chvis192_v1.py --project-root $Project --preflight-only`. Debe reportar `G4_PREFLIGHT_ONLY=PASS` y cero invocaciones.
6. Solo con ese PASS, ejecutar una vez el mismo runner con `--execute`. Es una acción irreversible de un solo uso. STOP_FIRST_FAILURE; no reintentar ni borrar marcadores.

## Prohibiciones y estado

No audio decode/generation/playback, no WAV mutation, no D3, no FFprobe, no mux, no video encode, no dispatch, no G5, no release. No modificar C11-C, D4.8, núcleo de audio/timeline/RNG/seeds, ni evidencia CHVIS191. `E6_ACCEPTED=0/18` hasta revisión humana de las 18 filas. C11-C sigue siendo autoridad de producción.


## 7. Corrective APPLY V2 package and current stage

The first authorized bundle APPLY V1 was rejected before transaction creation. Its P13 approval lookup mixed `\` into a package key whose manifest convention is `/`. The P13 approval records themselves are correct: 18/18 file hashes, register hashes, G4-manifest pins and sidecars agree. The attempted V1 `-ValidateOnly` and `-Apply` produced `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001`; neither wrote payloads or created a transaction journal. The V1 installer is retired.

A false marker subsequently appeared because the interactive command tested a `$ValidateOutput` variable that retained V4's previous value after the V1 invocation threw. The corrected operator command must initialize the variable, catch the current exception and stop before inspecting status. No Apply step follows a failed ValidateOnly.

V2 corrects the separator, cross-checks each approval's register leaf, G4 manifest path/SHA and `.sha256` bytes/hash, and uses distinct missing/hash/sidecar errors. It carries the incident RCA, updated prompts/roadmap/phase/evidence/compliance docs and a source-level installer regression test. P13/P14/G4 manifest/runner bytes remain unchanged; the approved one-shot is not consumed.

Re-entry is limited to the exact `SMOKE18_CHVIS192_G4_AUTHORIZED_EXECUTION_APPLY_20261216_V2.zip` and `INSTALL_SMOKE18_CHVIS192_G4_AUTHORIZED_EXECUTION_APPLY_V2.ps1` pair. Run native PS5.1 `-ValidateOnly`, then two direct Apply passes on the active checkout, then bundle/source tests and `--preflight-only`. Only after every gate passes execute the existing CHVIS192 one-shot once. CHVIS191 must never be retried.
