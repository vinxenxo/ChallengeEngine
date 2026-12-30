# C11-E Next Window Start Prompt V325 — Full Smoke18 static readiness + editorial/music/layout

**Checkout:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Comenzar leyendo:** Master Handover V108, Continuation Master V101 y `C11DE_FULL_SMOKE18_EDITORIAL_MUSIC_LAYOUT_EXECUTION_ROADMAP_V1.md` en el directorio de esta ventana.

## Nuevo resultado ya aceptado — no repetir

`PASS_REAL_D9_E1VP4_PREPARE_ONLY_4_CALLS_2_PARITY_PAIRS`  
Receipt SHA-256: `06f4a3fa1aff01a2c50ead7c91ae9a19a784a80c0b2c3f66abaa85cad8fa9f84`.

Loop GUI/CLI: 2 llamadas, 20 intent pins y 5 binding pins cada una. Drill GUI/CLI: 2 llamadas, 91 intent pins y 2 binding pins cada una. Intent validation 4/4, parity 2/2, live pins 123/123, writes 0, external process attempts 0, media 0. E1VP4 service SHA `e155ede53ada04b32c1030b9490b1880cfd91f678e25962ed87b13f03f6f6dbb`.

El JSON original y su `.sha256` deben estar archivados byte a byte bajo `docs/current/e/smoke18/20261230_d9_e1vp4_full_smoke18/evidence/`. El instalador del overlay realiza esa copia ADD_ONLY; no reconstruir el JSON desde el chat.

## Primera acción de la ventana

Auditoría **read-only** del flujo de la matriz Smoke18 18/18. No empezar por runtime ni por una nueva implementación. Confirma la Matrix V5 activa, lee el readiness matrix H4 V2 y construye una tabla con las 18 filas, sus fuentes, preparador E1, consumidor C/D/E, editorial/layout, WAV/mapping, writer, límites de proceso y huecos.

## Prioridades de la auditoría

1. Challenge: factibilidad del viewport PCM-free después de `RenderingServer.frame_post_draw`; no Movie Maker AVI; no adopción de 60→30 ni `2*k`.
2. Loop: prep V1.8 frente a executor V1.7, secuencia completa y colorimetría/resampler.
3. Drill: writer silencioso dedicado + composición D-only; sin Media Foundation/Phase B ni ruta E4C A/V.
4. Editorial/layout: 18 payloads en la fábrica C/RAMA C con mejoras D+E; field ownership HOLD_UNCHANGED; D9.11 sin promoción; verificar fonts y safe areas por familia.
5. Música: inventario SHA/mapping de 48 slots: 18 Challenge D3 V5, 12 WAV Loop existentes, 18 WAV Drill existentes; reutilizar WAV, no generar.

## Entregable al final

Una reconciliación de fuentes y readiness 18/18 con pins pre/post; lista de gaps y orden de cierre; propuesta de manifest unified D9/H4 (no ejecutable) con 10.170 frames, allowlists y STOP_FIRST_FAILURE; lista de parámetros pendientes para G5. Separar el manifest de vídeo/editorial/layout del manifest de audio/mux.

## No hacer

No ejecutar/importar código de proyecto; no GUI/CLI entrypoints; no adapter invocation/dispatch; no Godot/FFmpeg/FFprobe/QImage runtime; no audio/PCM/mux/capture/render/media; no crear output roots; no modificar C11-C, D4.8 V2, H2 V1, Matrix V5 o cualquier pin protegido. No repetir pruebas aceptadas. No Git. No `continue.md`. Sin C++/GDExtension/MSVC/SCons/godot-cpp. Sin Media Foundation.

**Estado de salida que debe preservarse:** `D9_REAL_PREPARE_ONLY_E1VP4_LOOP_DRILL=PASS`; `D9_MEDIA=0/18`; `E6=0/18`; `D4.8=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.
