# C11-D/E — roadmap de integración de una única factoría C+D+E V176

**Fecha:** 19-12-2026  
**Estado:** `ACTIVE_ENGINEERING_ROADMAP_AFTER_DOCUMENTARY_RECOVERY`  
**Sustituye operativamente:** el orden de trabajo V175 cuando interprete que primero deben construirse más preflights o sistemas paralelos. No borra V175 ni altera sus recibos.

## Misión

Actualizar la factoría productiva C con las capas D+E de editorial, layout/presentación y música, para tener una única factoría de Challenge, Visual Loop y Visual Drill. C sigue aportando la generación de contenido, render/captura, launchers y entrega probados. D+E aportan las mejoras y la integración común.

No es un proyecto para reemplazar Godot Movie Maker, crear otra fuente de frames ni reconstruir los launchers C.

## Reglas que gobiernan el roadmap

1. Un único servicio/orchestrator para GUI y CLI.
2. Tres family adapters internos, uno por Challenge/Loop/Drill, que reutilizan sus launchers y consumidores existentes.
3. Una semántica editorial y de seed común; layouts/ventanas/slots específicos por familia.
4. Audio con un provider por familia bajo una misma interfaz/receipt. Conservar D3 V5 para Challenge y `FAMILY_MUSIC_V4` para Loop/Drill hasta que exista una decisión y perfiles aprobados para migrarlos.
5. El vídeo silencioso se obtiene mediante la ruta C: Movie Maker/launcher, FFmpeg video-only y FFprobe del producto. PCM en AVI temporal no se confunde con PCM en el producto.
6. Evidencia aceptada se reutiliza. No repetir G4, 306 PNG, LSEQ, Drill native decode, D9.10/P08 o A/V pilot salvo drift o condición concreta fallida.
7. Cada incremento debe conectar una parte real del flujo. No se acepta un hito cuyo único resultado sea más JSON, más pins o un nuevo status PREPARE_ONLY.

## Hito 0 — documental y arquitectura (este paquete)

**Resultado:** misión corregida; call graph C levantado; inventario D+E de reuse; CHVIS213 apartado; prompts y entrada documental actualizados.

Exit: paquete documental instalado ADD_ONLY y sus pruebas de integridad/AST de PowerShell 5.1 superadas en Windows.

## Hito 1 — Challenge: enchufar D/E al backend C existente

**Objetivo:** una solicitud Challenge del servicio canónico debe llegar al `C11EChallengeLiveEditorialConsumer` dentro de la misma ejecución C/Godot que genera el vídeo físico. No se vuelve a crear el consumer ni a demostrar el representante CH004: E4A.7/E5 ya aportan el precedente físico A/V y su aceptación humana.

Trabajo:

1. Seguir el flujo real desde D9.9 request → E1 prepared intent → Challenge envelope/adapter → argumentos/config efectiva del launcher C → consumer GDScript después de los bindings nativos. E5 ya probó GUI/CLI semantic parity en PREPARE_ONLY; el cambio necesario es pasar de intent preparado a dispatch conectado, no volver a hacer la canary.
2. Identificar el punto exacto de transporte que falta. No duplicar el binder ni añadir otro capturador.
3. Conservar `run_c11c_challenge_production.ps1`, Godot `Main.tscn`, Movie Maker AVI y la validación FFprobe/FFmpeg de C. En salida silenciosa, excluir explícitamente audio del producto con `-map 0:v:0 -an`.
4. Reutilizar la prueba visual Challenge existente/G4 como cobertura previa. Solo crear una ejecución física de integración si un agujero real de cableado no puede probarse con los recibos actuales y después de definir su autorización concreta.
5. El primer resultado de ingeniería es un Challenge con editorial D visible en los slots aprobados y body/gameplay C invariantes; no se requiere generar 234 PNG nuevos.

Exit: mismo gameplay/source lineage y timing C, editorial D aplicada, MP4 físico válido, FFprobe PASS, logs/cmd/exit codes archivados, sin alteración de C freeze.

## Hito 2 — orquestación compartida GUI/CLI

**Objetivo:** GUI y CLI usan la misma entrada canónica, preparación, family routing, salida y recibo.

Trabajo:

1. Reutilizar `c11e_production_service.py` como preparación/resolución D9.9 y el `c11e_production_cli.py` como facade; añadir un dispatcher E explícito, no fingir que el servicio actual ya lo hace.
2. Conectar GUI y CLI al mismo método/contrato de dispatch. Mantener el comportamiento de cola, salida, error y cancelación de QProcess/launcher donde corresponda.
3. Conservar como regresión las pruebas existentes `self_test.py`, `test_producer_gui_contract.py`, `test_powershell_parse.py`, `test_d9_test_integration.py` y `C11CVisualDrillMovieCaptureContractTest.gd`. Deben verificar la transición de E1 plan-only a dispatch físico sin debilitar los assertions de C.
4. `main.py` ya contiene extensiones C11-E y su postimage en el snapshot (125.111 bytes / SHA `86eeca0c3fc37105c1202295db3f27e6dc249f4eafdcb48c5709cd2d76164393`) difiere de la entrada histórica del manifest C11-C (66.432 bytes / SHA `b975d1d9158c113c89a7ed8a91245cb0d6a553531b0df2b3c36869730f572c49`). No restaurar la versión congelada; antes de editar el hook GUI, identificar el segmento E existente y delimitar un cambio E-owned mínimo.
5. El dispatcher selecciona únicamente los launchers y consumers ya existentes por `content_type`; no añade superficies ni duplica los renderers.
6. Crear recibo común de trabajo con request/editorial/seed/profile/source/backend/command/log/output/ffprobe/QA identities y recibos de familia anidados.

Exit: una solicitud equivalente de GUI y CLI genera la misma solicitud canónica, mismo backend/argv efectivo y semántica/receipt equivalentes.

## Hito 3 — Loop y Drill dentro de la fábrica común

**Objetivo:** la capa compartida normaliza el ciclo de solicitud/entrega sin cambiar las rutas visuales familiares ya probadas.

Loop: usar el launcher C y `LSEQ_DIRECT_CAPTURE`; el compositor P09 QImage V3 consume los frames y el mapping P08/D9.10 existente. Mantener contain 0,7, canvas 720×1280 y bandas 720×192. Colorimetría sigue sin declarar. Conservar E4B Loop22 44/44 A/V + aceptación humana y el cierre D-only G4 de seis filas como evidencias distintas.

Drill: usar el launcher C/Godot, decodificación FFmpeg vídeo-only RGB24 por pipe y compositor D-only QImage; preservar R6 y las fases PRE_ROLL/GAME/END_CTA/DONE. No usar Media Foundation. Conservar E4C V59 20/20 family acceptance y el G4 Smoke18 4.380-frame receipt como coberturas diferentes.

Exit: GUI/CLI route común; seis filas Smoke18 de cada familia consumen sus adapters ya aceptados; outputs nuevos de integración validados sin regenerar las fuentes G4 históricas. No proclamar Matrix101 por el Smoke18.

## Hito 4 — música integrada como provider por familia

**Objetivo:** un ciclo común de music request, seed isolation, WAV receipt, mastering/mux y QA, manteniendo el engine/profile correcto por familia.

- Challenge: conectar D3 V5 con el contrato E1 y resolver los valores nulos de tempo/duración/variación según la autoridad vigente. No asumir 104 BPM/4 s.
- Loop/Drill: preservar `FAMILY_MUSIC_V4` y las asociaciones aprobadas de perfil; `music_seed` sigue separado de gameplay. No migrar por conveniencia.
- A/B debe ser determinista con semilla de música repetida; C debe diferir solo en la semilla musical. El vídeo debe mantener identidad cuando solo cambia música.
- FFmpeg mux, FFprobe, A/V sync, formatos, loudness/clipping y escucha humana se verifican sobre los outputs finales.

Exit: un receipt común por trabajo con backend musical declarado, WAV/master identity, stream map, final MP4, FFprobe y aceptación audiovisual. G5 requiere su propia autorización ligada al artefacto exacto.

## Hito 5 — Smoke18 como acceptance de la nueva factoría

Ejecutar la nueva ruta unificada sobre Matrix V5: seis Challenge, seis Loop y seis Drill. Reutilizar G4 como evidencia visual previa y las 306 PNG ya aceptadas; no confundirlas con la aceptación del nuevo MP4 final audiovisual.

Exit: 18/18 outputs integrados con request/editorial/layout/music/seed provenance, FFprobe/QA, determinismo A/B/C aplicable y revisión audiovisual humana.

## Hito 6 — Matrix101 y regresión C vs C+D+E

- E7: 54 Challenge + 27 Loop + 20 Drill = 101 escenarios, con sus manifests y ampliación de cobertura propia.
- E8: comparación completa contra la factoría C: producción física, editor, layout, editorial, audio/video, GUI/CLI, seeds/RNG, source lineage, operación Windows, errores/recuperación, rendimiento, seguridad de rutas, QA y rollback.
- No se retira C por el hecho de que Smoke18 o Matrix101 pasen aisladamente.

Exit: aceptación técnica independiente, gaps críticos resueltos/aprobados y plan de coexistencia/rollback.

## Hito 7 — cutover separado

Solo después de E8: build/manifest de release, instalación/operación/rollback ensayados, aprobación formal y decisión explícita de cambiar la autoridad productiva. Hasta entonces C11-C sigue siendo autoridad.

## Primer paquete de trabajo tras el hito documental

El siguiente incremento de código debe ser el Hito 1: cableado Challenge D/E hacia el launcher C existente. No iniciar con CHVIS213, un renderer PNG, otra ronda de preflight de fuentes, ni con el full-family compositor. Antes de editar, el agente debe comprobar únicamente los pins de los archivos que tocará y describir el recorrido de datos exacto. Después debe entregar un diff E-owned mínimo y tests enfocados sobre el consumidor real. La ejecución de Godot/FFmpeg/FFprobe/media queda sujeta a un alcance operativo concreto y a autorización one-shot independiente.
