# C11-D+E — Corrección de arquitectura: una sola factoría, sin compilación nativa

**Fecha:** 24-12-2026  
**Estado:** corrección documental propuesta; no concede autoridad de ejecución.  
**Baseline histórico inspeccionado:** snapshot 23-12-2026 SHA-256 `e90db9a72e655711c0902a35888e8c1fc5e84dfcb41921c53744ab61974fb0fc`.

## 1. Decisión corregida

D+E debe convertirse en la siguiente factoría audiovisual **ampliando la factoría C11-C existente**. No debe convertirse en una factoría paralela ni obligar a compilar C++.

Además, el snapshot ya contiene un precedente de encoding por pipe: `tools/c11d/d9/c11e_e4c_drill_execution.py` (53.851 bytes, SHA-256 `b7cbf7bd97f76f4c2e339840fc694d3f5b0e50186ba2456e45ff00e585751abe`) abre FFmpeg decoder stdout y FFmpeg encoder stdin `rawvideo`, compone con QImage y escribe únicamente bytes de imagen al encoder. Su flujo completo es A/V y está prohibido como entrypoint D9; sin embargo, demuestra que el sink de vídeo silencioso puede implementarse con Python/PySide6 + FFmpeg, sin C++ ni GDExtension. La ruta correcta es aislar/reutilizar la primitiva visual, no invocar el motor E4C A/V completo.

La ruta de producción conservará:

- los generadores, escenas Godot, mecánicas, seeds, timelines y binders específicos de cada familia C;
- los launchers y los límites de propiedad de procesos existentes;
- FFmpeg/FFprobe para encode, mux y QA;
- el servicio E1 único como orquestador común de GUI/CLI;
- los consumidores D de editorial/layout/composición, distintos por familia;
- manifests, sidecars, logs, receipts, output preservation y human review.

**No forma parte de la arquitectura aprobada:** `MovieWriter` GDExtension, compilador MSVC, Windows SDK para C++, SCons, `godot-cpp`, DLL nativa, segundo renderer, segundo launcher o segunda factoría.

## 2. Evidencia histórica que demuestra que C no necesitaba C++

La ruta de Challenge ya tenía una opción de vídeo silencioso:

1. `tools/prototypes/c11c_bulk/run_c11c_challenge_production.ps1` acepta `-NoSound`.
2. El launcher invoca el Godot existente con `--write-movie` y `--fixed-fps` derivados de la definición efectiva.
3. Con `-NoSound` no añade `--audio-output`.
4. FFmpeg codifica el vídeo con `-map 0:v:0 -an` y produce el MP4 silencioso final.
5. FFprobe valida el MP4 y el manifest registra `audio_present=false`.

La misma ruta es la base del runner histórico `tools/c11d/d9/run_d9_14_production_qualification.ps1`: invoca el launcher C con `NoSound=$true`, valida un MP4 sin audio, genera WAV con D3 Music Engine V5 y después muxea el WAV con FFmpeg usando `-c:v copy`. La prueba demuestra que **la incorporación posterior de música no necesita compilación nativa**.

La arquitectura C11-C original ya producía Loop y Drill con su captura familiar, WAV de familia/seed, FFmpeg H.264/AAC y FFprobe. `-NoSound` separa la producción visual de la composición de audio.

## 3. Qué problema originó G3 y por qué no es la solución general

La captura Movie Maker AVI histórica puede contener un flujo PCM S16LE incluso cuando se desactiva la exportación de audio. G3 propuso un `MovieWriter` nativo para no escribir ese PCM en el AVI intermedio.

Eso es una solución candidata a una condición más estricta —no producir PCM en ningún intermedio—, no un requisito para:

- crear un MP4 final con un único stream de vídeo y cero streams de audio;
- generar música posteriormente con D3 o reutilizar WAV existentes;
- muxear AAC con FFmpeg;
- validar streams y sincronización con FFprobe.

El ADR G3 también añade prohibiciones de no AVI intermedio y cero PCM persistente. Esas son restricciones específicas del candidato G3 y no deben convertirse silenciosamente en la arquitectura obligatoria D+E.

## 4. Disposición de G3 y del paquete de toolchain

Desde esta corrección:

- G3-B0: **NO-GO como dependencia de la factoría D+E**.
- G3-B1: prototipo C++ aparcado; no compilar.
- G3-B2: no cargar extensión.
- G3-B3: no ejecutar canary nativo.
- `SMOKE18_G3_B0_TOOLCHAIN_DECISION_RECORD_20261224_V1.md`: documento de investigación no adoptado; no es autorización de instalación.
- `G3B1_COMPILE_ONLY_PROTOTYPE_SOURCE_V2/V4`: fixtures conservados como evidencia, no como camino de implementación.
- `extension_api.json`, `gdextension_interface.json` y `.h` recuperados: metadatos históricos válidos que se conservan; no obligan a compilar ni a repetir Godot.

No descargar ni instalar Visual Studio Build Tools, MSVC, Windows SDK para C++, SCons o `godot-cpp`. No generar otro paquete para reparar B0/B1.

G3 solo podría reabrirse mediante una decisión de arquitectura independiente si aparece un requisito de producto explícito que prohíba absolutamente cualquier PCM dentro de cualquier artefacto temporal y se demuestra que ninguna ruta existente ni sink gestionado por Python/Qt/FFmpeg puede satisfacerlo. Esa excepción no está vigente y no debe bloquear Smoke18.

## 5. Distinción que debe gobernar D9 y G5

- **D9:** cada artefacto final de fila es un MP4 H.264 con exactamente un stream de vídeo y cero streams de audio.
- **G5:** añade el audio mediante D3 V5 (Challenge) o reutiliza los WAV C11-C (Loop/Drill), y genera el producto A/V final con FFmpeg.
- La presencia accidental de PCM en un AVI temporal interno no convierte el MP4 silencioso final en un archivo con audio. La policy D9 debe describir claramente el objeto al que se aplica la condición `zero_audio_streams`.
- El AVI nunca será el producto D9, nunca será la entrada de G5 y nunca se copiará al output allowlist. El MP4 silencioso validado es el artefacto intermedio contractual entre D9 y G5.

La política CHVIS210 está en estado draft/unapproved. Se debe preparar una revisión que diferencie el AVI temporal interno del MP4 final D9. No se altera ni se supersede D4.8 V2. La revisión de política y su aprobación son un gate de gobernanza antes de D9; este documento no concede esa aprobación.

## 6. Restricciones inmutables

No cambiar:

- C11-C freeze manifest SHA `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`;
- D4.8 R1V V2 SHA `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cd59301c8f3208239c07`;
- Matrix V5 SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`;
- H2 resolver, E1 service, D9.10 semantic consumer y D-only QImage V3;
- generadores, audio core, gameplay RNG, timelines, seeds y binders C;
- WAV Loop 12/12 y Drill 18/18 ya aceptados;
- los 306 PNG de G4 y su revisión humana ya aceptada.

No reabrir tests ya aceptados si no existe drift demostrado.

## 7. Resultado de esta corrección

El proyecto vuelve a una arquitectura coherente: **C aporta la factoría y sus rutas; D aporta editorial/layout/composición; E aporta solicitud/servicio/adapters/lifecycle, QA y trazabilidad**. El trabajo pendiente es cerrar el enlace entre esos componentes y materializar los vídeos silenciosos de Smoke18, no construir un toolchain C++.
