# CHVIS206 — histórico D aplicado a Smoke18 y G5 prepare-only — 18-12-2026

## Resultado de la decisión histórica

El operador instruyó expresamente que la decisión de BPM, duración musical y variation index se tomase de los registros históricos de D. Se creó el registro versionado `C11E_SMOKE18_MUSIC_PARAMETER_DECISION_RECORD_HISTORICAL_D_20261218_V1.json`.

- BPM global de prueba: **104** para los seis selectores y las 18 variantes.
- `variation_index`: **0** para las 18 variantes.
- A/B music seed: 840001; C: 840002; gameplay seed permanece idéntico dentro de cada triplete.
- Duración: suma de fases canónica de cada selector (9, 10, 15, 7, 9 y 10 s), obligatoriamente contrastada con el MP4 silencioso final D-composited mediante FFprobe en el G5 aprobado. Un desfase bloquea antes de D3.
- Esto es un fixture E6 **TEST_ONLY**. No cambia defaults de E1 ni se eleva a valor por defecto de producción.

## Por qué esta resolución es correcta

- D9.2 registró un piloto Challenge real con 104 BPM, variation 0 y 9.0 s derivados del vídeo 540/60.
- D3.2 empleó 104/0, pero sus 4 s eran solo una prueba de determinismo; no se trasladan como duración de entrega.
- E3 fijó que la duración venga del visual validado y que no se use el default CLI de 4 s.
- E4A.7 volvió a demostrar CH004 con 104/0 y 15 s derivados de 450 frames/30 fps.
- La propuesta histórica de seis selectores fijó 104/0 como fixture de prueba y fase-sum como origen de duración.

Todos los registros fuente y hashes están en el decision record.

## Estado del manifiesto

Se generó `C11E_SMOKE18_G5_PREPARE_ONLY_MANIFEST_CANDIDATE_HISTORICAL_D_20261218_V1.json`, que contiene 18 requests exactos y los contratos de audio. **No es un manifiesto final ni ejecutable**.

El snapshot Representative no contiene los seis MP4 visuales Challenge ni todos los WAV Loop/Drill. Además, el G4 manifest declara `ffprobe=false`, por lo que no proporciona el hash del ejecutable FFprobe. Los bloqueos están enumerados dentro del candidato y el preflight independiente los notificará. La presencia de recibos/hashes históricos no sustituye la resolución y verificación de rutas activas.

## Secuencia

1. Instalar este overlay add-only en el checkout activo.
2. Ejecutar tests y el candidato preflight independiente, ambos estáticos y read-only.
3. Resolver los path bindings faltantes y el pin exacto FFprobe en una siguiente versión del manifiesto.
4. Ejecutar el preflight final sobre el manifiesto exacto.
5. Presentar su SHA-256 y efectos previstos.
6. Esperar aprobación one-shot expresa vinculada a ese SHA-256.
7. Solo después, ejecutar G5 una vez, STOP_FIRST_FAILURE, sin retry.

No se ha invocado D3, FFmpeg, FFprobe, audio, mux, encode, Godot o dispatch al crear este paquete.
