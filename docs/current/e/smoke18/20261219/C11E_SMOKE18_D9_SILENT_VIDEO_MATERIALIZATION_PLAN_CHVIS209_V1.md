# Smoke18 C11-E — CHVIS209 D9 silent-video materialization plan — 19-12-2026

## Resultado

CHVIS208 ha validado la procedencia de las 18 filas: 306 PNG de revisión, Challenge G4 6/6 y 234 muestras, Loop 6/6, Drill 6/6, WAV Loop 12/12 y WAV Drill 18/18. CHVIS209 transforma esa reconciliación en un plan de materialización D9 exacto, pero **no ejecuta** capturas, composición, codificación ni probes.

**CHVIS209 plan SHA-256:** `5dc06fdfb073506dd71795bd604967ddb529526ba1c4ce13c5e60dfadf4553c5`  
**Self-hash del plan:** `df007c77430033f6ca6736807855da34e2b1123d5fbbe6a060df98d38fc694c2`

## Decisión CHALLENGE_004

No se reutiliza el MP4 silencioso histórico. El recibo D9 `E6CAPPLAN_20261118T082416Z_68342FCD` contiene `historical_ch004_reuse=DISALLOWED_PENDING_ADJUDICATION`; su grupo de captura clasifica CHALLENGE_004 como `FRESH_SOURCE_CAPTURE_REQUIRED_HISTORICAL_SOURCE_PIN_DIVERGENCE_NO_WAIVER`. Sin un waiver aceptado, CH004 se captura de nuevo como los otros cinco selectores. El archivo histórico permanece como evidencia, no como fuente.

## Alcance exacto

| Familia | Filas | Fotogramas de salida | Fuente |
|---|---:|---:|---|
| Challenge | 6 | 1.800 | Seis capturas D9 full-frame nuevas, 60 fps; salida review propuesta 30 fps |
| Loop | 6 | 3.990 | PNG `LSEQ_DIRECT_CAPTURE/source_frames` y QImage D-only |
| Drill | 6 | 4.380 | Seis MP4 E4C exactos, decodificación exclusivamente de vídeo y QImage D-only |
| **Total** | **18** | **10.170** | Un MP4 silencioso por fila, compartido por A/B/C |

Contrato objetivo de cada vídeo: un stream H.264 High, 720×1280, 30/1 fps, yuv420p, rango TV y cero streams de audio. Los 54 productos A/B/C posteriores reutilizarán los 18 vídeos silenciosos; no se crearán 54 copias visuales.

## Fuentes y puertas de identidad

- Challenge: seis grupos D9 existentes, uno por selector. La captura sigue `capture_authorized=false` y `path_status=PROPOSED_NOT_CREATED`. Los PNG G4 y sus hashes se conservan; no se vuelve a ejecutar G4 ni se repite revisión humana.
- Loop: usar exclusivamente los manifiestos fuente LSEQ `LSEQ_DIRECT_CAPTURE`. En la materialización hay que comparar los 3.990 hashes RGBA8888 D-only, fotograma a fotograma, con los ledgers G4. MP4 históricos y `composited_frames` son referencia, nunca entrada.
- Drill: usar los seis MP4 E4C exactos como decodificación vídeo-only. Comparar los 4.380 hashes RGBA8888 de salida con los ledgers G4. No usar Media Foundation. Los WAV permanecen byte-identical y no entran en la composición visual.

## Bloqueo de tiempo Challenge

La relación de tiempo está documentada: la fuente Challenge usa 60 fps y el vídeo review objetivo 30 fps con la mitad de fotogramas. No obstante, la política exacta de selección 60→30 (índices/filtro) y los argumentos de codificación no están vinculados a un contrato de ejecución D9 aceptado. CHVIS209 los deja sin inventar: antes de armar la ejecución, el adaptador debe fijar esa correspondencia y sus SHA dentro de un manifiesto de ejecución y autorización independientes.

## Toolchain

FFmpeg y FFprobe están enlazados por ruta, bytes y SHA-256. FFprobe se identifica como `9.0_full_build_www.gyan.dev` mediante el directorio WinGet versionado y el banner histórico E4A.7; `FileVersionInfo` está vacío y no se usa como prueba. Ningún ejecutable se invoca en esta fase.

## Gobernanza

P14 es autorización para el G4 visual ya realizado; no se amplía a nuevas capturas D9, FFmpeg encode o FFprobe. El materializador silencioso necesita una autorización D9 de un solo uso, ligada a hashes y argv exactos. D4.8 R1V V2 sigue protegido y no supersedido; D3, audio/PCM, mux y G5 permanecen bloqueados hasta una política E6 sucesora y una autorización G5 aparte. E6 sigue `0/18_PENDING_HUMAN_VISUAL_REVIEW`; se preservan exactamente las 306 PNG.

## Ejecución actual

`PREPARE_ONLY`. Este paquete añade plan, auditoría read-only y tests. No crea el output root `artifacts/tests/c11e/e6_d9_silent_video_materialization/CHVIS209_20261219_V1`, ni modifica los recibos G4, ni escribe medios, ni llama Godot, FFmpeg, FFprobe, D3 o dispatch.
