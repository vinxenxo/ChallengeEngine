# Smoke18 — revalidación de disponibilidad de fuentes audiovisuales

Fecha de corte: 28/11/2026. Tipo: auditoría de disponibilidad sobre el ZIP de checkout aportado; no ejecuta procesos externos ni genera medios.

## Identidad examinada

- ZIP: `ChallengeEngineV01_STATELESS.zip`
- Bytes: 87295974
- SHA-256: `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`
- Miembros ZIP: 25973
- CRC: PASS

## Hallazgos exactos

| Entrada | Encontradas / esperadas | Estado |
|---|---:|---|
| Challenge G2 terminal receipts | 1/1 | PASS |
| Loop source MP4 | 0/6 | BLOCKED |
| Loop source manifests | 6/6 | PASS |
| Loop composite manifests | 6/6 | PASS |
| Loop source manifest records | 3990/3990 | PASS |
| Loop composite manifest records | 3990/3990 | PASS |
| Loop PNG payload files | 0/7980 | BLOCKED; 7980 missing |
| Drill E4C receipts | 6/6 | PASS |
| Drill native gameplay MP4 | 0/6 | BLOCKED |
| Drill family music WAV | 0/18 | BLOCKED |

## Conteo de medios por extensión en el ZIP de checkout

- `.png`: 0
- `.mp4`: 1
- `.wav`: 0
- `.rgb24`: 22
- `.h264`: 8
- `.s16le`: 6

Los 22 `.rgb24` incluyen las capturas frame-zero y las composiciones QImage rehasheadas por el coordinador anterior; no son las secuencias PNG de 7.980 frames. Los `.h264` y `.s16le` encontrados pertenecen a evidencias históricas E4A y no sustituyen los MP4/WAV de los seis rows E4C. El único MP4 del snapshot es `tools/c11e/e3/fixtures/CHALLENGE_001_R4_A_REVIEW_720.mp4`, un fixture R4, no una fuente Loop o Drill.

## Consecuencia técnica

- Loop: las 12 secuencias JSONL y sus 7.980 hashes de PNG están presentes en los manifiestos, pero los 7.980 PNG no están incluidos en el checkout aportado; tampoco están los seis MP4 R1V fuente. No regenerar LSEQ. Recuperar las fuentes existentes o rehidratar de su paquete/evidence original; no reconstruir frames desde los hashes.
- Drill: seis recibos E4C están presentes y sus hashes/tamaños coinciden con la matriz. Los seis MP4 gameplay y 18 WAV están referenciados por los recibos/matriz, pero no están incluidos en el checkout aportado. Deben localizarse y rehashearse en el checkout real antes de reutilizar; no regenerar gameplay ni música.
- Challenge: G2 permanece terminal y no requiere repetición. Su A/V E6 sigue siendo un ejecutor pendiente, no un problema de disponibilidad de fuente Loop/Drill.

## Seguridad y alcance

- `external_processes_invoked=0`
- `media_created=0`
- `project_files_written=0`
- No Godot, FFmpeg, FFprobe, renderer, audio, mux ni dispatch.
- Matriz V4 sigue siendo candidata, no congelada; E6=0/18, G4=BLOCKED, G5=NOT_AUTHORIZED.

El JSON completo de la auditoría está en `evidence/SNAPSHOT_MEDIA_AUDIT.json`. El script `smoke18_media_input_audit_v1.py` es de solo lectura y puede ejecutarse contra el checkout activo; descubre la ruta habitual automáticamente o admite un override opcional.
