# Loop D — ownership editorial y gap del consumidor renderer

**Estado:** `STATIC_CONTRACT_PREPARED; FIELD_OWNERSHIP_HOLD; RENDERER_INPUT_NOT_APPROVED`.

## Contrato de coexistencia

La propuesta mantiene intacto el viewport C11-C de 504×896 px dentro de un canvas 720×1280 en (108,192). Las bandas D de título/subtítulo (0–192) y CTA (1088–1280) no pisan el viewport. La composición candidate no sustituye el header/footer nativo, no cambia gramática, tecnobabble, métricas, paleta, duración, semilla, generador ni la secuencia LSEQ. El escalado propuesto sigue `UNIFORM_CONTAIN` 0,7, sin recorte ni stretch.

## Campos y límites de propiedad

| Campo | Propiedad candidata | Región candidata | Estado real |
|---|---|---|---|
| `title` | D | Banda superior | HOLD / no enlazado |
| `subtitle` | D | Banda superior | HOLD / no enlazado |
| `call_to_action` | D | Banda inferior | HOLD / no enlazado |
| `language` | Metadato D | No dibujado | HOLD / no enlazado |

La propuesta `C11E_E4B_LOOP_EDITORIAL_COMPOSITION_PROPOSAL_V1` continúa `PROPOSED_NOT_APPROVED_NOT_RENDERER_INPUT`. `D_RENDERER_LOOP_DRILL_EDITORIAL_FIELD_WINDOW_PROPOSAL_V1` continúa `PROPOSAL_ONLY_NOT_RENDERER_INPUT`. Los contratos unificados D de audio, timebase y presentation region también permanecen en modo propuesta. La verificación de sus SHA confirma que no se ha supuesto su aprobación.

## Huecos que impiden el enlace real

1. No existe todavía una implementación D admitida que consuma las seis gramáticas concretas del conjunto Loop con un binding común y no intrusivo.
2. El mapping histórico identificó ramas bloqueadas para `interference_plane`, `parametric_ribbon`, `lattice_wave` y `orbital_wave`; el V4 revalida los proposal pins, pero no cambia su estado.
3. No se ha aprobado el ownership de los cuatro campos ni ventanas de visibilidad temporales.
4. No se ha ejecutado la prueba de shaping/raster de Godot ni un render de las seis filas.
5. Colorimetría de LSEQ sigue `UNDECLARED`; no se infiere color transform.

## Siguiente diseño permitido

Preparar una especificación de interfaz D consumidora para las seis gramáticas, de solo lectura y versionada, que defina entradas/salidas, preservación del contenido nativo, región de bandas, line-break/overflow y predicates de no-interferencia. Mantener el status `NOT_RENDERER_INPUT` hasta una decisión expresa de ownership y la autorización exacta del gate correspondiente. No se debe cambiar `C11EChallengeLiveEditorialConsumer.gd` ni ampliar el consumidor Challenge como atajo.
