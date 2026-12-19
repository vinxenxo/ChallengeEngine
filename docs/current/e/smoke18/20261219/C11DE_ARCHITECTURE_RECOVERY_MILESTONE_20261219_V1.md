# C11-D/E — hito de recuperación de arquitectura y foco de fábrica V1

**Fecha:** 19-12-2026  
**Estado:** `DOCUMENTARY_MILESTONE_COMPLETE; IMPLEMENTATION_SCOPE_RECONCILED; NO_SOURCE_PATCH_APPLIED`  
**Autoridad:** este hito redefine el orden de ingeniería y la interpretación de la documentación anterior. No modifica contratos protegidos, medios, código ni recibos históricos.

## 1. Directiva del operador — misión fijada

La factoría final no se construye sustituyendo C por otra factoría D+E. Se construye **actualizando la factoría C existente con las capas de presentación, editorial, layout y música desarrolladas durante D+E**, para que Challenge, Visual Loop y Visual Drill se produzcan desde una única factoría normalizada.

La división de responsabilidades queda fijada:

- **C aporta el chasis productivo:** generadores y mecánicas, lanzamiento real de Godot, captura de vídeo, launchers por familia, FFmpeg, FFprobe, gestión de procesos, productos, logs y validación de entrega.
- **D aporta la capa avanzada:** solicitud canónica, resolución editorial, perfiles, layout/presentación y motor musical D3 donde exista un contrato de familia válido.
- **E integra ambas capas:** una entrada compartida GUI/CLI, adaptación por familia, composición editorial/layout, música y entrega audiovisual con una única trazabilidad.

La normalización significa una experiencia de fábrica, una semántica de solicitud, una gestión común de trabajos y una entrega verificable. **No significa forzar a las tres familias a utilizar el mismo renderer, el mismo binder, las mismas coordenadas o un único perfil musical.** Cada familia conserva su consumidor visual y sus características nativas.

C11-C sigue siendo la autoridad productiva hasta completar la integración, la regresión comparativa y el cutover formal. Este hito no autoriza release ni retirada de C.

## 2. Baseline y alcance documental

### 2.1 Baseline reconciliado

Snapshot completo empleado para la inspección de código y documentación:

- Archivo: `ChallengeEngineV01_STATELESS_AI_WORK_20261218_221601_192_218cf029.zip`
- SHA-256: `ad70d3e47d07e2fe701154d2a30e4441eb9e9fe55239e03b156bfda7e5b91f7e`
- Tamaño: 76.661.427 bytes.
- Inventario: 31.797 archivos extraídos para la inspección aislada.
- CRC del ZIP: PASS.

El snapshot se utilizó como referencia de lectura; **no se extrajo sobre el checkout activo**. La instalación de CHVIS212 y sus resultados posteriores se toman de la salida PowerShell comunicada por el operador, no se atribuyen al contenido del snapshot.

CHVIS212: el operador confirmó PS 5.1 AST PASS, ValidateOnly PASS, Apply 12 archivos, segunda aplicación idempotente 13/13, 29/29 pruebas Python, ValidateOnly 18/18 y 10.170 frames, y PrepareOnly con cuatro archivos metadata, cero medios y cero invocaciones de runtime.

CHVIS213 se propuso como capturador completo PNG/PCM-free separado. **No forma parte de la arquitectura aprobada en este hito y no debe instalarse ni utilizarse como ruta productiva.** La ruta de producción que debe prevalecer es la de C.

### 2.2 Documentación revisada y método

La revisión combinó:

1. El catálogo combinado C11-D/E V3 de 29-11-2026: 2.719 entradas (1.049 CURRENT_E, 575 CURRENT_D, 388 HISTORY_E, 347 PROMPTS, 153 HISTORY_MASTER_PROMPTS, 116 MASTER_PROMPTS y 91 HISTORY_D).
2. Los documentos Start Here, Reorganization Policy, Reorg Handover, Retention Register, Supersession y Reorganization Map V3. Su regla crítica es que el catálogo solo navega, la reorganización mueve archivos byte-for-byte y `successor_path` es una pista de lectura: **mover un archivo a HISTORY no demuestra por sí solo que su contenido haya quedado semánticamente supersedido**. La autoridad debe resolverse por el contenido, la relación de evidencia, el estado del código y los recibos posteriores; no por la ruta o el número de versión.
3. Los puntos de entrada actuales: C11E Program Charter V3, Product Scope Presentation/Editorial/Music V1, C11-D Render Integration Read Order V3, Active Checkout Analysis, el call graph de C11C, los launchers reales y la GUI/servicio/CLI de Producer.
4. La cadena de familia E4A (Challenge), E4B (Loop), E4C (Drill), E3/D3 (música), D9.9/D9.10, P08 y P09.
5. El índice Smoke18 del 18-12-2026, Master Handover V66, Continuation V60, First Prompt V52, Next Window Start V292, Phase State V10, Evidence Ledger V31, Lessons Learned/RCA V1, G4 closeout y roadmap V175.
6. Antecedentes históricos necesarios para establecer el comportamiento físico: E4A.6 runtime closeout, E4A.6 pixel postmortem, E4A.7 A/V test-only, E5 cross-family closeout, Loop R1V/Loop22 y la ejecución/consumidor de Drill.

Se inventarió el corpus completo de 2.719 referencias y se siguió la política de retención/supersesión. Se leyeron los documentos canónicos de misión, alcance, call graph, E4A/E4B/E4C/E5, D3/D9 y Smoke18, además de los antecedentes históricos que determinan cada ruta. No afirmo haber releído línea por línea cada copia histórica duplicada: la selección se hizo por contenido y cadena de evidencia, no por una regla automática de ubicación/versionado. Los documentos del nuevo directorio `20261219` son el punto de entrada operativo de este hito.

## 3. La factoría C que hay que conservar

### 3.1 Call graph real de GUI

El `main.py` actual usa `QProcess` y conserva los canales stdout/stderr, el código de salida y la cola de trabajo. Los métodos de ejecución observados son:

- Challenge: `MainWindow._run_challenge_job()` → `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1`.
- Visual Drill: `MainWindow._run_content_job()` → `c11c-suite/c11c-producer/run_visual_drill_production.ps1`.
- Visual Loop y el resto de contenido visual no Drill: `MainWindow._run_content_job()` → `tools/prototypes/c11c_bulk/run_c11c_production.ps1`.

Estos tres launchers son los backends C existentes. Deben reutilizarse; no se construye un segundo renderer para sustituirlos.

### 3.2 Lanzamiento físico Challenge

`run_c11c_challenge_production.ps1` deriva el número de frames de las fases declarativas y prepara una definición efectiva por trabajo. El patrón real de Godot es:

```powershell
$godotArgs = @(
    '--path', $ProjectRoot,
    '--scene', 'Main.tscn',
    '--write-movie', $avi,
    '--fixed-fps', ([string]$fps),
    '--quit-after', ([string]$frames),
    '--',
    ('--config={0}' -f $request)
)
```

El launcher crea el proceso con `System.Diagnostics.ProcessStartInfo`, redirige stdout/stderr, preserva UTF-8 y guarda `godot_command.txt`. Después exige código de salida cero, marcadores de Movie Maker, archivo AVI presente y FFprobe de fuente con dimensiones, FPS y número de frames esperados.

En modo silencioso, la ruta de entrega utiliza FFmpeg con `-map 0:v:0 -an`. Esa es la separación correcta entre fuente temporal y producto silencioso. El AVI temporal puede contener un stream PCM generado por Movie Maker; eso no obliga a cambiar el capturador si el producto final descarta el audio y FFprobe confirma cero streams de audio.

### 3.3 Qué demostró el antecedente PCM

E4A.6 ejecutó el root Challenge con `audio_enabled=false` y sin `--audio-output`; el AVI de Movie Maker aun así incluyó PCM S16LE estéreo a 48 kHz. La postproducción eliminó ese stream del derivado visual mediante `-map 0:v:0 -an`. La evidencia de postproceso obtuvo H.264 High, 720×1280, 30 fps, 450 frames, 15 s, `yuv420p/tv` y cero streams de audio.

Conclusión: el problema detectado es del contenedor intermedio de Movie Maker, no una razón para reemplazar el pipeline C por 3.600 archivos PNG. En una entrega `NoSound`, lo que debe comprobarse es el MP4 final. Para una entrega con música, el audio autorizado se añade como stream separado después del vídeo silencioso.


### 3.4 Pruebas que ya protegían la factoría C

La factoría C no dependía únicamente de documentos de diseño. El checkout conserva pruebas de contrato y runners operativos que deben seguir siendo la referencia de regresión:

- `c11c-suite/c11c-producer/self_test.py`: compila/verifica módulos del Producer, perfiles, schema y `BUILD_MANIFEST`; además afirma que el servicio E1 es compartido pero todavía `renderer_input_emitted=false`, `renderer_dispatch_invoked=false`, `production_execution=false` y `media_created=false`.
- `c11c-suite/c11c-producer/test_producer_gui_contract.py`: usa AST para verificar la GUI `MainWindow`, callbacks Qt, `QProcess`, rutas de familia, D9.9, bridge, E1 GUI/CLI planning parity, y que no se pierdan los jobs pendientes en errores por semilla.
- `c11c-suite/c11c-test/test_powershell_parse.py` y `test_d9_test_integration.py`: verifican parsing PowerShell y paridad de la superficie de pruebas.
- `tests/C11CVisualDrillMovieCaptureContractTest.gd`: exige AVI temporal, `--write-movie`, el lanzamiento probado de Movie Maker, `--path .`, espera a fichero estable y conversión con `-i $avi -an`; prohíbe OGV y conservar AVI como producto.
- Las pruebas complementarias `tests/C11CVisualDrillSocialDeliveryContractTest.gd`, `C11CVisualDrillEndCTAContractTest.gd`, `C11CVisualDrillCountdownContractTest.gd`, `C11CVisualDrillTypographyContractTest.gd`, `C11CVisualDrillSeedVariationContractTest.gd` y `C11CVisualDrillReviewEnvelopePathContractTest.gd` preservan entrega social, CTA, countdown, tipografía, seeds y envelope.
- Los runners operativos de `c11c-suite/c11c-test/` —`run_c11c_one_video_each_type.bat`, `run_c11c_challenge_family_smoke.bat/.ps1`, `run_c11c_family_coverage_smoke.bat`, `run_c11c_complete_video_review.bat` y `run_c11c_acceptance.bat`— son rutas de comprobación física de C. No se repiten ahora como diagnóstico genérico; se incorporan a la regresión E8 cuando la integración esté lista.

La conclusión importante del test del Producer es doble: GUI/CLI ya tienen paridad de **preparación E1**, pero el propio test fija explícitamente que no hay dispatch físico E1. Las pantallas de producción conservan los launchers C por familia. El hueco es el dispatch integrado, no la ausencia de solicitudes o pruebas contractuales.

### 3.5 Precaución de propiedad sobre `main.py`

El manifiesto congelado C11-C sigue teniendo su SHA original `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`. Ese manifiesto enumera `c11c-suite/c11c-producer/main.py` con su identidad histórica de 66.432 bytes / SHA `b975d1d9158c113c89a7ed8a91245cb0d6a553531b0df2b3c36869730f572c49`. El snapshot del 18-12 contiene un postimage de `main.py` de 125.111 bytes / SHA `86eeca0c3fc37105c1202295db3f27e6dc249f4eafdcb48c5709cd2d76164393`, que incluye la superficie de trabajo C11-E actual.

No se debe restaurar `main.py` al SHA del manifiesto ni sobrescribirlo. Antes de tocar el punto GUI se debe identificar el segmento E ya añadido y limitar el cambio al callsite/orquestación E. El hito no autoriza a alterar el código C congelado ni a perder las extensiones E actuales.

## 4. Qué ha aportado D+E y qué está realmente demostrado

### 4.1 Capa Challenge

Challenge continúa utilizando la mecánica y el render nativo de C. La revisión corrige una posible interpretación incompleta del resumen inicial: **la capa D Challenge no está ausente ni necesita diseñarse de cero**. E4A.6 ya validó el consumidor vivo, E4A.7 produjo una prueba A/V física test-only y E5 la aceptó junto con editorial y layout. Lo pendiente es conectar ese trabajo existente a la entrada/dispatch normalizado de la fábrica y llevar la cobertura al alcance Smoke18, conservando el backend Challenge C. D+E ya construyó un consumidor editorial Challenge específico:

- `tools/c11d/d9/C11EChallengeLiveEditorialConsumer.gd`.
- `tools/c11d/d9/c11e_challenge_editorial_presentation_adapter.gd`.
- Integración de consumidor en el root Challenge después de los bindings nativos.
- Allowlist de seis campos: `title`, `subtitle`, `call_to_action`, `language`, `player_name`, `challenge_label`.
- `title`/`subtitle` ocupan el ámbito HEADER; CTA ocupa FOOTER; `language` es metadata-only. `player_name` y `challenge_label` siguen bloqueados para dibujo mientras su geometría no esté aprobada.
- Los intervalos de fase de duración cero se suprimen intencionadamente; no se migran a GAME.

La revisión G4 de Smoke18 ya reutilizó 18 invocaciones Challenge existentes, 117 pares de muestra y 234 PNG. Además, E5 cerró A/V físico y aceptación del representante Challenge `parking_v2/CHALLENGE_004` en E4A.7: vídeo, audio, editorial, música y layout aceptados por el operador. Esto prueba que la capa D Challenge no debe diseñarse de cero; falta conectarla al nuevo dispatch normalizado y ampliar la evidencia del alcance Smoke18. No debe repetirse G4 ni generarse otra captura de prueba solo para redescubrir lo aceptado.

La integración pendiente para la factoría es transportar la solicitud editorial D/E desde la entrada canónica hasta ese consumidor dentro de la ejecución C, y conservar la misma cadena de Movie Maker → FFmpeg → FFprobe.

### 4.2 Capa Loop

La ruta Loop tiene un contrato propio:

- `LSEQ_DIRECT_CAPTURE` y `source_frames` son la fuente visual canónica; no se usa un MP4 histórico ni `composited_frames` como entrada alternativa.
- Smoke18: seis filas, 3.990 frames y 18 PNG de revisión.
- Canvas 720×1280; fuente 504×896 en (108,192); bandas superior/inferior de 720×192; contain uniforme 0,7; `QImage_SmoothTransformation`; sin crop, stretch, reordenación o resampling temporal.
- P08/D9.10 definen el mapping editorial aprobado para las seis filas del alcance Smoke18.
- Colorimetría y color de texto permanecen `UNDECLARED`; no inferir transformaciones.

La cualificación A/V nativa E4B Loop22 cerró 44/44 salidas (22/22 parejas A/B), 25/25 tests enfocados y revisión visual/audio humana aceptada. R1V aporta además cinco selectores piloto. Es evidencia de fuente/familia y música, no prueba de que el consumidor de píxeles D estuviera universalmente conectado al shared service: el review E4B V3 declaraba `PASS_TEST_ONLY_SHARED_SERVICE_PREPARATION` y `no request-scoped payload rendered`. La composición P09 QImage D-only V3 posterior aporta el cierre visual G4 Smoke18 de seis filas/3.990 frames. Ambas evidencias son complementarias y no se deben confundir.

La composición P09 QImage D-only V3 es el consumidor que debe reutilizarse para este alcance. No se debe reabrir el diseño de bandas ni reconstruir la secuencia LSEQ.

### 4.3 Capa Drill

La ruta Drill conserva su fuente y su composición específicas:

- La adquisición usa Godot y el launcher C11-C existente.
- La lectura visual en la fase de composición utiliza FFmpeg vídeo-only (`0:v:0`, `-an -sn -dn`) y RGB24 por stdout/pipe hacia QImage.
- Smoke18: seis filas, 4.380 composiciones y 54 PNG de revisión.
- Se preserva el frame nativo 720×1280 y sus regiones header/body/footer. PRE_ROLL solo puede reemplazar la máscara reservada; GAME usa overlays aditivos; END_CTA es passthrough y DONE no tiene frame.
- El contrato R6 gobierna roles/paleta; falla ante ambigüedad u oclusión. No introducir Media Foundation ni Phase B.

La cualificación E4C V59 cerró el matrix completo de Drill: 20/20 selectores aprobados (Tracking, Pursuit, Saccade y Peripheral Scan, cinco tiers por familia). Cada perfil mantiene su música de familia —`FLOWING_VECTOR`, `ORGANIC_BLOOM`, `CIRCUIT_PULSE`, `ORBITAL_RITUAL`— y contrato A/B/A-C de identidad de streams, FFprobe, AAC-LC estéreo 48 kHz y cero drift A/V. El cierre E4C 20/20 es diferente del smoke visual G4 Drill (seis filas / 4.380 composiciones); deben reutilizarse ambos recibos sin reejecutar sus suites.

La composición D-only de Drill se reutiliza; no se vuelve a crear un capturador PNG ni un compositor nuevo.

### 4.4 Editorial y layout: una semántica, adaptadores por familia

E5 cerró tres representantes A/V físicos (Challenge CH004, Loop radial_bloom, Drill tracking/tier-2) con aceptación explícita de vídeo, audio, editorial, música y layout. También cerró tres pruebas visibles del Producer Qt. Su canary GUI/CLI contenía 12 pares semánticos, 24 filas de servicio, A/B determinista, C como cambio solo de `music_seed`, D como cambio solo de gameplay seed y tres bindings de perfil musical. Sin embargo, toda esa integración E5 seguía `PREPARE_ONLY`: `family_adapter=NOT_CONNECTED_E1`, renderer input/dispatch false, producción/media false. Esta combinación es la evidencia más clara de que las capas se han demostrado por separado en las tres familias, pero no se han unificado todavía como ruta física de fábrica.

El modelo canónico comparte la intención editorial, no los slots físicos:

- Challenge tiene seis claves canónicas y su consumer y time windows propios.
- Loop y Drill tienen cuatro claves (`title`, `subtitle`, `call_to_action`, `language`) y reglas temporales/geométricas diferentes.
- Valores desconocidos, bloqueados o vacíos no se promueven a texto visible por fallback.
- `language` permanece metadata-only.
- No se copian las bandas de Loop a Challenge ni la composición PRE_ROLL/GAME/END_CTA de Drill a las otras familias.

El D9.10 existente es bridge/semántica y la extensión Smoke18 D-only contiene mapping por fila. No se debe convertir la identidad común en un binder universal que ignore las diferencias de familia.

### 4.5 Música: reutilizar rutas probadas, no imponer un motor sin perfiles

La música ya tiene separación de dominios: `request.seed` pertenece al gameplay; `request.music_seed` pertenece a música. A/B repite la semilla musical; C cambia solo esa semilla.

- Challenge: D3 V5 + perfil `challenge_8bit_v1` + D3.3 mastering tiene un antecedente físico A/B/C E4A.7 test-only, con vídeo idéntico y audio diferente cuando cambia `music_seed`.
- En el estado Smoke18 vigente, `tempo_bpm` y `duration_seconds` permanecen `null` para los seis selectores Challenge. Los valores históricos 104 BPM/4 s o el piloto CH004 no son defaults de producto.
- Loop y Drill están fijados por sus rutas de familia `FAMILY_MUSIC_V4` y sus perfiles. E1 documenta `PROTECTED_FAMILY_NOT_REWIRED`; no se debe sustituirlas silenciosamente por el perfil D3 de Challenge.

La futura fábrica tendrá una sola interfaz/recibo musical y un único control de semillas/QA, pero mantendrá proveedores por familia hasta que existan perfiles, compatibilidad y aceptación para una migración global. La integración de D3 V5 en Challenge no autoriza a generalizar su perfil a Loop/Drill.

## 5. El hueco real: orquestación común y dispatch

La implementación actual contiene gran parte de los componentes, pero no está normalizada como una fábrica de extremo a extremo:

- `c11c-suite/c11c-producer/c11e_production_service.py` prepara el intent E1 compartido y resuelve D9.9; los límites Loop/Drill producen contratos de preparación. El propio servicio declara que no despacha runners, no invoca Godot/FFmpeg y no crea medios.
- `c11e_production_cli.py` presenta E1 como preparación. Su `--execute-drill-av` es una ruta acotada de cualificación Drill, no el dispatch universal de los tres tipos.
- La GUI de producción sigue lanzando directamente los tres launchers C por sus ramas de familia. El formulario/plan D9.9 y el servicio E1 aún no son el único camino físico que comparten GUI y CLI.

Por eso el siguiente trabajo no es un nuevo capturador ni otro preflight. Es **conectar el servicio canónico y las capas D/E a los launchers C existentes mediante un único orchestrator/dispatcher E, con adaptadores específicos para Challenge, Loop y Drill**.

## 6. Arquitectura objetivo normalizada

```text
Producer GUI ─┐
              ├──> UN ÚNICO SERVICIO / ORCHESTRATOR DE FÁBRICA
Producer CLI ─┘        │
                       ├─ D9.9: request canónico, identidad, semillas, perfil
                       ├─ D9.10/E: valores editoriales efectivos + policy/layout
                       ├─ family adapter (no renderer nuevo)
                       │    ├─ Challenge: launcher C + Godot Movie Maker
                       │    │              + ChallengeLiveEditorialConsumer
                       │    ├─ Loop: launcher C + LSEQ_DIRECT_CAPTURE
                       │    │         + compositor D-only QImage
                       │    └─ Drill: launcher C/Godot + decode FFmpeg video-only
                       │              + compositor D-only QImage
                       ├─ music provider por familia (semillas separadas)
                       ├─ FFmpeg: encode/mux de entrega
                       └─ FFprobe + receipt común + revisión
```

La factoría tendrá una sola superficie GUI/CLI y un único ciclo de vida de solicitud/trabajo/recibo. Mantendrá tres family adapters internos porque las fuentes, timings y layouts difieren. El motor de juego y los launchers C no se replican.

## 7. Decisiones de diseño para evitar otro agujero de conejo

1. No desarrollar `Image.save_png()` como sustituto del Movie Maker. Ese camino se rechaza para adquisición productiva Challenge.
2. No añadir una segunda secuencia de captura por familia. Se reutilizan las fuentes y evidencias G4 aceptadas.
3. No crear un renderer D genérico, otro producer, un sexto módulo, ni una segunda implementación GUI/CLI.
4. No extender el servicio E1 plan-only llamándolo dispatcher. Añadir la capa E de dispatch explícitamente, usando sus validaciones y resultados semánticos existentes.
5. No obligar a los tres consumers a tener las mismas regiones, ventanas temporales o formatos de fuente.
6. No volver a abrir auditorías/one-shots aceptados cuando sus hashes y artefactos no han cambiado.
7. No convertir la presencia de JSON/hash/preflight en prueba de consumo visual. La aceptación productiva requiere MP4 físico y FFprobe.
8. No fijar BPM, duración musical, perfiles o timebase mediante defaults históricos.
9. No tocar C11-C core, generadores, mecánicas, simulación, RNG, timelines o artefactos congelados; el trabajo nuevo debe permanecer en la capa E/D autorizada.
10. No ejecutar capturas, Godot, FFmpeg, FFprobe, D3, audio, mux ni dispatch mientras el siguiente paso sea documental/estático. La ejecución física se solicitará como one-shot de alcance concreto, no como permiso implícito.

## 8. Resultado de este hito

- La misión de producto queda corregida y documentada.
- La arquitectura C real queda identificada y preservada.
- Las contribuciones reutilizables D+E quedan clasificadas por familia.
- Los componentes `PREPARE_ONLY` se distinguen de los ejecutores físicos.
- CHVIS213 queda fuera de la ruta.
- El siguiente trabajo de ingeniería queda reducido a una integración de fábrica real, sin otra fase documental de auditoría.

**Estado final del hito:** `PASS_DOCUMENTARY_ARCHITECTURE_RECOVERY`. No implica `FACTORY_IMPLEMENTATION_PASS`, `SMOKE18_G5_PASS`, `E7_PASS`, `E8_PASS` ni cutover.
