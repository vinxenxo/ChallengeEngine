# C11DE H1 V2 R3 — guía única de instalación

## Descargas obligatorias

Descarga con estos nombres exactos los dos ZIP, sus instaladores, los sidecars `.sha256` y el orquestador:

- `C11DE_FACTORY_RECOVERY_H1_V2_DOCUMENTATION_ONLY_R3_20261220.zip`
- `INSTALL_C11DE_FACTORY_RECOVERY_H1_V2_DOCUMENTATION_ONLY_R3_20261220.ps1`
- `C11DE_CHALLENGE_C_FACTORY_H1_V2_CODE_OVERLAY_R3_20261220.zip`
- `INSTALL_C11DE_CHALLENGE_C_FACTORY_H1_V2_CODE_OVERLAY_R3_20261220.ps1`
- `RUN_C11DE_H1_V2_R3_INSTALL_AND_VERIFY_20261220.ps1`

Mantén cada `.sha256` junto a su archivo. No reutilices instaladores R1, R2 ni archivos descargados con nombres antiguos.

## Instalación

Abre Windows PowerShell 5.1 y ejecuta el orquestador R3 una sola vez. Comprueba primero que el script indica el checkout activo correcto. El orquestador valida los hashes del ZIP e instaladores, parsea externamente los tres scripts con el parser PowerShell 5.1, instala primero documentos y luego código, y verifica los recibos de ambos paquetes. Si una llamada falla, el proceso termina con una excepción: no imprime un marcador global de éxito.

No extraigas ningún ZIP sobre el checkout. No edites variables dentro de los instaladores ni cambies sus hashes.

## Pruebas posteriores

Una vez que el orquestador haya terminado con `C11DE_H1_V2_R3_INSTALLATION=PASS`, ejecuta:

- `python -m py_compile` para builder, adapter, suite H1 y contrato E6 actualizado.
- H1 15/15.
- Envelope E4A.6 17/17.
- Challenge readback 38/38.
- Contrato Challenge E6 36/36.
- ValidateOnly de los seis fixtures (001, 002, 004, 005, 006, 007).
- PrepareOnly únicamente CH004, que debe crear 14 archivos metadata y cero medios.
- AST PowerShell 5.1 del launcher derivado, sin ejecutarlo.

No repitas la regresión histórica G4, E4B, E4C o E5 si los hashes de sus fuentes no han cambiado.

## Límites

No ejecutar el launcher derivado. No ejecutar Godot, FFmpeg, FFprobe, D3, audio ni mux. El canary CH004 necesita autorización operativa independiente y SHA-bound. El paquete sólo instala documentación y código de preparación; `runtime_authorized=false`.
