# C11-E Smoke18 — reconciliación forense de evidencias

**Fecha de auditoría:** 28 de noviembre de 2026  
**Resultado:** `EVIDENCE_RECONCILED_NOT_SMOKE18_CLOSED`  
**Alcance:** lectura del checkout ZIP aportado y de los recibos/paquetes históricos disponibles en la Biblioteca. No se modificó el checkout activo del usuario.

## 1. Conclusión ejecutiva

Ahora tenemos una línea de evidencia rastreable para Challenge, Loop y Drill. No es correcto decir que todos los intentos fueron fallidos ni que no tenemos nada: hay tres resultados terminales de familia con recibos, informes y enlaces de evidencias que se han vuelto a hashear desde el ZIP de checkout aportado. También hay fallos históricos y suites de pruebas que fallaron por pins obsoletos o por ejecutarse fuera del contexto de paquete requerido.

Tampoco es correcto decir que Smoke18 esté cerrado. La matriz interna de 18 filas puede reconstruirse, pero hay un desacuerdo de identidad entre el ZIP de referencia de la matriz y el ZIP de checkout recién aportado; faltan payloads audiovisuales esenciales para un rehash completo; no existe un runner común integrado; E6 aceptados sigue en **0/18**; G4 está bloqueado y G5 no autorizado.

## 2. Integridad de esta auditoría

- Dos procesos independientes ejecutaron el verificador de reconciliación.
- Cada proceso obtuvo **68/68 comprobaciones PASS, 0 FAIL**.
- Los dos JSON de resultado son byte-equivalentes y tienen SHA-256 `283301dc053978d3200b5d4a4050a6111694bf3a7e13a5fb15b190426e4591c5`.
- Se rehashearon recibos y manifests existentes desde la copia extraída del ZIP de checkout. No se ejecutó Godot, FFmpeg ni FFprobe. No se generaron PNG, WAV o MP4. No hubo escrituras en el checkout activo.
- Esto es una auditoría de identidad/procedencia/recibos y no una aceptación de producto ni una reproducción de los ensayos audiovisuales históricos.

Verificador: `SMOKE18_FORENSIC_VERIFY_V1.py` (SHA-256 `7ac60b90bc7869694da406feda74843a4af18196ce4cd0e29a886803d63bbdfa`).

## 3. Qué evidencia válida tenemos

### Challenge — G2 runtime readback terminal

**Run:** `E6CHALLENGERB_20261126T162227Z_8A803EE5`  
**Estado:** `PASS_CHALLENGE_18_NESTED_RUNTIME_READBACK_TEST_ONLY`  
**Receipt SHA-256:** `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`  
**Report SHA-256:** `010304359ad609f73142c773c9cc8e9bf3e6ec6f820e723dec1947e5a9916bd5`

El resultado terminal contiene 18/18 probes `PASS_TEST_ONLY`: seis selectores (`CHALLENGE_001`, `002`, `004`, `005`, `006`, `007`) por tres variantes (A, B_REPEAT, C_CHANGED_MUSIC_SEED). El plan acredita 19/19 procesos Godot (un editor import más 18 lecturas), 36/36 hashes de logs y 12/12 dependencias del manifiesto revalidadas contra el checkout aportado. No se generaron medios, audio ni entrada de renderer. La autorización one-shot quedó consumida; no repetir G2.

Los dos intentos anteriores se conservan como fallos separados: `E6CHALLENGERB_20261125T222517Z_C84328B3` (timeout de import/editor, salida -9) y `E6CHALLENGERB_20261126T124713Z_DC4CA2DC` (marcador de error en `01_CHALLENGE_001_A`). No se mezclan con el run terminal PASS.

El fallo fresco de `test_c11e_e6_challenge_drill_readback_audit_v1.py` no invalida el G2 terminal, pero el defecto del auditor es más profundo que una constante obsoleta. En el checkout, el auditor declara `eba81fff...` y también lee el plan histórico `E6CHEDITORIALBIND_20261119T074340Z_361029B4`, cuyo propio `consumer_source_pins.consumer_sha256` conserva ese SHA histórico. Probé en una copia aislada cambiar solo la constante del auditor a `c0fb83b9...`: el suite pasó de 9/1 a **8/2**, porque dos pruebas detectan `CHALLENGE_CONSUMER_PIN_IN_PLAN_MISMATCH`. Restauré el archivo original byte por byte (SHA `bab22a8d9876ad4cf68c909b7a549f5899984788cfa158483abe73659f665579`). No debe mutarse el plan ni el recibo histórico. La solución es un contrato de auditoría versionado que compruebe por separado la cadena del binding histórico y la cadena del G2 terminal actual. Informe y log del experimento incluidos en el dossier.

**Límite:** G2 solo prueba consumo/readback del consumidor editorial D en modo test-only. No prueba composición audiovisual final ni aceptación E6.

### Loop — LSEQ full-timebase terminal

**Run:** `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`  
**Estado:** `PASS_SIX_LOOP_FULL_TIMEBASE_SOURCE_AND_QIMAGE_PNG_SEQUENCES_TEST_ONLY_PENDING_OPERATOR_FULL_SEQUENCE_REVIEW`  
**Receipt SHA-256:** `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`  
**Report SHA-256:** `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`

Seis selectores, **3.990 source frames y 3.990 QImage compositions**, repartidos en 660/690/660/600/690/690. Los 12 manifests JSONL se han hasheado; sus 7.980 registros tienen índices contiguos y PTS `index × 512`, con `time_base=1/15360`. El run usó tres procesos Godot, sin vídeo de duración completa, audio, FFmpeg, FFprobe ni mux. La autorización one-shot se consumió; no repetir LSEQ.

La evidencia de cierre de fuente mantiene 116 PASS, 2 PENDING, 0 FAIL. Sigue pendiente completar colorimetría y la decisión/revisión visual del resampler; `L2_READY=false`. El registro de aceptación visual solo cubre los seis compuestos QImage de **frame cero**, no las secuencias completas. El G3 no debe interpretarse como aceptación visual full-timebase.

**Limitación de rehash:** el ZIP de checkout aportado no contiene los PNG de origen ni compuestos. El archivo visual citado por `L4_VISUAL_ACCEPTANCE_V1`, `e6_l4_attempt5_capture_namespace_alignment_v1.zip` (12.914.785 bytes; SHA-256 `fe3d1faa789cd4af6bfc41f5d5f67376cb7973a32502933355f19e667829b231`), no venía en los materiales aportados. No repetiremos las 3.990 capturas para suplir un archivo ausente.

### Drill — seis recibos E4C enlazados en G3

**Readback estático:** `E6CDREADBACK_20261125T191800Z_FCEBD2BB`  
**Estado:** `PASS_STATIC_CHALLENGE_AND_DRILL_RECONCILIATION_RUNTIME_HELD`  
**Receipt SHA-256:** `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867`  
**Report SHA-256:** `024bd018965cbc81daae8189164a90883972de94b5d2afbb039539a42816db9b`

G3 enlaza seis receipts E4C individuales y cada archivo de receipt presente en el checkout coincide en tamaño y SHA-256:

| Fila | SHA-256 del receipt | Bytes |
|---|---|---:|
| E6-DR-01 | `f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7` | 83131 |
| E6-DR-02 | `57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7` | 83156 |
| E6-DR-03 | `930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606` | 83133 |
| E6-DR-04 | `eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b` | 83256 |
| E6-DR-05 | `6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61` | 83132 |
| E6-DR-06 | `5644ffa386c2d1388e7dd657cb566c796a87de93b22c28bd84197dbb8ad3a224` | 83256 |


Los enlaces históricos acreditan 91 source pins por fila y 1.680 checks históricos (280 por fila). La decisión registrada es reutilización candidata, no regeneración. Los receipts son íntegros, pero los WAV, MP4 nativos y árboles completos de 91 archivos por fila no están en el ZIP de checkout recién aportado, por lo que no se han rehasheado esos medios/fuentes.

Los MP4 finales E4C no son entregables E6 finales: la copia E4C no coincide con la fixture editorial E6 (`E6 · DRILL EN PRUEBA` / `CONTROL DE SERIES EN PRUEBA` / `INICIAR SERIE`). No se debe regenerar gameplay ni música; el trabajo pendiente es revalidar componentes fuente cuando estén disponibles y recomponer la capa editorial E6, encode/mux y QA.

## 4. G0 y G3

- **G0:** `G0A3_20261127T164951Z_CE264929`, terminal PASS. Receipt SHA-256 `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4`. Cerrado; no repetir.
- **G3:** `G3CLI_20261127T205708Z_1D456212`, terminal PASS. Receipt SHA-256 `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e`. Los tres readbacks de familia son `D9=PLANNED` y `E1=PASS_E1_PREPARATION_ONLY`. 11 source pins antes/después coinciden y se vuelven a hashear contra el checkout aportado. No se invocaron Godot, FFmpeg, FFprobe, audio, mux, renderer, dispatch ni medios. G3 demuestra preparación/readback CLI de las tres familias, no producción audiovisual.

Hay documentos de autoridad antiguos que todavía describen G3 como no ejecutado/preparado. La cronología debe actualizarse con el receipt terminal de G3, sin modificar la evidencia original.

## 5. Matriz Smoke18: 18 filas sí, freeze no

Las 18 identidades de fila recalculan correctamente: 6 Challenge + 6 Loop + 6 Drill. La matriz V1 tenía un pin D4.8 de 65 caracteres (una `c` adicional). La V2 corrigió el pin a 64 caracteres, pero no actualizó su `matrix_identity_sha256`; el hash raíz recalculado para el contenido V2 es `53681ded24e2a2b24096cd2415cded9e4c952d87102e306aa867ae6d6eed5c5a`.

Se ha construido una **candidata V3 no congelada**, conservando los 18 row identities y usando el pin D4.8 correcto de 64 caracteres: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. Su `matrix_identity_sha256` recalculado es `3f099c782743cc3bbf22df7bf96fb3b2b1204d24cc55f956e07105c7d3cdd9de`; el archivo candidato tiene SHA-256 `1ed6b28fb3d2a0dda87f4823f8627f7a72b3fae99bedb94ee41308c1889cf2e6`. La candidata no está congelada ni aprobada.

La V3 se mantiene explícitamente como candidata porque la matriz original referencia el ZIP `ChallengeEngineV01_STATELESS_LATEST_CHECKOUT_271126.zip` SHA `dd050012d500d735f1a3f9be4b9055a3d39d454ef2c7cf0b8a71673b3ee4b079`, mientras que el checkout ZIP aportado ahora es `ChallengeEngineV01_STATELESS.zip` SHA `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`. Se verificaron 22 pins fuente y otros enlaces críticos contra este nuevo snapshot, pero no se ha demostrado equivalencia binaria/semántica de los dos ZIP ni se han aportado los medios faltantes. No congelar V3 aún.

## 6. Revisión honesta de las suites de tests

Estas ejecuciones frescas fueron tests Python offline en Linux Python 3.13.5. No son pruebas Windows PowerShell, Godot ni producción audiovisual.

| Suite | Resultado | Interpretación |
|---|---:|---|
| Challenge readback | 9 passed / 1 failed | Fallo del auditor legacy: su constante y el plan histórico enlazado están fijados a `eba81…`. Experimento aislado cambiando solo la constante: 8/2 por pin divergente dentro del plan histórico. No invalida G2; exige auditor version-aware. |
| Challenge preparation | 26 passed / 1 failed | El test recorre el root del checkout, donde existe `AGENTS.md`; espera el root de paquete staged. Contexto de prueba incorrecto, no un fallo del ejecutor. |
| G3 CLI plan readback | 31 passed / 3 skipped / 15 subtests passed | Suite fresca ejecutada en la ruta correcta. |
| Reuse requalification | 28 passed / 6 failed | Los seis tests requieren instalador, runner y `PACKAGE_MANIFEST` en el root staged `/mnt/data`; no estaban ahí al ejecutar sobre el checkout desnudo. No es PASS completo. |
| Loop full-timebase | 43 passed / 6 failed / 6 deselected | Los seis fallos necesitan `I.ps1`, approval runner, `PACKAGE_MANIFEST` y runbook bajo el root staged de paquete. No es PASS completo. |

Estas suites deben estabilizarse con sus fixtures de paquete correctos antes de atribuirles un PASS global. No se debe repetir G2/LSEQ/E4C para arreglar tests de auditoría/contexto.

## 7. Auditoría del último overlay y su harness

El último intento V1.1.3 R1 tuvo un resultado distinto de las versiones anteriores:

- El preflight nativo de Windows PowerShell 5.1 terminó `PASS_PREFLIGHT_ONLY_NOT_INSTALLED` con 31 payloads.
- El harness terminó `PASS_APPLY_POSTIMAGE_ROLLBACK_VERIFIED`: preflight PASS, Apply en sandbox PASS, postimage PASS, control negativo PASS y rollback PASS. Creó 31 archivos y retiró esos mismos 31.
- `LIVE_CHECKOUT_WRITES=0`; el checkout activo no recibió escrituras y el overlay no quedó instalado.

Las invocaciones posteriores del rollback independiente fallaron porque se le proporcionaron entradas que no eran un recibo de instalación real: primero la ruta literal de ejemplo `C:\FULL\PATH\...`, después el recibo del harness (schema distinto) y finalmente el recibo de preflight (`NOT_SUCCESSFUL_ADD_ONLY`, porque no había ejecutado Apply en el checkout real). Esos cierres `FAILED_CLOSED` fueron el comportamiento correcto ante recibos inválidos, pero **yo no debí indicarte ejecutar esas invocaciones**: el harness ya había completado el rollback de su sandbox. No existía un Apply real pendiente que revertir.

Conclusión: el ciclo de seguridad del instalador se probó correctamente en aislamiento; no se instaló documentación en el checkout y el runner tampoco quedó integrado. No volver a ejecutar el rollback independiente sobre esos recibos.

## 8. El runner Smoke18 anterior no está integrado

El artefacto `c11e_e6_smoke18_plan_runner_v1.py` tiene SHA-256 `32cde4e11fc26448bf3e4bfbb88a78f4ea34c690304789db6203241d158e6bd2`. Sus 22 source pins, cinco historical receipt pins y seis Challenge definition pins coinciden con el checkout exportado. Sin embargo:

- su matriz V3 predeterminada no está en el checkout suministrado;
- las matrices disponibles V1/V2 ligan el snapshot SHA anterior `dd050…`, y el runner las rechaza al cotejarlas con el nuevo ZIP `0e8e…`;
- el overlay anterior solo fue aplicado y revertido en TEMP; `LIVE_CHECKOUT_WRITES=0`;
- por tanto, el runner no está instalado ni listo para ejecutar en el checkout local.

Este runner fue un prototipo PLAN_ONLY y no un orquestador audiovisual Smoke18. No se debe lanzar como si produjera las 18 filas.

## 9. Qué hace realmente el código ejecutable del checkout

La inspección de los entrypoints confirma por qué los resultados terminales de familia aún no forman un runner de producción Smoke18:

- `c11c-suite/c11c-producer/c11e_production_cli.py` se describe como facade de preparación E1. Su único interruptor audiovisual es `--execute-drill-av`, que llama una vez a `execute_drill_av_request(...)` con un único JSON de petición. No acepta una matriz Smoke18 ni hace un loop de 18 filas.
- `tools/c11d/d9/c11e_e4c_drill_execution.py` valida una petición individual `visual_drills` (familia y tier), crea un único output root y ejecuta la cualificación A/V E4C para esa selección. Es un adaptador individual, no batch Smoke18.
- `tools/c11d/d9/c11e_e6_challenge_prepare_only_orchestrator_v1.py` prepara 6 grupos, 18 intents E1 y 18 D envelopes. El código fija explícitamente Godot, renderer, FFmpeg, FFprobe, audio, mux y medios a `False`; no es el ejecutor audiovisual Challenge.
- `tools/c11d/d9/c11e_e6_l4_loop_six_selector_executor_v1.py` ejecuta captura de un frame directo por selector y composición QImage frame-zero. Su recibo declara `source_frame_zero_only=True`, `full_duration_video_render=False` y `smoke18=False`. No genera los seis MP4 finales.
- `tools/c11d/d9/c11e_e6_loop_option_c_frame_compositor_v3.py` contiene la composición RGB24 de un frame; no es una ruta de encode/mux final.

Por tanto, el trabajo de ingeniería no es “conectar un botón Smoke18” a estos entrypoints. Faltan tres ejecutores/consumidores audiovisuales familiares con contratos de salida E6 y luego un coordinador común que llame exactamente a esos ejecutores con límites y recibos por fila.

## 10. Bloqueos actuales para Smoke18

1. **Identidad:** reconciliar formalmente el ZIP de autoridad `dd050…` con el checkout ZIP `0e8e…` y conservar pruebas de equivalencia; validar la candidata V3 con la fuente real.
2. **Challenge:** corregir el pin del auditor y cerrar el contrato de un ejecutor A/V multiselector para seis selectores; cinco filas requieren A/V final nuevo. CH004 solo ofrece componentes históricos condicionales.
3. **Loop:** obtener el archivo visual de fuente faltante para rehash; cerrar colorimetría/resampler; establecer el D consumer y la ruta Option C final de encode, música, mux y FFprobe sin normalizar a ciegas `yuvj420p/pc`.
4. **Drill:** revalidar los medios originales MP4/WAV y los source trees; implementar el consumidor de fixture editorial E6 y recomponer/muxear seis entregas reutilizando gameplay/música, no regenerándolos.
5. **Común:** orquestador CLI con comandos/argv allowlisted, hashes/versions de ejecutables, límites y concurrencia de procesos, inputs por fila, output roots vacíos, cardinalidad, timeouts, stop-on-first-failure y receipts.
6. **Gobernanza:** la policy está en draft y el Execution Manifest está unarmed. Faltan 13 elementos antes de G4. Las aprobaciones de policy y manifest deben ser separadas y por hash exacto. No ejecutar G5 hasta la autorización explícita.

## 11. Qué no se repetirá

No se repiten G0, G2 Challenge, LSEQ ni E4C Drill. Sus autorizaciones one-shot están consumidas y sus evidencias terminales están presentes. No se generaron medios durante esta auditoría. Primero se repara la autoridad de auditoría, se recuperan los payloads faltantes y se implementan los ejecutores que no existen todavía.

## 12. Resultado final

**Tenemos evidencia histórica terminal y comprobada para los tres dominios, pero no tenemos Smoke18 final cerrado.** El estado riguroso es: identidades de fila 18/18 reconciliadas en candidata; G0 y G3 cerrados; Challenge G2 18/18 test-only; Loop LSEQ 6/6, 3.990+3.990 secuencias test-only con dos pendientes y scope visual frame-zero; Drill seis receipts E4C íntegros y 1.680 checks históricos; E6 aceptados **0/18**; matriz no congelada; G4 bloqueado; G5 no autorizado.
