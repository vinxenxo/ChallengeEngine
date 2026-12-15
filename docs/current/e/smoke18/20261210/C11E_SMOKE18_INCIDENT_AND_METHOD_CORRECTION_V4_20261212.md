# C11-E Smoke18 — incidencia y corrección de método V4 — 12-12-2026

## Decisión de método

Se abandona definitivamente Media Foundation/Foundation Phase B V1–V5. No ejecutar, reparar ni crear más helpers de esa línea. Fue un desvío de implementación, no una regresión de C11-C ni una prueba Smoke18. Los errores fueron: V1 manejo de HRESULT `S_OK`; V2 negociación RGB32; V3 `PropVariantInit` macro no exportada; V5 ReadSample flags `0x20` rechazados. Ninguno produjo un PASS de lectura y no se cuentan como fallos E6.

## Método histórico restaurado

- Challenge: Godot 4.7.1 Mono windowed, invocaciones visuales G4 exactas por fila.
- Drill: FFmpeg CLI decodifica exclusivamente el flujo de vídeo a RGB24 rawvideo por stdout/pipe; PySide6/QImage compone en memoria. No audio, no FFprobe, no encode, no AAC, no mux en G4.
- Loop: fuentes LSEQ `source_frames` solamente; QImage `SmoothTransformation`; color/style Loop permanece no declarado y bloquea el dibujado de texto hasta resolverlo.

## Evidencia reutilizable

`DRILLE6FULLFRAME_20261201T213314Z_349D64B4`: 4.380/4.380 composiciones QImage, seis FFmpeg decode-only invocations; PRE/GAME/END 540/3300/540. Report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`. Se conserva y no se repite.

El preflight activo de hashes MP4 del 12-12-2026 pasó 6/6 con bytes y SHA exactos. No volver a hacer ese preflight salvo drift demostrado. Las 18 WAV y los seis MP4 son reutilización de fuentes nativas; no regenerar.

## Aprobación exacta P10/P11

- Policy V6: `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` — aprobada por el operador por hash exacto.
- Output Contract V2: `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a` — aprobado por el operador por hash exacto.
- Registro: `C11E_SMOKE18_EXACT_HASH_APPROVAL_BINDING_V2_20261212.json`.
- Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57`, Output Contract V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de`, D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` y C11-C `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` no se modifican.

Esta aprobación solo cierra la aprobación documental P10/P11. G4 no está autorizado; los 18 permisos individuales Challenge siguen 0/18; G5 no autorizado.

## Siguiente trabajo

1. Consumir el fixture Matrix V5 actual mediante el adaptador Drill E6 y `compose_frame()` existente, sin invocar el executor E4C completo.
2. Mantener el contrato 90 PRE / 510 o 630 GAME / 90 END, seis filas, 4.380 frames; composición additive en GAME y passthrough END.
3. Loop y Challenge continúan en paralelo en sus respectivos bloqueos. No repetir LSEQ ni G2.
4. Emitir el G4 manifest completo solo después de cerrar compositor P09, color Loop P08 y autorización Challenge P13.
5. G5 requiere permiso y manifest separados.
