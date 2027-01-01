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
| ADR-010 | Loop usa LSEQ/direct capture; no inferir fallback, colorimetría o resampler. | La secuencia, color pipeline y transform son materialmente relevantes para parity. La discrepancia preparer/executor debe resolverse por hashes y contrato. |
| ADR-011 | El compositor QImage D-only es una etapa de composición en memoria, no un writer ni propietario de procesos. | Separar frame transform de fuente/decoder/sink. El writer debe ser silencioso, explícito y ejecutado por E1. |
| ADR-012 | Editorial actual permanece `HOLD_UNCHANGED`; sentinel copy no es copy de producción. | Crosswalk de 30 targets no prueba que texto/layout se consuman en píxeles; copy/ventanas requieren aprobación y QA por fila. |
| ADR-013 | Reutilizar 12 WAV Loop + 18 WAV Drill existentes; 18 slots Challenge D3 se rigen por manifiesto/semillas aprobados. | No regenerar fuentes aceptadas ni cambiar semillas/sonido sin decisión. Mapping 48 slots no equivale a autorización G5. |
| ADR-014 | La aprobación V6 Smoke18 del 31-12 es sólo una base de política; cada familia tiene cualificación propia; Challenge fue primero. | Aprobación de policy no autoriza TEST_ONLY runner, ejecución multimedia, G5 o release. Los gates siguen separados. |
| ADR-015 | D4.8 V2 y C11-C freeze manifest permanecen inmutables. | Son anclas protegidas. V6 es un sucesor limitado, no edición de V2. |
| ADR-016 | SHA-256 siempre se calcula desde bytes; nunca se copia manualmente a un paquete. | Evita errores de longitud/transcripción y sidecar mismatch. Valida 64 hex lowercase, sidecar y referencias cruzadas. |
| ADR-017 | No repetir pruebas/capturas aceptadas salvo drift reproducible. | G4 306 PNG, LSEQ, audio readback, DR-01 y D9 PREPARE_ONLY son activos de evidencia; volver a ejecutarlos sin causa desperdicia tiempo y puede crear divergencia. |
| ADR-018 | La ausencia de media en snapshot `Representative` no se interpreta como ausencia en checkout. | Snapshot sólo incluye muestras y media inventory; verificar rutas/bytes reales cuando se necesiten, no extrapolar. |

## Decisiones aún no cerradas (no ADR aprobados)

- Timebase de entrega Challenge 60→30 y selección de índices.
- Colorimetría y resampling final Loop.
- Contrato exacto del writer visual silencioso Drill.
- Copy editorial final, ownership y ventanas de campos.
- Contrato de 48 slots de G5, seeds/BPM/duración/mezcla y criterios de sync/listening.
- Congelación efectiva/autoridad operativa de Matrix V5 tras el status `CANDIDATE_NOT_FROZEN` del inventario.

No convertir estas propuestas en decisiones silenciosamente.
