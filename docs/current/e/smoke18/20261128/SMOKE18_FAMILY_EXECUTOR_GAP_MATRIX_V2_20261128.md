# Smoke18 — matriz de huecos por familia V2

| Familia | Evidencia/candidatos que se reutilizan | Qué falta para E6 final |
|---|---|---|
| Challenge (6) | G2 terminal 18/18 test-only; seis definiciones canónicas; 18 seeds A/B/C reconciliadas | Adaptador audiovisual batch de seis selectores; D consumer visible por fila con seed dinámica; D3 V5 por duración canónica; encoder/mux/FFprobe; revisión visual y listening QA por fila |
| Loop (6) | 6 MP4 source rehasheados; 12 JSONL; 3.990 source +3.990 composites; 7.980 PNG rehasheados; 18 RGB24 frame-zero rehasheados; familia musical nativa | Resolver los predicados pendientes de espacio/primaries/transfer/resampler; Option C de secuencia completa; preservar música; encode/mux/FFprobe y QA de seis filas |
| Drill (6) | 6 E4C receipts; 91 pins/fila; 6 MP4 gameplay y 18 WAV rehasheados; 1.680 checks históricos | Consumidor de fixture editorial E6; recomposición de copy E6 por fila; encode/mux/FFprobe y QA de seis filas. No rerender gameplay ni regenerar música |

## Huecos concretos

### Challenge

`c11e_e4a6_challenge_live_editorial_envelope.py` y `c11e_e4a_challenge_av_review.py` son CH004/single route, no batch seis. `c11d_e3_audio_pipeline.py` es CH001/R4 piloto. El nuevo seed binding plan prueba las 18 relaciones pero no construye intents ni renderiza.

### Loop

Las secuencias PNG existen en el checkout local, no faltan. La falta está en el contrato de colorimetría: `color_space`, `color_primaries`, `color_transfer` siguen sin declarar y `color_conversion_qualified=false`, `L2_ready=false`. No convertir `yuvj420p/pc` a `yuv420p/tv` por suposición. Option C actual es compositor RGB24 de un frame; falta ejecutar la secuencia completa a entrega final.

### Drill

Los 24 medios originales A/B/C y gameplay están disponibles y rehasheados en el checkout. Los seis MP4 finales E4C usan copy antiguo, por lo que no se admiten como salida final E6. Se reutilizan las fuentes, se aplica nuevo D composition con la fixture E6 y se encodea/muxea; E4C no se repite.

## Coordinador común

El orquestador V2 ya soporta READINESS y un ejecutor fail-closed con validación de G4/G5; ninguna fila tiene steps/argv listos. No se debe ejecutar EXECUTE sobre el draft. Faltan rutas reales, toolchain paths/version/SHA, argv allowlists, límites de procesos, output roots/cardinalidades, timeout, stop-on-failure y recibos finales antes de presentar la policy/manifest G4.
