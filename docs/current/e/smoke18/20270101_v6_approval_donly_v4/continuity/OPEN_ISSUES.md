# OPEN_ISSUES — defectos, limitaciones y riesgos pendientes

| ID | Severidad | Área | Descripción / impacto | Cierre verificable |
|---|---|---|---|---|
| OI-001 | Bloqueante global | Política V6 | El SHA exacto de V6 está identificado de forma coincidente en el approval record y family gate plan (31-12), pero el payload/ZIP aprobado no está presente en el baseline ni en Library; sólo se encontró el sidecar del ZIP de revisión. El JSON V6 de 12-12 es otro draft. | Recuperar el ZIP payload de revisión V6 y rehashar policy/manifest/sidecars desde bytes; comparar con ambos approval records antes de sucesor/ejecución. |
| OI-002 | Bloqueante global | Matrix V5 | Row identity 18/18 recalculada, pero inventario final la marca `CANDIDATE_NOT_FROZEN`. | Resolver/fijar el artefacto exacto de Matrix y registrar freeze/pins pre/post. No inferir freeze desde handovers previos. |
| OI-003 | Bloqueante Challenge | Captura PCM-free | Movie Maker AVI observado con PCM incluso con audio desactivado. El método post-frame-draw sigue candidato, no integrado ni probado bajo E1. | Contrato y prueba independiente de adquisición PCM-free, timestamps, formato/stride, fallo y output root; one-shot cuando se autorice. |
| OI-004 | Bloqueante Challenge | Cadencia | Los 3.600 frames/60 fps son nativos; 1.800/30 y `2*k` no adoptados. Riesgo de alterar sincronía/fases/umbrales. | ADR aprobada, reproducción determinista y verificación de fases antes de convertir. |
| OI-005 | Condicional / lane L4 frame-zero | Preparación/ejecución | El executor frame-zero V1 fija preparer V1.7; V1.8 corrige únicamente readback de negative_controls anidados. No es la pareja usada por LSEQ full-timebase ni modifica la fuente canónica Matrix V5 (`source_frames`). | Si se reutiliza el lane L4 frame-zero, cerrar crosswalk versionado y pins exactos. No bloquear ni repetir LSEQ por esta discrepancia. |
| OI-006 | Bloqueante Loop | Color pipeline | Falta declaración completa de range, primaries, transfer, matrix, chroma location, bit depth, pixel format/planes/stride y resampler. | Contrato concreto pinneado y validado de fuente a salida; no inferir metadatos. |
| OI-007 | Cerrado parcialmente / siguiente integración | Secuencia Loop | G1 full-timebase ya cubre 3.990 source + 3.990 QImage compositions; el registro V9 del 25-11 confirma full-sequence visual review PASS 6/6. El sink D-only/final E6 no está conectado ni aceptado. | Preservar LSEQ y review 6/6; no recapturar. Cerrar el compositor policy-bound, E1/D9 input boundary y pruebas de pixel/timebase cuando estén autorizadas. |
| OI-008 | Bloqueante Drill | Writer | No hay sink MP4 silencioso dedicado integrado y calificado; compositor sólo produce QImage/frames en memoria. | Writer/sink dedicado, argv exacto, limits, timeout, FFprobe, 0 audio, error/partial cleanup; E1 como único owner. |
| OI-009 | Bloqueante Drill | Fuente media | Snapshot de muestra contiene 1/6 MP4 nativos; DR-01 transport diag no es la prueba para los seis. El snapshot no representa todos los medios. | Reconciliar fuentes completas del checkout contra la matriz sin asumir missing del snapshot; probar sólo cuando autorizado. |
| OI-010 | Bloqueante compartido | D9/E1 actual | D9 E1VP4 receipt usa E1 SHA anterior al servicio del baseline. No se puede transferir el PASS de preparación a la fuente nueva. | Verificar source pins y, si se requiere, realizar un nuevo PREPARE_ONLY con aprobación específica. |
| OI-011 | Bloqueante editorial | Copy/consumo | 30 targets existen como crosswalk, pero usan sentinel copy y `HOLD_UNCHANGED`; pixel consumption no probado. | Copy/ventanas aprobados por fila y evidencia pixel de consumo real dentro de C11-C. |
| OI-012 | Bloqueante G5 | Música/A-V | 48 slots son mapping, no autorización; no hay manifiesto final ni autorización G5. | Manifiesto exacto, source hashes, BPM/duración/seeds, sync, loudness/listening criteria y aprobación one-shot separada. |
| OI-013 | Bloqueante E6 | Acceptance | E6 remains 0/18 aunque G4 PNG review esté aceptada. | 18 MP4 finales y sidecars aceptados, review final por vídeo, música/sync de G5 y acceptance receipts. |
| OI-014 | Riesgo | Source integration | D-only export bundle no incluye los archivos actuales C11-C/Producer necesarios para cerrar el call graph de producción (GUI/CLI/launcher). | Incorporar las fuentes vivas exactas en revisión técnica focalizada; no usar hashes de snapshots viejos. |
| OI-015 | Riesgo no bloqueante C | Godot cleanup | Aceptación C11-C registró advertencia de un CanvasItem RID y una instancia ObjectDB al shutdown. | Investigación futura aislada, sin patch preventivo durante Smoke18. |
| OI-016 | Cerrado | Challenge qualification | El receipt y sidecar originales están disponibles en Library. El receipt se rehashó desde bytes y su SHA coincide con el sidecar; `PASS_TEST_ONLY_STATIC_QUALIFICATION`. | No repetir. Mantener el alcance Challenge-only; no extrapolar a Loop/Drill, captura o media. |

| OI-017 | Bloqueante Loop | Policy binding compositor | `c11e_smoke18_donly_qimage_pixel_compositor_v3.py` sigue embebiendo un policy SHA anterior que no coincide con V6 aprobado. | Recuperar V6 payload, leer policy completa y crear un successor ADD_ONLY con pin derivado y checks de schema/scope. No ejecutar ni modificar V3. |
| OI-018 | Bloqueante Loop | Color pipeline | El canonical source es SubViewport RGBA8/PNG y su metadata declara `UNDECLARED`, `color_transform_applied=false`. Los checks históricos MP4 no describen esta rama de source. | Reconciliar framebuffer/PNG semantics y contrato destino; especificar tags/transform sólo con evidencia. No inferir BT.709/sRGB. |

## Bloqueos de proceso permanentes

- Cualquier discrepancia de SHA/sidecar, policy o Matrix: STOP.
- No ejecutar GUI/CLI/adapter/dispatcher/renderer/Godot/FFmpeg/FFprobe ni generar audio/PCM/mux sin un artefacto de autorización one-shot que fije paquete, fuente, args, outputs, límites y STOP_FIRST_FAILURE.
- No retry, overwrite, fallback ni reparación automática fuera del contrato aprobado.
- No crear una segunda fábrica, compositor/renderer o process owner.
- No tocar D4.8 V2, C11-C freeze manifest, H2 V1, Matrix V5 ni `.continue/rules/CONTINUE.md`.

## Actualización 2027-01-01 — issues abiertos tras Gate A

- **Loop colorimetry:** `UNDECLARED` en source capture. V4 exige un registro de resolución aprobado y ligado a V6/Matrix/row antes de QImage. Sin ese registro, Loop no compone.
- **Drill silent writer:** el RGB24 pipe helper está implementado y probado sintéticamente, pero no crea MP4 ni está conectado a E1. Hace falta writer silencioso dedicado y cualificación exacta.
- **E1 integration seam:** source bundle contiene E1 service, no las tres fachadas activas GUI/CLI/launcher necesarias para cerrar el enrutamiento del batch. Deben revisarse contra el checkout activo antes de reemplazos coordinados.
- **E4C consumer authority:** bytes y AST del consumidor QImage están fijados, pero el source bundle lo etiqueta `DISCOVERY_ONLY_UNAPPROVED`. Necesita adjudicación de autoridad antes de ejecución. El wrapper E4C A/V continúa prohibido para visual-only.
- **Gate B:** paquete y static code review parcialmente preparados; no emitir `PASS_TEST_ONLY_STATIC_QUALIFICATION` hasta resolver los exit criteria y comprobar el checkout vivo.
- **Gate C:** no existe autorización one-shot ni manifest, y la plantilla V6 sigue vacía.
- **Loop compositor output review:** G1 source-sequence human review PASS 6/6; review de las futuras composiciones D aún pendiente. No confundirlos.

## 2027-01-01 — Corrección V4 tras preflight ADD_ONLY

El instalador V3 se detuvo correctamente antes de escribir al detectar que `docs/continuity/CURRENT_STATE.md` ya existía con bytes distintos. El preflight de colisiones se ejecuta completo antes de la primera escritura y el recibo de operador confirmó que no se instaló ningún archivo. Los comandos de pruebas posteriores fallaron porque sus rutas no llegaron a crearse. No borrar ni reemplazar los documentos preexistentes.

Para preservar ADD_ONLY, esta revisión conserva los ocho documentos de continuidad como snapshots versionados bajo `docs/current/e/smoke18/20270101_v6_approval_donly_v4/continuity/`. Deben leerse como la actualización de continuidad de este hito; los ocho archivos canónicos preexistentes en `docs/continuity/` permanecen intactos.

