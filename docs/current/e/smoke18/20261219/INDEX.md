# C11-D/E — índice de continuidad de fábrica C+D+E — 19-12-2026

**Estado:** hito de recuperación documental completado; siguiente tarea = integración real Challenge D/E sobre el launcher C existente.  
**Baseline inspeccionado:** `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`  
**SHA-256:** `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`

Este es el punto de entrada operativo para continuar hacia una única factoría basada en C, enriquecida con las capas D+E. Sustituye operativamente las instrucciones previas que inicien una nueva ronda de capturas PNG, creen otra factoría/renderizador o mantengan una sucesión de preflights sin dispatch.

## Orden de lectura

1. `C11DE_ARCHITECTURE_RECOVERY_MILESTONE_20261219_V1.md` — misión corregida, flujo C real, hallazgos y arquitectura final.
2. `C11DE_REUSE_MATRIX_AND_DOCUMENT_RECONCILIATION_20261219_V1.md` — qué reutilizar, adaptar, preservar o descartar; mapa documental y fuentes leídas.
3. `C11DE_SINGLE_FACTORY_ROADMAP_20261219_V176.md` — hitos concretos de implementación, empezando por Challenge D/E sobre C.

## Estado de continuidad

- CHVIS212: operador confirmó PASS en Windows (29/29 tests, 18/18 filas, 10.170 frames y cuatro ficheros metadata); no volver a revisar ese fallo de identity salvo que cambien las fuentes.
- CHVIS213: no es la ruta productiva. No instalar ni ejecutar el capturador PNG propuesto.
- Smoke18 G4: 18/18; 306 PNG aceptadas por el operador; no reabrir ni regenerar.
- C11-C sigue siendo producción autoritativa.
- No hay todavía una ejecución final de la nueva factoría común aceptada.
- D3 V5 Challenge BPM/duración siguen sin decisión en el registro Smoke18.
- G5, E7, E8 y cutover mantienen sus gates separados.

## Prompts vigentes

- `prompts/C11E_MASTER_HANDOVER_20261219_V67.md`
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261219_V61.md`
- `prompts/C11E_FIRST_PROMPT_20261219_V53.md`
- `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261219_V293.md`
- `prompts/README_C11E_PROMPT_ENTRYPOINTS_20261219_V5.md`

Usar V67/V61/V53/V293. Los prompts anteriores se conservan como historia.

## Límites

Este índice/documentación no modifica código, medios, manifests ni recibos. La nueva implementación debe reutilizar launchers C y capas D/E existentes, crear un único dispatch GUI/CLI y preservar adaptadores por familia. No se autorizan ejecuciones multimedia por este hito documental.
