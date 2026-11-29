# Smoke18 — entradas de diseño para los tres ejecutores V1 (2026-11-29)

**Propósito:** convertir las auditorías del 28/11 en requisitos técnicos concretos para diseño e implementación. Este documento no es una especificación congelada ni una autorización de ejecución.

## 1. Contrato de conteo y unidad de aceptación

Smoke18 contiene exactamente **18 escenarios superiores**:

- 6 Challenge;
- 6 Visual Loop;
- 6 Visual Drill.

Challenge tiene además 18 subprobes internos A/B/C (tres por escenario Challenge). No confundir esos 18 subprobes con 18 escenarios superiores adicionales. La unidad de aceptación Smoke18 sigue siendo 18 filas superiores; los subprobes Challenge aportan cobertura intrafila.

Cada fila superior debe tener identidad inmutable y trazable: `scenario_id`, family/selector, profile, source hashes, canonical times, seed domains, reuse/new-output decision, inputs, expected output profile, process budget, QA contract y receipt identity.

## 2. Challenge — ejecutor audiovisual multi-selector

### Entradas y evidencia reutilizable

- Selectores de trabajo: `CHALLENGE_001`, `002`, `004`, `005`, `006`, `007`.
- G2 terminal: `E6CHALLENGERB_20261126T162227Z_8A803EE5`, 18/18 nested probes `PASS_TEST_ONLY`; no repetir.
- Semillas gameplay canónicas:

| Selector | Gameplay seed | Music seed A/B | Music seed C |
|---|---:|---:|---:|
| CH001 | 193847 | 840001 | 840002 |
| CH002 | 987654 | 840001 | 840002 |
| CH004 | 314159 | 840001 | 840002 |
| CH005 | 998877 | 840001 | 840002 |
| CH006 | 884422 | 840001 | 840002 |
| CH007 | 7770001 | 840001 | 840002 |

A/B repite gameplay y música. C mantiene gameplay y cambia solo music seed. E1 tempo/duration se mantienen null donde la definición lo prescribe. No introducir CH004 como default para los otros selectores.

### Trabajo pendiente

Diseñar un batch AV real para seis selectores, con consumer por fila y seed dinámica, D3 V5 por duración canónica, composición editorial/presentación, encode/mux/FFprobe y revisión visual/listening QA. El seed-binding plan del 28/11 es plan-only; no construye por sí solo intents ni medios. El experimento de pin del auditor Challenge demostró que no se puede actualizar una constante aislada si el plan histórico sigue fijado al preimage anterior. Preservar el binding histórico y crear contrato de auditoría versionado cuando corresponda.

## 3. Loop — cierre de color y secuencia audiovisual completa

### Entradas y evidencia reutilizable

- LSEQ: seis selectores, 3.990 source frames + 3.990 QImage composites; manifests JSONL y PTS/timebase fijados. No repetir LSEQ.
- Transcript de medios del checkout local: 6/6 MP4 fuente, 12 manifests, 3.990+3.990 registros y 7.980 PNG presentes/hash válidos.
- 18 payloads RGB24 frame-zero también se habían rehasheado en el snapshot/auditoría histórica.

### Trabajo pendiente

- Cerrar `color_space`, `color_primaries`, `color_transfer` y la selección/cualificación de resampler.
- `color_conversion_qualified=false` y `L2_ready=false` mientras esos predicados no estén aprobados.
- No convertir `yuvj420p/pc` a `yuv420p/tv` por suposición.
- Cualificar el consumer D de seis selectores y la ruta Option C a duración completa; no confundir compositor de frame-zero con entrega full-timebase.
- Preservar música familiar existente; cerrar encode/mux/FFprobe y QA de las seis salidas solo después de la decisión de color y del contrato de fuente.

## 4. Drill — recomposición editorial E6 sobre fuentes reutilizadas

### Entradas y evidencia reutilizable

- Seis receipts E4C, 91 source pins por fila y 1.680 checks históricos.
- Transcript local: 6/6 MP4 gameplay y 18/18 WAV familiares A/B/C presentes y hash válido.
- Reconciliación de recibos V2: 6/6 mappings de MP4 y 18/18 mappings WAV alineados con la matriz.

### Trabajo pendiente

- Implementar consumidor de fixture editorial E6 y recomponer copy/presentación de las seis filas.
- Los MP4 finales E4C contienen editorial antigua y no son salidas E6 aceptables.
- Reutilizar gameplay y WAV originales después del rehash; no rerender gameplay ni regenerar música.
- Completar encode/mux/FFprobe y QA para las seis entregas.

## 5. Contrato común del orquestador CLI

Antes de G4, el diseño común debe fijar, por fila:

1. Identidad de fila y hash de matriz, incluido el estado de reuse y sus recibos fuente.
2. Entradas con path, size, SHA-256 y procedencia; raíces de salida nuevas y vacías.
3. Ruta completa de ejecutable, versión, SHA-256, argumentos allowlisted y working directory.
4. Presupuesto de procesos/concurrencia, límites de memoria si aplican, timeout por proceso y por fila.
5. Orden determinista, fail-fast/stop-on-first-failure y política de no reintentar runs one-shot.
6. Perfil de encode/mux y perfil FFprobe; checks de cardinalidad, codecs, fps/timebase, duración, audio no-silencioso y layout según contratos de familia.
7. Recibo por fila con hashes de entradas y salidas, exit codes, stdout/stderr, QA automático y resultado humano.
8. Recibo agregado que calcule las 18 filas sin convertir subprobes en filas adicionales.

## 6. Límites de gobierno

- CLI-first; GUI no es prerequisite de Smoke18.
- No modificar C11-C ni la política D4.8.
- No ejecutar el draft de G4 ni inferir autorización a partir de READINESS o tests.
- Policy y execution manifest de G4 requieren revisión y aprobación independientes por SHA exacto.
- G5 requiere autorización one-shot independiente.
- Hasta entonces: renderer/dispatch/media OFF, `E6_ACCEPTED=0/18`, `release_authority=NONE`.
