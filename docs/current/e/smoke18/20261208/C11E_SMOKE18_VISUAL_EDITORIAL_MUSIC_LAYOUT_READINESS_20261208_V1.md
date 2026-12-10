# Smoke18 — estado de preparación visual, editorial, música y layout V4

## Resultado alcanzado en esta iteración documental

- Baseline de checkout 08/12/2026 revalidado: ZIP SHA `f57a254965fcff649ed9362b60142f1d3f23641ca597fd28f91b915beda90b6f`, 72.051.380 bytes, 29.905 payloads, snapshot CRC/rehash PASS.
- `geometric.zip`: 104 payloads, 96 documentos/metadata byte-identical respecto al snapshot y ocho MP4 fuente R02–R05 fuera del snapshot por política representative.
- V3.1 operator run PASS: harness base 13/13, dos anchors pre/post, suplemento documental previo añadido 10/10 ADD_ONLY.
- L06 metadata lineage: PASS. R02 A/B se vinculan expresamente a `CIRCUIT_PULSE` / seed `500002` y al output WAV nativo `C11CSafeAmbient.py`; hashes y tamaños esperados A/B son idénticos.
- L06 payload identity: requiere una última rehash de los dos WAV en checkout activo a través del runner V4. El snapshot conserva el hash inventariado, no los bytes WAV.
- Visual Loop: seis manifests LSEQ, 3.990 frames, 133 segundos; rama `LSEQ_DIRECT_CAPTURE` para todos.
- Layout geometry: canvas 720×1280, viewport nativo 504×896@(108,192), bandas D 720×192; cajas de texto fuera del viewport.
- Tipografía estática: glyph coverage 3/3 y fit de una línea 3/3 usando los hashes exactos de Inter Bold/Noto Sans Mono; avances 168,97 / 235,67 / 115 px en cajas de 648 px.
- Música: ruta C11C family V4 para las seis filas; R1V L01–L05 permanece aceptado como evidencia reutilizable; L06 metadata linkage completada; no audio generado.

## No confundir preparación con aceptación

No se ha producido ningún render, QImage, PNG decode, salida de media o prueba Godot. Las métricas de fuente no equivalen a visual QA. D field ownership sigue HOLD, visibility NOT_APPROVED_NOT_BOUND, renderer fields 0, text draw false. No se ha cerrado el mapping de un consumidor D para las seis gramáticas. La colorimetría continúa UNDECLARED. Aún se requiere revisión técnica y aceptación independiente por fila, más autorizaciones distintas para G4/G5.

## Próximos hitos

1. Ejecutar una vez el V4 one-shot en el checkout: rehash L06 WAV A/B, seis manifests LSEQ, fuentes, policy pins, anchors y harness; instalar los 14 documentos V4 de forma ADD_ONLY; generar recibos.
2. Con resultado PASS, completar el diseño de interfaz D consumidora de las seis gramáticas y adjudicar field ownership/visibility sin invadir el frame C11-C.
3. Preparar manifiestos por fila para la futura prueba visual y A/V, sin lanzar Godot/renderer/QImage/FFmpeg hasta tener el exact manifest + autorización one-shot G4/G5.
4. Reconciliar Challenge/Loop/Drill con los gates independientes y construir Matrix V4/G3b; no congelar mientras haya predicates sin prueba.
5. Solo tras Smoke18 18/18 y freeze authority podrá reanudarse E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill), y después E8 regresión/freeze/promoción.

## Gobernanza vigente

`E6_ACCEPTED=0/18`; Matrix V4 `CANDIDATE_NOT_FROZEN`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
