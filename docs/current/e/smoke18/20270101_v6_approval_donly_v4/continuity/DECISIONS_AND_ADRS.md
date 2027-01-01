# DECISIONS_AND_ADRS — decisiones arquitectónicas y razones

Este registro prevalece sobre propuestas antiguas que hayan quedado supersedidas. Los registros históricos se conservan; no se reescriben.

| ADR | Decisión vigente | Motivo / consecuencia |
|---|---|---|
| ADR-001 | Mantener una sola fábrica C11-C/RAMA C; D+E se integra aditivamente. | Evita duplicar reglas, simulación, productor, QA y cadena de producción. Smoke18 debe salir por la fábrica existente, no por una fábrica D+E nueva. |
| ADR-002 | E1 es el único propietario de lifecycle, procesos, límites, STOP y receipts. | Una sola autoridad para invocaciones y efectos secundarios. Ningún adaptador/compositor familiar lanza procesos directamente. |
| ADR-003 | Challenge, Loop y Drill conservan adaptadores y contratos diferenciados. | Las fuentes/timebases y los pipelines son distintos; se comparte la frontera E1, no se fuerza un contrato familiar universal. |
| ADR-004 | El binding E1 es adyacente y PREPARE_ONLY; el intent sellado conserva `family_adapter.status=NOT_CONNECTED_E1`. | Un binding declarativo no es dispatch ni invocación del adapter. No mutar el intent para fingir conexión productiva. |
| ADR-005 | No C++, GDExtension, MSVC, SCons, godot-cpp ni MovieWriter nativo en la ruta activa. | La ruta adoptada es RAMA C + mejoras D/E; no hay evidencia de necesidad de compilación nativa. El prototipo G3 fue aparcado. |
| ADR-006 | No Media Foundation ni Phase B. | Decisión explícita de arquitectura. Para Drill se exige una ruta existente compatible con Godot/FFmpeg sólo con policy/manifest futuros. |
| ADR-007 | Excluir el wrapper E4C A/V del camino D-only Drill. | Contiene audio/música, FFmpeg/FFprobe y mux; cruza la frontera silenciosa y mezcla responsabilidades. |
| ADR-008 | Preservar los 306 PNG y la revisión humana G4 ya aceptada. | Evita repetir adquisición/review sin drift; los PNG G4 no son vídeos finales E6. |
| ADR-009 | Challenge conserva 60 fps y 3.600 frames nativos hasta aprobación de otro timebase. | 30 fps/1.800 y `2*k` son propuestas; downsampling puede afectar fases/umbrales y no puede asumirse. |
| ADR-010 | Loop usa LSEQ direct capture y `source_frames` como única entrada D canónica, tal como declara Matrix V5 para las seis filas. No usar MP4 histórico ni QImage composited LSEQ como fallback/input D. | Matrix V5 crosswalk marca ambos como excluidos. La revisión full-sequence de G1 es PASS 6/6; preservar sin repetir. Colorimetría de la fuente SubViewport RGBA8 sigue UNDECLARED. |
| ADR-011 | El compositor QImage D-only es una etapa de composición en memoria, no un writer ni propietario de procesos. | Separar frame transform de fuente/decoder/sink. El writer debe ser silencioso, explícito y ejecutado por E1. |
| ADR-012 | Editorial actual permanece `HOLD_UNCHANGED`; sentinel copy no es copy de producción. | Crosswalk de 30 targets no prueba que texto/layout se consuman en píxeles; copy/ventanas requieren aprobación y QA por fila. |
| ADR-013 | Reutilizar 12 WAV Loop + 18 WAV Drill existentes; 18 slots Challenge D3 se rigen por manifiesto/semillas aprobados. | No regenerar fuentes aceptadas ni cambiar semillas/sonido sin decisión. Mapping 48 slots no equivale a autorización G5. |
| ADR-014 | La aprobación V6 Smoke18 del 31-12 es sólo una base de política; cada familia tiene cualificación propia; Challenge fue primero. El SHA exacto de V6 está registrado en el approval record y family gate plan; el payload aún debe recuperarse. | Aprobación de policy no autoriza TEST_ONLY runner, ejecución multimedia, G5 o release. Los gates siguen separados. |
| ADR-015 | D4.8 V2 y C11-C freeze manifest permanecen inmutables. | Son anclas protegidas. V6 es un sucesor limitado, no edición de V2. |
| ADR-016 | SHA-256 siempre se calcula desde bytes; nunca se copia manualmente a un paquete. | Evita errores de longitud/transcripción y sidecar mismatch. Valida 64 hex lowercase, sidecar y referencias cruzadas. |
| ADR-017 | No repetir pruebas/capturas aceptadas salvo drift reproducible. | G4 306 PNG, LSEQ, audio readback, DR-01 y D9 PREPARE_ONLY son activos de evidencia; volver a ejecutarlos sin causa desperdicia tiempo y puede crear divergencia. |
| ADR-018 | La ausencia de media en snapshot `Representative` no se interpreta como ausencia en checkout. | Snapshot sólo incluye muestras y media inventory; verificar rutas/bytes reales cuando se necesiten, no extrapolar. |

## Decisiones aún no cerradas (no ADR aprobados)

- Timebase de entrega Challenge 60→30 y selección de índices.
- Colorimetría de la fuente Loop SubViewport RGBA8/PNG y resampling final.
- Compositor successor D-only QImage policy-bound a la política V6 aprobada; V3 actual tiene un pin de política anterior.
- Contrato exacto del writer visual silencioso Drill.
- Copy editorial final, ownership y ventanas de campos.
- Contrato de 48 slots de G5, seeds/BPM/duración/mezcla y criterios de sync/listening.
- Congelación efectiva/autoridad operativa de Matrix V5 tras el status `CANDIDATE_NOT_FROZEN` del inventario.

No convertir estas propuestas en decisiones silenciosamente.


## ADRs añadidos — reconciliación 01-01-2027

| ADR | Decisión / estado | Motivo / consecuencia |
|---|---|---|
| ADR-019 | **Ratifica** Matrix V5 `LSEQ_DIRECT_CAPTURE` → `source_frames` como única entrada D canónica de las seis filas Loop. | Es una decisión declarada en cada fila de Matrix V5. MP4 histórico R1V/Loop22 es `REFERENCE_ONLY_NOT_FEED`; `composited_frames_manifest` histórico también está excluido. No crear fallback automático. Matrix sigue sin freeze. |
| ADR-020 | **Preservar** G1 LSEQ 3.990+3.990 y review full-sequence PASS 6/6 del registro V9. | El 25-11 el operador cerró la revisión de toda la secuencia y el registro indica no repetir. La etiqueta pending del recibo es supersedida para ese subgate. El synthetic resampler review permanece separado/pending. |
| ADR-021 | **No declarar ni transformar** colorimetría Loop por inferencia. | Source capture obtiene SubViewport RGBA8 y declara `UNDECLARED` / no transform. No asumir BT.709, sRGB, primaries, transfer, matrix ni range. Resolver desde el pipeline real antes de encode. |
| ADR-022 | **No ejecutar compositor QImage V3** hasta una sucesión ADD_ONLY ligada al payload V6 real. | V3 lleva un policy SHA distinto del SHA aprobado V6. No editar V3 ni usar una policy draft/sidecar suelto como sustituto. |

## ADR-2027-01-01-01 — Aprobación de base D4.8 Smoke18 V6

**Decisión:** Aprobado el artefacto V6 exacto como excepción de política base, scope `POLICY_BASE_ONLY_QUALIFICATION_AND_EXECUTION_SEPARATE`.

**Motivo:** autorización explícita del operador sobre el archivo V6 recuperado de Library. La decisión está vinculada al hash del paquete y al hash del JSON V6; los bytes originales se preservan.

**Consecuencia:** permite avanzar por Gate B estático según los límites V6; no concede ejecución one-shot, captura, QImage de producción, D9 materialization, media, audio, G5, E6 ni release. Gate C requiere aprobación separada.

## ADR-2027-01-01-02 — Mantener un handoff semántico D9.10 → QImage V3/V4

**Decisión:** conservar el objeto D9.10 `PREPARATION_ONLY_D_ONLY_COMPOSITION_BINDING_NOT_RENDERER_INPUT` como request semántico que V3/V4 valida para componer frames en memoria. No renombrarlo como renderer-native input ni tratarlo como dispatch.

**Motivo:** las constantes `OUTPUT_SCHEMA` y `OUTPUT_STATUS` de D9.10 coinciden con las que comprueba `validate_binding_request` del compositor.

**Consecuencia:** no crear binder/renderer alternativo. La llamada de composición requiere Gate C; la conexión de batch al ciclo de vida E1 sigue pendiente.

## ADR-2027-01-01-03 — E1 único propietario del stream

El nuevo RGB24 pipe helper no crea ni termina procesos. Sólo acepta un stream E1 ya creado, verifica frame order/cardinality y escribe bytes; no cierra el stream. E1 mantiene subprocess lifecycle, argv, timeout, archivos, logs y stop-first-failure.

## 2027-01-01 — Corrección V4 tras preflight ADD_ONLY

El instalador V3 se detuvo correctamente antes de escribir al detectar que `docs/continuity/CURRENT_STATE.md` ya existía con bytes distintos. El preflight de colisiones se ejecuta completo antes de la primera escritura y el recibo de operador confirmó que no se instaló ningún archivo. Los comandos de pruebas posteriores fallaron porque sus rutas no llegaron a crearse. No borrar ni reemplazar los documentos preexistentes.

Para preservar ADD_ONLY, esta revisión conserva los ocho documentos de continuidad como snapshots versionados bajo `docs/current/e/smoke18/20270101_v6_approval_donly_v4/continuity/`. Deben leerse como la actualización de continuidad de este hito; los ocho archivos canónicos preexistentes en `docs/continuity/` permanecen intactos.

