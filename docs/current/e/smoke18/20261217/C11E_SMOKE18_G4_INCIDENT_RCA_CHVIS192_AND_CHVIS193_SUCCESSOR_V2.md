

---

## ACTUALIZACIÓN V2 — 17-12-2026 — cierre de preparación CHVIS193

### CHVIS192 failure preserved

CHVIS192 remains a consumed one-shot and is never retried. The controller compared the Godot `Engine.get_version_info().string` display representation with a banner-like authorization value. CHVIS193 corrects this by checking typed `major/minor/patch/status/build`, Git hash prefix and full executable SHA. The headless identity probe now passes on the exact binary.

### CHVIS193 installer incidents closed

The preparation ZIP itself remained unchanged. Installer-only issues were: (1) literal PowerShell `` `n `` tokens; (2) UTF-8 accented statement comparison under Windows PowerShell 5.1; (3) control temp path budget regression; (4) root README ADD_ONLY collision. The final V3 installer was corrected using the staged artifact and a deterministic File.Replace recovery; it passed ValidateOnly and two active-checkout Apply passes. The later installer source-contract test launcher argument issue was corrected with a Python file-based unittest harness. No new overlay rebuild was required.

### CHVIS193 project identity check

Godot 4.7.1 stable official passed typed identity + Git prefix + complete EXE SHA. `.NET: Failed to load project assembly` was investigated: `[dotnet]` exists but is empty and the checkout has zero `.cs`, `.csproj`, `.sln` or `.slnx` files. No Mono cache deletion/rebuild was performed; it was not indicated for this GDScript controller.

### Current terminal preparation state

CHVIS193 P13 is 18/18, P14 was explicitly approved on 2026-12-17 and bound to the exact final G4 manifest. The exact manifest, P14 receipt and activation binding hashes are recorded in the CHVIS193 G4 plan V2. This does not claim G4 execution. `G4_ONE_SHOT_STARTED.json` does not yet exist; no CHVIS193 runtime authorization request or output root has been created. Next is `--preflight-only`, then one `--execute` only on PASS.


---

## Historical RCA V1

# CHVIS192 — RCA del fallo G4 y corrección CHVIS193

Fecha: 16-12-2026. Estado: incidente preservado, no reintentable.

## Evidencia exacta

- Manifest G4 CHVIS192: `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`.
- Run: `CH192_F1A69E6DDED9204903F32E07DCB8DE43`.
- Primer proceso: `GODOT_EXIT_NONZERO:1:2`; marcador `same_run_retry=PROHIBITED`.
- Error del controlador: `CHVIS192_PRE_RUNTIME_BLOCK=GODOT_VERSION_STRING_AUTHORIZATION_MISMATCH`, `_load_and_validate_authorization()` línea 181.
- Etapas completadas: 0; salidas aceptables: 0; Loop y Drill no iniciados.
- Archivo de evidencia aportado por el operador: `e6_g4_smoke18_visual_v7_and_control.zip`, SHA-256 `454e305e440d71befd49806d2a195fe7042fb317d72bbea5398903fcda09ba3d`.
- Instalación CHVIS192 V2 previa al G4: 63 altas, journal comprometido, 63/63 idénticos en el segundo Apply. Se preserva.

## Causa raíz

El guard comparaba `Engine.get_version_info().string` con `godot_version` de P13, que era la notación de banner/paquete `4.7.1.stable.mono.official`. En Godot 4.7, `string` es una representación ensamblada de `major`, `minor`, `patch`, `status` y `build`; no es el banner. La prueba previa creó un fixture artificial con el formato equivocado y reprodujo el supuesto del controlador.

## Corrección CHVIS193

- Controlador y escena nuevos; CHVIS192 queda intacto.
- Validación tipada de `major=4`, `minor=7`, `patch=1`, `status=stable`, `build=official`.
- Se conserva el prefijo de commit `a13da4feb` y SHA-256 íntegro del ejecutable `8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d`.
- `string` solo queda como diagnóstico; no interviene en la decisión.
- Runner nuevo, run ID nuevo, nuevos roots de salida y nuevos P13 links.
- 18 P13 approvals enlazados a nuevos descriptor, controller y scene hashes; runtime retenido.
- P14 one-shot nuevo pendiente. El permiso de crear el sucesor no se interpreta como permiso de lanzar el manifiesto final.

## Límites preservados

G4 es exclusivamente visual: 18 procesos Challenge, 3.990 composiciones Loop, 4.380 Drill, 8.370 composiciones y 306 PNG de revisión; `STOP_FIRST_FAILURE`, concurrencia 1 y 180 s por proceso Challenge. G5, audio decode/generation/playback, WAV mutation, mux, encode, FFprobe, D3, dispatch y release continúan no autorizados.
