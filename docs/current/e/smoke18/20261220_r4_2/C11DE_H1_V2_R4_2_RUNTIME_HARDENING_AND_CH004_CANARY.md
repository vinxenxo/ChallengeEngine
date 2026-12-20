# C11DE H1 V2 R4.2 — corrección AST y canary CH004

Fecha: 20-12-2026  
Estado: sucesor ADD_ONLY construido; pruebas focalizadas 21/21 PASS en staging; instalación, PS5.1 AST y PrepareOnly en Windows pendientes. Runtime retenido.

## 1. Incidente R4.1 y causa exacta

R4.1 se instaló en Windows y sus 20 pruebas pasaron; `ValidateOnly` y `PrepareOnly` también terminaron correctamente con 14 metadatos. Sin embargo, el análisis AST PS5.1 del launcher derivado detectó `DuplicateKeyInHashLiteral` para `color_range`. Los dos helpers de PowerShell sí pasaron AST.

La causa está confirmada en la transformación del manifiesto: el launcher base R3 ya contenía `color_range='tv'`; R4.1 insertaba de nuevo la misma clave al añadir `video_profile='high'`. R4.1 no se acepta para runtime y su autorización no debe crearse.

## 2. Corrección R4.2

R4.2 deriva del mismo módulo R3 fijado por SHA `2f5df412207ceb6c3428161914ee790ca41d51fa6c7f95da2d12643587aa066c`. Conserva la clave `color_range='tv'` existente y añade únicamente `video_profile='high'`. La transformación falla cerrada si el manifiesto derivado no contiene exactamente una declaración `color_range='tv'`. Un test de regresión verifica la cardinalidad exacta.

R4.2 usa módulo, fixture, tests, helpers, carpetas de preparación, autorizaciones y outputs distintos. Es `ADD_ONLY`: no reemplaza R4.1, R3, el launcher C original ni fuentes protegidas.

## 3. Estado R4.2 en staging

- 21/21 tests focalizados PASS.
- `ValidateOnly`: cero escrituras.
- `PrepareOnly`: exactamente 14 metadatos; runtime y media 0.
- Un único `color_range='tv'` y un único `video_profile='high'` en el manifiesto generado.
- Herramientas, hashes, límites y cardinalidad de procesos conservados: Godot 900 s, FFmpeg 900 s, FFprobe 120 s; 1/1/2.
- Estos resultados no sustituyen el AST nativo PS5.1 del launcher derivado en el checkout Windows.

## 4. Canario H1

Sólo CHALLENGE_004, modo REVIEW, perfil REVIEW_720, gameplay seed 314159 y music seed 840001. Captura de fuente 900 frames @60 fps; entrega 450 @30 fps mediante `source_index = 2 * output_index`. Resultado previsto: MP4 test-only H.264 High, 720×1280, yuv420p, TV, un stream de vídeo y cero audio.

El canario R4.2 sigue siendo silencioso: `audio_enabled=false`, `-NoSound`, D3=0, audio=0, mux=0, release authority NONE. La semilla musical se conserva en E1/envelope como identidad de prueba, pero no se sintetiza ni se mezcla música en H1.

## 5. Puerta de ejecución y música

Antes de la autorización: instalación R4.2, 21 tests Windows, `ValidateOnly`, `PrepareOnly`, AST nativo PS5.1 de ambos helpers y del launcher derivado, y verificación real de los tres SHA del toolchain. Mostrar y revisar el `required_approval_text` R4.2. No usar la frase R4.1.

Tras el canario visual aceptado, la prueba audible de música requiere una fase D3/G5 separada, con sus propios límites, hashes, envelope, proceso de audio, mux y autorización explícita. No cambiar `audio_enabled`, D3 ni mux dentro de esta canaria silenciosa.

## 6. Preservación

C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` y D4.8 V2 permanecen protegidos. No se repiten las suites 106/106 de R3 ni las aceptaciones E4B/E4C/E5 ni se regeneran los 306 PNG sin drift. No instalar CHVIS213. No editar `AGENTS.md` ni `CONTINUE.md`.
