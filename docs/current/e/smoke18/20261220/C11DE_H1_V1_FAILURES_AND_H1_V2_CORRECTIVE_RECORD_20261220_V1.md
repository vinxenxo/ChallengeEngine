# C11DE H1 — registro de retirada V1 y correcciones V2

**Estado:** `H1_V1_WITHDRAWN_NOT_INSTALLED; H1_V2_STAGING_TESTED; WINDOWS_CHECK_PENDING; RUNTIME_HELD`.

## H1 V1: no instalar

H1 V1 fue auditado antes de su aplicación. No se instaló en el checkout. La revisión detectó:

1. `D9_RUNNER_REL` y `D9_RUNNER_SHA256` se utilizaban sin declaración. El builder pretendía ajustar el segundo mediante una expresión regular que no encontraba una declaración válida.
2. El rechazo de una selección no soportada propagaba `C11EProductionServiceError` mientras el test esperaba `FactoryAdapterError`; el límite de excepción entre el servicio E1 y el adaptador no estaba normalizado.
3. El test de FFmpeg buscaba literalmente `fps=30` en el texto, en lugar de comprobar el filtro efectivo, el número de frames de salida y la validación FFprobe.
4. H1 V1 recreaba en un PowerShell nuevo el arranque de Godot, redirección de logs, timeouts, FFmpeg y FFprobe. Fijaba el launcher C como referencia, pero no reutilizaba el código del launcher C ni el pipeline de finalización.
5. Trataba el builder E4A.6 CH004-only como si ya cubriera los seis selectores.

No se repara V1 en sitio. El paquete no aplicado queda retirado.

## H1 V2: corrección aplicada en staging

- Normaliza los errores de E1 y del builder dentro de `H1Error`; conserva el fallo fail-closed y un único contrato CLI.
- Generaliza el builder E4A.6 a los seis selectores Challenge actuales sin cambiar el schema del consumer.
- Verifica el SHA del builder posimage, el SHA del launcher C original y los anchors antes de generar el derivado.
- No vuelve a implementar el proceso de producción. Parte de los bytes del launcher C congelado y genera un derivado temporal bajo `artifacts/tests/...`, con once transformaciones exactas. El original y el manifiesto freeze permanecen byte-identical.
- El derivado usa el mismo `Main.tscn`, Movie Maker, `ProcessStartInfo`, redirecciones, gestión de errores, `-NoSound`, FFmpeg, FFprobe, logs y receipt de C.
- El filtro final selecciona frames nativos pares: `select=not(mod(n\\,2)),setpts=N/(30*TB)`. El AVI de 60 fps se convierte directamente en una sola codificación a MP4 30 fps. No existe segundo encode ni dependencia del postprocessor E4A.6 V3 de un único AVI histórico.
- `-NoSound`, `-map 0:v:0 -an` y FFprobe final cero-audio son obligatorios. Un PCM dentro del AVI temporal no se introduce en el MP4 final.
- El launcher derivado exige autorización externa ligada a request, selector, seeds, envelope, SHA del propio derivado, SHA C y scopes exactos. La plantilla se emite como `NOT_APPROVED`; no se genera autorización válida.

## Alcance editorial exacto

La ruta de H1 V2 usa `C11EChallengeLiveEditorialConsumer.gd`, no el consumer pixel-seam TEST_ONLY. El consumer actual dibuja `title`, `subtitle` y `call_to_action`; `player_name` y `challenge_label` siguen bloqueados por geometría, `language` es metadata-only. No se afirma integración de esos campos bloqueados.

## Evidencia de staging

- H1 V2: 15/15 pruebas.
- Regresión builder/consumer E4A.6: 17/17 pruebas.
- Seis `ValidateOnly`: todos PASS con los frame counts exactos.
- PowerShell 5.1 AST del launcher derivado: pendiente de ejecutar en Windows.
- Runtime invocations y media outputs: cero.
