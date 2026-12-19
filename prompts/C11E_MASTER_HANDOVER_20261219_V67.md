# C11E MASTER HANDOVER V67 — 19-12-2026
## Recuperación de enfoque: una factoría C enriquecida con D+E

**Este es el handover operativo principal.** Leer también el índice `docs/current/e/smoke18/20261219/INDEX.md` y sus tres documentos. Sustituye como instrucción de trabajo el roadmap y prompts anteriores cuando conduzcan a construir capturadores paralelos, más preflights de preparación o una factoría D+E que ignore C.

## 1. Misión fijada por el operador

Construir una única factoría productiva actualizando C con las capas D+E de editorial, layout/presentación y música. C conserva el motor de juego, la generación/captura, los launchers, Godot Movie Maker, FFmpeg, FFprobe y validación. D+E añade la capa avanzada y una orquestación común.

No construir una segunda factoría ni sustituir el pipeline de C. Mantener adaptadores internos por familia; no imponer un renderer o layout idéntico a Challenge, Loop y Drill.

## 2. Baseline / checkout

Checkout activo del operador: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

Snapshot inspeccionado: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`  
SHA-256: `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`.

Este ZIP fue sólo referencia de lectura y staging aislado. No extraerlo sobre el checkout. Las salidas CHVIS212 posteriores son evidencia comunicada por el operador.

CHVIS212 Windows: PS 5.1 AST PASS; ValidateOnly 12 missing/1 identical; Apply +12; segunda Apply 13/13 idéntica; 29/29 tests; preflight 18/18 y 10.170 frames; PrepareOnly 4 metadata, media 0, runtime 0.

CHVIS213: descartado como arquitectura de producción. No instalar. No desarrollar el capturador completo PNG como sustituto de Movie Maker.

## 3. Código productivo C que se conserva

- GUI `c11c-suite/c11c-producer/main.py` usa QProcess.
- `main.py` en el freeze C11-C histórico era 66.432 bytes / SHA `b975d1d9158c113c89a7ed8a91245cb0d6a553531b0df2b3c36869730f572c49`; el postimage C11-E del snapshot actual es 125.111 bytes / SHA `86eeca0c3fc37105c1202295db3f27e6dc249f4eafdcb48c5709cd2d76164393`. No restaurar ni sobrescribirlo: cualquier cambio de GUI debe localizar y respetar las extensiones E ya existentes.
- Challenge → `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1`.
- Loop → `tools/prototypes/c11c_bulk/run_c11c_production.ps1`.
- Drill → `c11c-suite/c11c-producer/run_visual_drill_production.ps1`.
- Challenge invoca Godot sobre `Main.tscn`, `--write-movie`, `--fixed-fps` y `--quit-after`; conserva `godot_command.txt`, logs, código real de salida y FFprobe.
- En entrega silenciosa usa FFmpeg `-map 0:v:0 -an`. Un AVI temporal con PCM no implica que el MP4 final contenga audio. E4A.6 ya demostró y documentó este caso; no reemplazar Movie Maker para evitarlo.
- Mantener la regresión C: `c11c-suite/c11c-producer/self_test.py`, `test_producer_gui_contract.py`, `c11c-suite/c11c-test/test_powershell_parse.py`, `test_d9_test_integration.py`, `tests/C11CVisualDrillMovieCaptureContractTest.gd` y contratos Drill asociados. El Movie Capture contract exige AVI temporal y `-an`; el self-test del Producer exige E1 dispatch=false.

## 4. Capas D+E reutilizables

- D9.9 canonical request resolver y E1 shared production-intent service como resolución/preparación semántica.
- Challenge: `C11EChallengeLiveEditorialConsumer.gd` + adapter + envelopes/phase windows existentes; no rehacer consumidor ni volver a capturar G4.
- E5 ya cerró A/V físico/operador para representantes Challenge CH004, Loop radial_bloom y Drill tracking/tier-2, además de tres pruebas visibles GUI Qt. E5 sigue TEST_ONLY/PREPARE_ONLY; `family_adapter=NOT_CONNECTED_E1`, por tanto no acredita dispatch universal.
- Loop: D9.10/P08 mapping, `LSEQ_DIRECT_CAPTURE`, P09 QImage compositor V3, geometría 720×1280/504×896/bandas 192 px; colorimetría sigue UNDECLARED.
- Evidencia familiar Loop/Drill a preservar: E4B Loop22 44/44 A/V outputs, 22/22 A/B y aceptación humana; E4C Drill V59 20/20 selectors aprobados. Estos cierres no se sustituyen ni repiten por los seis rows G4 Smoke18 D-only.
- Drill: E4C D-only composition consumer, Godot/C native source y FFmpeg vídeo-only RGB24 pipe/QImage, R6; no Media Foundation.
- Música: Challenge D3 V5; Loop/Drill mantienen FAMILY_MUSIC_V4 y perfiles familiares hasta migración explícita. Gameplay seed y music seed son independientes.

## 5. Hueco exacto de integración

E1 `c11e_production_service.py` prepara y valida intent; no es dispatcher. `c11e_production_cli.py` ofrece preparación, más una cualificación Drill acotada; no es la factoría universal. GUI/CLI sí comparten la preparación E1/D9.9, pero la GUI sigue lanzando físicamente los tres launchers C en ramas separadas. La paridad de planificación no es paridad de dispatch.

El trabajo real pendiente es un orchestrator/dispatcher E único para GUI y CLI que:
1. resuelva D9.9/intent y editorial;
2. seleccione un family adapter;
3. invoque el launcher C existente;
4. active el consumer/layout D/E correspondiente;
5. aplique el provider musical por familia;
6. entregue MP4 y receipt común con FFprobe/QA.

## 6. Smoke18 y decisiones preservadas

- Matrix V5: 18 filas; SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- G4: Challenge 18 invocaciones/117 pares/234 PNG; Loop 3.990 composiciones; Drill 4.380; total 306 PNG. Revisión humana aceptada. No reabrir.
- D9.10 `af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f`; D-only compositor V3 `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`; D3 V5 `03ae7e2997796e0c67ca15c8886b1e5b290791a142b6631a572d1cba6eba4eb1`.
- Challenge Smoke18 conserva tempo/duración musical sin decisión (`null`). No copiar defaults 104 BPM/4 s ni el piloto histórico CH004.
- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`; D4.8 R1V V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`. No modificar anchors.

## 7. Orden de ejecución

1. Leer el hito documental V1 y la matriz de reutilización V1.
2. Empezar Hito 1 del roadmap V176: cablear Challenge D/E hacia el launcher C existente. Seguir el flujo de datos real; cambio mínimo E-owned; tests centrados en el consumidor.
3. No crear un renderer/capturador/servicio paralelo ni volver a auditar G4.
4. Conectar GUI/CLI al mismo orchestrator; integrar Loop y Drill mediante sus consumers existentes.
5. Resolver la integración de música usando providers por familia y decisiones explícitas.
6. Ejecutar Smoke18 final, luego E7 Matrix101 y E8 C-vs-C+D+E; cutover separado.

## 8. Reglas operativas permanentes

- Checkout activo directo, sin clone y sin extraer snapshot sobre checkout.
- ZIPs sólo evidencia/paquetes.
- No Git/HEAD/status/branch checks; commits operator-managed.
- PowerShell 5.1 AST, paths ≤220 caracteres, SHA/receipt, Apply ADD_ONLY dos pasadas cuando aplique.
- No mutar C11-C core, mecánicas, seeds, timeline, RNG, D4.8, Matrix V5, D9.10, P08, P09 V3 ni WAV fuente.
- No repetir pruebas/one-shots aceptados salvo drift o condición fallida concreta.
- No usar Media Foundation/Phase B Drill.
- No ejecutar Godot, FFmpeg, FFprobe, D3, audio, mux, encode o dispatch sin la autorización operativa específica ligada al alcance/manifiesto. Este handover no es esa autorización.
- Un PASS de unit tests/preflight no equivale a MP4 aceptado ni a cutover.
