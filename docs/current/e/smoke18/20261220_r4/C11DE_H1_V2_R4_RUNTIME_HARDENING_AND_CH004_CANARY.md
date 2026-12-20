# C11DE H1 V2 R4 — endurecimiento operativo y canary CH004

Fecha: 20-12-2026  
Estado: preparado en staging; pendiente de instalación en checkout y validación PowerShell 5.1 del operador.  
Alcance: una única captura Challenge CH004 en perfil REVIEW_720. No es autorización de ejecución.

## 1. Estado de partida confirmado por el operador

H1 V2 R3 está instalado correctamente en el checkout. El orquestador de instalación comunicó:

- AST PowerShell 5.1 PASS para el orquestador y ambos instaladores.
- documentación: 12 añadidos, segunda pasada 12/12 idénticos;
- código: 8 añadidos, 2 replacements exactos y 12 idénticos; segunda pasada 22/22 idénticos;
- suites focalizadas: H1 15/15, E4A.6 17/17, Challenge readback 38/38 y E6 consumer contract 36/36;
- sin Godot, FFmpeg, FFprobe, D3, audio, mux ni medios.

R4 no sustituye ni altera los artefactos R3. Reutiliza el módulo R3 mediante pin SHA exacto y añade una preparación runtime más estricta para un único CH004.

## 2. Por qué se necesita R4

La auditoría del derivado R3 encontró dos límites operativos insuficientes para una captura física:

1. los ejecutables se resolvían desde PATH sin comprobar identidad de binario;
2. las llamadas nativas no tenían timeout efectivo.

R4 añade pins de ruta y SHA para Godot 4.7.1 Mono, FFmpeg 9.0 y FFprobe 9.0. Antes de iniciar procesos, el runner deriva el SHA real de cada archivo y lo compara con el pin y con la autorización.

Los límites recuperan los valores históricos ya usados en las herramientas E4A.6: Godot 900 s, FFmpeg 900 s y FFprobe 120 s. El recuento permitido es exactamente Godot 1, FFmpeg 1 y FFprobe 2 (sonda de AVI y QC final). Los contadores se registran y se comparan al final con la autorización.

## 3. Ruta técnica

Se conserva la factoría C:

1. `Main.tscn` y Godot Movie Maker capturan la fuente nativa completa a 60 fps en AVI temporal.
2. El argumento `--c11e-editorial-envelope` entrega el envelope D al consumer Challenge ya existente.
3. FFmpeg selecciona los índices pares, aplica la conversión temporal a 30 fps, escala a 720×1280 y genera H.264 High, `yuv420p`, rango `tv`.
4. La codificación usa exclusivamente `-map 0:v:0 -an`; el AVI puede contener el stream PCM conocido de Movie Maker, pero nunca se copia audio al producto final.
5. FFprobe verifica el producto final: exactamente un stream de vídeo, cero streams de audio, H.264 High, 720×1280, 30 fps, 450 frames, 15 s, `yuv420p`, rango `tv`.

La relación aprobada de frames es `source_index = 2 * output_index`. Para CH004, 900 frames de origen a 60 fps producen 450 frames de entrega a 30 fps. No se generaliza desde este canary a Loop o Drill.

## 4. Alcance editorial

Se reutiliza el envelope E4A.6 y el consumer Challenge ya instalado. Continúan dibujándose únicamente los campos con disposición habilitada en la geometría actual: `title`, `subtitle` y `call_to_action` según ventana/política. `player_name` y `challenge_label` siguen bloqueados por geometría; `language` sigue siendo metadata-only. R4 no promociona el consumer pixel-seam TEST_ONLY.

`gameplay_seed` y `music_seed` permanecen separados. Este canary no genera música: D3, audio y mux están explícitamente deshabilitados.

## 5. Autorización y límites

La preparación R4 sólo dispone de `ValidateOnly` y `PrepareOnly`; no tiene API para lanzar procesos. Genera 14 archivos de metadata bajo:

`artifacts/tests/c11e/c11de_challenge_factory_h1_v2_r4/C11DE-H1-V2-R4-CH004-REVIEW/`

La salida runtime propuesta queda bajo:

`artifacts/tests/c11de_challenge_factory_h1_v2_r4_runtime/C11DE-H1-V2-R4-CH004-REVIEW/`

Nunca bajo `artifacts/production`.

La plantilla de autorización permanece `NOT_APPROVED`. La frase `required_approval_text` contiene request ID, intent SHA, envelope SHA, launcher SHA, los tres SHA del toolchain, recuentos, timeouts y las exclusiones de audio/D3/mux/release. El helper `CREATE_C11DE_H1_V2_R4_CH004_RUNTIME_AUTHORIZATION.ps1` sólo crea el archivo SHA-bound cuando el operador proporciona exactamente esa frase. El helper no ejecuta runtimes.

El wrapper `RUN_C11DE_H1_V2_R4_CH004_CANARY.ps1` requiere el switch `-ExecuteCanary`; sin él se limita a declarar `HELD`. Con autorización válida, una ejecución única no repetible genera evidencia, valida el manifiesto y no reintenta ni borra diagnósticos.

## 6. Criterios de aceptación del canary

- un único MP4 CH004 en `artifacts/tests`;
- 900 frames fuente a 60 fps → 450 frames a 30 fps;
- H.264 High, 720×1280, `yuv420p`, rango `tv`, duración 15 s;
- exactamente un stream de vídeo y cero streams de audio;
- procesos: Godot 1, FFmpeg 1, FFprobe 2; sin procesos D3/audio/mux/dispatch;
- recibo runtime con hashes de autorización, envelope, launcher, toolchain, MP4 y manifiesto;
- revisión visual humana pendiente hasta inspección del artefacto.

Un PASS del canary sólo valida CH004 REVIEW. No equivale al Smoke18 18/18, no cierra aceptación humana, no autoriza G5 ni promoción.

## 7. Preservación

- C11-C freeze manifest permanece en SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- Launcher C original, `GeneradorMaestro.gd`, `Main.tscn`, consumers protegidos y D4.8 V2 no se modifican.
- CHVIS213 queda descartado como ruta de producción.
- Las 306 PNG de revisión existentes se preservan; no se regeneran ni reauditan sin drift concreto.
- Las aceptaciones E4B, E4C y E5 se reutilizan mientras sus fuentes/pins sigan idénticos.
- El paquete no contiene ni modifica `CONTINUE.md`; `AGENTS.md` no se modifica.

## 8. Próxima secuencia

1. Instalar R4 ADD_ONLY y comprobar AST PowerShell 5.1 de instalador y helpers.
2. Ejecutar H1 R4 `ValidateOnly` y `PrepareOnly` para el fixture CH004; parsear también el launcher derivado con el parser AST nativo.
3. Verificar los tres toolchain SHA reales en Windows. Si alguno difiere, detener y reconciliar la identidad; no sustituir pins automáticamente.
4. Mostrar la frase exacta de autorización al operador y esperar su autorización específica.
5. Sólo tras autorización, crear el archivo SHA-bound y lanzar una sola vez el canary CH004.
6. Inspeccionar MP4, recibo y editorial; después avanzar al dispatcher común E1/GUI/CLI.

No introducir otra fase de auditoría documental. No repetir las cuatro suites R3 si los pins permanecen idénticos; R4 añade una suite focalizada de 20 pruebas.
