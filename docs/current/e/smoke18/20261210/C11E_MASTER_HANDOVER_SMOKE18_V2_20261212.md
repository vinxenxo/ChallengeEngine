# C11-E Master Handover — Smoke18 V2 — 12-12-2026

## Continuidad

Checkout activo único: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`. El asistente no tiene acceso de ejecución a ese checkout; toda ejecución Windows se confirma por consola del operador. No extraer ZIPs sobre el checkout. PowerShell 5.1; Python 3.13.14; PySide6 6.11.2. No Git. Operador gestiona commits.

## Objetivo del producto

Sustituir la rama de vídeo C11-C en producción por la factoría D+E solo después de E6 Smoke18, E7 Matrix101, E8 regresión histórica C→D+E, aceptación independiente/freeze y cutover explícito. Hasta entonces C11-C permanece como autoridad de producción.

## Inmutables

- C11-C freeze manifest `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 R1V V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57` y Output Contract V1 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de` aprobados y sin cambios.
- Matrix V5 `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`, canonical row root `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`, identity freeze aprobado y live combined preflight 9/9.

## Aprobaciones nuevas

Policy V6 `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` y Output Contract V2 `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a` aprobados por hash exacto el 12-12-2026. Fuente autoritativa del registro: `C11E_SMOKE18_EXACT_HASH_APPROVAL_BINDING_V2_20261212.json`.

## Evidencia terminal preservada

G0/G1/G2/G3, D9.10 22/22, D9.11 33/33, Challenge 114/114, Loop LSEQ 3.990/3.990 + seis frame-zero visual reviews, Drill historical full-frame 4.380/4.380. Drill MP4 hash preflight 12-12 6/6 PASS. No repetir sin source drift.

## Incidencias y método

Phase B Media Foundation V1–V5 abandonada; no volver a ella. Método establecido: Godot windowed Challenge; FFmpeg decode-only video→RGB24 stdout/pipe + in-memory QImage Drill; LSEQ `source_frames` + QImage Loop. Reutilizar las entradas existentes MP4/WAV y no regenerar.

## Smoke18 actual

- 18 filas superiores; 6 por familia.
- Challenge: G2 cerrado 18/18; 18 runtime autorizaciones G4 aún pendientes; plan 18 procesos/117 pares/234 PNG.
- Loop: LSEQ cerrado; 3.990 composiciones D pendientes; P08 color/style no declarado impide texto visible.
- Drill: predecessor de 4.380 composiciones PASS; adaptación fixture Matrix V5 actual pendiente; 54 PNG/review + seis recibos.

P08 OPEN, P09 OPEN, P12 OPEN, P13 0/18, P14 NOT APPROVED. G4 BLOCKED; G5 NOT AUTHORIZED; E6_ACCEPTED 0/18; G3b NOT_COMPLETE; release NONE.

## Próximas acciones

Instalar bundle V7, verificar binding P10/P11 y ejecutar tests de validación documental nuevos. Después implementar/testear adaptador E6 Drill y compositor QImage D-only; en paralelo resolver Loop color/style y sus pruebas, y cerrar autorizaciones individuales Challenge. No ejecutar G4 hasta manifiesto final exacto y aprobación one-shot; G5 después como autorización separada. Posteriormente E7 Matrix101 y E8 regresión/cutover.

## Hábitos obligatorios de trabajo

Revisar logs y evidencias antes de diagnosticar; depurar fase actual hasta cierre; no repetir gates aceptados; consultar docs y roadmap antes de decisiones; mantener master handover, master prompt, start prompt y first prompt sincronizados; aprovechar cada iteración para pasos paralelos seguros; no perder el objetivo Smoke18→E7→E8 ni inventar resultados de ejecución local.
