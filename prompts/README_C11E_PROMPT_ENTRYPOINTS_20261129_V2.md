# C11-E — índice de prompts de trabajo V2

## Prompts canónicos

Usar los prompts versionados en `docs/current/e/` junto con `C11E_CURRENT_AUTHORITY_20261129_V241.md` y `C11E_MASTER_HANDOVER_20261129_V41.md`.

Reglas permanentes: `prompts/C11E_CONTINUATION_RULES_20261126_V27.md`.

## Reorganización documental vigente

- La herramienta vigente es `tools/maintenance/Reorganize_C11_DE_Documentation_V2.ps1`.
- V1 solo completó un Plan read-only fallido; no aplicar V1.
- V228 permanece en su ruta debido a una referencia del recibo histórico QImage Recovery V6.
- Los 186 movimientos V2 requieren cero referencias entrantes en el checkout vivo antes de cualquier Apply.
- No elegir un prompt antiguo por número de versión; los prompts citados por receipts/manifests no se mueven sin migración referencial explícita.

## Límites

C11-C congelado y D4.8 V2 son inmutables. No Git. No reejecutar gates aceptados. Smoke18 está aparcado; E6 0/18, G4 BLOCKED, G5 NOT_AUTHORIZED y release authority NONE. Sin medios nuevos ni procesos audiovisuales en esta fase.
