# C11DE H4 — Challenge Viewport V2: reconciliación técnica y bloqueos

**Fecha:** 28-12-2026  
**Estado:** V2 candidate static; no instalado; no runtime autorizado.  
**Checkout activo:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`  
**Snapshot base:** `ChallengeEngineV01_STATELESS_AI_WORK_20261223_121114_506_b6aea467.zip`  
**Snapshot SHA-256:** `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`

## 1. Evidencia aceptada en esta ventana

El operador ejecutó el cierre H4 Challenge en Windows y reportó:

- Source pins: 19/19.
- Python AST: 8/8.
- Source assertions: 12/12.
- Semantic assertions: 18/18.
- Cero imports, ejecución de proyecto, escrituras, subprocess, Godot, FFmpeg, FFprobe, audio, PCM, mux o medios.
- Recibo H4 SHA-256: `1e654aa1fa1e0b605543caa6bef9dfce0bafbd021e9333555eb6cbbaea2db2b2`.
- Resultado: `PASS_LIVE_CHALLENGE_SOURCE_STATIC_RECONCILIATION`.

El operador también informó `H4_LIVE_CLOSEOUT_DOC_OVERLAY=PASS`, seis destinos documentales nuevos, cuatro pins protegidos PASS y cero escrituras de código/runtime/media.

## 2. Candidato V1: validado, pero no apto para captura Smoke18 completa

El operador ejecutó el V1 en Python 3.13.14 Windows:

- 10/10 pruebas estáticas.
- Payload hashes 5/5, inventario 5/5, `ADD_ONLY_NEW=5`, `REPLACED=0`.
- Source pins 27/27.
- Cero escrituras/imports/ejecución/subprocess/Godot/multimedia.

La validación conserva su valor como prueba estructural, pero la revisión más profunda detectó una omisión: V1 no exigía ni pasaba `--c11e-editorial-envelope=<ruta>`. `GeneradorMaestro.gd` solo configura el consumidor editorial D cuando recibe ese argumento. Por tanto V1 no podía demostrar captura con la composición D activa. **No usar V1 como ruta Smoke18 de captura.** No sobrescribirlo; queda como evidencia histórica.

## 3. Candidato V2: cambio correctivo

`C11DE_H4_CHALLENGE_VIEWPORT_CAPTURE_CANDIDATE_V2.zip` contiene seis payloads ADD_ONLY:

- Harness/escena V2 que instancia el único `Main.tscn`.
- Observer `RenderingServer.frame_post_draw` V2.
- Template de manifest V2.
- Template de binding E1 Challenge Viewport V2.
- Pruebas estáticas V2.

SHA-256 del ZIP: `45e61243df0f49cf7b113f1c8788dac77a5af3e6129e8b2778dc1cb14ff46c79`.

Pruebas del entorno de construcción local: 13/13 PASS con Python 3.13.5. Preflight contra un árbol sintético reconstruido desde el snapshot + paquete E1B1 V2: payload 6/6, inventario 6/6, source pins 33/33, seis nuevos, cero reemplazos, ZIP CRC PASS. El candidato exige también autorización TEST_ONLY one-shot, recibo de consumo E1 previo al proceso y SHA de resolución D4.8 TEST_ONLY; el template por sí solo no es ejecutable. **No es todavía el resultado de Python 3.13.14 sobre el checkout Windows activo.**

V2 exige exactamente una vez estos argumentos de usuario:

- `--config=<ruta absoluta>`
- `--c11e-editorial-envelope=<ruta absoluta>`
- `--c11e-frame-capture-manifest=<ruta absoluta>`

El manifest vincula hashes raw de config, envelope, intent E1 y binding E1; además enlaza `intent_sha256`, `identity.intent_hash`, selector, seed, FPS, frames y viewport. V2 exige que Main haya activado el consumidor D, que éste vea todos los frames y se monte una sola vez. No crea ni supervisa procesos.

La plantilla mantiene `runtime_authorized=false` y `dispatch_authorized=false`. El observer solo admite un manifest materializado por un E1 sucesor después de verificar una autorización TEST_ONLY one-shot, el recibo de consumo de esa autorización emitido por E1 antes de crear el proceso y el SHA de una resolución D4.8 TEST_ONLY. Estos son registros de gobernanza separados: no modifican el intent E1 sellado (`family_adapter.status=NOT_CONNECTED_E1`, `execution_boundary.dispatch_authorized=false`) y nunca elevan `release_authority` por encima de `NONE`. El recibo de consumo debe estar ligado al selector, ruta, autorización y resolución D4.8 exactos.

## 4. Bloqueo D real en los seis envelopes R4.3

Se inspeccionaron los seis `D_EDITORIAL_ENVELOPE_V1.json` preservados en el snapshot. Todos conservan ambos campos con `BLOCKED_GEOMETRY_UNRESOLVED`:

| Selector | Frames nativos | Campos bloqueados |
|---|---:|---|
| CHALLENGE_001 | 540 | `player_name`, `challenge_label` |
| CHALLENGE_002 | 600 | `player_name`, `challenge_label` |
| CHALLENGE_004 | 900 | `player_name`, `challenge_label` |
| CHALLENGE_005 | 420 | `player_name`, `challenge_label` |
| CHALLENGE_006 | 540 | `player_name`, `challenge_label` |
| CHALLENGE_007 | 600 | `player_name`, `challenge_label` |

V2 rehúsa capturar si uno de esos campos visuales sigue bloqueado. No se debe falsear el disposition ni omitir la comprobación para forzar un PASS. El siguiente envelope debe resolver esas geometrías y superar el propio consumidor D.

## 5. R4.3 no puede reutilizarse como launcher

R4.3 conserva seis prepares aceptados, pero su `C_FACTORY_LAUNCH_SPEC_V2_R4_3` y launcher PowerShell siguen atados a Movie Maker/AVI y al candidato de entrega 30 fps. El mapping `source_index=2*k` sigue siendo propuesta no adoptada. Ningún launcher/argv R4.3 se debe reutilizar para la captura de PNG nativos.

El sucesor propuesto R4.4 debe ser PREPARE_ONLY y ADD_ONLY. Debe conservar la identidad y los hashes del intent E1 y del envelope D, pero emitir un descriptor nuevo para `VIEWPORT_FRAME_POST_DRAW_60FPS`; no debe emitir C launcher, PowerShell derivado, `--write-movie`, `--audio-output`, filtro FFmpeg ni regla `2*k`.

## 6. E1, GUI y CLI: propiedad única todavía no implementada

Fuentes instaladas esperadas a verificar de nuevo contra el checkout activo:

- E1 service: `9a104d03e8d1fc62240430f080d73815330bee0d7bc001d367cc1879c2f6cfa7`.
- GUI `main.py`: `05bbd97d5c5d4f7830d1a1681b655a277437b7618012ef00f50688248a777a49`.
- CLI: `07905c8616db53d8f74b402cf9ca0f145174033e971e38072f1b5c844c06fb40`.
- E1 binding helper V1: `fe533734fc118efbbcaec18a2c26578ab66a2683c2de5521efb904a273c0b37f`.

Estado observado:

- E1 `0.5.0-E1B1` valida y prepara; no tiene `Popen` ni runtime dispatch.
- Binding V1 nombra el launcher PowerShell heredado.
- GUI conserva el `QProcess` y el comando PowerShell Challenge antiguo.
- CLI no es propietario de captura Challenge.

Por eso no se permite añadir un segundo `QProcess`, un launcher paralelo ni un segundo servicio. Hace falta un único successor coordinado para E1 service + GUI + CLI + helper. H2 V1 sigue intacto.

## 7. Contrato de proceso único que debe implementar el sucesor E1

- El servicio E1 es el único componente autorizado a crear/supervisar el hijo Godot.
- GUI y CLI solo solicitan el trabajo y consultan el estado; no crean `QProcess`, `Popen` ni un PowerShell Challenge alternativo.
- E1 obtiene un bloqueo OS/inter-process exclusivo compartido por GUI y CLI; un `threading.Lock` no basta para procesos distintos.
- El lock debe liberarse automáticamente por el SO al morir el proceso y no se debe borrar/recrear mientras esté adquirido.
- Concurrencia Godot máxima: 1. Seis sesiones secuenciales, una por selector. A/B/C comparten la misma captura visual.
- El hijo usa el `Godot.exe` pinneado y `--path <root> --scene res://tools/c11d/e6/challenge_viewport_capture_v2/C11DEChallengeViewportCaptureHarnessV2.tscn --fixed-fps 60 -- --config=... --c11e-editorial-envelope=... --c11e-frame-capture-manifest=...`.
- No usar `--headless`, `--write-movie`, `--audio-output` ni `--quit-after`. Main termina al completar su timeline.
- E1 controla stdout/stderr, timeout, código de salida, terminación, inventario exacto de PNG, dimensiones 540×960, hashes, recibo, y ausencia de otros artefactos.
- Output, lock, manifiestos y logs externos al checkout; bloquear symlinks/junctions/reparse points y rutas que puedan escapar.
- La ruta de ejecución exige una autorización one-shot independiente. Todos los templates V2 siguen `runtime_authorized=false`, `dispatch_authorized=false`, `release_authority=NONE`.

## 8. Plan de cierre

1. El operador valida V2 ZIP SHA/sidecar, 13 tests con Python 3.13.14, y runner read-only con `SOURCE_PINS=33/33` en el checkout real.
2. Resolver la geometría `player_name`/`challenge_label` y emitir nuevos envelopes D hash-bound.
3. Implementar H1 R4.4 PREPARE_ONLY que emite descriptor viewport nativo sin Movie Maker/2*k.
4. Implementar E1 binding V2 y un successor coordinado de E1 service + GUI + CLI. E1 único proceso owner; H2 V1 intacto; GUI/CLI sin proceso paralelo.
5. Ejecutar validación offline/sintética de las nuevas fuentes. No Godot ni medios.
6. Preparar una autorización runtime one-shot específica y separada; solo después podría hacerse un smoke aislado.
7. G4 revisión PNG y G5 audio/mux siguen siendo gates distintos y no autorizados.

## 9. Estado terminal de esta fase

- H4 source audit: PASS según recibo Windows informado por operador.
- Candidate V1: static pass, no usar para captura D completa.
- Candidate V2: 13 tests / 33 pins en entorno de construcción sintético; pendiente Windows operador.
- R4.3: prepares preservados; launcher no reutilizable.
- D envelopes: 6/6 geometry blocked.
- E1 viewport dispatch: no implementado.
- D9 runtime: no autorizado.
- G5: no autorizado.
- E6: 0/18 accepted.
- `release_authority=NONE`.
