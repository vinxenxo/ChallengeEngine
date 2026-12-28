# C11DE H1 R4.4 — contrato PREPARE_ONLY para captura Viewport PNG

**Estado:** diseño de sucesor; no implementado; no runtime autorizado.  
**Base:** H1 V2 + R4.3 preservado, sin modificarlo.

## Por qué R4.3 no se reutiliza

R4.3 prepara seis selectors y envelopes, pero sus launch specs y el PowerShell derivado son la ruta Movie Maker/AVI con una entrega candidata 30 fps. Además, `source_index=2*k` no está adoptado. Ese launcher no forma parte de R4.4 y no se copia.

## Entrada que debe conservarse

Por selector, R4.4 debe enlazar:
- definición Challenge exacta y SHA;
- gameplay seed de la definición;
- E1 intent emitido/validado por el E1 live service, `intent_sha256` + `identity.intent_hash`;
- D envelope aprobado, SHA raw + `.sha256`, request_id e intent_hash;
- E1 Challenge viewport binding V2 y su hash;
- `Main.tscn`, `GeneradorMaestro.gd`, D consumer y dependencias con pins activos;
- `fps=60`, `total_frames` nativo, viewport 540×960.

No tratar las copias históricas R4.3 de intent/envelope como fresh E1 output si ya no corresponden al request, source pins o binding activo. E1 debe revalidar y emitir el set actual.

## D envelope readiness

Los seis envelopes preservados tienen `player_name` y `challenge_label` bloqueados por geometría. R4.4 no debe cambiar la etiqueta de disposición ni ocultar esos campos. Solo acepta envelopes nuevos donde todos los campos visuales obligatorios se encuentren resueltos conforme al consumidor E4A.6/D, con hashes/sidecar válidos y geometría aprobada.

## Salida R4.4 propuesta

`C11DE-H1-CHALLENGE-VIEWPORT-PREPARE-ONLY-V1`, por selector:
- identidad E1/D y hashes exactos;
- args de usuario requeridos `--config`, `--c11e-editorial-envelope`, `--c11e-frame-capture-manifest`;
- ruta `res://tools/c11d/e6/challenge_viewport_capture_v2/C11DEChallengeViewportCaptureHarnessV2.tscn`;
- proceso owner `E1_SERVICE_ONLY`;
- secuencia native frame indices `0..N-1`, cursor postdraw `1..N`;
- `fps=60`; sin downsample ni map `2*k`;
- 540×960; salida PNG externa, cardinalidad N;
- `audio_enabled=false`; MovieWriter/AVI/WAV/PCM/FFmpeg/FFprobe/mux false;
- `PREPARE_ONLY`, `dispatch=false`, `runtime_authorized=false`, release NONE.

R4.4 no genera PowerShell launcher, no crea runtime authorization, no arranca Godot y no escribe medios. `C_FACTORY_LAUNCH_SPEC_V2_R4_3` permanece preservado como evidencia histórica, pero no se consume.

## Cuadro de frames

| Selector | Seed | FPS | Frames |
|---|---:|---:|---:|
| CHALLENGE_001 | 193847 | 60 | 540 |
| CHALLENGE_002 | 987654 | 60 | 600 |
| CHALLENGE_004 | 314159 | 60 | 900 |
| CHALLENGE_005 | 998877 | 60 | 420 |
| CHALLENGE_006 | 884422 | 60 | 540 |
| CHALLENGE_007 | 7770001 | 60 | 600 |
| **Total** | | | **3.600** |

Cada selector produce un único bloque visual. Las tres filas de música A/B/C reutilizan el mismo bloque si la identidad visual es igual; no son 18 capturas.

## Gate de admisión

El preflight debe demostrar 6/6 descriptores con source pins live, 6/6 E1 intents, 6/6 D envelope hash/sidecar, 6/6 bindings V2 y frames total 3600. Si falta cualquier geometría, hash, binding o fuente, falla el lote completo. R4.4 no concede autorización de ejecución.
