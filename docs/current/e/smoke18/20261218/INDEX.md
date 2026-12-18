# Smoke18 C11-E — índice de continuidad y autoridad — hito 18-12-2026

**Estado:** G4 visual cerrado y revisión humana aceptada por declaración expresa del operador. Preparación de Editor/Layout/Música autorizada. G5 runtime todavía no autorizado.

**Baseline de referencia:** `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`  
**SHA-256:** `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`  
**Recibo G4:** `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`  
**Manifiesto G4 ligado por P14:** `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`

Esta carpeta es el punto de entrada autoritativo para la siguiente ventana. Sustituye como referencia operativa las instrucciones antiguas que todavía indiquen CHVIS193, CHVIS194 o cualquier otro paso previo a CHVIS204. Los documentos históricos no se borran ni se reescriben.

## Orden de lectura obligatorio

1. `C11E_SMOKE18_PHASE_STATE_AND_NEXT_ACTIONS_20261218_V10.md` — estado ejecutivo y acción inmediata.
2. `C11E_SMOKE18_G4_CLOSEOUT_AND_HUMAN_REVIEW_20261218_V1.md` — cierre técnico G4 y aceptación humana separada.
3. `C11E_SMOKE18_EVIDENCE_LEDGER_V31_20261218.md` — inventario de evidencias, identidades y hashes.
4. `C11E_SMOKE18_LESSONS_LEARNED_AND_FAILURE_RCA_20261218_V1.md` — errores reales, causa y regla para no repetirlos.
5. `C11E_SMOKE18_AUTHORITY_AND_IMMUTABLE_ANCHORS_20261218_V1.md` — límites de autoridad y anclas que no se modifican.
6. `C11E_SMOKE18_EDITOR_LAYOUT_MUSIC_PREFLIGHT_G5_GATE_20261218_V1.md` — preflight estático y frontera G5.
7. `C11E_SMOKE18_G5_PREPARE_ONLY_PLAN_20261218_V1.json` y `C11E_SMOKE18_MUSIC_OPERATOR_DECISION_TEMPLATE_20261218_V1.json` — plan y decisiones aún pendientes.
8. `C11D_TO_C11E_FULL_FAMILY_ROADMAP_V175_20261218.md` — camino desde Smoke18 hasta E8 y sustitución formal de C.

## Prompts vigentes para cambiar de ventana

- `prompts/C11E_MASTER_HANDOVER_20261218_V66.md`
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V60.md`
- `prompts/C11E_FIRST_PROMPT_20261218_V52.md`
- `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261218_V292.md`
- `prompts/README_C11E_PROMPT_ENTRYPOINTS_20261218_V4.md`

Usar **V66/V60/V52/V292**. Los prompts anteriores siguen siendo historia, no instrucciones activas.

## Instalación / prueba del overlay

El instalador `INSTALL_SMOKE18_CHVIS205_EDITOR_LAYOUT_MUSIC_ADD_ONLY_V1.ps1` trabaja directamente contra el checkout activo, sin clonar ni extraer un checkout. Primero `ValidateOnly`, después dos llamadas `Apply` idénticas. El overlay instala únicamente documentación de continuidad, un preflight Python de solo lectura y tests estáticos; no instala ni ejecuta un motor G5 ni crea medios. Esta primera comprobación CHVIS205 valida el baseline y la puerta de decisiones; el futuro preflight G5 será un gate separado, aplicado sobre un manifiesto G5 completo, y también será distinto de la ejecución one-shot.

Después de instalar:
```powershell
$Project = 'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
Set-Location $Project

$Python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
& $Python tests\c11d\e6\test_smoke18_editor_layout_music_preflight_chvis205_v1.py -v
& $Python tools\c11d\e6\c11e_smoke18_editor_layout_music_preflight_chvis205_v1.py --project-root $Project
```
El preflight debe declarar `EDITOR_LAYOUT_BASELINE=PASS` y `G5_PARAMETER_GATE=BLOCKED_PENDING_OPERATOR_DECISIONS` mientras sigan nulos BPM/duración. Ese resultado es el esperado y **no es una autorización para G5**.

## Qué está cerrado y qué no

| Bloque | Estado |
|---|---|
| Matrix V5, identidad 6+6+6 | Congelada; no reabrir |
| G0/G1, Challenge visual previo, E4C, G3 CLI y sus auditorías aceptadas | Reutilizar evidencia; no repetir sin drift concreto |
| D9.10 / P08 / D-only compositor V3 | Pines y contratos aceptados para el ámbito Smoke18 |
| G4 visual | PASS: Challenge capturas reutilizadas 18/18; Loop 6/6; Drill 6/6 |
| Revisión humana de 306 PNG | Aceptada por atestación expresa del operador |
| Editor/Layout | Contratos fijados; siguiente fase debe verificar consumo/editorial y layout con el scope autorizado |
| Música Challenge D3 V5 | Bloqueada hasta BPM, duración y variación decididos |
| G5 ejecución / mux / FFprobe / codificación | No autorizados todavía |
| Producción / dispatch / release / sustitución de C | No autorizados |

**Regla de oro:** esta es una línea de continuidad, no un reinicio de Smoke18. No reconstruir lo que ya está aceptado, no reintentar one-shots consumidos, y no llamar “G5 PASS” a un preflight.
