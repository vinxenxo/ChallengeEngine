# C11-D / C11-E — política de reorganización documental V2

**Fecha:** 2026-11-29. **Estado:** política operativa de navegación y archivo; no concede autoridad de producto ni de release.

## Corrección respecto de V1

El `Plan` de V1 ejecutado en el checkout real terminó en `FAILED_CLOSED_PREWRITE` con una referencia entrante válida desde un recibo histórico de instalación L4 Attempt 5 / QImage Recovery V6. El documento referenciado es `docs/current/e/C11E_CURRENT_AUTHORITY_20261124_V228.md`. V228 se conserva en su ubicación actual. El recibo no se modifica.

V1 nunca se aplicó: el Plan falló antes de escribir. No ejecutar `Reorganize_C11_DE_Documentation_V1.ps1 -Mode Apply`.

## Alcance V2

- 186 movimientos byte-preserving: 110 documentos antiguos de `docs/current/e/`, 62 prompts C11-E de raíz y 14 master prompts C11-E.
- 1 documento retenido explícitamente: V228, con evidencia de referencia entrante verificada en tiempo de ejecución.
- Los 186 movimientos siguen sujetos a un escaneo vivo completo. Cualquier referencia entrante no declarada bloquea el Plan/Apply; no se desactiva ni se debilita el control.
- La referencia de V228 se comprueba por ruta y línea esperada, y se calcula el SHA-256/bytes reales del recibo largo en el checkout.

## Límites inmutables

1. No borrar archivos, ni reescribir contenido histórico. Los movimientos cambian únicamente la ruta; bytes y SHA-256 deben permanecer idénticos.
2. No tocar el universo C11-C congelado, su manifest, `AGENTS.md`, `.continue/` ni D4.8 V2.
3. No mover `docs/current/d/`, `docs/history/c11d/`, evidencia, receipts, manifests, código, tests, definiciones ni medios.
4. No inferir supersesión por número o fecha. Cada fila del manifiesto está cerrada por hash del origen y del sucesor.
5. Cada destino debe estar ausente. No se sobrescribe ningún archivo.
6. Se exige Windows PowerShell 5.1 y su parser AST nativo antes de cualquier acción.
7. `Plan` es read-only. `Apply` necesita el SHA-256 exacto del manifiesto V2 como aprobación explícita.
8. La transacción comprueba cada postimage y ejecuta rollback inverso si falla.

## Registros de referencia

El manifiesto V2 contiene `retained_documents` con el hash/bytes de V228 y la referencia conocida:

`artifacts/tests/c11e/e6_l4_attempt5_qimage_recovery_v6_package_closure_v1_install/QIMGCLSV1INST_20261124T182421Z_F713FD5E/C11E_E6_L4_ATTEMPT5_QIMAGE_RECOVERY_V6_PACKAGE_CLOSURE_V1_INSTALL_RECEIPT.json`, línea 21.

El manifiesto V1 queda como evidencia histórica del primer intento. No editarlo para ocultar el hallazgo.
