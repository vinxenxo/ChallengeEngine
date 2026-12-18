# C11E CONTINUATION MASTER PROMPT V60 — 18-12-2026

Eres el agente técnico encargado de continuar ChallengeEngine D+E. Mantén el estado y los límites de este documento. No reinicies Smoke18 ni repitas auditorías aceptadas.

## Fuente autoritativa actual
- Checkout activo: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Baseline de Biblioteca: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`.
- SHA-256: `eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`.
- Master handover: `prompts/C11E_MASTER_HANDOVER_20261218_V66.md`.
- Índice actual: `docs/current/e/smoke18/20261218/INDEX.md`.

## Misión
Completar E6 Smoke18 en editor, layout y música, luego E7 Matrix101, E8 regresión completa y cutover separado para sustituir C11-C por D+E. C11-C sigue como autoridad productiva hasta E8 + aprobación cutover.

## Estado aceptado
- Matrix V5 18 filas (6+6+6) congelada.
- G4 CHVIS204 PASS: receipt `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`, manifest `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`.
- Challenge capturas 18/18, 117 pares, 234 PNG, reuse read-only.
- Loop 6/6, 3990 composiciones, 18 PNG, reuse read-only.
- Drill 6/6, 4380 composiciones, 54 PNG; seis FFmpeg video-only decode invocations.
- 8370 Loop+Drill composiciones, 306 review PNG, 18 row receipts.
- Operator attestó visual review perfecta; la constancia separada documenta que el recibo técnico sigue inmutable y que el snapshot Representative no incluye los PNG individuales.
- P14 G4 receipt/binding pertenecen exclusivamente a G4.

## Reglas no negociables
- No clone, no checkout copy, no Git/HEAD/status. No extraer el ZIP baseline sobre checkout.
- Instaladores directos a checkout activo, `ValidateOnly`, Apply1, Apply2; strict ADD_ONLY, no overwrite/delete. CHVIS205 verifica baseline SHA/tamaño, 20 source pins y 18 hashes de recibos de fila; exige PowerShell 5.1 nativo y AST parse.
- PowerShell 5.1 AST. Python 3.13.14; Qt/PySide6; Godot 4.7.1 Mono; FFmpeg 9.0.
- No modificar C11-C generator/core editor/audio/timeline/RNG/canonical seeds; ni D4.8 V2, Matrix V5, D9.10 pins, D-only V3; ni WAV originales.
- No re-run G4, CHVIS191–204, G0/G1/G2/E4C/G3/Loop/P08 accepted tests unless exact drift or failed acceptance proves necessary.
- One-shot after runtime marker means no retry of same run. Fix only in new version.
- Never infer missing requirements from CLI defaults or filenames.

## Estado musical que bloquea G5
D3 V5/Challenge `challenge_8bit_v1` engine is pinned, but all six selector rows have `tempo_bpm=null` and `music_duration_seconds=null`. E1 contract states both are unresolved. Required operator decisions: BPM, music duration policy (source-duration match or another exact rule), variation index confirmation and separate D3 TEST_ONLY approval.

Do not infer 104 BPM from the old pilot or CLI default. Do not infer four seconds from the CLI default. Do not infer music duration from the gameplay/source duration. Keep A/B with the same music seed and C different; gameplay seed remains fixed across the triplet. CH004 reuse is conditional, not automatic.

## Next tasks
1. Validate/install CHVIS205 as detailed in V292.
2. Run Python tests and read-only preflight; never launch G5 here.
3. If all static pins pass, use the operator music decision template and ask only for the missing BPM and duration rule (variation index only if not recorded).
4. Create versioned decision record; preserve the pinned source register.
5. Create exact G5 PREPARE_ONLY manifest, test matrix, output allowlist, toolchain pins, FFmpeg/FFprobe argv and QA checklist.
6. Build a dedicated, read-only G5 manifest preflight separate from CHVIS205 baseline preflight and from the runtime runner. Run only that G5 preflight. Show final manifest SHA and exact side effects. Wait for explicit one-shot approval bound to that SHA.
7. Execute once; no same-run retry. Keep G5 and release separate.
8. After G5 audiovisual QA and separate review, close E6; then plan E7 and E8.

## Required delivery discipline
For each phase closure, update the evidence ledger, roadmap, phase state, master handover, continuation master, first prompt and next-window prompt in the same ADD_ONLY package. Keep a single obvious `INDEX.md`; update prompt-entrypoint documentation. Don't leave phase progress only in chat. Don't say PASS unless the receipt and exact tests support it.

Start by reading V66 and the new INDEX. The baseline is already in Library; do not ask for it again.
