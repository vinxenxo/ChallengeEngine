# OPEN_ISSUES — defectos, limitaciones y riesgos pendientes

| ID | Severidad | Área | Descripción / impacto | Cierre verificable |
|---|---|---|---|---|
| OI-001 | Bloqueante global | Política V6 | El operador aprobó V6 por un SHA en el registro, pero los bytes exactos de ese V6 no están identificados entre los miembros del baseline; el V6 JSON presente es un draft con identidad distinta. | Recuperar el payload aprobado y verificar SHA/bytes/sidecar; asegurar que package y run plan referencian exactamente esos bytes. |
| OI-002 | Bloqueante global | Matrix V5 | Row identity 18/18 recalculada, pero inventario final la marca `CANDIDATE_NOT_FROZEN`. | Resolver/fijar el artefacto exacto de Matrix y registrar freeze/pins pre/post. No inferir freeze desde handovers previos. |
| OI-003 | Bloqueante Challenge | Captura PCM-free | Movie Maker AVI observado con PCM incluso con audio desactivado. El método post-frame-draw sigue candidato, no integrado ni probado bajo E1. | Contrato y prueba independiente de adquisición PCM-free, timestamps, formato/stride, fallo y output root; one-shot cuando se autorice. |
| OI-004 | Bloqueante Challenge | Cadencia | Los 3.600 frames/60 fps son nativos; 1.800/30 y `2*k` no adoptados. Riesgo de alterar sincronía/fases/umbrales. | ADR aprobada, reproducción determinista y verificación de fases antes de convertir. |
| OI-005 | Bloqueante Loop | Preparación/ejecución | Diferencia entre preparer V1.8 y executor V1.7; la preparación real E1VP4 es PREPARE_ONLY y no cierra el consumidor. | Elegir versiones compatibles con SHA vivos y prueba del contrato en seis filas. |
| OI-006 | Bloqueante Loop | Color pipeline | Falta declaración completa de range, primaries, transfer, matrix, chroma location, bit depth, pixel format/planes/stride y resampler. | Contrato concreto pinneado y validado de fuente a salida; no inferir metadatos. |
| OI-007 | Bloqueante Loop | Secuencia | Falta calificación de secuencia completa de 3.990 frames en las seis filas y enlace final al sink. | Seis receipts y validación del orden/identidad de frame; preservar evidence previa. |
| OI-008 | Bloqueante Drill | Writer | No hay sink MP4 silencioso dedicado integrado y calificado; compositor sólo produce QImage/frames en memoria. | Writer/sink dedicado, argv exacto, limits, timeout, FFprobe, 0 audio, error/partial cleanup; E1 como único owner. |
| OI-009 | Bloqueante Drill | Fuente media | Snapshot de muestra contiene 1/6 MP4 nativos; DR-01 transport diag no es la prueba para los seis. El snapshot no representa todos los medios. | Reconciliar fuentes completas del checkout contra la matriz sin asumir missing del snapshot; probar sólo cuando autorizado. |
| OI-010 | Bloqueante compartido | D9/E1 actual | D9 E1VP4 receipt usa E1 SHA anterior al servicio del baseline. No se puede transferir el PASS de preparación a la fuente nueva. | Verificar source pins y, si se requiere, realizar un nuevo PREPARE_ONLY con aprobación específica. |
| OI-011 | Bloqueante editorial | Copy/consumo | 30 targets existen como crosswalk, pero usan sentinel copy y `HOLD_UNCHANGED`; pixel consumption no probado. | Copy/ventanas aprobados por fila y evidencia pixel de consumo real dentro de C11-C. |
| OI-012 | Bloqueante G5 | Música/A-V | 48 slots son mapping, no autorización; no hay manifiesto final ni autorización G5. | Manifiesto exacto, source hashes, BPM/duración/seeds, sync, loudness/listening criteria y aprobación one-shot separada. |
| OI-013 | Bloqueante E6 | Acceptance | E6 remains 0/18 aunque G4 PNG review esté aceptada. | 18 MP4 finales y sidecars aceptados, review final por vídeo, música/sync de G5 y acceptance receipts. |
| OI-014 | Riesgo | Source integration | D-only export bundle no incluye los archivos actuales C11-C/Producer necesarios para cerrar el call graph de producción (GUI/CLI/launcher). | Incorporar las fuentes vivas exactas en revisión técnica focalizada; no usar hashes de snapshots viejos. |
| OI-015 | Riesgo no bloqueante C | Godot cleanup | Aceptación C11-C registró advertencia de un CanvasItem RID y una instancia ObjectDB al shutdown. | Investigación futura aislada, sin patch preventivo durante Smoke18. |
| OI-016 | Calidad de evidencia | Challenge qualification | El PASS TEST_ONLY Challenge fue comunicado el 01-01 pero el recibo original no se había adjuntado al baseline revisado. | Ingesta y rehash del receipt/sidecar original; mantener separado de runtime/capture. |

## Bloqueos de proceso permanentes

- Cualquier discrepancia de SHA/sidecar, policy o Matrix: STOP.
- No ejecutar GUI/CLI/adapter/dispatcher/renderer/Godot/FFmpeg/FFprobe ni generar audio/PCM/mux sin un artefacto de autorización one-shot que fije paquete, fuente, args, outputs, límites y STOP_FIRST_FAILURE.
- No retry, overwrite, fallback ni reparación automática fuera del contrato aprobado.
- No crear una segunda fábrica, compositor/renderer o process owner.
- No tocar D4.8 V2, C11-C freeze manifest, H2 V1, Matrix V5 ni `.continue/rules/CONTINUE.md`.
