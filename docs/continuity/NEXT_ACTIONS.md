# NEXT_ACTIONS — trabajo siguiente, ordenado y verificable

**Principio:** continuar desde lo ya aceptado. No repetir G4, LSEQ, WAV readback, DR-01, source export ni D9 PREPARE_ONLY histórico salvo drift concreto. La prioridad es cerrar las cualificaciones familiares independientes y volver al camino de producción único C11-C + D/E.

## P0 — activar esta continuidad

- [ ] Instalar este paquete en `docs/continuity/` con política ADD_ONLY. Verificar el ZIP/sidecar y los destinos; no sobrescribir nada distinto. La instalación no fue ejecutada por ChatGPT porque el checkout local no está montado.
- [ ] Incorporar al expediente el recibo/sidecar original del resultado Challenge `PASS_TEST_ONLY_STATIC_QUALIFICATION` comunicado el 01-01; rehash desde bytes y comprobar pins. No repetir su runner si recibo y source pins siguen válidos.
- [ ] Obtener el payload exacto de la política V6 aprobada (SHA citado por el registro del 31-12), no el JSON draft V6 que aparece en 20261210; rehash y sidecar. Hasta entonces ningún paquete operativo puede sustituir esa política.

## P1 — cerrar Loop como siguiente cualificación familiar

- [ ] Usar el preparer real ya demostrado por D9 E1VP4 y el contrato Loop del checkout actual. Resolver la discrepancia documental/técnica entre preparer V1.8 y executor V1.7: fijar una única pareja compatible con hashes/sidecars vivos y actualizar solamente los contratos/consumidores que deban cambiar, bajo autorización.
- [ ] Cerrar el contrato de colorimetría desde la fuente hasta QImage/output: range, primaries, transfer, matrix, chroma location, bit depth, pixel format/planes/stride y algoritmo/calidad del resampler. No inferirlos desde `yuvj420p`, `pc` o un nombre de codec.
- [ ] Reconciliar los 3.990 frames y el orden exacto de los seis Loop, preservando LSEQ y evidencia visual existente. La nueva evidencia debe cubrir la secuencia completa de cada fila o declarar claramente qué prueba sólo es estática.
- [ ] Preparar un paquete de cualificación TEST_ONLY Loop acotado y hash-bound. Antes de ejecutarlo, mostrar al operador scope, pins, argv/call graph y efectos; exigir aprobación one-shot específica. No producir MP4 ni audio en esa cualificación si el manifiesto no lo habilita.

## P2 — cerrar Drill sin A/V mixto

- [ ] Partir del consumidor D-only QImage existente, sus 4.380 frames históricos y el diagnóstico DR-01 ya aceptado. No repetir DR-01.
- [ ] Definir un sink visual silencioso dedicado: entrada exacta (frames/format/stride), codificación, argv exacto, límites de proceso/timeout, manejo de fallos/parciales, verificación FFprobe y comprobación estricta de 0 streams de audio.
- [ ] Mantener E1 como único invocador y owner de lifecycle. El compositor devuelve frames; no lanza procesos. No crear un renderer/fábrica paralelos.
- [ ] Excluir `c11e_e4c_drill_execution.py`/wrapper E4C A/V (música/PCM/mux), Media Foundation y Phase B. Preparar cualificación estática primero; pedir autorización one-shot independiente antes de cualquier invocación.

## P3 — Challenge y contrato audiovisual común

- [ ] Preservar el TEST_ONLY static PASS comunicado por el operador, sujeto a validar su recibo/sidecar.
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
