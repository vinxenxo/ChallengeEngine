# C11-E Smoke18 — estado y siguientes acciones V4 — 12 de diciembre de 2026

## Misión

Cerrar las 18 filas Matrix V5 (6 Challenge, 6 Loop, 6 Drill), completar E7 Matrix101 y E8 regresión histórica C11-C→D+E, y solo entonces tramitar el corte productivo independiente. C11-C permanece inmutable y en producción hasta la aceptación E8 y la autorización de cutover.

## Aprobaciones registradas

- Policy V6 aprobada por hash exacto: `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d`.
- Output Contract V2 aprobado por hash exacto: `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a`.
- Registro independiente: `C11E_SMOKE18_EXACT_HASH_APPROVAL_BINDING_V2_20261212.json`.
- Antecesores inmutables: Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57`; Output Contract V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de`; D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`; C11-C manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- Estas aprobaciones cierran P10 y P11 documentalmente. No son autorización G4, autorización de los 18 invocadores Challenge, ni autorización G5.

## Evidencia aceptada — preservar, no repetir

- Matrix V5 identidad congelada: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`; live preflight combinado 9/9 PASS.
- D9.10 22/22; D9.11 33/33; Challenge preflight 114/114 PASS.
- Challenge G2 18/18 nested no-media PASS; no repetir G2.
- Loop LSEQ: 3.990 source frames + 3.990 composite manifest records; no recapturar.
- Drill full-frame: `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`, 4.380/4.380 QImage, seis invocaciones FFmpeg decode-only, fases 540/3300/540; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`. No repetir.
- Preflight nativo de MP4 Drill 12-12-2026: 6/6 PASS. 18 WAV existentes reutilizables; no regenerar gameplay ni música.

## Incidencia cerrada de método

Media Foundation/Foundation Phase B V1–V5 queda abandonada. No ejecutar ni reparar esos helpers. El método restaurado es Godot para Challenge; FFmpeg CLI video-only→RGB24 por stdout/pipe y PySide6/QImage para Drill; Loop consume exclusivamente LSEQ `source_frames` con QImage. No se repiten pruebas aprobadas.

## Trabajo pendiente por familia

| Familia | Evidencia previa | Pendiente real |
|---|---|---|
| Challenge | G2 18/18 y preflight 114/114 | Captura visual G4: 18 procesos secuenciales A/B/C, 117 pares y 234 PNG; faltan 18 autorizaciones individuales. No repetir G2. |
| Loop | LSEQ 3.990/3.990 y seis revisiones frame-zero | Consumidor QImage full sequence, 18 PNG y seis recibos; color/style visible continúa `UNDECLARED`, bloqueo antes de dibujar texto. |
| Drill | Full-frame predecessor 4.380/4.380 y MP4 6/6 | Adaptador E6 Matrix V5/fixture con 4.380 composiciones actuales, 54 PNG y seis recibos. Reutilizar MP4/WAV. |

## G4/G5 límites

G4 es únicamente visual TEST_ONLY. Drill permite seis procesos FFmpeg, uno por fila y secuenciales, solo vídeo RGB24 a stdout/pipe; sin audio mapping/decode/playback, sin FFprobe, encoding, AAC, mux o media-video files. Challenge usa Godot 4.7.1 Mono windowed. Loop no usa el histórico MP4 ni `composited_frames`. No se emiten píxeles hasta el manifiesto final hash-bound y su autorización G4.

G5 es independiente: reusa WAV nativos y requiere su propia policy, manifest y one-shot approval para audio binding/mux/FFprobe/sync QA y revisión humana. No incluye regeneración de música Loop/Drill.

## Predicados abiertos

- P08: fuente de color/style Loop autoritativa y pin por SHA.
- P09: consumidor D-only QImage versionado y pruebas de semántica/layout/phase/source preservation para 12 solicitudes Loop/Drill.
- P12: manifiesto G4 final, exacto y reproducible; obtener la ruta/version/SHA/argv FFmpeg del runner establecido, no inventarlos.
- P13: 18 autorizaciones individuales Challenge; hoy 0/18.
- P14: aprobación separada del manifiesto G4 one-shot.
- G5: autorización one-shot independiente aún no solicitada/aprobada.

## Gobierno y siguiente orden

`E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

Orden: (1) instalar este bundle ADD_ONLY y ejecutar el nuevo validador contractual; (2) desarrollar y testear el adaptador Drill E6/consumidor QImage sin repetir el predecessor; (3) cerrar Loop color/style y consumidor; (4) completar los 18 registros de autorización Challenge; (5) reconciliar 18 filas y emitir manifest G4 final para aprobación independiente; (6) ejecutar G4 solo tras su aprobación; (7) ejecutar G5 separadamente; (8) aceptar fila por fila hasta 18/18; (9) E7 y E8.
