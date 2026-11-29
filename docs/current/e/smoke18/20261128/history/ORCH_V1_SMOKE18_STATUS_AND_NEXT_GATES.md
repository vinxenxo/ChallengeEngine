# Smoke18 — estado y gates al 28/11/2026

## Demostrado

- 18 row identities V4 candidate recalculadas; matriz no congelada.
- Challenge terminal G2: recibo/reporte, sidecars y 36 logs; 18/18 nested probes PASS_TEST_ONLY.
- Loop terminal LSEQ: recibo/reporte, seis selector receipts, 3.990 source + 3.990 composite manifest records; 18 RGB24 frame-zero files rehasheados.
- Drill E4C: seis recibos exactos, source pin arrays pre/immediate/post iguales, 546 source files rehasheados y 1.680 controles históricos desde los recibos.
- G3: recibo final y 11 pins before/after idénticos.
- Orchestrator V1: tests 24/24 × 2; READINESS dos ejecuciones separadas; V2 read-only audit 268/268 en ambas; cero medios.

## Bloqueado

- Matriz V4 aún no congelada; la referencia ZIP del histórico y el snapshot actual no se declaran equivalentes.
- Challenge AV multiselect no implementado.
- Loop: 7.980 PNG completos no disponibles en snapshot; colorimetría UNDECLARED y dos predicados pendientes.
- Drill: MP4 gameplay/WAV ausentes del snapshot; final E4C editorial difiere del fixture E6.
- La rama Windows Job Object no está validada nativamente.
- Ninguna fila tiene steps de producción armados.

## Secuencia técnica

1. Recuperar/verificar las secuencias PNG de Loop y los MP4/WAV de Drill desde el checkout real/evidence archive, sin regenerar las pruebas aceptadas.
2. Resolver colorimetría/resampler Loop con la source closure y decisión explícita.
3. Implementar adaptador E6 Challenge six-selector sobre la lectura G2 existente.
4. Implementar adaptador E6 Drill six-row que recomponga solo editorial/presentación y mux con componentes rehashados.
5. Implementar adaptador Loop full-sequence Option C → encode/mux/FFprobe.
6. Integrar 18 adapters en el runner; READINESS debe rechazar cualquier input/argv/output/process contract incompleto.
7. Validar supervisor Windows con procesos sintéticos, congelar matriz y generar policy/manifest G4 separados.
8. Presentar los SHA-256 de policy y manifest por separado para aprobación exacta. G5 sigue siendo una autorización one-shot independiente.
9. Solo entonces ejecutar Smoke18 con fail-fast y recibo completo.

## No repetición

Las identidades de G2/LSEQ/E4C están fijadas y auditadas por el runner. No volver a llamar Godot para G2, al generador LSEQ ni al ejecutor E4C salvo una autorización nueva de regresión basada en un cambio concreto.
