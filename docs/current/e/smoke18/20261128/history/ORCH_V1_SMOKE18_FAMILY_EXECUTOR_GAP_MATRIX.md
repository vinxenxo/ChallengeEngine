# Smoke18 — contratos por familia y huecos exactos

| Familia | Evidencia reutilizable | Entry point que existe | Capacidad efectiva | Pendiente para E6 |
|---|---|---|---|---|
| Challenge | G2 18/18 nested runtime probes; seis definiciones; recibo/reporte terminal y 36 logs | `c11e_e4a6_challenge_live_editorial_envelope.py` (`--root --output --show-hook-countdown`); `c11e_e4a_challenge_av_review.py` (`--root --base-run --compositor-run`) | E4A6 está ligado a CH004/preparación; revisión A/V individual, no batch productor | Adaptador E6 de seis selectores; consumidor D visible-pixel; D3 V5 A/B/C por duración; encode/mux/FFprobe; QA por fila |
| Loop | LSEQ seis selectores, 3.990+3.990 manifiestos, 18 ficheros RGB24 frame-zero, recibos globales y selector | `c11e_e6_l4_loop_six_selector_executor_v1.py` (`--project-root --godot-exe --execute`); `c11e_e6_loop_option_c_frame_compositor_v3.py` (función RGB24) | Captura/QImage frame-zero; Option C compositor de un frame; no entrega final AV | Recuperar los 7.980 PNG; resolver primarias/transfer/resampler; consumidor D full-sequence; música nativa; encode/mux/FFprobe/QA |
| Drill | Seis recibos E4C, 91 pins/fila, 1.680 controles históricos | `c11e_e4c_drill_execution.py` (`--request --project-root --origin --ffmpeg --ffprobe --python`); CLI general `--execute-drill-av` | Una fila Drill E4C, no Smoke18 six-row; el copy E4C no es E6 | Rehash live MP4 gameplay y WAV A/B/C; consumidor editorial fixture E6; recomposición seis filas sin gameplay rerender/music regen; encode/mux/FFprobe/QA |

## Reutilización obligatoria

- No reejecutar G2, LSEQ ni E4C para producir evidencia duplicada.
- Challenge: reutilizar readback y definiciones, no confundirlos con vídeo final.
- Loop: reutilizar evidencia existente y frame-zero. Los bytes completos de secuencia deben localizarse/re-hashearse; JSONL no sustituye los PNG.
- Drill: revalidar en checkout activo los medios MP4/WAV ausentes del snapshot antes de reutilizar. No reutilizar MP4 E4C como final E6 si el copy no coincide.

## Antes de G4

Para cada fila hay que fijar ejecutable y SHA-256, versión, argv exacto, cwd, entorno allowlist, inputs completos con SHA/bytes, pasos/procesos y límites, timeout, condiciones de salida, outputs, FFprobe/validadores, audio/visual QA, recibos/sidecars, stop-on-first-failure y política one-shot. Los borradores actuales deliberadamente no contienen steps armados.
