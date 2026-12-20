# C11-D/E — hito de recuperación de arquitectura y foco de fábrica V2

**Fecha:** 20-12-2026  
**Estado:** `H1_V1_WITHDRAWN; H1_V2_STAGING_VALIDATED; DOCUMENTATION_ONLY_OVERLAY_PREPARED; RUNTIME_HELD`  
**Autoridad:** este hito desarrolla el V1 instalado el 19-12-2026. No sustituye C11-C, no altera C11-C freeze y no concede autorización de runtime.

## 1. Misión fijada por el operador

La factoría final es **C enriquecida con D+E**. La tarea no es sustituir C por una nueva factoría ni construir otro renderer, otro capturador o un segundo pipeline. La tarea es incorporar a la factoría C existente las capas más avanzadas de solicitud editorial, layout/presentación y música que ya se desarrollaron y aceptaron dentro de D+E, conservando el backend productivo por familia.

- **C conserva el chasis:** mecánica y generación, `Main.tscn`, Godot Movie Maker, launchers, gestión de procesos, FFmpeg, FFprobe, productos, logs y validación física.
- **D conserva la capa avanzada:** solicitud canónica, valores editoriales efectivos, perfiles, layout/presentación y D3 según el contrato musical de cada familia.
- **E proporciona una sola factoría normalizada:** GUI/CLI, orquestación, adaptadores por familia, ciclo de vida de trabajo, entrega y receipt común.

La normalización no significa homogeneizar los renderers ni eliminar las diferencias de geometría, timebase, composición o música de Challenge, Loop y Drill.

C11-C 2.19.12 sigue siendo la autoridad de producción hasta que Smoke18, Matrix101, E8 y el cutover formal estén cerrados. No se toca su manifiesto congelado, mecánicas, generadores, RNG, timelines, audio core ni definiciones canónicas protegidas.

## 2. Estado reconciliado

### 2.1 Hito documental V1 y CHVIS212

El operador confirmó la instalación ADD_ONLY del hito documental C11DE V1: nueve documentos añadidos, receipt instalado y segunda aplicación idempotente. También confirmó CHVIS212 en Windows: PowerShell 5.1 AST PASS, 12 archivos añadidos, una referencia idéntica, segunda aplicación 13/13 idéntica, 29/29 pruebas Python, Challenge definitions 6/6, envelopes/sidecars 18/18, matriz 18/18 y 10.170 frames; `PrepareOnly` generó cuatro archivos de metadata sin medios ni invocaciones de runtime.

### 2.2 Smoke18

- Smoke18 conserva 18 filas: seis Challenge, seis Loop y seis Drill; objetivo D9: 10.170 frames de entrega.
- El resultado G4 y las 306 PNG de revisión ya aceptadas se conservan. No deben regenerarse ni reabrirse si sus fuentes y hashes siguen iguales.
- E4A, E4B, E4C y E5 se reutilizan exclusivamente en sus alcances aceptados. Sus pruebas no se repiten por defecto.
- E6 A/V global sigue en `0/18` aceptadas; `release_authority=NONE`.
- E1 continúa `PREPARE_ONLY`; los family adapters siguen `NOT_CONNECTED_E1`. La paridad de preparación GUI/CLI no demuestra dispatch físico.

### 2.3 H1 V1 retirado

H1 V1 no se instaló y queda retirado. Su revisión detectó: constantes de identidad del runner sin declarar, contrato de excepción E1 incoherente, prueba FFmpeg excesivamente literal y duplicación del proceso de captura/finalización C en un segundo runner. No debe aplicarse ni repararse incrementalmente.

## 3. Evidencia y decisión técnica H1 V2

### 3.1 C es el launcher físico que debemos reutilizar

El launcher original es `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1`, SHA-256 `c3fed414912f50efed1687e258c48c5e85c08989a473ed12c38dc9784db171d5`. Su contenido está protegido por el manifiesto C11-C. El comando usa `Main.tscn`, Godot Movie Maker (`--write-movie`), `--fixed-fps 60`, `--quit-after` con el número exacto de frames, configuración efectiva y control de proceso/diagnósticos ya existentes.

No se modifica el launcher original. Como el script congelado no tiene parámetro para el envelope D, H1 V2 genera bajo `artifacts/tests/...` un **derivado temporal y determinista del propio launcher C**. El derivado parte de los bytes exactos del original y aplica once transformaciones ancladas: binding del envelope y autorización, raíz de proyecto, pins, timebase de entrega, selección par de frames, QC de audio/pixel range y metadata de salida. El derivado conserva las funciones, quoting, aislamiento de viewport, creación de proceso, captura, FFmpeg, FFprobe, logs y receipts de C. No queda un segundo launcher persistente en `tools/` ni se altera el original.

### 3.2 Cadena de vídeo exacta

1. E1 prepara la solicitud D9.9 en modo `REVIEW`, con `audio_enabled=false` y perfil `REVIEW_720`.
2. El builder E4A.6 genera el envelope D para uno de los seis selectores Challenge Smoke18.
3. Godot se ejecuta con el launcher C derivado, `Main.tscn`, Movie Maker y timebase de origen 60 fps. El argumento `--c11e-editorial-envelope=<ruta>` llega al consumidor D existente.
4. El AVI temporal se procesa dentro del mismo runner derivado con FFmpeg. La selección es exactamente `source_index=2*output_index`, implementada mediante `select=not(mod(n\\,2))` y `setpts=N/(30*TB)`, y se entrega a 30 fps.
5. El producto final es H.264 High, 720×1280, `yuv420p`, rango TV, duración conservada, la mitad de frames del origen y cero streams de audio. El runner añade la comprobación explícita de cero audio cuando se solicita `-NoSound`.

El Movie Maker puede incluir PCM en el AVI temporal, como ya se observó en E4A.6. Eso no exige reemplazar Movie Maker ni generar una secuencia PNG: la ruta de review no mapea el audio (`-map 0:v:0 -an`) y FFprobe exige cero streams de audio en el MP4 final. El MP4 D9 se codifica directamente desde el AVI dentro de la cadena derivada; no se encadena un segundo MP4 intermedio ni un segundo encode.

### 3.3 Consumer y alcance editorial que sí están probados

H1 V2 conserva el `C11EChallengeLiveEditorialConsumer.gd` existente, conectado a `GeneradorMaestro.gd` después del binder nativo de C. El builder E4A.6 se generaliza desde CH004 a los seis selectores actuales, manteniendo su schema, política y layout D1.5.

Alcance visual real y no sobredimensionado:

- `title`, `subtitle` y `call_to_action`: listos para el consumer de la ruta aprobada.
- `player_name` y `challenge_label`: siguen `BLOCKED_GEOMETRY_UNRESOLVED`; no se dibujan.
- `language`: metadata-only.

`C11EChallengeVisualPixelSeamConsumer.gd` y la ruta CHVIS197 son TEST_ONLY. No se promueven ni se insertan en la factoría productiva. La evidencia G4 se conserva como revisión, no como permiso para cambiar la política de layout.

### 3.4 Reconciliación temporal de los seis selectores

| Challenge | Origen 60 fps | Entrega 30 fps |
|---|---:|---:|
| CHALLENGE_001 | 540 | 270 |
| CHALLENGE_002 | 600 | 300 |
| CHALLENGE_004 | 900 | 450 |
| CHALLENGE_005 | 420 | 210 |
| CHALLENGE_006 | 540 | 270 |
| CHALLENGE_007 | 600 | 300 |
| **Total** | **3.600** | **1.800** |

Los seis envelopes verificados tienen timebase de 60 fps y todos los límites de fase son pares. Por ello la selección par preserva las fronteras temporales. La regla es Challenge-only; no se generaliza a Loop ni Drill.

### 3.5 Música y semillas

`gameplay_seed` y `music_seed` permanecen independientes. H1 V2 conserva `music_seed` en la identidad E1/envelope pero no ejecuta D3 ni audio. Challenge continuará utilizando D3 V5 cuando estén cerrados sus parámetros; Loop y Drill conservan `FAMILY_MUSIC_V4` mientras su contrato siga vigente. No se crea un contrato musical universal.

## 4. Pruebas focalizadas realizadas en staging

Contra el snapshot aislado del 18-12-2026:

- H1 V2: 15/15 pruebas Python PASS.
- Regresión del builder/consumer E4A.6 existente: 17/17 PASS.
- `ValidateOnly` E1/envelope/launcher: seis selectores PASS, con sus recuentos exactos de 60→30 fps.
- Se comprobaron los pins del launcher C, C11-C freeze, `GeneradorMaestro.gd`, `Main.tscn`, consumer, adapter de presentación, shared layer, política E4A y contrato D1.5.
- El launcher C original conserva exactamente su SHA. No se invocaron Godot, FFmpeg, FFprobe, D3, audio ni mux.

Entorno de staging: Python 3.13.5. No hay PowerShell en el entorno de construcción; el AST nativo PowerShell 5.1 del instalador y del launcher derivado se debe comprobar en Windows antes de cualquier autorización operativa. Esto no se declara PASS.

El paquete de código H1 V2 está separado del overlay documental. Su `PrepareOnly` generará catorce archivos de metadata, incluido el derivado C y una plantilla de autorización marcada `NOT_APPROVED`. El derivado exige un archivo de autorización SHA-bound con `APPROVED_BY_OPERATOR`, identidad exacta y scopes `GODOT_MOVIE_MAKER`, `FFMPEG_FINAL_VIDEO` y `FFPROBE_FINAL_QC`. No se crea esa autorización en este hito.

## 5. Orden de finalización sin bucle de pruebas

1. Instalar este overlay documental ADD_ONLY, sin código fuente.
2. Instalar H1 V2 code overlay separado; validar source pins y preimage exacto del builder.
3. Ejecutar una sola vez: 15 pruebas H1 V2, 17 pruebas E4A.6 existentes, `ValidateOnly` seis selectores, `PrepareOnly` del canary CH004 y AST PowerShell 5.1 del launcher derivado. No repetir pruebas de C que no han cambiado.
4. Revisar la línea de diferencias de once anclas. No ejecutar el derivado: el runtime sigue retenido.
5. Si los resultados de Windows son correctos, solicitar una autorización operativa única y concreta para el canary CH004. Esa ejecución validará captura real C, consumer D, conversión 60→30 y MP4 final con FFprobe. No se ejecutan seis canaries adicionales.
6. Con el canary cerrado, conectar GUI y CLI al mismo dispatcher E1 y reutilizar los adapters C de Loop y Drill, sus consumers y compositores existentes. No reimplementar P09/QImage ni las rutas aceptadas E4B/E4C.
7. Conectar D3 y mux por familia con semillas independientes y una única matriz A/B/C de determinismo. Después ejecutar el Smoke18 físico final de 18 filas, preservar las 306 PNG, completar QA/receipts y revisión humana.
8. Solo después: E7 Matrix101 (99 filas provisionales hasta resolver CH008/009), E8 regresión C→C+D+E y decisión formal de cutover.

Regla anti-bucle: cada suite aceptada se repite solo si el source pin que cubre cambia o si el gate correspondiente falla. Cada fallo se corrige por causa raíz, se conserva su log y no se reejecuta una autorización one-shot consumida.

## 6. Inmutables y exclusiones

- C11-C freeze manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- Matrix V5: `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`.
- D9.10: `af0afedf24589c95fd423c7acec1f959b30de3ac4e3d818dc5b8ee264b39a11f`.
- P09 QImage V3: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- El launcher C original, `GeneradorMaestro.gd`, `Main.tscn` y los consumers aceptados se verifican por SHA; no se sobrescriben.
- No CHVIS213, no capturador PNG completo, no Media Foundation, no Phase B, no regeneración G4/306 PNG.
- No runtime Godot/FFmpeg/FFprobe/D3/audio/mux/dispatch sin autorización exacta separada.
- Este milestone no modifica `AGENTS.md`, ningún archivo de reglas externo ni ningún documento de configuración ajeno al proyecto.

**Cierre:** el foco vuelve a ser una sola factoría C enriquecida con D+E. H1 V2 entrega el puente Challenge más pequeño que conserva el launcher C y el consumidor editorial D existente. El resto del trabajo es dispatch/GUI-CLI, adapters de Loop/Drill, música y terminar Smoke18; no una nueva infraestructura de captura.
