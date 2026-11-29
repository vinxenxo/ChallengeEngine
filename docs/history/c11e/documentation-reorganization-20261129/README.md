# Archivo de reorganización documental C11-E — 2026-11-29

Este árbol contiene documentos D+E antiguos que estaban en `docs/current/e/` y que cumplían los criterios conservadores del manifest V1: un sucesor de la misma familia estaba disponible, el documento no tenía referencias entrantes detectadas en el snapshot base (ignorando solo catálogos/inventarios generados), y su origen no estaba en el freeze C11-C.

No se borró ni reescribió contenido. Cada archivo se movió byte por byte y se verificó contra su SHA-256 y tamaño original. La ubicación histórica no significa que el documento haya sido semánticamente supersedido en todos sus detalles. El campo `successor_path` es una pista para revisar la evolución de la familia, no un sustituto de la lectura histórica.

El manifest exacto, su criterio y el mapa de ejecución se encuentran en `tools/maintenance/manifests/C11DE_DOCUMENTATION_REORG_MOVES_20261129_V1.json` y `docs/current/e/C11DE_DOCUMENTATION_REORGANIZATION_MAP_20261129_V1.md`.
