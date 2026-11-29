# Revalidación de medios Smoke18 — checkout local, 28/11/2026

## Resultado del operador

El script `smoke18_media_input_audit_v1.py`, invocado por el operador en Windows, leyó el checkout local `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` y devolvió:

- `status = PASS_SOURCE_MEDIA_REVALIDATION`
- `MEDIA_INPUT_AUDIT_EXIT=0`
- `blockers=[]`
- `external_processes_invoked=0`
- `media_created=0`
- `project_files_written=0`

Transcript original: `docs/evidence/smoke18/20261128/operator/Texto pegado(20261128-105349).txt`, SHA-256 `7e3259f7d53d6ac2cbfaa69d5e9b5c935755fdbd22832377a25b62c075d7995a`.

JSON parseado de ese transcript: `docs/evidence/smoke18/20261128/operator/SMOKE18_MEDIA_INPUT_REVALIDATION_OPERATOR_TRANSCRIPT_20261128.json`, SHA-256 `4baffefbacbd777182fd6d81caaf6052cceafd77198cb47b814d5693ab4517f0`.

## Resultados reportados en el checkout local

| Recurso | Esperado | Presente y hash válido |
|---|---:|---:|
| Loop source MP4 | 6 | 6 |
| Loop source JSONL | 6 | 6 |
| Loop composite JSONL | 6 | 6 |
| Loop source frame records | 3.990 | 3.990 |
| Loop composite frame records | 3.990 | 3.990 |
| Loop PNG source + composite | 7.980 | 7.980 |
| Drill E4C receipts | 6 | 6 |
| Drill native gameplay MP4 | 6 | 6 |
| Drill family music WAV A/B/C | 18 | 18 |

El reporte anota 0 PNG missing y 0 PNG mismatched. Cada uno de los 6 MP4 Loop incluye bytes/SHA esperado y actual coincidentes. Los 24 medios Drill incluyen bytes/SHA esperado y actual coincidentes; la reconciliación E4C posterior demuestra también los bindings de receipt a matriz.

## Por qué el resumen del ZIP decía otra cosa

`DROP_VERIFY=PASS` verificaba los 12 payloads del paquete, pero su `SNAPSHOT_AUDIT=BLOCKED_EXPECTED` advertía que el ZIP/snapshot usado para empaquetar el verificador no llevaba los medios binarios. Ese control sobre el snapshot no describe el checkout local.

El primer auditor V1 sí encontró y rehasheó los binarios en tu checkout, pero marcó las seis filas Drill como `BLOCKED_MEDIA_SOURCE_NOT_REVALIDATED` debido a una comparación de nombres de campos equivocada. Por tanto, su `status=PASS` global no debe usarse sin reparar el agregado por fila. El auditor V2 normaliza el esquema, revalida cada fila y solo permite PASS global cuando las seis filas Drill y sus 24 medios están conformes. El operador debe ejecutar la versión V2 después de instalar el overlay; el transcript adjunto prueba el resultado V1 en el checkout real, mientras que los tests y reconciliación V2 prueban la corrección del comparador. No se afirma que el V2 ya se haya ejecutado en ese Windows antes de instalarlo.

## Limitación de esta evidencia

El resultado de rehash de medios está aportado por el transcript generado en Windows. El contenedor de construcción no tenía esos binarios montados, así que no afirmamos que se hayan rehasheado en Linux. El paquete instala el auditor V2 para que su comprobación se pueda reproducir en el propio checkout y deje un nuevo recibo. No crea ni cambia medios.
