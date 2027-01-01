# NEXT_ACTIONS — trabajo siguiente, ordenado y verificable

**Principio:** continuar desde lo ya aceptado. No repetir G4, LSEQ, WAV readback, DR-01, source export ni D9 PREPARE_ONLY histórico salvo drift concreto. La prioridad es cerrar las cualificaciones familiares independientes y volver al camino de producción único C11-C + D/E.

## P0 — activar esta continuidad

- [ ] Instalar este paquete en `docs/continuity/` con política ADD_ONLY. Verificar el ZIP/sidecar y los destinos; no sobrescribir nada distinto. La instalación no fue ejecutada por ChatGPT porque el checkout local no está montado.
- [x] Challenge TEST_ONLY receipt/sidecar incorporados y rehashados; PASS confirmado para Challenge-only. No repetir el runner.
- [ ] Recuperar el payload exacto del paquete de revisión V6 (su SHA está registrado en ambos artefactos de aprobación; el ZIP payload falta en Library y sólo está el sidecar). No sustituir por el draft V6 del 12-12. Tras recibirlo, rehash ZIP, manifiesto, policy payload y sidecars.

## P1 — cerrar Loop como siguiente cualificación familiar

- [x] Fuente canónica reconciliada: los seis rows Matrix V5 seleccionan `LSEQ_DIRECT_CAPTURE` / `source_frames`; MP4 históricos y LSEQ composited manifest son excluidos como D input.
- [x] G1 full-timebase: 3.990 source + 3.990 QImage composites; review humana full sequence PASS 6/6 (V9). No repetir captura/composición/review.
- [ ] Recuperar y revisar el payload exacto de política V6 aprobada; ambos approval records contienen el mismo SHA, pero el ZIP payload no está disponible en Library.
- [ ] Preparar compositor D-only successor ADD_ONLY del QImage V3: actualizar policy binding sólo después de leer V6 completo; conservar `QImage_SmoothTransformation`; no usar el Option C Box compositor ni modificar V3.
- [ ] Cerrar color source contract desde la salida SubViewport RGBA8/PNG: primaries/transfer/color-space interpretation y destino de encode. Hoy fuente explícitamente `UNDECLARED`, transformación false. No inferir BT.709/sRGB.
- [ ] Conectar compositor D-only a la frontera E1/D9 en PREPARE_ONLY (renderer input aún false); fijar frame ordering, pixel format, stride, frame bytes, dimensions, timestamps y fail-closed authorization. Sin ejecución todavía.
- [ ] Reconciliar editorial ownership/windows para los seis Loop; `HOLD_UNCHANGED` / `PROPOSED_NOT_APPROVED` no se modifican por inferencia.
- [ ] Sólo después de cerrar lo anterior, preparar un manifiesto de cualificación Loop TEST_ONLY con pins/argv/call graph/efectos/STOP_FIRST_FAILURE y pedir one-shot separada antes de ejecutar.

## P2 — cerrar Drill sin A/V mixto

- [ ] Partir del consumidor D-only QImage existente, sus 4.380 frames históricos y el diagnóstico DR-01 ya aceptado. No repetir DR-01.
- [ ] Definir un sink visual silencioso dedicado: entrada exacta (frames/format/stride), codificación, argv exacto, límites de proceso/timeout, manejo de fallos/parciales, verificación FFprobe y comprobación estricta de 0 streams de audio.
- [ ] Mantener E1 como único invocador y owner de lifecycle. El compositor devuelve frames; no lanza procesos. No crear un renderer/fábrica paralelos.
- [ ] Excluir `c11e_e4c_drill_execution.py`/wrapper E4C A/V (música/PCM/mux), Media Foundation y Phase B. Preparar cualificación estática primero; pedir autorización one-shot independiente antes de cualquier invocación.

## P3 — Challenge y contrato audiovisual común

- [x] Preservar el Challenge TEST_ONLY static PASS con receipt y sidecar ya rehashados.
- [ ] Cerrar un método de adquisición PCM-free alineado con el estado real de escena/render-loop y E1. El Movie Maker AVI histórico se descarta como fuente PCM-free porque se observó PCM aunque audio estuviera desactivado.
- [ ] Mantener 60 fps/3.600 frames nativos Challenge. No adoptar 30 fps/1.800 ni `source_index=2*k` hasta decisión explícita de timebase y prueba de fases/umbrales.

## P4 — editorial/layout y música, una vez que vídeo puede consumirlos

- [ ] Sustituir `TEST_ONLY_SENTINEL_COPY_NOT_APPROVED_PRODUCTION_COPY` sólo mediante aprobación de copy por fila/variante; no cambiar `HOLD_UNCHANGED` ni las ventanas propuestas por inferencia.
- [ ] Validar en píxeles que C/RAMA C consume los 30 targets editoriales y las geometrías/tipografías/safe areas de las tres familias. Crosswalk o JSON no prueban consumo.
- [ ] Preparar manifiesto de 48 slots: 18 Challenge D3, 12 WAV Loop existentes y 18 WAV Drill existentes. No generar nuevos WAV Loop/Drill. G5 necesita su propio manifiesto y autorización, separada de vídeo.

## P5 — integración, aceptación y release

- [ ] Reconciliar 18/18 outputs y sidecars contra Matrix V5 congelada, tras resolver status `CANDIDATE_NOT_FROZEN` del inventario y proteger la identidad exacta.
- [ ] Autorizar ejecución media D9 por one-shot, exact package hash, inputs/output roots, concurrency=1 y STOP_FIRST_FAILURE; sin retry ni overwrite salvo regla explícita nueva.
- [ ] Ejecutar review final de cada MP4 (no la review G4 de PNG ya aceptada) y generar receipts por fila; luego G5/A-V y human acceptance.
- [ ] E6 sólo puede moverse de 0/18 con evidencias finales aceptadas; E7/E8 y release quedan después de E6.

## Definición de terminado de Smoke18

18 vídeos D9 silenciosos correctamente compuestos y reconciliados; 30 targets editoriales realmente consumidos; 48 fuentes de audio identificadas y validadas; G5 con A/V, sync y listening aprobados; E6 18/18; E7/E8 completados; release autorizado. Ninguno de estos pasos se declara PASS por un PASS de preparación.

## Continuación inmediata tras aprobación Gate A

1. Instalar ADD_ONLY este overlay V4 en el checkout activo, con source-pin preflight, collision stop, postimage SHA y recibo externo en Downloads.
2. Ejecutar en el checkout sólo las pruebas sintéticas nuevas y las verificaciones estáticas del compositor V4; no importar el proyecto ni iniciar procesos. Esto completa el trabajo de revisión técnica de Gate B, no Gate C.
3. Cerrar la decisión de colorimetría Loop usando evidencia real de `LSEQ_DIRECT_CAPTURE/source_frames`; no inferir sRGB/BT.709. La revisión de secuencia G1 6/6 ya está cerrada y no se repite.
4. Formalizar la autoridad del consumidor visual E4C y probar sus límites sin invocar el wrapper A/V.
5. Integrar el RGB24 frame sink en el único lifecycle de E1: E1 debe crear/terminar el proceso y ser dueño de argv, timeout, outputs y logs; el helper sólo acepta el stream E1. Inspeccionar también las fachadas GUI/CLI activas antes de conectarlo.
6. Diseñar y cualificar el writer silencioso MP4 por separado; el nuevo frame sink no es un MP4 writer. Excluir audio, PCM y mux.
7. Cerrar Drill y Loop por familia, completar Gate B `PASS_TEST_ONLY_STATIC_QUALIFICATION`, y sólo entonces preparar un Gate C one-shot por familia con rutas/argv/hash/cardinalidad exactos. Challenge va primero y 60→30 sigue `NOT_ADOPTED`.
8. G5 audio/music, E6 acceptance y release permanecen separados. No crear WAV nuevos Loop/Drill; conservar los 48 slots y los 306 PNG ya aceptados.

## 2027-01-01 — Corrección V4 tras preflight ADD_ONLY

El instalador V3 se detuvo correctamente antes de escribir al detectar que `docs/continuity/CURRENT_STATE.md` ya existía con bytes distintos. El preflight de colisiones se ejecuta completo antes de la primera escritura y el recibo de operador confirmó que no se instaló ningún archivo. Los comandos de pruebas posteriores fallaron porque sus rutas no llegaron a crearse. No borrar ni reemplazar los documentos preexistentes.

Para preservar ADD_ONLY, esta revisión conserva los ocho documentos de continuidad como snapshots versionados bajo `docs/current/e/smoke18/20270101_v6_approval_donly_v4/continuity/`. Deben leerse como la actualización de continuidad de este hito; los ocho archivos canónicos preexistentes en `docs/continuity/` permanecen intactos.

