# Make_zip AI Work Snapshot V3 — validation record

**Fecha:** 29-11-2026  
**Resultado:** `STATIC_PACKAGE_AND_INVENTORY_POLICY_VALIDATED_NATIVE_PS51_AST_PENDING`.

## Evidencia del V2

| Métrica | Valor V2 |
|---|---:|
| ZIP bytes | 2.517.434.971 |
| Payload bytes | 2.654.280.138 |
| Archivos incluidos | 29.826 |
| MP4/WAV C11-E incluidos | 450 |
| Otros medios C11-E solo inventariados | 8.229 |
| Archivos escaneados | 43.931 |
| Rutas omitidas por longitud | 214 |

## Reconciliación por listado_recursivo.txt

- Ficheros listados: 56.287.
- Candidatos MP4/WAV bajo las rutas C11-E que aplica el selector V2: 457.
- Candidatos con full path de hasta 240 caracteres: 450; concuerda con el recibo V2.
- Candidatos por encima de 240 caracteres: 7; permanecen fuera del ZIP por la guarda de longitud.
- Bytes de los 450 MP4/WAV incluidos por V2: 2.460.606.810.
- Inventario scoped total de la lista: 8.686 entradas (8.229 otros medios + 457 MP4/WAV). Siete MP4/WAV exceden 240 caracteres y quedan fuera del hash inventory de V2/V3; por ello el inventario V3 esperado es 8.679 registros (8.229 otros medios + 450 MP4/WAV elegibles), de los que seis se incluirán como muestras y 8.673 quedarán inventory-only.

## Muestras V3 verificadas contra el listado del operador

| Familia | Ruta | Longitud full path | Bytes | Comprobación |
|---|---|---:|---:|---|
| Challenge | `artifacts/tests/c11e/e4a_d_composited_av_review/RUN_20261106T070808Z-62F31F9C/CHALLENGE_004_D_COMPOSITED_CHALLENGE_004_WITH_AUDIO_A.mp4` | 188 | 1.045.687 | Presente y bajo 240 |
| Challenge | `artifacts/tests/c11e/e4a_d_composited_av_review/RUN_20261106T070808Z-62F31F9C/A_raw.wav` | 140 | 1.323.044 | Presente y bajo 240 |
| Loop | `artifacts/tests/c11e/e4b_loop22_av/L22_191801_27ABF3/delivery_av/invisible_forces/A/L22_191801_27ABF3_R25_A_AV_720.mp4` | 171 | 3.147.015 | Presente y bajo 240 |
| Loop | `artifacts/tests/c11e/e4b_loop22_av/L22_191801_27ABF3/native_audio/invisible_forces/A/L22_191801_27ABF3_R25_A_native_44100.wav` | 178 | 3.528.044 | Presente y bajo 240 |
| Drill | `artifacts/production/c11e/E4C-SAC-T1-57fdf44b/native_source/saccade/VisualDrill_saccade_seed_12345_T1_constant_S075/VisualDrill_saccade_seed_12345_T1_constant_S075.mp4` | 220 | 567.777 | Presente y bajo 240 |
| Drill | `artifacts/production/c11e/E4C-SAC-T1-57fdf44b/qualification/family_music_A_seed_840001.wav` | 143 | 4.057.244 | Presente y bajo 240 |

Suma de muestra: **13.668.811 bytes**. Se eligió SAC-T1 y no PSC-T1 porque el MP4 nativo PSC-T1 tiene una ruta de 244 caracteres y sería rechazado por la regla de 240.

## Estimación de tamaño V3

- Payload V2 no correspondiente a esos 450 MP4/WAV: 193.673.328 bytes.
- Sustituyendo los 450 medios por las seis muestras: payload estimado **207.342.139 bytes**.
- Presupuesto V3 predeterminado: 268.435.456 bytes (256 MiB), aplicado antes de crear el ZIP al payload y después de construirlo al ZIP final. El overlay preserva además el listado recursivo de 18.682.542 bytes y el recibo V2; con ambos y las nuevas notas, el payload previsto queda aproximadamente en 226,1 MB de payload antes del manifiesto interno generado, aún por debajo del techo, pero solo el recibo V3 real confirma el resultado.
- La estimación no sustituye al cálculo del nuevo recibo; el Make_zip ejecutado en el Windows del operador es la fuente del resultado real.

## Límites de validación

Comprobados en este entorno: estructura y selección de rutas, correspondencia de las seis muestras con el listado, tamaños reportados, recuento completo del listado, reconciliación de las siete excepciones de longitud, coherencia aritmética con recibo V2 y diseño estático del script. No disponible aquí: ejecución del parser AST nativo de Windows PowerShell 5.1 ni generación real del snapshot desde el checkout activo. Por tanto no se declara `POWERSHELL_51_AST_PARSE=PASS` de V3 ni `SNAPSHOT_STATUS=PASS` hasta el resultado Windows del operador.
