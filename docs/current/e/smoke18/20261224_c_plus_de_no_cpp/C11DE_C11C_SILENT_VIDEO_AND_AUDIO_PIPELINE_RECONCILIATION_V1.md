# C11-C → D+E — Reconciliación del pipeline visual silencioso y audio

**Fecha:** 24-12-2026. **Estado:** evidencia histórica reconciliada; policy successor pendiente.

## 1. Challenge — prueba de que el audio es una fase separada

Fuente inspeccionada: `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1` (snapshot 23-12-2026, 18.191 bytes, SHA-256 `c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5`).

El runner:

- declara `-NoSound`;
- mantiene captura Godot nativa a 540×960 con FPS y frame count derivados de la definición/timeline;
- escribe un AVI temporal mediante Movie Maker;
- cuando `-NoSound` está activado, no añade `--audio-output`;
- llama a FFmpeg con entrada AVI y `-map 0:v:0 -an`;
- codifica H.264/yuv420p y crea el MP4 de entrega;
- verifica con FFprobe resolución/FPS/frame count/códec y que no exista audio en el resultado;
- mantiene el AVI como staging/diagnóstico, no como producto final ordinario.

**Resultado:** la salida silenciosa final de Challenge ya existe en C sin C++. El AVI temporal puede contener PCM, como se observó en E4A.6; eso debe quedar fuera del output allowlist y no ser la entrada D9/G5. La eliminación de staging después de éxito y la retención diagnóstica en fallo siguen las reglas del launcher.

## 2. D9.14 — prueba histórica de audio posterior sin recompilar

Fuente inspeccionada: `tools/c11d/d9/run_d9_14_production_qualification.ps1` (snapshot 23-12-2026, 27.641 bytes, SHA-256 `9c68d299d1391d293aaeb3b88ed5ecf9d6ccc2d25471d44ad285cb010a75bd74`).

La secuencia Challenge histórica es explícita:

1. Invocar `run_c11c_challenge_production.ps1` con `NoSound=$true`.
2. Comprobar MP4 y production manifest, incluida la condición `audio_present=false`.
3. Ejecutar D3 Music Engine V5 para producir WAV y recibo de música.
4. Ejecutar FFmpeg sobre el vídeo silencioso y el WAV, mapeando vídeo de la primera entrada y audio de la segunda, con `-c:v copy` y AAC.
5. Auditar streams, duración, canales, loudness, hashes y A/V.

El informe histórico de verificación D9.14 registra `challenge_audio=MUXED` y `ENGINE_V5_MUXED`, y demuestra una ejecución de contrato sintética con FFmpeg. Es prueba del patrón técnico, no aceptación de Smoke18 ni autorización de producción.

## 3. Qué demuestra y qué no demuestra

**Demuestra:**

- vídeo silencioso final con el launcher C;
- D3 WAV independiente;
- mux posterior sin volver a renderizar gameplay;
- FFprobe/audio QA sin compilación nativa.

**No demuestra todavía:**

- seis Challenge Smoke18 con el consumidor editorial D y R4.3 realmente enlazados;
- la política de muestreo 60→30 para todas las seis filas;
- el output final D9 720×1280/30fps/frames exactos;
- el dispatch común E1→H2→R4.3 en runtime;
- cierre E6.

El script C actual produce a la frecuencia de la definición Challenge. Smoke18 necesita fijar la conversión de 60 fps fuente a 30 fps de entrega. `source_index=2*k` continúa siendo candidato aritmético, no política adoptada. No inventar el filtro `fps`, `select`, `-r`, `vsync` ni argv hasta que un test de contrato vincule los frames, phase boundaries y conteos.

## 4. Loop y Drill — conservar audio existente

- Loop: los seis artefactos D9 deben partir de `LSEQ_DIRECT_CAPTURE/source_frames` y QImage D-only; 3.990 frames, parity exacta con G4. Después G5 reutiliza los 12 WAV A/B existentes.
- Drill: los seis artefactos D9 parten de los seis MP4 E4C exactos, decode vídeo-only y 4.380 composiciones QImage. Después G5 reutiliza los 18 WAV A/B/C existentes.
- No ejecutar D3 para Loop/Drill, no regenerar WAV, no invocar el motor E4C A/V como atajo.

## 5. Contrato de la policy sucesora CHVIS210

Preparar una revisión draft que establezca:

- `zero_audio_streams=true` se aplica al MP4 final D9 y al producto visual entregado a G5;
- el AVI Movie Maker, si se utiliza dentro del launcher C, es un intermedio temporal interno, no un D9 source, no un producto, no un G5 input y nunca pertenece al output allowlist;
- FFmpeg extrae únicamente `0:v:0` y aplica `-an` para escribir el MP4 silencioso final;
- el output final se re-probea y se exige exactamente un stream vídeo y cero audio;
- el staging temporal se elimina tras el éxito; los fallos preservan el diagnóstico bajo una ruta segregada, no promovible ni consumible por G5;
- no se interpreta la presencia de PCM en el AVI temporal como audio del MP4 D9.

Esto es una propuesta para revisión/aprobación expresa. CHVIS210 actual es draft/unapproved; CHVIS212 es PREPARE_ONLY; D4.8 V2 queda byte-inmutable. No ejecutar D9 hasta aprobar policy, manifest y one-shot SHA-bound.

## 6. Parámetros musicales

- Challenge: D3 V5, 18 slots A/B/C; A y B repiten `music_seed=840001`, C usa `840002`; gameplay seed no cambia entre variantes de un selector.
- Loop: 12 WAV A/B de origen C, reuso byte-identical.
- Drill: 18 WAV A/B/C de origen C, reuso byte-identical.
- Los valores de BPM/duración para Challenge deben resolverse en una decisión de parámetros V5 versionada. No inferir el piloto histórico de 104 BPM ni los defaults del CLI. El handover V66 dejó `tempo_bpm` y `music_duration_seconds` sin fijar; el 104 BPM del launch control posterior es candidato, no autorización final.

**Conclusión:** el audio no requiere G3. El problema pendiente está en D9 visual, D3/WAV/mux y QA, con herramientas ya existentes.
