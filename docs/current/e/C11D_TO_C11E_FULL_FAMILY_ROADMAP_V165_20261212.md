# C11-D→C11-E Full-Family Roadmap V165 — 12-12-2026

**Delta sobre V164:** registra la aprobación exacta de Policy V6/Output Contract V2, y ordena el trabajo pendiente del compositor y G4/G5. No cambia E7/E8 ni la autoridad productiva C11-C.

## Objetivo

Reemplazar C11-C producción por D+E solo tras E6 Smoke18 18/18, E7 Matrix101, E8 regresión histórica integral C→D+E, aceptación/freeze independiente y cutover explícito.

## Arquitectura

CLI-first, un único servicio compartido y GUI Producer existente como dispatcher QProcess fino; demostrar paridad CLI/GUI. No crear Producer, renderer, binder o business service paralelo. C11-C freeze, mechanics, generators, timelines, RNG, seeds, core audio y binders permanecen inmutables. Sin Git; operador gestiona commits.

## Evidencia aceptada (no repetir)

- Matrix V5 `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`, root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`, identidad frozen, checkout pins 9/9.
- D9.10 22/22; D9.11 33/33; Challenge preflight 114/114; G2 Challenge 18/18; G0/G1/G3 cerrados.
- Loop LSEQ 3.990 fuente + 3.990 manifest y frame-zero reviews.
- Drill `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`: 4.380/4.380 QImage; FFmpeg decode-only; report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`; receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`.
- Drill source MP4 12-Dec hash preflight 6/6 PASS; WAV nativos existentes, reuse-only.

## Contratos aprobados

Policy V6 `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` y Output Contract V2 `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a` aprobados exact-hash el 12-Dec. Predecessors Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57`, Output Contract V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de`, D4.8 V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` permanecen byte-inmutables. La aprobación no autoriza G4/G5.

## E6 Smoke18 — 18 filas superiores

- Challenge: 6 filas, 18 Godot invocations A/B/C, 117 pares, 234 PNG; G2 preservado; runtime auth 0/18.
- Loop: 6 filas, LSEQ `source_frames` 3.990; full D-only QImage y 18 PNG; color/style Loop OPEN, no rasterizar texto.
- Drill: 6 filas, FFmpeg video-only RGB24 stdout/pipe y 4.380 QImage, 54 PNG; native MP4/WAV reutilizados; fixture Matrix V5 actual pendiente.
- Global G4 plan: 18 row receipts, 306 review PNGs, 1 global receipt, sin video/audio/mux output.

## Gates

- P08 Loop text color/style authoritative hash pin: OPEN.
- P09 versioned D-only QImage pixel consumer: OPEN; unit/negative/layout/phase/source-preservation tests required for 12 Loop/Drill semantic requests.
- P10 Output V2: CLOSED exact-hash approved.
- P11 Policy V6: CLOSED exact-hash approved.
- P12 final G4 hash-bound manifest: OPEN; exact executable path, version, SHA and argv must be taken from established runners.
- P13 18 Challenge one-shot runtime auth: 0/18.
- P14 separate G4 one-shot approval: NOT APPROVED.
- G5 separate audio/mux/FFprobe/sync manifest and one-shot auth: NOT AUTHORIZED.

## Orden

1. Verificar el paquete V7, binding P10/P11 y test de contrato.
2. Completar E6 Drill adapter/derived plan y QImage tests; no repetir predecessor 4.380/4.380.
3. Completar Loop color/style source and QImage tests; no recapture LSEQ.
4. Completar Challenge runtime authorization links, then exact one-shot capture manifest; no rerun G2.
5. Consolidar P12 exact G4 manifest; submit separately for one-shot G4 approval.
6. Execute G4 once; inspect 306 samples/18 receipts and adjudicate each row.
7. Submit separate G5 policy/manifest; reuse WAVs for Loop/Drill; mux/audio QA only after approval.
8. Accept E6 only at 18/18.
9. E7 Matrix101: 54 Challenge + 27 Loop + 20 Drill; CH_008/009 held (11s declared vs 12s summed phases); 99 provisional.
10. E8 full historical C→D+E visual/audio/layout/editorial/GUI/CLI regression, independent acceptance/freeze and separate cutover.

## Gobernanza

`E6_ACCEPTED=0/18`; `G3b=NOT_COMPLETE`; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`. C11-C production authority unchanged.
