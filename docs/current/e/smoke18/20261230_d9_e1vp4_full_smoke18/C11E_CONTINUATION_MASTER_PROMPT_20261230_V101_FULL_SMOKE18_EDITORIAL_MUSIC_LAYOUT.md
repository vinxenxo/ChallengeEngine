# C11-E Continuation Master Prompt V101 — Full Smoke18 editorial + music + layout

Continúa desde **Master Handover V108**. Checkout único: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Lectura obligatoria

1. `docs/current/e/smoke18/20261230_d9_e1vp4_full_smoke18/C11E_MASTER_HANDOVER_20261230_V108_D9_E1VP4_PREPARE_ONLY_PASS_FULL_SMOKE18.md`
2. `docs/current/e/smoke18/20261230_d9_e1vp4_full_smoke18/C11DE_FULL_SMOKE18_EDITORIAL_MUSIC_LAYOUT_EXECUTION_ROADMAP_V1.md`
3. `docs/current/e/smoke18/20261230_d9_e1vp4_full_smoke18/C11DE_D9_E1VP4_PREPARE_ONLY_RECEIPT_V2_EVIDENCE_RECORD.md`
4. H4 family readiness matrix V2 del 28-12-2026 y Challenge PCM-free frame readback design V2.
5. H4 Challenge live static reconciliation V2 y D9/E1VP4 static audit receipt V2.
6. Los contratos actuales de Matrix V5, E1, D9.11 editorial/layout, D3 V5 y música WAV; comprobar sus hashes en el checkout y no reutilizar hashes de snapshots antiguos.

## Estado dinámico nuevo — ya completado; no repetir

D9 real E1VP4 Loop/Drill PREPARE_ONLY PASS: 4 calls, 4/4 intent validations, 2/2 GUI/CLI parity, 123/123 live pins pre/post, zero project write attempts, zero external-process attempts, zero media. Receipt SHA-256 `06f4a3fa1aff01a2c50ead7c91ae9a19a784a80c0b2c3f66abaa85cad8fa9f84`. E1 service SHA `e155ede53ada04b32c1030b9490b1880cfd91f678e25962ed87b13f03f6f6dbb`.

Esto cierra solamente las llamadas de preparación real D9 Loop/Drill. No entrypoints GUI/CLI, no adapter, no dispatch, no renderer ni media.

## Objetivo del nuevo ciclo

Avanzar a Smoke18 completo con vídeo + editorial + layout + música manteniendo la fábrica C/RAMA C como única pipeline y absorbiendo las mejoras D+E. No diseñar una fábrica D+E separada. E1 permanece como único process/lifecycle owner.

18 filas Matrix V5: Challenge 6 (001,002,004,005,006,007), Loop 6, Drill 6. Presupuesto de frames de entrega: 1.800 + 3.990 + 4.380 = 10.170. Preservar los 306 PNG G4 y la revisión humana ya aceptada.

## Primera tarea obligatoria de esta ventana

Realizar una auditoría viva **read-only** de los flujos y source pins para las 18 filas, por familia, que documente:

- selector/seed/timebase/envelope y fuente visual;
- preparador E1 y binding D9;
- inputs y outputs de composición D-only;
- modelo editorial, manifest de review, ventanas title/subtitle/CTA, locale y fonts;
- layout, bandas/safe area, resolución y transformación;
- music/WAV source, mapping y SHA sin reproducir ni decodificar audio;
- writer, argv/proceso propuesto, side effects y proceso owner;
- receipt/manifest y criterios STOP_FIRST_FAILURE.

Sin importaciones ni ejecución de módulos del proyecto; sin Godot, FFmpeg, FFprobe, QImage runtime, captura, render, audio, PCM, mux, dispatch o archivos de medios. Hacer pins antes/después y distinguir evidencia existente de los huecos pendientes.

## Cierres por familia

- **Challenge:** Movie Maker AVI rechazado por PCM histórico. Sólo estudiar viewport readback después de `RenderingServer.frame_post_draw`; reconciliarlo con Main.tscn/GeneradorMaestro/E1. Mantener 60 fps y 3.600 frames fuente nativos; `source_index=2*k` y 60→30 no adoptados.
- **Loop:** cerrar prep V1.8/executor V1.7, secuencia completa, colorimetría y resampler; preservar LSEQ y WAV aceptados.
- **Drill:** especificar writer silencioso dedicado con D-only; no Media Foundation, Phase B o wrapper E4C A/V.
- **Editorial/layout:** 18 payloads auditables, dentro de C/RAMA C; HOLD_UNCHANGED para field ownership, D9.11 no promovida, fonts/safe area por familia.
- **Música:** plan 48 slots (18 Challenge D3 V5 + 12 Loop WAV existentes + 18 Drill WAV existentes); reusar WAV, no generar nuevos. G5 sólo tras política sucesora de D4.8 V2, parámetros y manifest exacto, y autorización separada.

## Reglas y autoridad

- D4.8 V2 permanece bloqueada e inmutable; no bypass.
- D9 media 0/18; E6 0/18; G5 NOT_AUTHORIZED; release NONE.
- No repetir el runner D9 E1VP4 PREPARE_ONLY, CHVIS/H4/LSEQ/WAV/G4 accepted, salvo source drift comprobado.
- Checkout directo; no Git; PS5.1 AST; Python AST; ADD_ONLY/SHA/receipts/idempotencia/path budget ≤220; no `continue.md`.
- No C++/GDExtension/MSVC/SCons/godot-cpp, ni Media Foundation.

## Condición de parada

Si no se puede demostrar el owner único, source pin, determinismo temporal, límite PCM-free, composición/editorial input o destino externo sin side effects, detenerse en ese gap y documentarlo. No rellenar huecos con supuestos ni promover candidate/policy por inferencia.
