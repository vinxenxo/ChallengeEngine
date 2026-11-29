# C11-D / C11-E — política de reorganización documental V1

**Fecha:** 2026-11-29. **Estado:** política operativa de navegación y archivo, no autoridad de producto.

## Principios no negociables

1. No borrar archivos ni reescribir contenido histórico. El archivo físico es un movimiento dentro del mismo checkout, con SHA-256/bytes idénticos antes y después.
2. No tocar el universo C11-C congelado: `release/`, `docs/current/c11c/`, `docs/c11/`, `docs/history/c11c/`, `docs/history/c11-freeze/`, manifests y prompts C11-C.
3. No modificar D4.8 V2, `AGENTS.md`, `.continue/rules/CONTINUE.md` ni código, definiciones, pruebas, receipts, media o manifests históricos.
4. No usar fecha o número V como criterio de supersesión por sí solo.
5. Un archivo solo se mueve si está en el manifest cerrado de 187 entradas, el source hash/bytes coincide, el sucesor está presente y su hash/bytes coincide, no tiene referencias entrantes encontradas en el escaneo del checkout y el destino no existe.
6. Antes de mover, el script vuelve a escanear referencias en el checkout real. Cualquier referencia nueva, colisión, cambio de hash, ancla modificada, ruta larga o reparse point detiene la operación antes de la primera escritura documental.
7. Los movimientos se realizan en el mismo volumen con `File.Move`; cualquier fallo intenta revertir en orden inverso. No se sobrescriben destinos.
8. Los documentos con referencias entrantes permanecen en la ruta original hasta una migración futura de referencias con plan y validación independientes.

## Alcance fijado V1

| Origen | Cantidad | Destino |
|---|---:|---|
| Versiones E antiguas no referenciadas con sucesor | 111 | `docs/history/c11e/documentation-reorganization-20261129/` por categoría |
| Prompts C11-E raíz no referenciados con equivalente canónico | 62 | `docs/history/master-prompts/c11e/reorganized-20261129/root-prompts/` |
| Master prompts C11-E no referenciados con equivalente canónico | 14 | `docs/history/master-prompts/c11e/reorganized-20261129/master-prompts/` |
| **Total** | **187** | Archivo histórico, sin borrado |

El manifest exacto está en `tools/maintenance/manifests/C11DE_DOCUMENTATION_REORG_MOVES_20261129_V1.json`. No se amplía automáticamente por patrones. Todo archivo no incluido se conserva.

## Qué queda deliberadamente fuera

- Los documentos D actuales: se conservan; el árbol D tiene su índice/política V3 y dependencias que requieren un inventario separado antes de mover nada.
- 932 documentos E citados por otras fuentes del snapshot y 43 sin sucesor claro: permanecen.
- 410 prompts referenciados y dos prompts especialistas sin equivalente canónico actual: permanecen.
- Todos los historiales existentes, evidencias Smoke18, recibos, manifests, ZIPs, código, tests, definiciones y medios: permanecen.

## Integridad y recuperación

El ejecutor comprueba las cuatro anclas y cada source/successor. Produce mapa de migración, catálogo combinado, receipt y sidecar. Si falla después de comenzar, revierte únicamente los movimientos hechos en esa invocación; no elimina documentación ni sobrescribe archivos. Una ejecución repetida reconoce el estado completamente archivado y no duplica documentos.
