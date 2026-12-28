# C11DE — contrato de propiedad única E1 para Challenge Viewport

## Objetivo

Convertir la captura `frame_post_draw` en una capacidad coordinada del servicio E1 sin introducir un segundo propietario de proceso. El observer Godot solo captura imágenes y produce un recibo; no inicia, mata ni supervisa procesos.

## Topología requerida

```text
GUI --------------------┐
                        ├--> E1 production service --> OS-exclusive lock --> one Godot child
CLI --------------------┘                                |                  |
                                                         |                  +--> Main.tscn + V2 harness
                                                         +--> manifest/logs  +--> post-draw observer
```

H2 V1 no forma parte del nuevo camino y no se modifica. El binding E1 V2 debe declarar explícitamente el adapter route `C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V2`, selector `variant_id`, `process_owner=E1_SERVICE_ONLY`, `max_concurrent_godot_processes=1` y `lock_scope=OS_INTERPROCESS_EXCLUSIVE`.

## Interfaz E1 futura (contrato, no implementación instalada)

- `prepare_challenge_viewport_capture(request, project_root)` devuelve un intent sellado, binding V2, descriptor H1 R4.4, paths y hashes; no crea proceso.
- `authorize_and_start_challenge_viewport_capture(prepared_bundle, one_shot_authorization)` es la única operación futura de ejecución. Debe fallar si autorización está ausente, gastada, tiene SHA/pins distintos, o si el lock OS no se adquiere.
- `get_challenge_viewport_capture_status(batch_id)` permite a GUI/CLI consultar progreso/resultado sin poseer el proceso.
- `cancel_challenge_viewport_capture(batch_id)` solicita terminación al lifecycle manager E1; GUI/CLI no mata directamente al hijo.

En esta fase no hay autorización y las funciones de ejecución deben permanecer cerradas (`runtime_authorized=false`). No incluir un botón funcional, CLI `--execute` o ruta de proceso habilitada.

## Lock inter-process

- Un único archivo de lock en raíz de datos de usuario externa al proyecto (por ejemplo `%LOCALAPPDATA%\\ChallengeEngine\\locks\\challenge-viewport.lock`).
- Adquirirlo con primitivas de bloqueo del SO, no solo `threading.Lock`.
- Mantener un handle abierto durante la secuencia completa de los seis selectores.
- El cierre del handle libera el lock; no borrar ni sustituir el archivo mientras puede estar bloqueado.
- Si el lock no se adquiere, devolver `BUSY` antes de iniciar Godot.
- Guardar un `BatchId`, PID, selector actual y receipt path en registro externo. Los metadatos nunca autorizan por sí mismos una ejecución.

## Proceso y secuencia

- Un `subprocess.Popen` exclusivamente dentro del lifecycle manager E1; no QProcess GUI, no otro helper PowerShell y no launcher por familia.
- Concurrencia máxima 1. Secuencia: 001 -> 002 -> 004 -> 005 -> 006 -> 007.
- Un único proceso por selector, A/B/C comparten la misma imagen/captura visual.
- Args fijos: proyecto pinned; `--scene` harness V2; `--fixed-fps 60`; `--` y los tres parámetros requeridos (`--config`, `--c11e-editorial-envelope`, `--c11e-frame-capture-manifest`).
- Prohibidos: `--headless`, `--write-movie`, `--audio-output`, `--quit-after`, MovieWriter, FFmpeg/FFprobe, downsample y mux.
- Supervisor E1 recoge stdout/stderr en logs externos, aplica timeout y terminación controlada, espera el proceso y verifica código de salida.
- En primer fallo, parar la secuencia completa; no continuar a selector siguiente ni reutilizar una autorización gastada.

## Validación post-proceso E1

Para selector con N frames:

1. Código de salida 0 y receipt V2 válido.
2. Exactamente N PNG consecutivos `frame_000000.png` … `frame_(N-1).png`; ningún gap, duplicado, nombre inesperado o subcarpeta.
3. Cada PNG abre y mide exactamente 540×960; hash SHA-256 calculado y ledger materializado.
4. Recibo coincide con los hashes esperados de config, envelope, E1 intent y binding.
5. D consumer `enabled=true`, `failed=false`, `frames_seen=N`, `mount_count=1`.
6. Solo salidas permitidas: PNG, receipt y ledger JSON de verificación E1; no AVI/WAV/MP4/PCM ni temporales multimedia.
7. Ningún output, lock o log dentro del checkout. Rechazar reparse points, symlinks, junctions y escapes de root.

## Coordinated source successor

La implementación no puede reemplazar solo E1 ni dejar GUI en `_run_challenge_job()`/`_launch()` con `QProcess`. E1 service, GUI caller, CLI caller y helper/binding V2 se prueban como un único conjunto coherente. La GUI usa un worker/thread de la aplicación para no bloquear el event loop, pero ese worker solo consulta/solicita al lifecycle manager E1; no posee el hijo Godot. CLI llama al mismo método E1.

## No autorizado

Este documento no autoriza la captura, runtime Godot, D9, FFmpeg, audio, mux ni G5. La separación PREPARE_ONLY vs una futura autorización one-shot debe persistir en cada recibo.
