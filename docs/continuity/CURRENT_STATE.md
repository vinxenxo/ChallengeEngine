# CURRENT_STATE — continuidad obligatoria ChallengeEngine / Smoke18

**Corte documental:** 1 de enero de 2027  
**Checkout autoritativo:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Baseline leído:** `ChallengeEngineV01_STATELESS_AI_WORK_20261231_140210_187_c3a6ece8.zip`  
**Ámbito:** estado de proyecto y Full Smoke18. Este documento es la fotografía operativa; `VALIDATION_REGISTER.md` conserva la prueba y su límite.

## 1. Diagnóstico ejecutivo

**No estamos en cero.** C11-C 2.19.12 tiene aceptación funcional consolidada; el flujo Suite/Producer, múltiples rutas D9 de planificación y el enlace E1 de preparación están implementados; existe evidencia de preparación real Loop/Drill; se aceptó la revisión humana de 306 PNG G4; existen fuentes WAV Loop/Drill y sus crosswalks; la composición QImage D-only tiene evidencia histórica a escala de secuencia. Lo que no está terminado es convertir esas capacidades en las 18 salidas de vídeo Smoke18 aceptadas, integradas con editorial/layout y posteriormente música.

**Estado operativo Full Smoke18 al corte:**

- 18 filas canónicas: Challenge 6, Loop 6, Drill 6.
- D9 media producida/aceptada: **0/18** en el baseline del 31-12.
- E6 acceptance: **0/18** en el baseline y en la aprobación de política del 31-12.
- G5: `NOT_AUTHORIZED`.
- Release/promotion: `NONE`.
- G4: la revisión humana del conjunto de 306 PNG consta como aceptada el 18-12; no repetirla ni regenerar los PNG salvo drift real demostrado. Esta aceptación de review no es aceptación E6 de vídeos finales.
- Challenge V6 TEST_ONLY static qualification: **PASS directo verificado**. El recibo original y su sidecar están en Library; el SHA calculado desde los 19.700 bytes del recibo coincide con el sidecar. Alcance exclusivo Challenge (6 selectores / 18 variantes A-B-C), sin runtime ni medios. No autoriza captura.

## 2. Baseline y autoridad

El baseline fue verificado por bytes: ZIP de 78.620.000 bytes, CRC completo correcto, 32.415 entradas ZIP y ningún `docs/` excluido por el límite de rutas del snapshot. La documentación inventariada contiene 4.265 archivos y 4.069 contenidos únicos por SHA-256; 0 skips de documentación en el snapshot. La lista completa está en `DOCS_BASELINE_INVENTORY.json`.

Pins calculados desde los miembros del ZIP y registrados también en `CONTINUITY_PACKAGE_MANIFEST.json`:

- `release/C11C_FREEZE_PACKAGE_MANIFEST.json`: protegido.
- `definitions/c11d/production/C11E_D4_8_R1V_QUALIFICATION_ONLY_POLICY_V2.json`: protegido; no se modifica.
- `c11c-suite/c11c-producer/c11e_production_service.py`: identidad de servicio correspondiente al snapshot 31-12.
- Matrix V5: la identidad de fila aparece reconciliada 18/18, pero el inventario más reciente etiqueta el estado como `CANDIDATE_NOT_FROZEN`. No tratarla como liberada/congelada por repetir afirmaciones de handovers de 10–18 diciembre.

### Política D4.8 Smoke18 V6

El 31-12 existe un registro de aprobación de operador para V6 como base limitada de la excepción Smoke18, con Challenge primero y cualificación independiente por familia. **No** autoriza una cualificación TEST_ONLY concreta, ni captura, runtime, Godot, FFmpeg/FFprobe, D3, audio, PCM, mux, dispatch, BatchId, G5, E6 o release. La aprobación separa expresamente esas autorizaciones.

Límite de integridad: los registros de aprobación y plan de familia identifican el SHA exacto de la política V6 aprobada (`ee8177…46587`). Los bytes del payload aprobado no están en el baseline ni en Library; sólo está el sidecar del ZIP de revisión, no el ZIP. El JSON V6 de 12-12 es otro draft con hash diferente. Recuperar el ZIP/payload aprobado y verificarlo desde bytes antes de crear cualquier sucesor dependiente; nunca sustituirlo por el draft.

## 3. Estado por familia

| Familia | Completado que se preserva | Estado real y siguiente hueco |
|---|---|---|
| Challenge (6 filas; 001, 002, 004, 005, 006, 007) | Matriz 18/18 identity reconciliation; R4.3 PREPARE_ONLY 6/6 selectores, 72/72 payloads, 3.600 frames nativos @60 FPS; qualification static TEST_ONLY PASS comunicado por el operador el 01-01. | No hay captura Smoke18 ni MP4 D9 aceptado. Movie Maker AVI histórico contiene PCM incluso cuando se desactiva audio; no usar como fuente PCM-free. Ruta candidata: lectura post `RenderingServer.frame_post_draw`, aún sin implementación/contrato integrado con E1 y sin one-shot. No adoptar 60→30 ni `source_index=2*k`. |
| Visual Loop (6 filas) | Matrix V5 fija `LSEQ_DIRECT_CAPTURE` / `source_frames` como canonical D input para las seis filas; 3.990 source frames + 3.990 QImage compositions de G1; revisión humana de secuencia completa **PASS 6/6** (incidente V9, 25-11); 18 PNG G4 ya dentro de los 306 aceptados; linaje WAV reconciliado. | Cualificación independiente Loop sigue BLOCKED: colorimetría de fuente RGBA8/SubViewport `UNDECLARED`; compositor QImage V3 aún lleva pin de una política anterior, no V6 aprobado; D9.10 no emite renderer input; editorial ownership permanece HOLD. No repetir LSEQ ni review 6/6. El mismatch V1.7/V1.8 corresponde al lane L4 frame-zero, no al LSEQ full-timebase canónico. |
| Visual Drill (6 filas) | 4.380 composiciones QImage históricas en memoria; seis planes derivados; fuentes WAV existentes y revisión PNG G4 preservadas. DR-01 real MP4→QImage→MP4 diagnosticado 810/810 frames, QImage RGB byte identity y salida H.264 silenciosa. | Cualificación TEST_ONLY Drill bloqueada según ejecución comunicada el 01-01: falta un sink/escritor visual silencioso dedicado cualificado y límites/argv exactos. El diagnóstico DR-01 no constituye integración Smoke18. No usar E4C A/V ni Media Foundation. No hay D9 media 6/6. |

## 4. Arquitectura y pipeline vigentes

- Una sola fábrica de producción: **C11-C/RAMA C** (C11-C 2.19.12 como base protegida). D+E son extensiones aditivas de editorial, layout, planificación y orquestación.
- **E1 es el único propietario** de lifecycle, invocación de procesos y límites de ejecución. Las familias no pueden lanzar procesos por su cuenta.
- Challenge, Loop y Drill mantienen contratos/adaptadores distintos.
- E1B1 instalado: GUI/CLI coordinados y un binding adyacente de familia, estado `FAMILY_ADAPTER_BOUND_PREPARE_ONLY_NOT_DISPATCHED`; el intent sellado mantiene `family_adapter.status=NOT_CONNECTED_E1`.
- D9 E1VP4 del 30-12: cuatro preparaciones reales en memoria (Loop GUI/CLI y Drill GUI/CLI), validación E1 4/4, paridad 2/2, live pins 123/123; cero escrituras y procesos. Servicio E1 de ese recibo era anterior a la identidad del servicio en el baseline del 31-12: el PASS vale para esa identidad, no demuestra la preparación bajo el servicio posterior.
- D9.10 no emite todavía `renderer_input`; su salida es PREPARE_ONLY. El consumidor Drill descubierto dibuja QImage en memoria, pero no es el writer ni el renderer integrado de producción.

## 5. Editorial, layout y música

- Crosswalk V2: 18 filas Matrix V5; 30 targets editoriales (Challenge A/B/C 18, Loop 6, Drill 6), todos vinculados a row_id.
- Copy actual: `TEST_ONLY_SENTINEL_COPY_NOT_APPROVED_PRODUCTION_COPY`. Field ownership `HOLD_UNCHANGED`; ventanas editoriales `PROPOSED_NOT_APPROVED`; no se ha probado consumo efectivo del copy en píxeles finales.
- Layout Challenge: 540×960, header/body/footer 144/672/144, cadencia nativa 60 fps y 3.600 frames. La opción de 30 fps/1.800 frames es propuesta, no adoptada.
- Loop: 720×1280; viewport 504×896 en (108,192); bandas 192 px; `QImage_SmoothTransformation`; Matrix V5 consume sólo `source_frames` de LSEQ. Fuente: SubViewport PNG RGBA8 opaco; `colorimetry=UNDECLARED`, `color_transform_applied=false`; no asumir BT.709/sRGB ni aplicar transform sin contrato.
- Drill: 720×1280; header/body/footer 192/896/192; PRE_ROLL/GAME/END_CTA suman 4.380 frames.
- 10.170 frames es un **presupuesto de entrega propuesto** (Challenge 1.800 + Loop 3.990 + Drill 4.380), condicionado por la adopción de 30 fps Challenge; no reemplaza los 11.970 frames de cadencia nativa actualmente documentados (Challenge 3.600 + Loop 3.990 + Drill 4.380).
- 48 slots de audio mapeados: 18 Challenge D3, 12 WAV Loop ya existentes, 18 WAV Drill ya existentes. Mapping no equivale a aprobación G5. No generar WAV Loop/Drill nuevos.

## 6. C11-C y estado Suite

C11-C 2.19.12 cuenta con aceptación funcional consolidada: Suite 0.1.4, Producer 0.9.7, C11-A.1 54/54, C10-C physical smoke/export PASS, review de 52 vídeos PASS (27 Loop, 20 Drill, 5 Longform), Producer GUI/CLI y suite checks PASS. Se anotó una advertencia no bloqueante al cerrar Godot (`CanvasItem` RID y `ObjectDB` instance) para investigación futura. El manifiesto de freeze es un pin protegido. La documentación histórica de readiness tiene una nota anterior “freeze pending”; el baseline posterior trata el manifiesto como protegido. No se toca C11-C para Smoke18.

## 7. Regla anti-regresión

Nunca convertir `PASS` de una capa en `PASS` de la siguiente. Preparación ≠ qualification; qualification TEST_ONLY ≠ captura; captura ≠ vídeo validado; vídeo validado ≠ G5; G5 ≠ E6; E6 ≠ release. Ningún recibo se considera vigente para otra identidad de fuente sin rehash pre/post y reconciliación.


## 8. Reconciliación Loop — actualización 01-01-2027

- Matrix V5 SHA calculado desde el baseline: `aa3d95a7…f0148f`; 18/18 row identity; 6/6 Loop señalan `LSEQ_DIRECT_CAPTURE` y `canonical_D_input=source_frames`. Matrix sigue `CANDIDATE_NOT_FROZEN`; no elevar a G3b.
- G1 LSEQ run `LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`: 3.990 source PNG + 3.990 composiciones; revisión humana full-sequence `PASS 6/6` confirmada por `C11E_LOOP_SEQUENCE_INCIDENT_REGISTER_20261125_V9.md`; no repetir captura, QImage ni review.
- El informe Loop/Drill del 31-12 aún da `BLOCKED` a la familia, pero su afirmación de “full-sequence review pending” quedó supersedida por V9. La composición D-only de Smoke18 sigue sin ejecutarse.
- El snapshot `Representative` omite las carpetas PNG grandes; eso no demuestra que falten en checkout. No marcar pérdida ni recapturar sin live drift.
- `CaptureLoopFullSequence.gd` captura de SubViewport (`FORMAT_RGBA8`), escribe PNG y deja colorimetría `UNDECLARED` / transformación false. Los MP4 históricos R1V/Loop22 son referencia-only, no feed. Los composited LSEQ frames tampoco son feed D.
- El compositor QImage V3 embebe una policy SHA distinta de V6 aprobada. No invocarlo. Su sucesor debe ser ADD_ONLY y revisado contra el payload real V6.
- Challenge recibo: SHA calculado desde bytes y sidecar coincidente; `PASS_TEST_ONLY_STATIC_QUALIFICATION`, Challenge-only. No captura ni medios.

Documento técnico y crosswalk por fila: `docs/current/e/smoke18/20270101_loop_source_reconciliation/`.
