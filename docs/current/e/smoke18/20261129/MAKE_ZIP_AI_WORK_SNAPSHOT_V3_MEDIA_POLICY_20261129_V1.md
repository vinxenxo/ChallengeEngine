# C11-E Smoke18 — Make_zip AI Work Snapshot V3 media policy

**Fecha:** 29 de noviembre de 2026  
**Estado:** `READY_FOR_WINDOWS_POWERSHELL_51_OPERATOR_RUN_NOT_YET_OPERATOR_VALIDATED`  
**Sustituye:** `AI_WORK_SNAPSHOT_V2`  
**Ámbito:** política de selección de contenido del snapshot que se subirá a la Biblioteca para auditoría y continuidad de ingeniería.

## 1. Incidencia V2 y causa cuantificada

El recibo del operador `AI_WORK_SNAPSHOT_V2` registra:

- Archivo ZIP: `ChallengeEngineV01_STATELESS_AI_WORK_20261129_093148_761_0eed0351.zip`.
- SHA-256: `45b027d405319fdd369234973fbc3fdf214cc0e3441a043c30c501d0edb2b085`.
- Tamaño ZIP: **2.517.434.971 bytes**.
- Payload sin comprimir: **2.654.280.138 bytes**.
- Archivos incluidos: **29.826**.
- MP4/WAV C11-E incluidos: **450**.
- Medios C11-E solo inventariados: **8.229**.
- Archivos escaneados: **43.931**.

`listado_recursivo.txt` enumera 56.287 archivos visibles en el checkout a las 10:37:29 del 29-11-2026 (35.371.875.814 bytes de tamaño agregado según el listado). La reconciliación de rutas y tamaños identifica 457 candidatos MP4/WAV dentro del alcance C11-E: 450 tienen ruta de hasta 240 caracteres y siete exceden el límite que aplica Make_zip. El V2 incluyó precisamente los 450 elegibles. Los siete largos aparecen entre los `path_limit_skips`; no se han hasheado ni incluido, por lo que no se deben contar como parte del inventario SHA completo.

La suma de los bytes de esos 450 MP4/WAV incluidos es **2.460.606.810 bytes**. Los 457 candidatos suman 2.479.827.065 bytes; los siete que superan la longitud permitida suman 19.220.255 bytes. El ZIP V2 no es grande por el código, la documentación o los recibos: el problema dominante es transportar cientos de medios históricos, sobre todo Loop22.

## 2. Decisión V3

V3 separa **integridad de evidencia** de **transporte de los bytes audiovisuales**:

1. Conserva las fuentes, scripts, definiciones, configuración, documentación, prompts, tests, manifests, recibos, logs y evidencia textual que V2 incluía.
2. Recalcula SHA-256 y tamaño de los medios C11-E con rutas que superan el límite de 240 caracteres no se pueden hashear con esta política y quedan enumerados solo como `path_limit_skips`. Las demás entradas se conservan en `scoped_c11e_media_inventory`, aunque sus bytes no viajen en el ZIP.
3. Embebe seis muestras deterministas y completas: un MP4 y un WAV de referencia por familia Challenge, Loop y Drill.
4. Omite los bytes de los otros MP4/WAV; no los borra, no los transforma y no interpreta su omisión como ausencia en el checkout.
5. Mantiene el inventario de las secuencias PNG/frame y de otros medios C11-E. Los bytes de frame bajo artifacts siguen omitidos salvo las imágenes pequeñas de referencia documental que ya estaban permitidas.

Las seis muestras suman **13.668.811 bytes**. Con los totales del recibo V2 y la lista recursiva, el payload base V3 se estima en unos **207.342.139 bytes** antes de añadir la nueva lista y documentación de auditoría. El overlay preserva `listado_recursivo.txt` (18.682.542 bytes) como evidencia; por tanto, el siguiente payload sin comprimir estimado se acerca a **226 MB**, más el pequeño manifiesto generado. Frente a los 2.654.280.138 bytes de V2, la reducción procede principalmente de no transportar 444 MP4/WAV. Es una estimación; el script calcula tamaños e impone el límite real desde el checkout.

## 3. Las seis muestras fijadas

| Familia | Evidencia | Bytes | Función y limitación |
|---|---|---:|---|
| Challenge | E4A D-composited CH004 A MP4 | 1.045.687 | Ejemplo de entrega audiovisual histórica; no es una salida Smoke18 aceptada. |
| Challenge | E4A `A_raw.wav` | 1.323.044 | Ejemplo de entrada de audio A asociada a la revisión histórica. |
| Loop | E4B Loop22 R25 A AV MP4 | 3.147.015 | Ejemplo histórico de salida Loop22; no es el vídeo final Smoke18 ni sustituye LSEQ. |
| Loop | E4B Loop22 R25 A native WAV | 3.528.044 | Ejemplo histórico de audio nativo Loop22. |
| Drill | E4C Saccade T1 native gameplay MP4 | 567.777 | Muestra de fuente gameplay Drill. Se eligió SAC-T1 porque la ruta PSC-T1 de 244 caracteres excede el límite de 240. |
| Drill | E4C Saccade T1 family music A WAV | 4.057.244 | Muestra de música de familia A; no implica regeneración ni aceptación E6. |

Estas muestras son únicamente material de inspección técnica y continuidad. No convierten E4A, E4B o E4C en Smoke18 final, no cierran ninguna fila E6 y no sustituyen los recibos o hashes completos del inventario.

## 4. Modos disponibles

- `Representative` — valor predeterminado. Incluye seis muestras; los demás MP4/WAV C11-E quedan inventariados por SHA-256 y tamaño.
- `None` — no incluye bytes MP4/WAV; conserva el inventario completo. Útil cuando el snapshot de código/documentación crezca.
- `AllScoped` — incluye todos los MP4/WAV C11-E elegibles dentro del límite de 240 caracteres; los siete candidatos ya identificados que lo exceden seguirán excluidos por la guarda global de rutas. Solo debe utilizarse cuando haya una razón concreta para transferir los medios completos; no es el modo para subir el snapshot a la Biblioteca.

## 5. Presupuesto de tamaño y fallo cerrado

El valor predeterminado `MaxSnapshotSizeMB=256` (256 MiB en la conversión binaria usada por PowerShell) limita tanto el payload total sin comprimir como el ZIP final. El control de payload ocurre antes de abrir el ZIP de salida; el control del tamaño ZIP ocurre después de construir y reabrir el archivo temporal, pero antes de publicar ZIP, sidecar y recibo. Si se excede cualquiera de los dos límites, el archivo temporal se elimina y no se publica ningún snapshot.

Para `AllScoped`, el límite de 256 MB detendrá la creación antes de publicar. No elevar el límite para forzar una subida. Si una futura necesidad requiere un paquete de medios completo, esa decisión se toma como trabajo separado, fuera del snapshot de Biblioteca.

## 6. Reglas de integridad que permanecen

- Hashes de cada archivo incluido antes de archivarlo y rehash de cada entrada al reabrir el ZIP.
- Hash completo de cada archivo multimedia que entra en `scoped_c11e_media_inventory`, se incluya o no en el ZIP. Los siete archivos C11-E con rutas superiores a 240 caracteres son una excepción declarada y aparecen como omisiones de longitud de ruta, sin hash.
- C11-C freeze manifest: SHA-256 `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2: SHA-256 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- No Git checks, no Godot, FFmpeg, FFprobe, renderer, audio, mux ni generación de medios.
- Sin escrituras en el checkout; los tres artefactos se publican en el directorio de salida externo.
- No se cambia el límite de ruta de 240 caracteres. Las rutas rechazadas siguen apareciendo enumeradas en el manifiesto.

## 7. Precondición operativa

El V3 está construido sobre el Make_zip V2 que el operador ejecutó y cuyo SHA-256 de preimagen es `1bdc5fb18adefedd3c8fe18a44624eed9581ea99d363d6b72a8bbb41e7d7ca7c`. El paquete reemplaza deliberadamente solo `tools/maintenance/Make_zip.ps1`; los documentos y recibos añadidos son nuevos. La validación AST nativa real de Windows PowerShell 5.1 debe aparecer en la siguiente ejecución del operador. Este documento no la declara ejecutada. La lista recursiva completa y el recibo V2 original se preservan en `docs/evidence/smoke18/20261129/maintenance/` para que la próxima auditoría disponga de los inputs usados para tomar estas decisiones.
