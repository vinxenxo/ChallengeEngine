# Drill — reconciliación del schema E4C receipt ↔ Smoke18 matrix

## Defecto encontrado

El E4C receipt JSON y la matriz Smoke18 usan nombres distintos para el MP4 nativo. V1 comparaba nombres literales y generaba falso mismatch.

| Significado | E4C receipt | Smoke18 matrix |
|---|---|---|
| Ruta MP4 nativo | `native_source.mp4` | `historical_E4C_evidence.native_source.path` |
| SHA-256 MP4 | `native_source.mp4_sha256` | `historical_E4C_evidence.native_source.sha256` |
| Bytes MP4 | `native_source.mp4_bytes` | `historical_E4C_evidence.native_source.bytes` |
| Audio A/B/C | `family_music[A/B/C].path/sha256/bytes` | `music.family_music_inputs[A/B/C].path/sha256/bytes` |

El normalizador V2 mapea únicamente estos campos semánticamente equivalentes. No cambia ni el receipt ni la matriz.

## Resultado sobre seis recibos

El reporte JSON asociado tiene SHA-256 `2774bc378a3fd0c5788ced6b6aa1f172d680b491959bbc363847981767471a11`.

| Fila | Receipt identidad | MP4 mapping | WAV A/B/C |
|---|---|---|---|
| E6-DR-01 | PASS | PASS | 3/3 PASS |
| E6-DR-02 | PASS | PASS | 3/3 PASS |
| E6-DR-03 | PASS | PASS | 3/3 PASS |
| E6-DR-04 | PASS | PASS | 3/3 PASS |
| E6-DR-05 | PASS | PASS | 3/3 PASS |
| E6-DR-06 | PASS | PASS | 3/3 PASS |

Resultado: 6/6 recibos identical, 6/6 MP4 receipt/matrix mappings correct, 18/18 WAV mappings correct.

Los MP4 nativos y los tres WAV por fila se rehashean en el checkout local según el transcript operador. El recibo E4C final no es una entrega E6 final: su copy editorial histórico no coincide con la fixture E6. Debe recomponerse la capa editorial E6 y luego encode/mux/FFprobe, reutilizando gameplay y música.
