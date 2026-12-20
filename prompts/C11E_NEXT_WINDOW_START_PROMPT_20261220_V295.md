# C11E NEXT WINDOW START PROMPT V295 — 20-12-2026

## Punto de partida

H1 V2 R2 no se instaló: ambos instaladores superaron AST, pero fallaron al ejecutarse porque referenciaban una variable SHA inexistente bajo StrictMode. No hubo recibos ni escrituras; marcadores manuales posteriores al error no cuentan.

H1 V2 R3 se reconstruyó con nombres de ZIP e instaladores exclusivos. Staging sobre snapshot exacto: pins 10/10 por paquete, payload hashes y preimages exactos, transacción y segunda pasada idempotente. Pruebas focalizadas 106/106: 15 H1 +17 envelope +38 readback +36 E6. Seis ValidateOnly PASS; PrepareOnly CH004 14 metadata; cero medios.

## Leer

- `docs/current/e/smoke18/20261220/INDEX.md`
- `C11DE_H1_V2_INSTALLER_REPAIR_R3_20261220_V1.md`
- `C11DE_SINGLE_FACTORY_ROADMAP_20261220_V178.md`
- `prompts/C11E_MASTER_HANDOVER_20261220_V69.md`

## Primeras acciones

1. Descargar sólo los artefactos R3 con sus sidecars.
2. Ejecutar `RUN_C11DE_H1_V2_R3_INSTALL_AND_VERIFY_20261220.ps1` en Windows PowerShell 5.1.
3. Confirmar los dos recibos de instalación y el marcador final emitido por el orquestador, no por comandos manuales.
4. Ejecutar una vez las cuatro suites (106), seis ValidateOnly, PrepareOnly CH004 y AST del derivado C. No ejecutar el derivado.
5. Si todo pasa, solicitar autorización operativa concreta para un único canary CH004. No generar por anticipado la autorización.

## Límites

C11-C freeze, D4.8 V2, Matrix V5, D9.10, P08/P09 permanecen inmutables. Sin Godot/FFmpeg/FFprobe/D3/audio/mux hasta autorización. No CHVIS213, no G4/306 PNG regeneración, no Media Foundation, no Git ni clones; no editar `CONTINUE.md` ni `.continue`.
