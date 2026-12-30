# C11DE — Ruta de cierre Full Smoke18: fábrica C + mejoras D/E, editorial, layout y música

**Fecha de corte:** 30-12-2026  
**Clasificación:** plan técnico/documental; sin instalación de código, runtime, captura, audio, mux ni medios.  
**Checkout autoritativo:** `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`

## 1. Objetivo de producto

Completar Smoke18 como un único flujo coherente de producción con **vídeo, editorial, layout y música**, manteniendo la fábrica C/RAMA C como línea de producción y absorbiendo las mejoras D+E dentro de ella. No se crea una fábrica D+E independiente ni un segundo Producer, renderer, dispatcher o propietario de procesos. E1 continúa como único propietario de lifecycle/proceso.

El conjunto queda anclado a las 18 filas canónicas de Matrix V5: Challenge 6, Loop 6 y Drill 6. Los seis Challenge corresponden a `001, 002, 004, 005, 006, 007`; las seis filas Loop y seis Drill se deben leer literalmente de la matriz canónica vigente, sin inventar alias ni regenerar el conjunto. El plan de vídeo conserva el presupuesto conocido de 10.170 frames: Challenge 1.800, Loop 3.990 y Drill 4.380. Los 306 PNG de review G4 y la revisión humana ya aceptada se preservan; no se regeneran ni revisan de nuevo salvo drift demostrado.

**Estado actual:** D9 real PREPARE_ONLY Loop/Drill E1VP4 PASS; D9 media 0/18; E6 aceptación 0/18; G5 no autorizado; D4.8 V2 BLOCKED; release authority NONE.

## 2. Hitos ya cerrados que no deben repetirse

1. E1VP4 V1.3.2 instalado y verificado estáticamente: 3/3 reemplazos coordinados, 18/18 ADD_ONLY, 4/4 pins protegidos, 37/37 runtime pins, 389 UID sidecars, cero colisiones, AST 12/12.
2. Reconciliación estática viva D9/E1VP4 V2: 123/123 pins, AST 30/30, call graph 6/6; receipt SHA `d699c5f823e2c639512136a19c1cf30944aac0b3794f788b75d48b3f831f6981`.
3. D9 real PREPARE_ONLY Loop/Drill contra E1VP4: cuatro llamadas reales, validación de intención 4/4, paridad GUI/CLI 2/2, 123/123 pins pre/post, cero escrituras y procesos externos, cero medios; receipt SHA `06f4a3fa1aff01a2c50ead7c91ae9a19a784a80c0b2c3f66abaa85cad8fa9f84`.
4. G4: conservar los 306 PNG y su revisión humana ya aceptada; no repetir la adquisición/revisión global.
5. Preservar los WAV Loop/Drill existentes, el linaje musical ya aceptado y las auditorías LSEQ/R1V/L06 que no hayan sufrido drift.

Los cuatro calls D9 son preparadores reales en memoria, no ejecución de entrypoints. El recibo registra 18 módulos del proyecto cargados bajo guardas; `family_adapter_invoked=false`, `gui_entrypoint_executed=false`, `cli_entrypoint_executed=false`, `subprocess_invoked=false`.

## 3. Matriz de vídeo y bloqueos técnicos

### 3.1 Challenge — adquisición visual sin PCM

- El Movie Maker AVI histórico queda descartado para el boundary sin PCM: se observó PCM S16LE 48 kHz estéreo aunque se omitiera `--audio-output`/se pidiera `-NoSound`.
- `-map 0:v:0 -an` en un MP4 final no demuestra que la adquisición fuente fuera PCM-free.
- Candidate preferido para estudio: leer el viewport después de `RenderingServer.frame_post_draw`, sin MovieWriter. Aún no está implementado, integrado con el lifecycle E1, runtime probado ni aprobado.
- Mantener la especificación de adquisición a 60 fps nativos y 3.600 frames Challenge (540×960) hasta cerrar el contrato de cadencia y sincronización. El plan de entrega de 1.800 frames no autoriza por sí solo un muestreo 60→30. `source_index=2*k` continúa sin adoptar: exige decisión de timebase separada y evidencia de fases/umbrales.
- Próxima salida permitida: reconciliación de solo lectura contra `Main.tscn`, `GeneradorMaestro.gd`, el render-loop real, el envelope/intent E1 y el lifecycle D-only; especificar punto de inyección, avance determinista, frame-post-draw, timestamps, formato/stride, fallo y root externo. No crear PNG ni MP4 durante esa fase.

### 3.2 Loop — fuente secuencial y conversión determinista

- Mantener 3.990 frames / 133 s / 720×1280 como objetivo vigente.
- La referencia de viewport aceptada es 504×896 dentro del canvas 720×1280, con bandas de 108 px horizontales y 192 px verticales; no generalizar a otra familia sin validar su contrato.
- Mantener `QImage_SmoothTransformation` donde corresponda a la ruta aceptada.
- Resolver explícitamente el desacople entre la preparación Loop V1.8 y executor V1.7, y cerrar la unión de secuencia completa, colorimetría (range, primaries, transfer, matrix, chroma) y resampler. No aceptar un hash de configuración como prueba de consumo runtime.
- Reutilizar la evidencia musical/WAV y las auditorías LSEQ/R1V/L06 ya aceptadas. No repetirlas salvo drift objetivo.

### 3.3 Drill — writer silencioso dedicado

- Mantener los 4.380 frames de la matriz.
- Diseñar y reconciliar un writer visual silencioso dedicado alrededor del vídeo nativo y la composición D-only; no reutilizar el wrapper E4C A/V mixto.
- Media Foundation / Phase B permanecen rechazados. El route técnico aprobado debe estar basado en Godot + FFmpeg sólo si la política y el manifest de ejecución futuros lo permiten.
- No introducir C++, GDExtension, MSVC, SCons ni `godot-cpp`; no construir un segundo renderizador ni un segundo owner de procesos.
- La siguiente fase es read-only: encontrar preparador, fuente de frames, composición D-only, destino de writer, efecto secundario real y la frontera silenciosa. No escribir ni ejecutar.

## 4. Editorial y layout — integración dentro de C/RAMA C

El objetivo de contenido es disponer de un payload editorial explícito para las 18 filas y variantes aprobadas, consumido por la fábrica C existente con las mejoras D+E. La preparación D9 confirma que existen preparadores reales para Loop/Drill; no acredita el render editorial ni el consumo por el pipeline de producción.

Antes de cualquier composición material:

1. Construir un inventario editorial de 18 filas desde la matriz canónica: título, subtítulo, CTA, locale, variante, ventana temporal, prioridad y estado de revisión. No inventar copy ni rellenar huecos silenciosamente.
2. Reconciliar el modelo editorial universal, el bridge D9, el manifest de editorial review y los contratos de composición con los inputs reales de la fábrica C.
3. Mantener el ownership de campos existente (`HOLD_UNCHANGED`) y las ventanas D9.11 en estado de propuesta/no promoción hasta que la evidencia actual confirme una decisión aprobada. Un candidato de ventana no equivale a renderer input.
4. Leer los pins de fuentes tipográficas y D-policy; no copiar ni sustituir fuentes ni promover políticas por inferencia.
5. Verificar por familia el área segura, anclajes y tipografía. El layout Loop de 720×1280/504×896/108×192 es específico de Loop hasta que se pruebe que el mismo contrato aplica a Challenge y Drill.
6. Producir una especificación de composición C+D+E con una única cadena de lifecycle: resolución editorial → ventana/layout → composición D-only → writer de la familia → receipt. No añadir una rama de producción D+E paralela.

Los 306 PNG aceptados se mantienen como evidencia visual existente. Sólo se permitirá una review dirigida si un cambio de código, política, fuente o payload altera el resultado visual de una fila.

## 5. Música — objetivo de 48 slots A/V y gate G5

El diseño de cierre musical se mantiene en **48 slots A/V**:

- Challenge: 18 slots con el mapping D3 V5 correspondiente.
- Loop: 12 slots con los WAV existentes aceptados.
- Drill: 18 slots con los WAV existentes aceptados.

No se debe generar ningún WAV nuevo: se reutilizan los assets existentes y se verifica su identidad SHA, duración, sample rate, canales, silencios, clipping/loudness y mapping al slot. No crear un nuevo flujo de generación de música para Loop/Drill.

G5 es una fase separada posterior al cierre/revisión de vídeo. Requiere: (a) resolución del bloqueo de autoridad D4.8 V2 mediante una política sucesora aprobada, sin editar/bypassear D4.8 V2; (b) decisión de parámetros musicales que falten; (c) manifest exacto 48-slot con inputs/outputs, WAV SHA, toolchain, argv, cardinalidad, timeout, orden, concurrencia, logs y STOP_FIRST_FAILURE; (d) preflight de sólo lectura; y (e) autorización TEST_ONLY one-shot vinculada a los hashes exactos.

No se infiere autorización G5 de la aprobación de este roadmap, del PASS D9 PREPARE_ONLY ni de autorizaciones antiguas. No ejecutar audio, PCM, FFmpeg/mux ni crear MP4 A/V todavía.

## 6. Secuencia de avance hacia Full Smoke18

| Orden | Fase | Entregable | Gate de salida |
|---:|---|---|---|
| 0 | Archivo de evidencia | Recibo D9 V2 original + sidecar copiados byte a byte a `docs/.../evidence` | SHA igual a `06f4…9f84`; sidecar íntegro |
| 1 | Static live inventory 18/18 | Mapa fuente → preparador E1 → consumidor C/D/E → destino → efectos → owner, por familia | Pins pre/post; sin import ni ejecución; gaps explícitos |
| 2 | Challenge feasibility | Contrato de frame-post-draw y cadencia/timebase; candidato PCM-free | Determinismo de 60 fps y 3.600 frames; sin adopción automática 60→30 |
| 3 | Loop closure | Bind V1.8/V1.7, secuencia completa, colorimetría/resampler | Source/sequence pins y contrato de conversión cerrado |
| 4 | Drill closure | Contrato writer silencioso con composición D-only | Sin Media Foundation ni ruta A/V mixta |
| 5 | Editorial/layout contract | 18 payloads auditables y composición integrada en C/RAMA C | Ownership, field windows, fonts y safe areas reconciliados |
| 6 | Unified D9/H4 manifest proposal | Manifest de 18 filas, 10.170 frames, allowlists y STOP_FIRST_FAILURE | Preflight read-only PASS; aún sin runtime |
| 7 | Visual materialization | Ejecución TEST_ONLY one-shot de vídeo/editorial/layout cuando esté aprobada | 18/18 outputs y receipts; revisión dirigida de cambios visuales |
| 8 | G5 A/V | Integración de los 48 slots con WAV preservados | 48/48 mappings, sincronía/codec/loudness y manifest one-shot aprobado |
| 9 | E6 Smoke18 acceptance | Cierre de aceptación 18/18 con evidencia reproducible | Review humana y checks automáticos PASS; sólo entonces evaluar siguiente gate |

La tabla es orden de dependencia, no autorización de ejecución. Las fases 7–9 requieren aprobaciones independientes y específicas por manifest SHA. El release permanece `NONE` hasta su propia revisión y autorización.

## 7. Próxima ventana — primera tarea exacta

Después de instalar este overlay y archivar el recibo original:

1. Leer este roadmap, Master Handover V108 y el prompt de arranque V325.
2. Leer Matrix V5 vigente y el H4 readiness matrix V2 del 28-12-2026; confirmar la identidad SHA directamente en el checkout, sin copiar hashes de notas antiguas.
3. Preparar una auditoría **read-only** de flujo y pins para las 18 filas, usando la fábrica C/RAMA C y E1 como único owner. Separar visual source, editorial/layout, WAV/mapping, consumidor, writer y runtime effects.
4. Reconciliar de forma focalizada los tres bloqueos familiares (Challenge viewport, Loop executor/colorimetry, Drill silent writer); no volver a ejecutar la prueba dinámica D9 Loop/Drill E1VP4 ni las auditorías ya aceptadas.
5. Emitir una matriz de readiness por fila y un manifest propuesto sin activar ejecución, renderer, audio ni media.

## 8. Invariantes de ejecución

- Checkout activo único: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; no clones ni staging checkout.
- Descargas y extracción de paquetes en `%USERPROFILE%\Downloads`; el ZIP se extrae allí y el instalador ADD_ONLY copia únicamente Markdown/recibos al árbol `docs`.
- No Git/HEAD/status/branch; `COMMITS=OPERATOR_MANAGED`.
- PowerShell 5.1 AST antes de cualquier `.ps1`; Python AST antes de cualquier runner/import de proyecto.
- ADD_ONLY, hashes/sidecars, receipts, idempotencia, path budget ≤220.
- No reemplazar archivos, políticas ni anchors protegidos. No editar `continue.md`.
- Sin C++/GDExtension/MSVC/SCons/godot-cpp; sin Media Foundation/Phase B.
- Sin Godot, FFmpeg, FFprobe, QImage runtime, captura, render, audio, PCM, mux, dispatch, G4/G5 o producción hasta una autorización separada por scope/manifest SHA.
- No regenerar los 306 PNG aceptados ni repetir evidencia G4/LSEQ/WAV/Drill sin drift demostrable.
- `D4.8=BLOCKED`, `G5=NOT_AUTHORIZED`, `D9_MEDIA=0/18`, `E6=0/18`, `release_authority=NONE`.
