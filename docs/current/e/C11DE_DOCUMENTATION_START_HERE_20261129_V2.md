# C11-D / C11-E — documentación: punto de entrada V2

**Propósito:** índice de trabajo para la reorganización documental. Este punto de entrada prevalece sobre el Start Here V1 para esta fase.

## Estado de la reorganización

- El Plan V1 fue `FAILED_CLOSED_PREWRITE`; no movió ningún archivo.
- V228 permanece en `docs/current/e/` porque un recibo histórico L4 Attempt 5 / QImage Recovery V6 lo referencia.
- La herramienta vigente para esta fase es `tools/maintenance/Reorganize_C11_DE_Documentation_V2.ps1`.
- La allowlist V2 contiene 186 movimientos y registra V228 como una excepción retenida. El control de referencias del checkout sigue activo y puede bloquear el Plan si encuentra cualquier otra dependencia.

## Orden de lectura

1. `AGENTS.md` y `.continue/rules/CONTINUE.md`.
2. Comprobar sin modificar el manifest congelado C11-C (SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`).
3. Comprobar sin modificar D4.8 R1V V2 (SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`).
4. Leer `docs/current/e/C11E_CURRENT_AUTHORITY_20261129_V241.md` y `docs/current/e/C11E_MASTER_HANDOVER_20261129_V41.md` para el estado C11-E congelado al 29/11.
5. Leer este documento, `C11DE_DOCUMENTATION_REORGANIZATION_POLICY_20261129_V2.md`, `C11DE_DOCUMENTATION_REORG_RETENTION_REGISTER_20261129_V2.md` y `C11DE_DOCUMENTATION_REORG_HANDOVER_20261129_V2.md`.
6. Usar `docs/current/e/C11DE_DOCUMENTATION_CATALOG_20261129_V2.md/.json` y el mapa V2 solo después de que Apply haya terminado con PASS.
7. Para Smoke18, usar primero `docs/current/e/smoke18/20261128/` y la evidencia original bajo `docs/evidence/smoke18/`. Mantener la fase aparcada hasta cerrar la reorganización documental.

## Procedimiento de esta fase

Desde Windows PowerShell 5.1, en la raíz del checkout:

```powershell
.\tools\maintenance\Reorganize_C11_DE_Documentation_V2.ps1 -Mode Plan
```

No ejecutar V1 Apply. No ejecutar V2 Apply por anticipado. Revisar la salida completa del Plan, hashes, los 186 candidatos, la retención de V228 y el escaneo entrante. Solo una salida `PLAN_ONLY_READY` permitirá considerar Apply. Apply requiere proporcionar el SHA-256 exacto del manifiesto V2 mostrado por el Plan.

**Smoke18 sigue aparcado:** matriz V4 candidata/no congelada; E6 aceptados 0/18; G4 BLOCKED; G5 NOT_AUTHORIZED; release authority NONE. No generar medios ni repetir pruebas ya aceptadas.
