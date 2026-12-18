# C11E MASTER HANDOVER V66 — 18-12-2026
## Smoke18 G4 cerrado por completo en lo visual; siguiente hito Editor/Layout/Música; G5 separado

**Este documento es la autoridad principal de continuidad.** Sustituye la instrucción operativa de todos los prompts anteriores que todavía sitúen el proyecto en CHVIS193/194/195/196/197/200/202/203, o pidan reabrir G4. Las versiones previas quedan como historia y evidencia.

---

## 1. Baseline activo y procedencia

Checkout operativo del usuario:
`C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

Snapshot subido a Biblioteca:
`ChallengeEngineV01_STATELESS_AI_WORK_20261218_214439_948_30548fa7.zip`

SHA-256:
`eea0c1e79f217ba1fabfb0c32d68b29a212a38629ca7f8ae540cb6d8262e230e`

Tamaño: 76.599.794 bytes; 31.774 archivos de proyecto incluidos. ZIP en modo Representative. Recibo de snapshot y sidecar `.sha256` coinciden con el SHA recalculado. El recibo del ZIP indica 0 procesos externos y 0 escrituras de checkout para la creación del snapshot.

**Regla de uso:** el ZIP sirve para leer, reconciliar y construir un overlay. No extraerlo sobre el checkout. Las validaciones y aplicaciones de instaladores se ejecutan directamente sobre el checkout activo, sin clone ni full checkout copy. No usar Git/HEAD/status/branch.

## 2. Misión de proyecto

Completar la fábrica D+E para sustituir finalmente el camino productivo C11-C, pero mediante gates demostrables:
1. Cerrar E6 Smoke18 en visual, editorial, layout y música.
2. Cerrar E7 Matrix101 (54 Challenge + 27 Loop + 20 Drill).
3. Completar E8: regresión completa C11-C frente a D+E en audiovisual, editor, layout, GUI, CLI, determinismo, source lineage, operación, errores, QA y aceptación técnica independiente.
4. Aprobar un cutover separado y un plan de rollback. Solo entonces retirar C11-C como autoridad productiva.

**C11-C sigue siendo producción autoritativa** hasta aceptación E8 y aprobación formal de cutover. E6 y E7 no son una sustitución de C.

## 3. Estado Smoke18 que ya no se debe reabrir

### Matrix V5
- 18 filas: Challenge 6, Loop 6, Drill 6.
- File SHA: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- Root identity: `7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9`.
- V5 permanece inmutable; cualquier cambio exige una nueva versión con nueva autoridad. No reseed, no cambiar timebase, no reescribir matriz.

### G4 final (CHVIS204)
- Global receipt: `bae21f1e849ac90c984485366bc9cbf26643ca6056b2010cb1f57c66eb81fd74`.
- Manifest SHA: `8a23e544cc9098ec1e04e9ab61fb6eacbccc3675e6d65dcb07b0781617fb55a6`.
- Manifest ID: `SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH`.
- P14 receipt SHA: `2e3a073878af1eb00f11b939fd602b0b7aa0321f6b47946e0e92447084317ae0`.
- P14 binding SHA: `e988232df9456f5a9992e24827ab40c8df33a166811edbdb3a7cbc1a370465b3`.
- Challenge: captures 18/18 reutilizadas read-only; 117 sample pairs, 234 PNG; Godot relaunch 0.
- Loop: 6/6 filas, 3.990 frames, 18 review PNG; read-only reuse.
- Drill: 6/6 filas, 4.380 frames, 54 review PNG; FFmpeg video-only RGB24 rawvideo stdout/pipe a QImage.
- Total Loop+Drill: 8.370 composiciones. Total revisión: 306 PNG (234+18+54).
- First failure null, STOP_FIRST_FAILURE, no automatic retry.
- Audio processing false; WAV mutation false; D3 false; FFprobe false; mux false; video encode false; dispatch false; release NONE.

**No confundir:** 8.370 composiciones = Loop+Drill. Las 234 Challenge son capturas y se suman al conjunto de 306 PNG; no se añaden al contador 8.370.

### Revisión humana
El operador afirmó el 18-12-2026 que la revisión de las 306 PNG fue perfecta y aceptada, y autorizó continuar hacia editor/layout/música. La atestación queda en:
`docs/current/e/smoke18/20261218/C11E_SMOKE18_G4_HUMAN_REVIEW_OPERATOR_ATTESTATION_20261218_V1.json`

El recibo G4 original mantiene `E6_ACCEPTED=0/18_PENDING_HUMAN_VISUAL_REVIEW` porque se acuñó antes de la revisión. No editarlo. El ZIP Representative no contiene los 306 PNG como archivos individuales; la aceptación es la declaración expresa del operador, no una re-inspección o firma criptográfica durante esta reconciliación.

## 4. Anclas inmutables

- C11-C freeze: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 R1V qualification V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.
- Matrix V5: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- D9.10 semantic consumer JSON: `af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f`.
- D-only compositor V3: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- CHVIS204 runner: `bfa38a9a1586ebfd17c6b4b294fc820b4f4265042de429a7664808c49beb22fe`.
- D3 V5 engine: `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1`.

No alter C11-C generator/core editor/audio/timeline/RNG/canonical seeds; no alter D4.8, D9.10 pins, D-only V3, Matrix V5, or source WAV bytes. Any source drift blocks the task and must be investigated before an overlay is applied.

## 5. Loop / Drill layout contract

### Loop
- `LSEQ_DIRECT_CAPTURE` only; no historical MP4 fallback and no `composited_frames` input.
- 720×1280 canvas, 504×896 source at (108,192), top/bottom bands 720×192.
- Uniform contain factor 0.7; QImage SmoothTransformation; no crop, stretch, temporal resampling or frame reorder.
- Title/subtitle top band full sequence; CTA bottom band full sequence.
- Text color and colorimetry `UNDECLARED`; never infer.

### Drill
- Six rows; native 720×1280 frame retained.
- Header/body/footer 720×192 / 720×896 / 720×192.
- PRE_ROLL title can replace only reserved mask (184,64,352,102).
- GAME title/subtitle/CTA are additive; don't crop or mask native header/footer.
- END_CTA remains full native passthrough; DONE has no frame.
- Palette comes from the approved R6/native frame method and fails closed if no unique match or the overlay occludes native content.

D9.10 mapping is a Smoke18 versioned semantic extension, not a rewrite of the legacy D9.10 adapter/binder. P08 is pinned to `3591af634204a05e463a3e78863814022823e75e716fc26202cd107aa6b82f52`. The static mapping and G4 success do not, on their own, prove that all editorial fields were consumed end-to-end in a final G5 delivery.

## 6. Challenge editorial + music boundary

Challenge selectors:
- CH001, CH002, CH004, CH005, CH006, CH007.
- 18 editorial/music test subvariants: A, B_REPEAT, C_CHANGED_MUSIC_SEED.
- Gameplay seeds: 193847, 987654, 314159, 998877, 884422, 7770001.
- Music seeds per selector: A=840001, B=840001, C=840002.
- source frame rates 60 fps; source durations 9,10,15,7,9,10 seconds respectively.
- CH004 `REUSE_CONDITIONAL_ANCHOR_ONLY`; others `FRESH_REQUIRED`.

Challenge D3 V5:
- Engine SHA `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1`.
- Contract SHA `12c59ce2a2135a49ce0d5968a29905a1e5890743507db1ee0039da1374efcfe8`.
- Spec SHA `8970f4e93c878285b727697f3d269f5ee464b6029fe79eabc5fcbf4245e9dbf2`.
- Style profile SHA `0c877cbe6e1c288890da31fc4481a58e1051749b45a50b2290cbef5d1120d2de`.
- Register SHA `2840ec5c342d2ddd479d673e21f9c3ed201667c29d1a109cabc344a427ee374f`.

**Blocking decision:** all six rows keep `tempo_bpm=null` and `music_duration_seconds=null`. D3 E1 contract says both are unresolved. Do not infer BPM from `challenge_8bit_v1`; do not adopt CLI defaults 104 BPM/4 seconds; do not copy the historical 104 BPM CH004 pilot; do not match game duration to music duration without the operator explicitly selecting that rule.

Use `C11E_SMOKE18_MUSIC_OPERATOR_DECISION_TEMPLATE_20261218_V1.json`. The original register is source evidence and remains unchanged. Version a new completed decision record after the operator chooses BPM, duration policy and variation index.

## 7. Immediate package CHVIS205

CHVIS205 is ADD_ONLY and prepare-only:
- new continuity documents/prompts;
- a read-only Python preflight;
- focused Python unit tests;
- PS 5.1 installer which verifies source pins, archive payload hashes, path containment, path budget and collision behavior.

Installer procedure in the active checkout:
1. `ValidateOnly` (0 writes).
2. `Apply` pass 1 (adds missing files).
3. Repeat identical `Apply` pass 2 (0 new payloads; all identical).

No clone, checkout copy, extraction from baseline ZIP, Git inspection or source overwrite. Installer cannot invoke Godot, Qt, D3, FFmpeg or FFprobe. The Windows PS 5.1 AST/installer run remains an operator-side verification step; it has not been run in this analysis environment.

## 8. Next work sequence

1. Install CHVIS205 via direct active-checkout two-pass.
2. Run CHVIS205 Python tests.
3. Run its read-only preflight. Expected: `EDITOR_LAYOUT_BASELINE=PASS`; `G5_PARAMETER_GATE=BLOCKED_PENDING_OPERATOR_DECISIONS`; `G5_EXECUTION=NOT_AUTHORIZED_NOT_RUN`.
4. Resolve only the missing music parameter decisions; don't ask for G4 review again.
5. Produce versioned parameter decision record.
6. Build a separate exact G5 prepare-only manifest, with A/B/C request set, source WAV preservation, layout/editorial readback, output allowlist, executable hashes/argv, STOP_FIRST_FAILURE and no retry.
7. Build and run a dedicated read-only G5 manifest preflight, separate from CHVIS205 baseline preflight and from the G5 runtime runner.
8. Present the exact manifest SHA/scope/effects. Obtain explicit G5 one-shot approval bound to this manifest.
9. Execute only once. If a runtime marker is created, never retry that run.
10. Validate generated WAVs, mux, streams, sync, codecs/geometry/frame counts, A/B/C determinism, loudness/clipping and output reproducibility. Obtain separate human audiovisual acceptance.
11. Close E6; only then initiate E7 Matrix101.
12. Complete E8 and independent cutover review before replacing C11-C.

## 9. Operational rules to enforce

- Don't repeat accepted G0/G1/G2/E4C/G3, Loop/D9.10/P08, Drill readbacks or G4 evidence without source drift or a concrete failed acceptance condition.
- Don't re-run CHVIS191–204 one-shots.
- Don't use Media Foundation or Phase B for Drill. Use the accepted Godot/FFmpeg route only when a separately scoped runtime test requires it.
- Always preserve failed run receipts, stdout/stderr and source hashes. Fix in a new version.
- Distinguish manifest ID, run ID and approval ID.
- Normalize Windows filesystem paths and Godot `res://` paths with one canonical implementation.
- Distinguish full-frame and crop-region comparisons; test all region calls.
- Don't assume PySide6 QImage memoryviews expose SIP `.setsize()`.
- Don't copy hashes from truncated logs; derive them from bytes.
- Don't equate configuration pins or approved mappings with runtime consumption evidence.
- Never confuse a green preflight with execution PASS or release authority.

## 10. Current prompt entry points

- Master handover: `prompts/C11E_MASTER_HANDOVER_20261218_V66.md`
- Continuation master: `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261218_V60.md`
- First prompt: `prompts/C11E_FIRST_PROMPT_20261218_V52.md`
- New-window start prompt: `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261218_V292.md`

Read `docs/current/e/smoke18/20261218/INDEX.md` first. The previous window should not have to ask the operator to re-upload the baseline or restate accepted decisions.
