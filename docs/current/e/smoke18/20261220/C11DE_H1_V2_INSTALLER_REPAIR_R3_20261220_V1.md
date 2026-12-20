# C11DE H1 V2 — registro de recuperación de instalación R3

**Fecha:** 20-12-2026  
**Estado:** `R3_PACKAGES_REBUILT_AND_STAGING_VALIDATED; CHECKOUT_INSTALLATION_PENDING; RUNTIME_HELD`.

## Incidencias confirmadas

La instalación H1 V2 R2 no escribió archivos en el checkout. Ambos instaladores superaron el AST nativo PowerShell 5.1, pero al ejecutarse fallaron bajo `Set-StrictMode -Version 2.0`: declaraban `$ExpectedZipSha256` y consultaban `$ExpectedPackageZipSha256` en la validación del ZIP y en la creación del recibo. La variable consultada no existía. No hubo `ValidateOnly=PASS`, `Apply`, ni recibos. Los cuatro marcadores `PASS` impresos manualmente después de las excepciones no constituyen evidencia y se descartan.

La revisión sobre el snapshot exacto encontró también que `tools/c11d/d9/test_c11e_e6_challenge_consumer_contract_v1.py` tenía dos SHA de fuentes obsoletos: el consumer GDScript real y el builder E4A.6. Tras actualizar esos dos pins con hashes medidos contra el snapshot y el builder H1 V2, la suite pasó 36/36. No se suprimió ni excluyó la prueba.

## Paquete R3

Se emiten dos paquetes con nombres nuevos para evitar confusión con las descargas anteriores:

- `C11DE_FACTORY_RECOVERY_H1_V2_DOCUMENTATION_ONLY_R3_20261220.zip` — documentación exclusivamente, 12 miembros de payload.
- `C11DE_CHALLENGE_C_FACTORY_H1_V2_CODE_OVERLAY_R3_20261220.zip` — mismos 12 documentos, adaptación H1, fixtures y tests; dos replacements con SHA preimage exacto: builder E4A.6 y test de contrato E6.

Cada paquete utiliza un instalador R3 cuyo nombre también es nuevo. El instalador define y usa el mismo identificador `$ExpectedPackageZipSha256`; valida la identidad `package_id`, `schema`, `runtime_authorized=false`, `install_receipt_path`, miembros ZIP, pins, payloads, rutas y preimágenes. El recibo y sidecar se comprueban antes de escribir para detectar colisiones anticipadamente.

Los paquetes no contienen como destino ningún `CONTINUE.md` ni carpeta `.continue`. El trabajo documental se limita a `docs/current/e/smoke18/20261220/` y `prompts/`. No se modifica la documentación externa al checkout ni reglas ajenas al proyecto.

## Evidencia en staging

Baseline usado: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`, 76.661.427 bytes; `ZipFile.testzip()` PASS, 31.797 entradas.

- Pins protegidos verificados: 10/10 en cada paquete.
- Simulación de Apply secuencial sobre extracción limpia: documentación 12/12 nuevas; paquete de código 12/12 idénticas, 8 nuevas y 2 replacements con preimage exacta.
- Aplicación simulada comprobada byte por byte y segunda pasada idempotente: 22/22 idénticas.
- H1 específico: 15/15.
- Regresión del envelope E4A.6: 17/17.
- Challenge live consumer readback: 38/38.
- Contrato E6 Challenge: 36/36 después de actualizar los dos pins obsoletos.
- Total focalizado: 106/106.
- `py_compile`: PASS.
- Seis Challenge `ValidateOnly`: PASS; frames nativos 540/600/900/420/540/600 y salida derivada 270/300/450/210/270/300.
- `PrepareOnly` CH004: 14 archivos metadata, ningún medio, Godot/FFmpeg/FFprobe/D3/audio/mux todos cero.
- Launcher C original, `GeneradorMaestro.gd`, `Main.tscn` y C11-C freeze: sin cambios en staging.
- Presupuesto de ruta ≤220 caracteres.

## Lo que no se ha verificado aquí

El contenedor de construcción no incluye Windows PowerShell 5.1. Por tanto, aunque los instaladores se han revisado estáticamente y su cuerpo se ha corregido, el AST nativo, el comportamiento real de `ZipArchive`/`Move-Item`, ValidateOnly/Apply y los recibos deben verificarse en el Windows del operador mediante el instalador R3. No se afirma que la instalación en checkout haya sucedido.

No se ha ejecutado Godot, FFmpeg, FFprobe, D3, audio, mux ni ningún canary. La autorización física permanece `NOT_APPROVED`.

## Siguiente ejecución

Ejecutar únicamente `RUN_C11DE_H1_V2_R3_INSTALL_AND_VERIFY_20261220.ps1` después de descargar los dos ZIP, sus instaladores, sidecars y el orquestador. El orquestador valida hashes y AST, instala primero documentación y después código, comprueba los dos recibos y sólo entonces emite `C11DE_H1_V2_R3_INSTALLATION=PASS`. Si alguna acción falla, lanza excepción y no emite el marcador final.

Después: ejecutar las cuatro suites focalizadas, seis ValidateOnly, PrepareOnly CH004 y AST del launcher derivado. No ejecutar el launcher derivado. La autorización del canary CH004 es una decisión posterior e independiente.
