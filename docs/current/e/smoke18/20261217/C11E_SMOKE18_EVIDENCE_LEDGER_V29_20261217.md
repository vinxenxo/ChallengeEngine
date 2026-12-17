

---

## ACTUALIZACIÓN V29 — 17-12-2026 — CHVIS193 listo para G4

| Evidence item | Current disposition | Identity / detail |
|---|---|---|
| CHVIS192 G4 | Failed, consumed, preserve | `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `same_run_retry=PROHIBITED`; no reuse. |
| CHVIS193 install | PASS | ValidateOnly; first Apply 180 new; second Apply 0 new / 180 identical; journal transaction `888bf9126c03466a9f30f98ab713e8df`. |
| CHVIS193 focused tests | PASS | Prepare 12/12; identity 20/20; runner 5/5; installer source 8/8 = 45/45. |
| CHVIS193 P13 | PASS | 18/18 candidate/descriptor/approval bindings; readonly preflight PASS. |
| Godot identity probe | PASS | 4.7.1 stable official; Git `a13da4feb`; executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`; probe exit 0. |
| CHVIS193 P14 | APPROVED + BOUND | Manifest `ef57318d3f2403f05a1c118098a0bdae902c2aefaea7dcd0f77f882749e2b5e4`; receipt `2f209a2452052c4f58e8ebb5776c8fd615bf2e00eb06a7bec7956760ebdc302e`; activation `2dca11ccc71190161c32571e8fd5aaa8ad3d2479179359aa30fd3638aeb92de5`; ID `P14-SMOKE18-G4-ONE-SHOT-20261216-CHVIS193`. |
| G4 visual run | NOT STARTED | No one-shot marker, no runtime authorization requests, no outputs. Run preflight then one `--execute`. |
| E6 accepted | 0/18 | Pending human review of 306 PNG. |
| G5 / release | NOT AUTHORIZED / NONE | No audio processing, FFprobe, mux, encode, dispatch or release. |


---

## Historical ledger V28



---

## ACTUALIZACIÓN V28_20261216 — 16-12-2026 — sucesor CHVIS193

**Último estado autoritativo:** CHVIS192 G4 consumió su one-shot y terminó `FAILED_STOP_FIRST_FAILURE_NO_RETRY` por `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `completed_stages=[]`, 0/18, 0 capturas aceptables, Loop/Drill sin iniciar. Su marcador y logs son inmutables. No reintentar CHVIS192.

**Decisión del operador:** crear un sucesor limpio CHVIS193; no reconstruir Smoke18 ni repetir auditorías aceptadas. El objetivo sigue siendo 18 filas, 306 PNG de revisión, revisión humana y G5 posterior.

**Corrección de identidad:** el nuevo controlador `C11EChallengeVisualPixelCaptureController_CHVIS193.gd` valida `Engine.get_version_info()` por `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`; comprueba prefijo Git `a13da4feb` y SHA-256 de ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El campo `string` es diagnóstico, nunca comparación de autorización. Se añade probe headless de identidad sin escena Challenge ni composición.

**CHVIS193 actual:** run `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`; plan y 18 descriptores/candidatos regenerados conservando las seis filas, 18 variantes, seeds, sample frames, configs y sobres editoriales de la línea CHVIS180. P13 18/18 queda ligado al nuevo controller/scene/descriptors/argv y mantiene `runtime_authorized=false`. No se ha creado ninguna autorización runtime.

**P14:** NO APROBADO para el nuevo manifiesto. El permiso vigente autoriza crear el sucesor, no se hereda el one-shot P14 de CHVIS192. El paquete contiene un G4 manifest prepare-only y P14 pendiente; no contiene manifiesto final ni binding. No ejecutar `--execute`.

**Siguiente control:** instalar el overlay CHVIS193 mediante dos Apply directos en el checkout activo, ejecutar los tests nuevos y `c11e_smoke18_chvis193_p13_preflight.py`; después ejecutar una única prueba headless de identidad Godot sin render/scene, inspeccionar su resultado y vincular el nuevo P14 al hash final cuando exista aprobación explícita.

**Se mantiene:** G0/G1/G2/Drill E4C/G3, Matrix V5, D-only V3, D9.10, P08, QImage `SmoothTransformation`, Loop LSEQ directo y Drill video-only FFmpeg/RGB24. No repetir esas auditorías. G5/audio, WAV mutation, D3, FFprobe, mux, encode, dispatch y release siguen no autorizados. E6_ACCEPTED=0/18 hasta revisión humana.

# C11-E E6 Smoke18 evidence ledger — V27

| Evidence / artifact | ID or SHA | State | Interpretation |
|---|---|---|---|
| Matrix V5 | `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f` | Frozen | Root identity `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`. |
| P12 V1.2 | 291/291 | Operator-reported PASS | Active-checkout read-only preflight. |
| D-only semantic V3 | 196/196 package; 84/84 source chain | Installed | Keep; do not rebuild or repeat. |
| D-only semantic V3 tests | 17/17 | Operator-reported PASS | Twelve D9.10 semantic requests: six Loop + six Drill. |
| P13 CHVIS191 | 18/18 | Approved, consumed attempt context | Exact CHVIS191 candidates only; not transferable. |
| CHVIS191 G4 P14 manifest | `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b` | Bound, consumed | G4 one-shot started once; no same-run retry. |
| CHVIS191 first process | `GODOT_EXIT_NONZERO:1:2` | Failed before runtime | Version string was compared to banner including abbreviated Git hash. |
| CHVIS191 log | `artifacts/tests/c11e/e6_g4_smoke18_visual_v6/PROCESS_LOGS/CHALLENGE/001_INVOCATION_001.log` | Preserve | `GODOT_VERSION_AUTHORIZATION_MISMATCH`; no capture. |
| CHVIS191 runtime authorization | old run `.../AUTHORIZATION_REQUEST_001.json` | Preserve | Created before first Godot launch; retain its sidecar. |
| CHVIS192 plan | `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970` | Prepared | Run `CH192_F1A69E6DDED9204903F32E07DCB8DE43`; binding `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`. |
| CHVIS192 controller | `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d` | Prepared | Separates version `string`, Git `hash` prefix and full executable SHA. |
| CHVIS192 scene | `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516` | Prepared | Exact CHVIS192 scene included directly in candidate argv. |
| CHVIS192 candidates | 18 | Pending | Fresh P13 approval required; zero approved. |
| APPLY V1 | signed value `-2119958528` | Failed read-only gate | UInt32 overflow before writes. |
| APPLY V2 | `CONTROL_PATH_BUDGET_EXCEEDED` | Failed read-only gate | `.json.sha256.tmp` path measured 222 chars; before directory creation/journal/Apply. No V2 Apply. |
| APPLY V4 build | exact package report/sidecars | Built and independently verified | Independent package/source audit 30/30; CHVIS192 identity 12/12; py_compile 4/4; 122 payloads; short control-temp map; 220-char path budget. Target PS5.1 and active passes pending. |
| V4 ValidateOnly | pending | Read-only target gate | Require 125 members, 122 payloads, 32 pins, 2 anchors, all path budgets and zero writes. |
| V4 active Apply pass 1 | pending | Actual first pass | Expect 122 payloads + journal + install receipt. |
| V4 active Apply pass 2 | pending | Idempotence | Expect 0 new, 122 identical, no payload writes. |
| V4 installed-state test | pending | Target audit | Rechecks archive, receipt, journal, all payloads, source/anchor pins and incident evidence. |
| Drill visual full-frame | `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` | PASS | 4,380/4,380 QImages; preserve. |
| Drill audio readback | `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` | PASS/operator-approved | Existing WAV evidence only; no new G4 audio processing. |
| Loop source | `LSEQ_DIRECT_CAPTURE` | Approved | Six rows, 3,990 compositions; QImage SmoothTransformation; colorimetry UNDECLARED. |

## Evidence boundary

V1, V2 and V3 did not reach Apply; each stopped in read-only validation before checkout mutation. V3's 35/35 build tests were invalid as an independent anchor oracle because the build test repeated the same wrong 65-character transcription as its manifest; V4 now loads the verified source field and rejects that transcription explicitly. V4 is only build-tested in the current environment. No claim is made for native PS5.1 AST, live ValidateOnly, Apply pass 1, Apply pass 2 or installed-state test until the operator reports those results. `E6_ACCEPTED=0/18`; fresh CHVIS192 P13=18/18 approved; P14 bound; G4 authorized, execution pending target install/preflight; G5 not authorized; release authority NONE.

| CHVIS192 V4 target Apply | ZIP `0050c10434ac03cfa03aa502dc33f12c35c5d5bc093fc79e78e68ae08c29742f`; Installer `b22c5da0cd321333e7fe5172596d6038530bcd45baf65504531ae680c3439be5` | PASS, operador | ValidateOnly 125/125+122/122+32 pins; pass 1 122 new; pass 2 0 new/122 identical. |
| CHVIS192 installed-state | 21/21 | PASS, operador | Exact archive/receipt/journal/postimages, source pins, anchors, incident preservation, D4.8 provenance. |
| CHVIS192 version identity | 12/12 | PASS, operador | Engine version `.string` and `.hash` prefix split; no Godot launch. |
| CHVIS192 P13 preflight | PASS | PASS, operador | 18 candidates and descriptors exact; preflight showed 0 approved before explicit latest approval. |
| CHVIS192 P13 binding approvals | 18/18 | Recorded | `P13-CHVIS192-001..018`, each pinned to candidate SHA, descriptor SHA, plan and exact argv; runtime remains held until runner writes each matching auth. |
| CHVIS192 P14 | `P14-SMOKE18-G4-ONE-SHOT-20261215-CHVIS192` | Approved and hash-bound | User statement recorded; final manifest SHA `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`. |
| CHVIS192 G4 final manifest | `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d` | Bound | `artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json`; scope 18/18, 8,370 compositions, 306 review PNG. |
| CHVIS192 G4 runner | `8deee8b8d3ab8fa9b3908c1f4afc529523293a1779ffed784fae27b7f36bb142` | Built | `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis192_v1.py`; supports read-only `--preflight-only` then single `--execute`; no late scene argv rewrite. |
| G4 execution | Not yet run on target | Pending local preflight/apply | Package installation is still runtime-held; actual Godot/FFmpeg execution starts only on operator's `--execute`. |


## 16 December 2026 — authorized APPLY V1 incident

| Evidence | Status | Identity / result | Scope boundary |
|---|---|---|---|
| CHVIS192 authorized APPLY V1 target ValidateOnly | `FAILED_CLOSED_BEFORE_TRANSACTION` | ZIP/installer/sidecars verified by operator; native PS5.1 parsing reached P13 check; error `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001`. | No journal, no payload writes, no runtime. |
| CHVIS192 authorized APPLY V1 attempted Apply | `FAILED_CLOSED_BEFORE_TRANSACTION` | Same P13 lookup error. | Attempt stopped before transaction creation; not an installed pass. |
| P13 approval lineage audit | `PASS_18/18` | All 18 approval payload hashes match register and G4 manifest; all 18 sidecar bytes and sidecar hashes match. | Read-only package inspection. |
| Root cause | `CONFIRMED` | Installer key used backslash; package manifest map keys use forward slash. | Installer defect, not data corruption. |
| `$ValidateOutput` guard incident | `CONFIRMED_FALSE_STALE_RESULT` | Failed assignment retained prior V4 output; the V4 status marker did not belong to V1. | Command guard corrected in re-entry instructions. |
| Corrective APPLY V2 | `BUILT_LOCAL_TESTED_TARGET_PENDING` | New ZIP/manifest/installer pair; path normalization, path/hash/sidecar cross-links and source regression test. | No target Windows AST or active-checkout install yet. |
| CHVIS192 G4 one-shot | `AUTHORIZED_NOT_STARTED` | P14 remains bound to manifest `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`. | No marker, Godot or QImage execution. |

Do not count V1 as an Apply pass. V4 remains the installed predecessor. CHVIS191 remains a separately consumed failed one-shot. E6 accepted remains 0/18 until human review.
