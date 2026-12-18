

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

## ACTUALIZACIÓN V52 — 16-12-2026 — sucesor CHVIS193

**Último estado autoritativo:** CHVIS192 G4 consumió su one-shot y terminó `FAILED_STOP_FIRST_FAILURE_NO_RETRY` por `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`; `completed_stages=[]`, 0/18, 0 capturas aceptables, Loop/Drill sin iniciar. Su marcador y logs son inmutables. No reintentar CHVIS192.

**Decisión del operador:** crear un sucesor limpio CHVIS193; no reconstruir Smoke18 ni repetir auditorías aceptadas. El objetivo sigue siendo 18 filas, 306 PNG de revisión, revisión humana y G5 posterior.

**Corrección de identidad:** el nuevo controlador `C11EChallengeVisualPixelCaptureController_CHVIS193.gd` valida `Engine.get_version_info()` por `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`; comprueba prefijo Git `a13da4feb` y SHA-256 de ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`. El campo `string` es diagnóstico, nunca comparación de autorización. Se añade probe headless de identidad sin escena Challenge ni composición.

**CHVIS193 actual:** run `CH193_0BD4640459C20C1B9C66F8DF1B7E3AD5`; plan y 18 descriptores/candidatos regenerados conservando las seis filas, 18 variantes, seeds, sample frames, configs y sobres editoriales de la línea CHVIS180. P13 18/18 queda ligado al nuevo controller/scene/descriptors/argv y mantiene `runtime_authorized=false`. No se ha creado ninguna autorización runtime.

**P14:** NO APROBADO para el nuevo manifiesto. El permiso vigente autoriza crear el sucesor, no se hereda el one-shot P14 de CHVIS192. El paquete contiene un G4 manifest prepare-only y P14 pendiente; no contiene manifiesto final ni binding. No ejecutar `--execute`.

**Siguiente control:** instalar el overlay CHVIS193 mediante dos Apply directos en el checkout activo, ejecutar los tests nuevos y `c11e_smoke18_chvis193_p13_preflight.py`; después ejecutar una única prueba headless de identidad Godot sin render/scene, inspeccionar su resultado y vincular el nuevo P14 al hash final cuando exista aprobación explícita.

**Se mantiene:** G0/G1/G2/Drill E4C/G3, Matrix V5, D-only V3, D9.10, P08, QImage `SmoothTransformation`, Loop LSEQ directo y Drill video-only FFmpeg/RGB24. No repetir esas auditorías. G5/audio, WAV mutation, D3, FFprobe, mux, encode, dispatch y release siguen no autorizados. E6_ACCEPTED=0/18 hasta revisión humana.

# C11-E master handover V51 — CHVIS192 G4 authorized APPLY correction

**Checkpoint:** 16 December 2026, 12:45 Europe/Madrid. **Current continuity authority for this workstream.**

## 1. Active checkout and non-negotiable rules

- Active checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- 14-Dec uploaded snapshot SHA `8705c58e606e418c34b697615cea3db0e8078fd9b7ed1e61503f64f4fc51c396`, 72,255,294 bytes: read-only evidence/context only. Never extract it over the checkout.
- No Git/HEAD/status assumptions, no clone, no full checkout copy or staging checkout. Operator-managed commits.
- Windows PowerShell 5.1 native AST before installer mutation; Python 3.13.14; PySide6 6.11.2; Godot 4.7.1 Mono; FFmpeg 9.0. No FFprobe in G4.
- Strict ADD_ONLY, no overwrite, exact package/member/hash/sidecar, source-pin, path and reparse validation. Preserve first failures and consumed one-shot markers.
- C11-C production/freeze, D4.8 V2, core audio, timeline, RNG/canonical seeds and existing WAV bytes remain untouched. C11-C remains production authority.
- G4 visual only: no audio processing, D3, FFprobe, mux/encode, dispatch, G5 or release.
- `AGENTS.md` and `.continue/rules/CONTINUE.md` are not continuity requirements/protected pins.

## 2. Mission and roadmap

Complete E6 Smoke18, then E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill), then E8 C11-C→D+E full historical visual/audio/layout/editorial/GUI/CLI regression and independent acceptance, then a separate cutover decision. E6/E7 are not cutover. C11-C remains production authority until governance approves otherwise.

Current roadmap: `docs/current/e/smoke18/20261216/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V171_20261216.md`.

## 3. Frozen lineage and accepted evidence

- Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; root identity `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.
- Output Contract V2 `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a`; Policy V6 `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d`; P08 `3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52`.
- Immutable anchors: C11-C `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- P12 V1.2 operator result 291/291 PASS. D-only semantic V3 installed: 196/196 package, 84/84 source chain, 17/17 tests PASS.
- Reuse accepted G0, G1 LSEQ, G2 Challenge, Drill E4C, G3 CLI receipt `G3CLI_20261127T205708Z_1D456212`, existing Drill audio readback `DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463` (operator-approved), and full-frame visual `DRILLE6FULLFRAME_20261201T213314Z_349D64B4` (4,380/4,380 QImages). Do not duplicate them without a real regression.

## 4. CHVIS191 G4 failure — preserve, never retry

CHVIS191 G4 manifest SHA `d798feb6a8a18f5e2f9cf1074d2f7fb28f138ec700e019bd03d55c98e971aa4b`; package ZIP SHA `5f417ff5fa1874bc6e4342c64948ec954566569efe4c8dc743e2f29f597281b6`. Preflight passed, first Challenge process exited 2 at version-identity guard. Godot banner contained `4.7.1.stable.mono.official.a13da4feb`; controller compared that to `.string`, although `.hash` is a distinct field. `G4_RUN_STATE` has `completed_stages=[]`; ordinal 1 failed, not ordinal 2.

Preserve old state, consumed marker, first runtime authorization+sidecar and process log. No capture, Loop, Drill, QImage, FFmpeg or audio processing started. Never rerun or reset CHVIS191.

## 5. CHVIS192 clean prepare-only successor

Run ID: `CH192_F1A69E6DDED9204903F32E07DCB8DE43`. Plan SHA `4049d94158ff86c10c90e8c3b31e4ea06a1c2bb3c2ae8e024d2048054c7a5970`. Binding SHA `48c03d1002130503f41f9995672fad68547c15b04b6c1dfead7501d98ceee7a3`. Controller SHA `6cda6aefb2a47c9491d64789aa3e007de49d7e6fd4126f9d4c7aca26db0e502d`. Scene SHA `be9f35033915c5fc6b844cffc028a0003dc5b3ad7479f86b2aefab5f70189516`. Actual P13 process argv includes the CHVIS192 scene directly (no late rewrite).

Controller contract checks:
- `Engine.get_version_info().string` == `4.7.1.stable.mono.official`.
- `Engine.get_version_info().hash` starts `a13da4feb` (min prefix 9).
- Full Godot executable SHA `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d` and exact path retained.

There are 18 new P13 candidates pending. CHVIS191 approval records cannot be transferred. No P13 approval, new P14, runtime authorization or G4 permission is present in CHVIS192.

## 6. APPLY V1/V2 failures and V4 correction

V1 `-ValidateOnly` stopped before writes because ZIP `ExternalAttributes` is signed Int32 and the direct UInt32 cast overflowed at `-2119958528`. V2 corrected this using `BitConverter`, retaining symlink detection, but then failed a later read-only check because it appended `.tmp` to the full journal sidecar name and measured 222 characters. The V2 attempt stopped before directory creation, journal creation or payload writes. Neither V1 nor V2 was applied.

APPLY V3 `-ValidateOnly` then stopped at `PROTECTED_ANCHOR_PIN_IDENTITY_INVALID`, also before writes. Its manifest and its build test copied the 65-character `superseded_transcription` from the D4.8 reconciliation record instead of the authoritative 64-character `verified_sha256`. The V3 build test repeated the same wrong literal, so its 35/35 PASS was not an independent source-of-truth check and must not be treated as anchor verification. The live D4.8 anchor was not shown to have drifted. The correct verified value is taken from `authority_pin_correction.verified_sha256`, cross-checked against `source_rebind_verification.protected_anchors`, and required to be 64 lowercase hex characters with 12,996 bytes. APPLY V3 was never applied.

V4 is a coherent rebuild from the verified V2 source package, not a patch over V3. It retains the bit-preserving archive attribute reader and `0xA000` symlink rejection. It defines six short same-directory control temporaries up front, uses the same variables for preflight and actual writes, and tests every payload target/temp and control target/temp against the 220-character cap. It installs 122 exact payloads, including a target installed-state audit test. The build test independently loads the V5 reconciliation record and verifies that the installer pin, manifest pin, manifest provenance and installed-state test all use the `verified_sha256` value and reject the superseded transcription. See the V4 RCA and compliance record.

## 7. Required active-checkout Apply procedure — two actual passes

Both Apply passes run directly on the actual active checkout, as was done for the C branch. No clone, full checkout copy or staging checkout.

1. Keep exact V4 ZIP + sidecar and V4 installer + sidecar together in Downloads. Verify the supplied SHA-256 values. Run V4 `-ValidateOnly` from checkout root; it must pass native PS5.1 AST, 125 ZIP entries, 122 payloads, 32 live pins, 2 immutable anchors, CHVIS191 incident preservation, ADD_ONLY/collision/reparse and all 220-char target/temp/control-path gates. It must report zero checkout writes.
2. **Pass 1:** run exact V4 `-Apply` once on active checkout. Expected `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`, 122 payloads, durable precommit journal, receipt+sidecar.
3. **Pass 2:** run the same exact V4 installer and ZIP with `-Apply` again on that same active checkout. Expected `PASS_ALREADY_INSTALLED_IDENTICAL`, 0 new, 122 identical. Verify first receipt+journal+sidecars and all 122 postimages; no payload writes.
4. Run `test_c11e_smoke18_chvis192_apply_installed_state_v1.py` and the existing version-identity test, then read-only P13 preflight.

`-ValidateOnly` is not counted as a pass. If a journal exists without committed receipt, preserve it and stop; same-run retry is prohibited. Do not switch package or delete transaction artifacts.

## 8. CHVIS192 APPLY V4 — target active-checkout result confirmed

The operator completed the exact V4 ZIP and installer identity checks (both SHA-256 values and sidecars PASS) and ran the installer directly on the active checkout:

- ZIP: `0050c10434ac03cfa03aa502dc33f12c35c5d5bc093fc79e78e68ae08c29742f`.
- Installer: `b22c5da0cd321333e7fe5172596d6038530bcd45baf65504531ae680c3439be5`.
- `-ValidateOnly`: `POWERSHELL_51_AST_PARSE=PASS`, 125/125 archive members, 122/122 payloads, 32/32 live source pins, incident preserved, ADD_ONLY preflight PASS, all path budgets PASS, zero writes.
- Active-checkout Apply pass 1: 122 new files, durable precommit journal, atomic create-new writes, committed receipt, `PASS_INSTALLED_PREPARE_ONLY_RUNTIME_HELD`.
- Active-checkout Apply pass 2: 0 new, 122 identical unchanged, `PASS_ALREADY_INSTALLED_IDENTICAL`.
- Installed-state test 21/21 PASS; CHVIS192 version identity 12/12 PASS; read-only P13 preflight PASS. No Godot, QImage, FFmpeg or audio runtime operation was invoked during installation.

This completes and closes V4. The active checkout is the only test target; no clone/staging checkout was created.

## 9. Fresh CHVIS192 P13/P14 and final manifest binding

The operator then explicitly approved continuing and launching the complete Smoke18 with Godot: “ya tenemos el pass verde, tienes aproved para continuar y lanzar smoke18 completo con godot”. This fresh approval is recorded in 18 exact CHVIS192 P13 binding receipts (`P13-CHVIS192-001..018`) and a new P14 source receipt; it does not reuse or reset the CHVIS191 consumed marker.

- P13: 18/18 exact candidates approved as binding records. Each record binds the current candidate SHA, descriptor SHA, plan SHA/binding, six exact user arguments, selector/variant/scenario and its CHVIS192 run ID. `runtime_authorized=false` remains true in all candidate and P13 approval records; no controller authorization files exist before execution.
- P14: fresh one-shot approval for `SMOKE18_G4_VISUAL_ONLY`, bound to the exact final G4 manifest hash in `P14_FINAL_MANIFEST_BINDING_V1.json`.
- G4 manifest path: `artifacts/tests/c11e/e6_g4_smoke18_visual_v7_control/G4_EXECUTION_MANIFEST_V1.json`. SHA-256: `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_one_shot_runner_chvis192_v1.py`. SHA-256: `8deee8b8d3ab8fa9b3908c1f4afc529523293a1779ffed784fae27b7f36bb142`. It uses exact P13 process argv with the CHVIS192 scene and has separate `--preflight-only` and `--execute` modes. Preflight performs all read-only gates and does not create the one-shot marker.

The G4 scope remains exactly 18 rows / 18 Challenge processes / 3,990 Loop LSEQ compositions / 4,380 Drill compositions / 8,370 total visual compositions / 306 review PNG. Execution order Challenge → Loop → Drill, concurrency 1, STOP_FIRST_FAILURE, 180 seconds per Challenge, no automatic retry. Loop uses LSEQ direct capture and QImage SmoothTransformation. Drill uses video-only FFmpeg RGB24 stdout piping. No audio, WAV mutation, D3, FFprobe, mux/encode, dispatch, G5 or release.

## 10. Current delivery and execution boundary

The authorized bundle has been built and locally cross-checked. Its Add-only installer must be validated and applied twice on the active checkout. Package installation does not invoke runtime tools. After installation and the included bundle test, run the runner's `--preflight-only`; only on a complete PASS run `--execute` exactly once. `--execute` consumes the CHVIS192 one-shot before the first process/pixel operation. Any failure is `STOP_FIRST_FAILURE_NO_RETRY`.

G4 completion does not accept rows automatically: `E6_ACCEPTED=0/18_PENDING_HUMAN_VISUAL_REVIEW`. G5 remains unauthorized; release authority remains NONE. After G4, perform the 18-row visual review, then E7 Matrix101 → E8 full C11-C→D+E regression → separately authorized cutover. C11-C remains production authority.


## 10. CHVIS192 authorized APPLY V1 — failed before transaction; V2 correction

The operator verified the exact V1 ZIP/installer identities and sidecars, then invoked `-ValidateOnly`. The installer reached P13 record 001 and threw `P13_APPROVAL_PAYLOAD_HASH_MISMATCH: 001`. The subsequent attempted `-Apply` failed at the same check. Neither invocation reached the transaction writer. V1 is `FAILED_CLOSED_BEFORE_TRANSACTION`; do not reuse it.

**Root cause confirmed from exact bytes and source:** `payloadByPath` is keyed by package-manifest paths using `/`, while V1 constructed the P13 approval lookup with a `\`. All 18 P13 approval bytes, register hashes, G4 manifest pins and sidecars independently match 18/18. The error is a lookup-key separator defect, not corrupted P13 approvals.

**False status guard:** the supplied interactive command left `$ValidateOutput` populated with the preceding V4 output when the V1 command threw before assignment. The old V4 marker therefore remained visible and was incorrectly accepted by the following condition. Future command blocks initialize output variables, catch exceptions, and test the current invocation's result only.

V1 fails before source-pin completion, destination planning, journal creation, directories, temps or payload writes. No V1 runtime or media action occurred. V4 remains committed and unchanged; CHVIS191 failed/consumed evidence remains preserved. P13=18/18 and P14 remains hash-bound to G4 manifest SHA `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`; its one-shot has not been consumed.

Corrective package V2 normalizes P13 approval keys to forward slashes, cross-checks each approval path and both hashes against the G4 manifest, validates approval sidecars, and returns distinct missing/hash/sidecar failure codes. It also adds a standalone installer-source regression test and refreshed master/continuity/first/start prompts, roadmap, phase state, evidence ledger and D+E record.

**Re-entry:** use only the exact V2 ZIP + V2 installer pair. First run V2 `-ValidateOnly` as a separate guarded invocation. Only if the current call returns the exact no-write PASS may Apply pass 1 run. After pass 1's own success marker, run pass 2 using the same pair on the same active checkout. No clone/staging checkout. After install, run the V2 package test, installer-source regression test and read-only CHVIS192 G4 preflight. Only after all pass may the already approved CHVIS192 one-shot runner execute once.

Current state: V2 is build/test-verified; target Windows PowerShell 5.1 AST, active-checkout ValidateOnly, both Apply passes and installed-state tests remain pending. No Godot has launched; `E6_ACCEPTED=0/18`, `G5=NOT_AUTHORIZED`, release authority `NONE`. See `C11E_CHVIS192_AUTHORIZED_APPLY_V1_INCIDENT_AND_V2_CORRECTIVE_RECORD.md` for the full failure-stage evidence.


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

## Latest master handover — CHVIS201 / 2026-12-18

Milestone progress: CHVIS200 finally completed all Challenge and Loop work. Challenge: all 18 CHVIS197 invocations reused, 117 pairs/234 PNG; six top-level Challenge receipts. Loop: six rows, frame counts 660+690+660+600+690+690=3,990, six receipts and 18 review PNG. The only remaining G4 family is Drill.

Known defect: first Drill call stopped because D-only V3 `compose_drill_frame()` calls `_qimage_rgb_bytes()` on cropped `body_before/body_after/footer_before/footer_after`. That helper enforces full-frame 720×1280 RGB888 and must remain full-frame-only. CHVIS201 installs a strictly scoped in-memory AST adapter for these four crop comparisons, returns size-tagged packed RGB bytes and strips QImage stride padding. It leaves the D-only source on disk unchanged, keeps five prior memoryview setsize guards, and enforces the incoming frame full-frame contract exactly.

CHVIS201 execution strategy: create new one-shot root `e6_g4_smoke18_visual_v16`; deep-verify CHVIS200 receipts, 3,990 frame-hash records and 18 Loop review images; read-only reuse of CHVIS200 Challenge/Loop results; run only Drill 4,380 QImage compositions and 54 sample PNG. P14 binds identical aggregate `SMOKE18_G4_VISUAL_ONLY` scope and honors its explicit no-reapproval-for-identical-scope boundary. G4 aggregate remains 18 rows, 8,370 compositions, 306 review PNG. E6=0/18 pending human visual review. No G5/audio/FFprobe/mux/encode/dispatch/release.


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
