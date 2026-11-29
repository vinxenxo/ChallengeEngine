# C11-D / C11-E — documentación: punto de entrada V3

**Propósito:** punto de navegación operativo para la reorganización documental. Este documento prevalece sobre Start Here V1/V2 para esta fase.

## Estado

- Plan V1 falló antes de escribir y subcontó referencias porque se detenía en la primera coincidencia de cada archivo.
- Plan V2 falló antes de escribir y mostró cuatro referencias adicionales dentro del mismo recibo histórico.
- V3 mantiene cinco documentos citados en sus rutas originales; el manifiesto tiene 182 movimientos.
- La herramienta vigente para esta fase es `tools/maintenance/Reorganize_C11_DE_Documentation_V3.ps1`.

## Orden de lectura

1. `AGENTS.md` y `.continue/rules/CONTINUE.md`.
2. Comprobar sin modificar el manifest congelado C11-C (SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`).
3. Comprobar sin modificar D4.8 R1V V2 (SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`).
4. Leer `docs/current/e/C11E_CURRENT_AUTHORITY_20261129_V241.md` y `docs/current/e/C11E_MASTER_HANDOVER_20261129_V41.md`.
5. Leer este documento, `C11DE_DOCUMENTATION_REORGANIZATION_POLICY_20261129_V3.md`, `C11DE_DOCUMENTATION_REORG_RETENTION_REGISTER_20261129_V3.md` y `C11DE_DOCUMENTATION_REORG_HANDOVER_20261129_V3.md`.
6. Usar el mapa/catálogo V3 solamente después de una ejecución Apply V3 aprobada.
7. Para Smoke18, usar primero `docs/current/e/smoke18/20261128/` y la evidencia original bajo `docs/evidence/smoke18/`. Mantener Smoke18 aparcado hasta cerrar la reorganización documental.

## Procedimiento

Desde Windows PowerShell 5.1 en la raíz del checkout:

```powershell
.\tools\maintenance\Reorganize_C11_DE_Documentation_V3.ps1 -Mode Plan
```

Exigir `RETAINED_REFERENCES=PASS/5`, `PROTECTED_ANCHORS=PASS/4`, `MOVE_ALLOWLIST=PASS/182`, `INBOUND_REFERENCE_SCAN=PASS/0` y `DOCUMENTATION_REORG_STATUS=PLAN_ONLY_READY`. No ejecutar Apply sin revisar y aprobar el SHA del manifiesto V3.

Smoke18 continúa aparcado: E6 aceptados 0/18; G4 BLOCKED; G5 NOT_AUTHORIZED; release authority NONE. No generar medios ni repetir pruebas aceptadas.
