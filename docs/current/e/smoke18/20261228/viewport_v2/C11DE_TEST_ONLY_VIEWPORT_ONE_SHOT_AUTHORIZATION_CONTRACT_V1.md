# C11DE — contrato de autorización TEST_ONLY one-shot para Challenge Viewport

**Estado:** contrato futuro; no hay autorización emitida; no es una autorización de captura actual.

## Tres capas de gobernanza que no se deben mezclar

1. **Intent E1 sellado:** sigue `PREPARED_E1_NOT_DISPATCHED`, `family_adapter.status=NOT_CONNECTED_E1`, `execution_boundary.dispatch_authorized=false` y `media_created=false`. No se modifica para ejecutar el smoke.
2. **Autorización TEST_ONLY one-shot:** registro independiente, firmado/hash-pinneado para un selector o lote exacto, ruta `C11DE_CHALLENGE_VIEWPORT_FRAME_POST_DRAW_V2`, inputs y outputs exactos, Godot SHA, D4.8 TEST_ONLY resolution SHA, `one_shot=true`, caducidad, límites de proceso y `release_authority=NONE`. Autoriza solo el smoke de adquisición PNG descrito; no producción ni aceptación E6.
3. **Release authority:** sigue `NONE`. La autorización temporal no cambia C11C freeze, D4.8 BLOCKED en su política base, Matrix V5, Smoke18 acceptance ni autoridad de publicación.

## Consumo antes del proceso

E1 es el único componente que puede consumir la autorización y crear el proceso. Antes de `Popen` debe:

- adquirir el lock OS interprocesos global;
- validar el SHA raw y contenido de la autorización, el selector, ruta, config, envelope D, intent E1, binding V2, descriptor H1 R4.4, Godot executable SHA y resolución D4.8 TEST_ONLY;
- comprobar el estado de consumo en un ledger externo/atómico para impedir una segunda utilización del mismo `authorization_id`;
- registrar el consumo de forma durable y emitir `C11DE-E1-VIEWPORT-AUTH-CONSUMPTION-RECEIPT-V1` con status `CONSUMED_BY_E1_BEFORE_PROCESS_START`, `one_shot_consumed=true`, selector, route, authorization SHA, D4.8 SHA y `process_owner=E1_SERVICE_ONLY`;
- solo entonces crear el único hijo Godot, manteniendo el lock hasta la finalización y validación del resultado.

Si falla cualquier paso previo al `Popen`, no debe crearse el proceso. Si el proceso falla tras consumir la autorización, no se reembolsa ni reutiliza el token. Un nuevo intento exige una nueva autorización aprobada.

## Manifest que lee el observer

E1 materializa un manifest externo por selector, ligado a la autorización y recibo de consumo exactos. El template V2 se queda con rutas/SHAs de autorización vacíos y `runtime_authorized=false`, `dispatch_authorized=false`. Nunca se edita el template para hacerlo ejecutable. El observer valida el permiso/recibo y mantiene intactos los estados fail-closed del intent y binding sellados.

La marca `dispatch_authorized=true` solo aparece en el manifest efímero de ejecución derivado del permiso one-shot. No se copia de vuelta al intent E1 ni al binding PREPARE_ONLY.

## Límites

- Máximo un proceso Godot activo; seis selectores secuenciales si la autorización es de lote, o una unidad exacta si es por selector.
- No MovieWriter, AVI, WAV, PCM, FFmpeg, FFprobe, downsample, mux, D3 audio ni entrega 30 fps.
- Solo PNG 540×960 + ledger/receipt JSON externos, en un output root aislado y no reparse.
- Timeout, stdout/stderr, exit code, inventario, hashes y validación D consumer supervisados por E1.
- La autorización no aprueba G4 visual ni G5 A/V; son gates posteriores separados.
