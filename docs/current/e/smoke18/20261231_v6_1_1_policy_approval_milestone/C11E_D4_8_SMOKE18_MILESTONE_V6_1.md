# Smoke18 — hito de aprobación de política y apertura de cualificación por familia

**Fecha:** 2026-12-31  
**Revisión de política aprobada:** D4.8 successor V6  
**SHA-256 exacto de V6:** `ee81773173890f31c8e8dfc4758da3cf41d2bcdf7682739ba81ef98fe6946587`

## Decisión registrada

El operador aprueba V6 como base de la excepción de política Smoke18, con cualificación independiente por familia y Challenge como primer tramo. Esta aprobación no altera ni sustituye D4.8 V2. El documento V6 aprobado se identifica por su SHA-256; este hito no reescribe ese artefacto.

## Secuencia de trabajo

1. **Challenge — primer tramo.** Preparar una cualificación TEST_ONLY estática e independiente. Verificar los pins, los recibos de preparación R4.3, el contrato de ruta y el límite de propiedad de procesos E1. El resultado debe ser `PASS_TEST_ONLY_STATIC_QUALIFICATION` o `BLOCKED`.
2. **Visual Loop — tramo independiente.** No bloquea el análisis de Challenge. Mantiene sus bloqueos propios: compatibilidad preparer/executor, colorimetría y revisión visual de secuencia completa.
3. **Visual Drill — tramo independiente.** No bloquea el análisis de Challenge. Debe probarse estáticamente el consumidor visual y el sink silencioso dedicado; E4C A/V y Media Foundation quedan excluidos.
4. **Integración Smoke18.** Solo después de que las cualificaciones familiares estén cerradas se consolida el expediente conjunto. No se infiere autorización de ejecución.

## Arquitectura obligatoria

Se conserva una única factoría C11-C existente, ampliada aditivamente con D+E. E1 es el único propietario del ciclo de vida/procesos. Challenge, Loop y Drill mantienen adaptadores y contratos diferenciados. No se admite una segunda factoría, productor, renderer, dispatcher ni propietario de procesos. No C++, GDExtension, MSVC/SCons/godot-cpp, MovieWriter nativo, Media Foundation ni Qt Multimedia decoder.

## Estado de autoridad

| Gate | Estado | Efecto |
|---|---|---|
| Excepción de política Smoke18 basada en V6 | APROBADA | Base de política limitada a Matrix V5 y Smoke18 |
| Cualificación TEST_ONLY Challenge | PENDIENTE DE PAQUETE Y APROBACIÓN/INICIO SEPARADOS | No se declara PASS |
| Cualificación TEST_ONLY Loop | PENDIENTE | Independiente; bloqueos no resueltos |
| Cualificación TEST_ONLY Drill | PENDIENTE | Independiente; sink silencioso por cualificar |
| Autorización one-shot de ejecución/captura | NO EMITIDA | Ninguna ejecución permitida |
| G5 | NOT_AUTHORIZED | Sin audio/PCM/mux |
| E6 | 0/18 | Sin aceptación |
| Release | NONE | Sin promoción |

## Evidencia Challenge disponible

El recibo R4.3 PREPARE_ONLY tiene SHA-256 `658382a8f54da0ae8f4ecf162d35e318f0edd412aec73a35f77ec2d0eb3f93ad` y acredita 6/6 selectores, 72/72 payloads y 3.600 source frames @60 FPS preparados. No acredita cualificación TEST_ONLY, captura, ejecución, render, codificación ni creación de medios. El mapping 60→30 sigue `NOT_ADOPTED`.

## Criterios de parada

Cualquier pin protegido distinto, evidencia ausente, contradicción de contrato, proceso intentado, escritura del proyecto, decoder, audio/PCM/mux, dispatch, BatchId, fallback o ambigüedad de autoridad bloquea el tramo afectado. No reparar automáticamente, no sustituir pins y no reintentar.

## Alcance de este hito

Este hito es documental. El APPLY que lo instala solo puede añadir documentación de estado/contrato. No instala ni ejecuta runners de cualificación, no importa módulos del proyecto y no lanza procesos externos. El siguiente paquete Challenge TEST_ONLY deberá tener su propio manifiesto, runner auditado, recibo y gate explícito.
