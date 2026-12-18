# C11-D → C11-E full-family roadmap V175 — 18-12-2026

## Mission

Completar D+E como fábrica de producción robusta y verificable, capaz de sustituir el camino productivo C11-C solo después de una aceptación comparativa independiente y un cutover gobernado. Smoke18 es un hito de validación esencial, no el cutover.

El proyecto acumulado ha consumido aproximadamente tres meses; el cierre de Smoke18 se ha extendido durante más de mes y medio. La prioridad desde este hito es preservar lo ganado, no volver a hacer trabajo aceptado.

## Hito 0 — Baseline y cierre visual Smoke18

**Cerrado el 18-12-2026:**
- Baseline de checkout `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`, SHA `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`.
- Matrix V5 congelada, 18 filas (6 Challenge, 6 Loop, 6 Drill).
- Challenge 18/18 invocaciones previas, 117 pares, 234 PNG; reuso read-only.
- Loop 6/6, 3.990 frames, 18 PNG; reuso read-only.
- Drill 6/6, 4.380 frames, 54 PNG; seis decodificaciones FFmpeg vídeo-only por pipe.
- Global: 8.370 composiciones Loop+Drill, 306 PNG, 18 recibos de fila, sin first failure.
- Revisión humana de 306 PNG aceptada por declaración expresa del operador.
- CHVIS204 P14 y manifiesto ligados a la ejecución G4 final.
- Sin audio generado/procesado, WAV mutado, FFprobe, mux, encode, dispatch ni release.

## Hito 1 — E6 Editor + Layout + Music + G5 (siguiente)

### 1A. ADD_ONLY continuidad y preflight
- Instalar CHVIS205 en checkout activo mediante ValidateOnly y dos Apply directos.
- Ejecutar test suite Python del nuevo preflight.
- Ejecutar preflight de solo lectura y conservar su salida.
- Cerrar discrepancias de source pins antes de seguir; no tocar contratos protegidos.

### 1B. Editorial y layout
- Revalidar los seis Challenge selectors y sus 18 variantes editoriales A/B/C sin cambiar los valores o hashes canónicos.
- Loop: consumir mapping P08/D9.10 en las seis filas y mantener fuente LSEQ directa y geometría aprobada.
- Drill: consumir mapping D9.10 en las seis filas; respetar los estados PRE_ROLL/GAME/END_CTA/DONE, full-frame native y palette locks R6.
- Confirmar que no hay truncamiento, overflow, ocultación de contenido nativo o pérdida de metadatos; language permanece metadata only.
- Evidenciar lectura de campos, ventanas temporales y layout en un recibo por fila. El mapping está aprobado; el consumo efectivo en G5 requiere evidencia adicional.

### 1C. Decisiones de música
- Resolver explícitamente BPM, política de duración musical y variación.
- No usar 104 BPM ni 4 segundos por ser defaults de CLI.
- No inferir duración musical a partir de la duración de juego sin decisión.
- Mantener seeds de gameplay separados de los seeds de música.
- Mantener A/B con el mismo seed; C cambia solo el seed musical.
- CH004 conserva `REUSE_CONDITIONAL_ANCHOR_ONLY`; comprobar lineage y consumer readback antes de reusar.

### 1D. G5 prepare-only → approval → one-shot
- Construir un manifiesto de 18 solicitudes Challenge A/B/C, junto a las seis filas Loop y seis Drill.
- Preservar el audio original de Loop/Drill y sus WAV; comprobar su identidad.
- Definir exactas salidas intermedias/finales, límites, FFmpeg/FFprobe, streams, codec/bitrate, sync y QA.
- Preflight; entregar hash exacto, alcance y efectos; solicitar una autorización explícita vinculada a ese hash.
- Ejecutar una vez, concurrencia 1 y STOP_FIRST_FAILURE; no same-run retry.
- Validar PCM/WAV, parámetros de audio, sincronía, streams, contenedor, dimensiones, frames, reproducción/compatibilidad, loudness/clipping y A/B/C determinism.
- Revisión humana audiovisual independiente de los nuevos outputs.

**Exit criterion E6:** 18 filas con editor/layout/música integrada y trazable, todos los recibos y hashes, los 306 PNG aceptados más G5 outputs, QA de audio/video y aceptación humana audiovisual. No se habilita producción por ello.

## Hito 2 — E7 Matrix101

Después de E6 PASS y sin saltar gates:
- 54 Challenge
- 27 Loop
- 20 Drill
- Total 101 escenarios, ampliando cobertura de selectores, mecánicas, editor/layout, audio y rutas de ejecución.
- Matriz y manifest propios; no mutar Matrix V5 Smoke18.
- Reutilizar la lógica y evidencia solo donde exista equivalencia exacta y contrato de reuso.

## Hito 3 — E8 C11-C versus D+E full regression

Aceptación histórica y actual comparativa de C11-C → D+E:
- audio/video, composición, editor, layout y editorial;
- GUI y CLI, operación Windows, errores y recuperación;
- semillas/RNG/timeline, deterministic output y fuente de contenido;
- validación de outputs, side effects, rendimiento y escalabilidad;
- contratos de producción, seguridad, paths, receipts, hashes, observabilidad, documentación y soporte;
- pruebas negativas, fallo-controlado y rollback;
- aceptación técnica independiente y matriz de diferencias/cero gaps críticos.

La regresión no puede sustituirse por Smoke18 o Matrix101 aislados; requiere evidencia de la familia histórica completa y aprobación independiente.

## Hito 4 — Cutover separado y sustitución de C

La sustitución de C11-C necesita:
1. E8 aceptado independientemente.
2. Cero gaps críticos o excepciones aprobadas y documentadas.
3. Manifest/build de release inmutable con hashes y SBOM/inventario requerido.
4. Prueba real de instalación, operación, recuperación y rollback.
5. Autorización de cambio/producción y release específica.
6. Plan de coexistencia y retirada de C11-C, con criterios de vuelta atrás.
7. Decisión explícita de que D+E es la autoridad productiva.

Hasta que se cumpla, C11-C sigue siendo la autoridad de producción. E6/E7 no sustituyen a C.

## Principios de continuidad

- No rehacer auditorías aceptadas sin drift concreto.
- Nunca repetir un one-shot consumido.
- Preferir sucesores mínimos con tests contra el contrato consumidor real.
- Mantener un ledger de incidentes y decisiones, junto al master handover y prompts de ventana.
- El preflight no genera medios y no se confunde con runtime.
- Los hashes se derivan de bytes del baseline o checkout vivo, nunca de logs truncados.
