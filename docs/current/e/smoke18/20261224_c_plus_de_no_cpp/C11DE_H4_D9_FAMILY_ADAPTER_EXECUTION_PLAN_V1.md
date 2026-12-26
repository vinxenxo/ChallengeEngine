# C11-D+E — H4 y materialización D9: plan por familia sin código nativo

**Fecha:** 24-12-2026. **Estado:** plan técnico; PREPARE_ONLY hasta las autorizaciones exactas.

## 1. Principio de integración

Un único E1 Production Service y un único camino de solicitud GUI/CLI. El H2 façade/router es la frontera común. Los adapters son family-specific y consumen las rutas C existentes; no se crea un segundo Producer, renderer, binder, dispatcher, proceso propietario ni factoría.

H4 V1 es reconciliación de contratos, no runtime PASS: `adapter_invoked=0`, `universal_adapter_dispatch_proven=false`, `single_factory_runtime=false`. Mantener esta distinción.

No editar en el sitio el H2 resolver, el E1 service, el C11-C freeze ni D4.8. Si los pins actuales del H2 apuntan a un entrypoint antiguo, introducir una binding/version contract ADD_ONLY, probado contra la facade vigente; no duplicar el servicio.

## 2. Challenge — usar la ruta visual C existente

- Entrada: Challenge JSON canónico y definición temporal efectiva por seed; no reescribir JSON original.
- Preparación vigente: R4.3, seis selectores, 72 payloads, 48 límites pares; recibos aceptados reutilizados.
- Captura: launcher C `run_c11c_challenge_production.ps1`, `-NoSound`, escena `Main.tscn` existente, Godot 4.7.1, 540×960 fuente, timeline/FPS de definición.
- Enlace D: el consumidor Challenge E4A.6 ya está integrado en el root; H4 debe demostrar transporte del envelope D aprobado hacia ese consumidor a través de la ruta E1/family adapter. No crear un renderer ni tocar mecánicas/binder C.
- Entrega: MP4 silencioso C/FFmpeg; después materialización D9 720×1280/30fps conforme al contrato exacto aprobado.
- Bloqueo: binding H2→R4.3 y transporte envelope; mapping 60→30, frame identity, exact argv y conteos. `source_index=2*k` no está adoptado.

El launcher actual toma su FPS de la definición Challenge y no demuestra por sí solo el contrato de salida 30fps Smoke18. No asumir que una invocación `-NoSound` cierra D9 completa.

## 3. Loop — LSEQ directo + QImage D-only + FFmpeg

- Fuente única: `LSEQ_DIRECT_CAPTURE/source_frames`, seis filas y 3.990 frames.
- No utilizar MP4 históricos, `composited_frames` ni secuencias PNG como sustitución.
- Mantener QImage `SmoothTransformation`, geometría aprobada 720×1280 / contenido 504×896 en (108,192), top/bottom 720×192 y gutters laterales 108px.
- H4 debe seleccionar y reconciliar una sola pareja de preparación/ejecutor (V1.7/V1.8 mismatch actual). Cerrar colorimetría y la revisión completa del resampler; frame-zero 6/6 no equivale a full-sequence PASS.
- Materialización propuesta: escritor video-only gestionado por Python/PySide6 que emite bytes QImage a la entrada stdin de FFmpeg rawvideo y deja que FFmpeg codifique un único MP4 silencioso. No crear PNG por frame, no compilar C++, no añadir MovieWriter GDExtension.
- Antes de fijar argv, inspeccionar `QImage.format`, `bytesPerLine`, `sizeInBytes`, endianness y pixel order; luego probar cardinalidad, back-pressure, timeout, cierre de stdin, stderr, exit code y frame hash parity.

## 4. Drill — MP4 E4C video-only + QImage D-only + FFmpeg

- Fuente única: seis MP4 E4C exactos; FFmpeg decode-only a raw RGB24/stdout según el contrato ya aceptado.
- Composición: 4.380 QImage frames en memoria, PRE_ROLL 540, GAME 3.300, END_CTA 540; layout nativo 720×1280.
- No invocar `c11e_e4c_drill_execution.py`: posee superficie A/V/audio/mux y no es el executor visual D9.
- Materialización propuesta: el compositor visual D-owned entrega cada QImage al FFmpeg rawvideo writer de Python/PySide6. Una sola coordinación E1 controla el decoder existente y el encoder acotado, con process counts y orden explícitos. No crear un segundo proceso factory; no generar ficheros por frame; no compilar C++.
- Fijar y probar pixel format, stride, frame bytes, colorimetría, timebase, process lifecycle y hash parity antes de emitir manifest.

## 5. Contrato común del sink de salida

El snapshot ya contiene un patrón ejecutable que evita inventar una tecnología nueva: `tools/c11d/d9/c11e_e4c_drill_execution.py` (53.851 bytes; SHA-256 `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe`) configura un decoder FFmpeg a `rawvideo rgb24 pipe:1`, un encoder FFmpeg desde `rawvideo rgb24 pipe:0`, construye QImages desde el flujo decodificado y escribe los bytes de las imágenes compuestas a `encoder.stdin`. El mismo patrón confirma el formato de trabajo `RGB24`, 720×1280 y 30 fps en ese contexto.

**Límite:** no ejecutar `c11e_e4c_drill_execution.py` para D9. Es un motor E4C A/V completo, exige `audio_enabled=true` y contiene generación de música/mux. Reutilizar únicamente el patrón visual de pipe en un adapter/sink estrictamente visual, sin llamar a sus funciones de audio, ni importar su entrypoint de ejecución. La extracción debe ser source-reviewed y test-only antes de integrarse en E1. Si existe ya un helper reusable en el checkout actual, reutilizarlo en vez de copiarlo.

El sink de salida es un adaptador de encoding, no un renderer ni un engine:

1. Consume imágenes ya generadas por el runtime C o por el compositor D aprobado.
2. No interpreta ni calcula mecánicas, timelines, editorial, seeds o audio.
3. Valida dimensiones, formato de píxel, stride, bytes esperados y cardinalidad.
4. Envía rawvideo por stdin a FFmpeg; no usa ficheros intermedios por frame.
5. `-an` y ausencia de entrada de audio en D9; ningún WAV/PCM al encoder visual.
6. Back-pressure limitado, orden de frames determinista, concurrencia 1, STOP_FIRST_FAILURE, sin retry ni overwrite.
7. Guarda stdout/stderr/versiones/hash de FFmpeg, comando normalizado, exit code, frames escritos y SHA final.
8. Re-abre el MP4 final con FFprobe read-only y valida exactamente un vídeo/cero audio, codec, tamaño, fps, duración, frames y colorimetría.

El rawvideo writer debe implementarse en el lenguaje/orquestador existente Python/PySide6, usando FFmpeg ya fijado. Su exacta API y argv se sellarán tras inspección del código vigente y tests sintéticos. No se entrega un nuevo runner en este documento.

## 6. Siguiente orden de trabajo

1. Read-only source closure del challenge runner, envelope adapter y payload E4A.6; no rerender.
2. Cerrar el transporte H2/E1→Challenge R4.3 sin editar los pins protegidos.
3. Cerrar la pareja Loop prep/exec y colorimetría/resampler; no repetir LSEQ ni los receipts L4 aceptados.
4. Implementar/testear el rawvideo writer Python/Qt + FFmpeg en fixtures sintéticos: cardinalidad, pixel format/stride, error/timeout/back-pressure; sin proceso Godot ni media de proyecto.
5. Integrar el mismo contrato de sink para Loop/Drill outputs con adapters propios y process counts por familia.
6. Preparar el draft sucesor CHVIS210 distinguiendo AVI scratch interno de MP4 final D9; conservar D4.8 V2.
7. Emitir el manifest D9 exacto y obtener policy/operator one-shot approval SHA-bound.
8. Solo entonces realizar D9 una vez: 18 MP4 / 10.170 frames; review visual/editorial sobre esos hashes.
9. G5 en manifiesto/approval separado: D3 únicamente Challenge, 12 WAV Loop y 18 WAV Drill se reutilizan.
10. Aceptación E6 18/18 tras audiovisual/editorial/layout QA.

## 7. Límites

- No G3-B0/B1/B2/B3, no C++ compiler, no SDK C++, no SCons, no godot-cpp.
- No FFmpeg/FFprobe/Godot runtime hasta autorización exacta por fase.
- No `Image.save_png()` per frame, Media Foundation, Phase B, built-in Movie Maker AVI como input directo D9, E4C A/V engine como shortcut ni segundo renderer.
- No D3/audio/WAV/AAC/mux durante D9.
- No G5 antes del cierre visual D9/review y la aprobación G5 separada.
- No alterar C11-C freeze, D4.8 V2, H2 resolver, E1 service, D9.10 o D-only QImage V3.
