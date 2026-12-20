# C11DE H1 V2 R4.1 — corrección de contrato y canary CH004

Fecha: 20-12-2026  
Estado: sucesor ADD_ONLY preparado; 20/20 pruebas focalizadas PASS en staging. Instalación Windows PowerShell 5.1, AST de helpers y preparación en el checkout pendientes.  
Alcance: una única captura Challenge CH004 en REVIEW_720. No existe autorización de runtime.

## 1. Estado comprobado

- H1 V2 R3 está instalado en Windows; el operador confirmó las cuatro suites 106/106 PASS. No repetirlas mientras los pins sigan iguales.
- R4 se instaló correctamente en Windows: documentación 9/9, código 5/5, segunda aplicación idempotente y recibos correctos; runtime NOT_INVOKED y medios 0.
- La suite R4 ejecutada después falló (13 errores y 1 fallo). No se declara R4 aceptado ni se oculta el defecto: el adaptador leía `gameplay_seed` dentro de `intent.request`, aunque el contrato real de E1 almacena la semilla de gameplay y la de música en `intent.seed_domains`; además el fixture expone `seed` en la solicitud.
- Los helpers R4 exigían `e1_intent_relative_path`, pero la preparación R4 no rellenaba ese campo y el launcher derivado no revalidaba los bytes de E1 y su sidecar antes del primer proceso.
- R4.1 corrige estos puntos en cinco rutas nuevas. No reemplaza ni modifica los cinco archivos R4 ya instalados, R3, el launcher C congelado ni ninguna fuente protegida.
- La nueva suite R4.1: 20/20 PASS en staging. No se han ejecutado Godot, FFmpeg o FFprobe; no hay medios ni autorización.

## 2. Contrato E1 corregido

La solicitud canónica tiene `seed=314159` y `music_seed=840001`. El servicio E1 normaliza esas entradas en:

- `intent.seed_domains.gameplay.value = 314159`
- `intent.seed_domains.music.value = 840001`

El adaptador obtiene ambas semillas exclusivamente de esos dominios E1. No añade claves inventadas a `intent.request` ni cambia el fixture de origen más allá de un request ID R4.1 único.

## 3. Identidad de E1 y verificación previa a runtime

R4.1 registra por separado el SHA semántico `intent_sha256` y el SHA-256 del archivo completo `E1_INTENT_V1.json`. La plantilla de autorización y LaunchSpec incluyen `e1_intent_relative_path`:

`artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_1/C11DE-H1-V2-R4-1-CH004-REVIEW/E1_INTENT_V1.json`

El launcher temporal verifica, antes de cualquier invocación nativa: ruta relativa exacta, existencia, SHA del archivo, sidecar `.sha256` y coincidencia de `intent_sha256` dentro del registro. El helper de autorización y el wrapper canary repiten la comprobación de ruta y enlazan el archivo con envelope y LaunchSpec. Las semillas 314159/840001 se comprueban en E1, envelope, plantilla y autorización.

## 4. Alcance conservado

- CHALLENGE_004, modo REVIEW, perfil REVIEW_720.
- Gameplay seed 314159 y music seed 840001, sin generar música en este canary.
- Fuente 900 frames @60 fps; entrega 450 frames @30 fps mediante `source_index = 2 * output_index`.
- Salida sólo bajo `artifacts/tests`; nunca en `artifacts/production`.
- Toolchain fijado por path+SHA; Godot 900 s, FFmpeg 900 s, FFprobe 120 s; recuentos exactos 1/1/2.
- Producto esperado: H.264 High, 720×1280, 30 fps, 450 frames, 15 s, `yuv420p`, rango TV, un stream de vídeo y cero audio.
- Audio, D3, mux, dispatch, producción y release excluidos; release authority NONE.

## 5. Archivos y operación

El sucesor R4.1 instala cinco archivos bajo rutas nuevas `...r4_1...`: adaptador, fixture, tests, helper de autorización y wrapper canary. Produce 14 archivos de metadata en `artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4_1/C11DE-H1-V2-R4-1-CH004-REVIEW`. `ValidateOnly` no escribe; `PrepareOnly` no ejecuta procesos y genera plantilla `NOT_APPROVED`.

El operador debe instalar R4.1, ejecutar exactamente la suite de 20 pruebas, `ValidateOnly`, `PrepareOnly`, analizar los dos helpers y el launcher derivado con el parser nativo PS5.1 usando rutas absolutas y verificar los SHA reales del toolchain. El runner de instalación valida el AST de todos los payloads PowerShell antes de escribir en checkout.

No se crea autorización y no se ejecuta `-ExecuteCanary` en esta fase. Se revisará el `required_approval_text` sólo después de recibir evidencia Windows limpia.

## 6. Preservación y límites

- R3 sigue como dependencia exacta fijada por SHA `2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c`.
- C11-C freeze manifest permanece en SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- Se preservan el launcher C original, `GeneradorMaestro.gd`, `Main.tscn`, consumers protegidos y D4.8 V2.
- Los 306 PNG existentes y los resultados E4B/E4C/E5 aceptados no se regeneran ni reauditan sin drift concreto.
- No instalar CHVIS213. No editar `AGENTS.md`, `CONTINUE.md` ni reglas externas.

## 7. Puerta siguiente

Tras R4.1 instalado y validado en Windows, comprobar los tres SHA del toolchain y presentar la frase completa de aprobación. La autorización física es una decisión separada. No ejecutar el canary hasta recibir aprobación explícita para la frase exacta de ese intento.
