# C11-D/E — matriz de reutilización y reconciliación documental V1

**Fecha:** 19-12-2026  
**Estado:** `RECONCILED_FOR_FACTORY_INTEGRATION`  
**Baseline de código/documentación:** snapshot 18-12-2026 22:16, SHA-256 `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`.

Este documento decide qué debe reutilizarse, qué requiere una conexión/adapter y qué debe quedar fuera. No crea nuevas políticas de familia ni sustituye los contratos fuente.

**Precaución de ownership GUI:** el manifest congelado enumera `c11c-suite/c11c-producer/main.py` con su identidad original (66.432 bytes, SHA `b975d1d9158c113c89a7ed8a91245cb0d6a553531b0df2b3c36869730f572c49`), mientras el snapshot 18-12 contiene el postimage C11-E de 125.111 bytes / SHA `86eeca0c3fc37105c1202295db3f27e6dc249f4eafdcb48c5709cd2d76164393`. No se debe restaurar o reemplazar ese archivo; el dispatch GUI futuro debe identificar y respetar los segmentos E ya existentes, limitando cualquier cambio al ámbito E.

## 1. Matriz de componentes

| Componente | Evidencia/código de referencia | Disposición | Acción de integración |
|---|---|---|---|
| C Producer GUI y su `QProcess` | `c11c-suite/c11c-producer/main.py` | REUTILIZAR COMO SHELL OPERATIVO | Mantener cola, logs, errores y feedback. GUI debe terminar llamando al mismo servicio/dispatcher que CLI. |
| Contratos C Producer/Test GUI/Godot | `c11c-suite/c11c-producer/self_test.py`; `test_producer_gui_contract.py`; `c11c-suite/c11c-test/test_powershell_parse.py`; `test_d9_test_integration.py`; `tests/C11CVisualDrillMovieCaptureContractTest.gd` y tests Drill asociados | REUTILIZAR COMO REGRESIÓN | Mantener checks de proceso, request, callbacks, Movie Maker/AVI temporal/`-an`, entrega social y seeds. No debilitar asserts C al crear dispatch. |
| Challenge production runner | `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1` | REUTILIZAR | Conservar Godot Movie Maker, AVI temporal, `godot_command.txt`, proceso/logs, FFprobe de fuente, FFmpeg y validación del MP4 final. |
| Loop production runner | `tools/prototypes/c11c_bulk/run_c11c_production.ps1` | REUTILIZAR | No copiar ni crear una segunda generación Loop. |
| Drill production runner | `c11c-suite/c11c-producer/run_visual_drill_production.ps1` | REUTILIZAR | Conservar la captura nativa y la gestión C; no usar Media Foundation/Phase B. |
| D9.9 universal resolver | `tools/c11d/d9/universal_producer.py` | REUTILIZAR | Fuente común de selección, campos, seed domains, perfiles e identidad de petición. |
| E1 shared production service | `c11c-suite/c11c-producer/c11e_production_service.py` | REUTILIZAR Y COMPLETAR | Conservar preparación/validación y pinning. Añadir dispatch como capa nueva y separada; no fingir que E1 ya despacha. |
| E5 cross-family closeout | `C11E_E5_FULL_PHASE_CLOSEOUT_20261116_V1.md`; `C11E_E5_QT_GUI_RUNTIME_ACCEPTANCE_20261116_V1.md` | REUTILIZAR COMO EVIDENCIA CERRADA | Tres representantes A/V con vídeo/audio/editorial/música/layout aceptados y GUI runtime aceptado. E5 quedó TEST_ONLY/PREPARE_ONLY; adapters siguen NOT_CONNECTED_E1. No repetir sus GUI probes ni representantes. |
| E1 CLI facade | `c11c-suite/c11c-producer/c11e_production_cli.py` | REUTILIZAR Y COMPLETAR | Convertirlo en interfaz CLI real del mismo orchestrator que la GUI. El modo `--execute-drill-av` actual es solo una cualificación acotada. |
| E4B Loop22 A/V closeout | `C11E_E4B_LOOP22_OPERATOR_ACCEPTANCE_CLOSEOUT_20261109_V2.md` | REUTILIZAR COMO EVIDENCIA CERRADA | 44/44 outputs, 22/22 A/B pairs, 25/25 focused tests y aceptación humana visual/audio. No reejecutar sin regresión concreta. |
| Challenge D live consumer | `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd` + adapter | REUTILIZAR | Enlazar la solicitud canónica al consumidor existente dentro de la ruta C/Godot. No construir otra ruta de captura. |
| Challenge editorial envelope/time windows | E4A, D1.5/D1.7, E6 Challenge binding/readback | REUTILIZAR | Preservar seis claves Challenge, ownership HEADER/FOOTER, ventanas de fase y supresión de ventanas cero. Campos de geometría bloqueada siguen sin dibujarse. |
| Loop D9.10/P08 mapping | `C11E_SMOKE18_D9_10_D_ONLY_COMPOSITION_CONSUMER_V1.md`, P08 | REUTILIZAR | Mapping por fila ya aprobado para seis filas Smoke18. No reabrir su política si las fuentes no cambian. |
| Loop QImage compositor | `tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py` | REUTILIZAR | Conservar `LSEQ_DIRECT_CAPTURE`, frame order, `SmoothTransformation`, geometría aprobada y no inferir colorimetría. |
| Drill visual composition consumer | `tools/c11d/d9/c11e_e4c_drill_visual_composition_consumer.py` | REUTILIZAR | Conservar fases, máscara PRE_ROLL, overlays GAME aditivos, END_CTA passthrough y R6. |
| Drill execution adapter | `tools/c11d/d9/c11e_e4c_drill_execution.py` | REUTILIZAR SELECTIVAMENTE | Reusar invocación C, aislamiento de seeds, generación de familia, mux y QA como evidencia/patrón. No duplicar su ejecución fuera del dispatcher único. |
| E4C Drill family acceptance | `C11E_E4C_DRILL_EXECUTION_PLAN_20261116_V59.md` | REUTILIZAR COMO EVIDENCIA CERRADA | 20/20 (cuatro familias × cinco tiers) aprobados; mantener profiles y receipts family-native. No inferir cobertura Matrix101. |
| D3 V5 / D3.3 | `tools/c11d/d3/c11d_music_engine_v5.py` y contrato | REUTILIZAR CON GATE DE PARÁMETROS | Aplicar en Challenge bajo contrato. BPM/duración Smoke18 siguen sin decisión; no usar defaults ni generalizar `challenge_8bit_v1` a Loop/Drill. |
| FAMILY_MUSIC_V4 | `tools/prototypes/c11c_common/C11CSafeAmbient.py` y registry | PRESERVAR POR FAMILIA | Mantener como ruta actual de Loop/Drill hasta una migración explícita, con perfiles por familia y `music_seed` independiente. |
| FFmpeg/FFprobe C | Launchers C y cualificaciones E4B/E4C/E4A7 | REUTILIZAR | Misma familia de toolchain, logs, códigos de salida, map explícito de streams, encode/mux y QA físico. |
| Smoke18 G4 receipts y 306 PNG review | CHVIS204 P14/G4 closeout y atestación del operador | REUTILIZAR; NO REPETIR | No regenerar las 306 PNG ni ejecutar G4 sin drift concreto. La aceptación humana ya fue dada. |

## 2. Componentes que NO deben convertirse en ruta productiva

| Candidato/artefacto | Motivo | Decisión |
|---|---|---|
| CHVIS213 `Image.save_png()` por cada frame | Crea una segunda adquisición por fuera de Movie Maker/C runner; más código, archivos y estados. No resuelve un problema que C ya gestiona en postproceso. | NO APLICAR COMO CAPTURADOR PRODUCTIVO. |
| Godot MovieWriter PNG como sustituto de AVI | El MovieWriter PNG puede crear secuencia PNG y WAV asociado; no elimina el problema de audio del origen. | NO USAR PARA EVADIR EL PCM. |
| E1 PREPARE_ONLY como si fuera dispatcher | El servicio declara `launcher_invoked=false`, `godot_invoked=false`, `ffmpeg_invoked=false`, `media_created=false`. | CONSERVAR COMO PREPARACIÓN; AÑADIR DISPATCH E REAL. |
| Bridge D9.10 como compositor | Es un bridge semántico/plan; no dibuja píxeles ni emite renderer-native input. | USAR COMO ENTRADA DEL CONSUMER, NO COMO RENDERER. |
| Compositor Loop/Drill aplicado sin adapter a Challenge | Las regiones, ventanas, formato de entrada y geometría no son iguales. | NO GENERALIZAR LA GEOMETRÍA. REUTILIZAR CONSUMER CHALLENGE. |
| D3 V5 Challenge 8-bit para todas las familias por defecto | El contrato E1 marca Loop/Drill `PROTECTED_FAMILY_NOT_REWIRED`; sus perfiles actuales son FAMILY_MUSIC_V4. | NO MIGRAR SIN PERFILES Y DECISIÓN EXPLÍCITOS. |
| Repetición de G4/CHVIS191–204 | G4 Smoke18 está cerrado y el usuario aceptó las 306 imágenes. | NO REABRIR SIN DISCREPANCIA/DRIFT. |
| Nuevos paquetes de solo contratos/preflight como siguiente fase | No conectan la solicitud con el renderer ni entregan MP4. | NO CREAR OTRO HITO DE PREPARACIÓN. EL SIGUIENTE HITO DE CÓDIGO ES DISPATCH/INTEGRACIÓN. |

## 3. Estado aceptado que debe preservarse

### Smoke18 G4

- Matrix V5: 18 filas (6 Challenge, 6 Loop, 6 Drill), SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- Challenge: 18 invocaciones ya realizadas/reutilizadas; 117 sample pairs; 234 PNG.
- Loop: seis filas; 3.990 composiciones; 18 PNG.
- Drill: seis filas; 4.380 composiciones; 54 PNG.
- Total revisión: 306 PNG. El operador declaró la revisión perfecta y aceptada.
- G4 receipt/manifest son evidencia histórica inmutable. No editar el receipt para cambiar el estado retrospectivo.

### Música / A/V

- E4A.7 aporta una prueba A/V Challenge CH004 test-only: mismo vídeo A/B/C, audio A/B idéntico, C distinto, mux AAC-LC y sincronía 0 ms según su receipt.
- E4B Loop22 aporta 44/44 outputs A/V, 22/22 pares A/B, 25/25 tests y aceptación humana. E4C Drill V59 aporta aceptación de 20/20 selectores en cuatro familias.
- Los parámetros de ese piloto son fixtures históricos. No elevar 104 BPM/15 s a valores globales.
- Loop/Drill tienen receipts E4B/E4C para sus rutas de familia y perfiles. La cobertura de una familia o selector no se generaliza a todo Matrix101.

## 4. Reconciliación de documentos D+E

### 4.1 Documentos fuente de misión/alcance

- `C11E_PROGRAM_CHARTER_20261030_V3.md`: la misión ya decía integrar E sobre una cadena parcialmente existente, reusar C y compartir servicio GUI/CLI; no rehacer motor de juego.
- `C11E_E5_FULL_PHASE_CLOSEOUT_20261116_V1.md`: tres representantes A/V y las tres pruebas visibles GUI Qt aceptadas; E5 cierra sólo TEST_ONLY/PREPARE_ONLY, deja los family adapters `NOT_CONNECTED_E1` y no activa dispatch. Es el precedente de integración parcial que debe completarse, no repetirse.
- `C11E_PRODUCT_SCOPE_PRESENTATION_EDITORIAL_MUSIC_20261030_V1.md`: definía las tres familias, adaptadores editoriales por familia y separación de gameplay/music seeds.
- `C11D_RENDER_INTEGRATION_READ_ORDER_20261029_V3.md`, `C11D_RENDER_INTEGRATION_ACTIVE_CHECKOUT_ANALYSIS_20261029_V1.*` y el mapa de call graph: establecen los launchers C físicos y las piezas D plan-only.

Estos documentos se mantienen como fundamento técnico. La formulación operativa del roadmap V175, que puso demasiada carga en una secuencia de preflights antes de conectar la fábrica, queda corregida por el hito de arquitectura del 19-12-2026.

### 4.2 Challenge E4A

- E4A.6 runtime closeout: demuestra el consumer vivo después de los bindings nativos; 900 frames/60 fps en la prueba de 15 s; no es una factoría paralela.
- E4A.6 pixel postmortem: documenta el AVI con PCM inesperado y la corrección `-map 0:v:0 -an` para el derivado silencioso; también conserva los fallos reales de wrapper para no repetirlos.
- E4A.7: evidencia A/V test-only de D3 V5 + mux sin cambiar el H.264 fuente. E5 volvió a aceptar el representante Challenge CH004 junto con editorial y layout.
- E6 Challenge binding/readback y pixel/layout V6: fijan los slots, muestras y geometría source-level; los recibos G4 finales son el cierre del alcance Smoke18.

### 4.3 Loop E4B

- R1P/R1V y Loop22 prueban selector/parameter parity, perfiles de familia, determinismo A/B y separación de seeds en sus ámbitos. Loop22 cerró 44/44 A/V, 22/22 A/B y aceptación humana visual/audio. E5 añadió el representante radial_bloom con aceptación de editorial/layout/music.
- `C11E_E4B_LOOP_SHARED_SERVICE_INTEGRATION_REVIEW_20261107_V3.md` cerró sólo `PASS_TEST_ONLY_SHARED_SERVICE_PREPARATION`: el payload visual D no se renderizaba aún en esa fase. Loop22 cerró posteriormente 44/44 A/V; el compositor P09/G4 cerró seis filas Smoke18 D-only. No confundir esos tres límites.
- `C11E_E4B_LOOP_D_COMPOSITION_E6_PREREQUISITE_20261118_V1.md` es un antecedente de bloqueo del consumidor D antes de la implementación Smoke18. Su texto no debe usarse para negar el posterior resultado Smoke18 P09/G4: la composición posterior es evidencia sucesora para las seis filas Matrix V5, no una prueba automática de las 27 gramáticas.
- Loop source branch y colorimetry docs siguen aplicando: LSEQ directo y colorimetría no declarada.

### 4.4 Drill E4C

- El consumidor y executor E4C preservan el launcher C, la fuente nativa, el compositing D y `FAMILY_MUSIC_V4` con seed musical independiente. E5 aceptó además el representante `tracking/tier-2` y su editorial/layout/music.
- E4C V59 cierra 20/20 (Tracking, Pursuit, Saccade, Peripheral Scan × cinco tiers). No debe confundirse con el cierre G4 Smoke18 de seis filas/4.380 composiciones, que es una prueba de composición Smoke18 distinta.
- No usar Media Foundation/Phase B.

### 4.5 Smoke18 y documentación de continuidad

El índice Smoke18 del 18-12, Evidence Ledger V31, Phase State V10, Lessons Learned/RCA V1, Authority Anchors V1, G4 Closeout y roadmap V175 se usan para conservar identidades, decisiones, fallos y resultados. El nuevo índice `20261219/INDEX.md` pasa a ser el punto de entrada para la integración de fábrica y deja V66/V60/V52/V292 como historia inmediatamente anterior.

## 5. Registro de fuentes principales inspeccionadas

| Área | Archivos/rutas principales |
|---|---|
| C factory | `c11c-suite/c11c-producer/main.py`; `c11e_production_service.py`; `c11e_production_cli.py`; `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1`; `run_c11c_production.ps1`; `c11c-suite/c11c-producer/run_visual_drill_production.ps1` |
| Challenge D | `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd`; `c11e_challenge_editorial_presentation_adapter.gd`; `tools/c11d/e6/C11EChallengeVisualPixelCaptureController.gd`; E4A6/E4A7 docs and Smoke18 CH receipts |
| Loop D | `tools/c11d/d9/c11e_smoke18_donly_qimage_pixel_compositor_v3.py`; `c11e_e4b_loop22_av_qualification_v2.py`; LSEQ exporter/evidence and P08/D9.10 documents |
| Drill D | `tools/c11d/d9/c11e_e4c_drill_execution.py`; `c11e_e4c_drill_visual_composition_consumer.py`; Smoke18 DR receipts; R6.3A and E4C V34/V59 |
| Music | `tools/c11d/d3/c11d_music_engine_v5.py`; E3.2 contract; D3 V5 spec/profile; E4A.7; `C11CSafeAmbient.py`; `c11c_visual_music_profiles.json` |
| Matrix and authority | Matrix V5, D4.8 R1V V2, D9.10 V1, P08, P09 compositor V3, C11-C freeze manifest |
| Document system | C11DE Documentation Catalog V3; Reorganization Map/Policy/Retention/Supersession V3; Prompt Entrypoints V4 and Smoke18 INDEX 18-12 |

## 6. Gates and open product decisions retained

- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953` remains protected.
- D4.8 R1V V2, Matrix V5, D9.10 V1, P08 and D-only compositor V3 remain protected by their own pins and scopes.
- Smoke18 Challenge D3 V5: BPM/duration/variation decisions and final G5 binding are still separate inputs. No historical default.
- GUI/CLI ya tienen paridad de preparación E1/D9.9; el dispatch físico único aún no está demostrado. `self_test.py` fija explícitamente `renderer_dispatch_invoked=false` y `production_execution=false`.
- No final unified factory run has been accepted; no final Smoke18 G5 output/acceptance follows from G4.
- E7 Matrix101, E8 regression and C11-C cutover remain future milestones.

## 7. Acceptance of this reconciliation

This matrix is the read-order and reuse authority for the first unified-factory implementation slice. If a later source pin changes, inspect only the affected component and downstream consumer. Do not restart the complete historical audit. If a proposed change needs a new renderer, new capture subsystem, new global layout contract or another document-only preparation phase, it fails the focus rule and must be redesigned around the existing C/D/E components.
