# Smoke18 G4 — cierre técnico y revisión humana — 18-12-2026

## 1. Resultado

El baseline del 18 de diciembre contiene el recibo global G4 y sus 18 recibos de fila. El recibo global tiene SHA-256 `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74` y el manifiesto final ligado al P14 tiene SHA-256 `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`.

**Resultado de ejecución G4:** `PASS_G4_VISUAL_EXECUTION_PENDING_HUMAN_REVIEW` (la revisión humana se declaró posteriormente aceptada).

- 18 filas superiores: seis Challenge, seis Loop y seis Drill.
- Challenge: 18 invocaciones ya completadas en CHVIS197; 117 pares de muestra; 234 PNG. CHVIS204 los reutilizó en modo solo lectura; relanzamientos Godot = 0.
- Loop: seis filas, 3.990 frames compuestos, 18 PNG de revisión; evidencia reutilizada en modo solo lectura.
- Drill: seis filas, 4.380 composiciones QImage, 54 PNG de revisión; seis invocaciones FFmpeg video-only RGB24 por stdout/pipe.
- Total Loop + Drill: 8.370 composiciones.
- Total de imágenes de revisión: 234 + 18 + 54 = **306 PNG**.
- `first_failure_or_null = null`; `automatic_retries = false`; `failure_policy = STOP_FIRST_FAILURE`; `release_authority = NONE`.

**No sumar 234 capturas Challenge a 8.370 composiciones:** el contador `total_pixel_compositions=8370` corresponde a Loop+Drill. Las 234 imágenes Challenge se reportan como capturas/pairs independientes.

## 2. Estado inmutable del recibo técnico

El recibo G4 se generó antes de la revisión humana y mantiene:
- `E6_ACCEPTED = 0/18_PENDING_HUMAN_VISUAL_REVIEW`
- `G5_authorized = false`
- `audio_processed = false`
- `wav_mutated = false`
- `d3_invoked = false`
- `ffprobe_invoked = false`
- `mux_invoked = false`
- `video_encode_invoked = false`
- `dispatch_invoked = false`
- `release_authority = NONE`

No se debe editar este recibo para hacerlo coincidir con una decisión posterior. El recibo representa el estado exacto al finalizar G4, antes de la revisión humana.

## 3. Aceptación humana posterior

El operador escribió el 18-12-2026:

> “por fin un todo full verde pass, revision humana perfecta todo ok tienes aproved para seguir hacia smoke18 editor, layout y musica full”

Se registra como aceptación global de la revisión visual de los 306 PNG y autorización para preparar la fase Editor/Layout/Música. El registro de atestación está en `C11E_SMOKE18_G4_HUMAN_REVIEW_OPERATOR_ATTESTATION_20261218_V1.json`.

**Límite probatorio:** el ZIP baseline fue construido en modo `Representative` y no contiene los 306 PNG como archivos individuales. Sí contiene el recibo global y los 18 recibos de fila; sus hashes se contrastaron con los bytes incluidos. La aceptación humana se registra como declaración expresa del operador, no como una nueva revisión independiente realizada durante esta reconciliación y no como firma criptográfica.

Por tanto:
- La aceptación visual se considera cerrada por la decisión del operador.
- El recibo G4 original permanece byte a byte.
- No se reabre ni se vuelve a renderizar G4.
- No se afirma que el baseline contenga los PNG que no incluyó el modo de snapshot.

## 4. Procedencia por familia

### Challenge
- Fuente de capturas: `CH197_3E3B3CBA69FB4334BF0CE03C342DD756`.
- Manifiesto de origen: `1b16496eae4ab375243a822ca5a5b37f916eb85e911300fbc7a0e378dff0cf48`.
- 18 invocaciones; 117 sample pairs; 234 PNG.
- El proceso CHVIS197 terminó con un error posterior de `memoryview.setsize`, después de haber escrito las capturas. La validez de capturas fue respaldada mediante recibos/rehash y se reutilizó en modo read-only. No se repitió la captura.
- CHVIS204 importó/reutilizó esas capturas; no relanzó Godot.

### Loop
- `LSEQ_DIRECT_CAPTURE` se conserva como única fuente.
- 3.990 composiciones y 18 PNG, reutilizados read-only.
- No utilizar MP4 histórico ni `composited_frames` como input.
- QImage `SmoothTransformation`; colorimetría y color de texto permanecen `UNDECLARED`.

### Drill
- CHVIS204 ejecutó solo las seis filas Drill.
- 4.380 frames y 54 PNG.
- Recuento por fila: DR-01 810; DR-02 690; DR-03 690; DR-04 690; DR-05 810; DR-06 690.
- Método: FFmpeg decode de vídeo únicamente, `0:v:0`, `-an -sn -dn`, RGB24 rawvideo por stdout/pipe hacia QImage.
- La ruta de adquisición es Godot + FFmpeg en el proyecto; **no** Media Foundation ni Phase B.

## 5. Qué no significa G4 PASS

G4 PASS solo acredita composición/captura visual del alcance Smoke18. No acredita:
- generación D3 de los WAV Challenge;
- lectura/revisión de audio ni sincronización audiovisual final;
- FFprobe;
- mux o encode final;
- consumo end-to-end del editor en un paquete de entrega final;
- G5;
- E7 Matrix101;
- E8 regresión completa;
- sustitución de C11-C;
- autorización de producción o release.

El siguiente trabajo es precisamente cerrar editor/layout/música con fronteras separadas, primero el preflight y después, tras decisiones y autorización específicas, G5.
