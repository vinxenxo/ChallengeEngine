# C11DE — Roadmap factoría única C+D+E V181

## Misión

Conservar C como backend de captura/entrega física y añadirle las capas D+E demostradas de editorial, layout y música. No construir otro renderer, otro capturador ni otra factoría de procesos.

## Estado 20-12-2026

- H1 V2 R3 está instalado; el operador confirmó las cuatro suites 106/106 PASS. No repetirlas mientras sus pins sigan iguales.
- R4 quedó bloqueado por el acceso incorrecto a las semillas E1 y el enlace incompleto del archivo E1.
- R4.1 se instaló en Windows y pasó 20/20 tests, `ValidateOnly` y `PrepareOnly` (14 metadatos). El AST de helpers fue PASS, pero el launcher derivado falló con `DuplicateKeyInHashLiteral: color_range`. R4.1 no se autoriza.
- Causa R4.1 confirmada: el manifiesto base R3 ya contiene `color_range='tv'`; el transform R4.1 lo duplicó al insertar `video_profile='high'`.
- R4.2 es sucesor ADD_ONLY. Conserva la clave original `color_range`, añade sólo `video_profile`, e incluye guard/test para cardinalidad 1/1. Staging 21/21 PASS; la instalación y las comprobaciones Windows están pendientes.
- Runtime NOT_INVOKED; media 0; autorización R4.2 no creada. H1 silencioso y G5 musical siguen separados.
- Smoke18 continúa 0/18 aceptación final. Preservar 306 PNG existentes y resultados E4B/E4C/E5 aceptados.

## Secuencia finita

### H1 — Challenge
1. Instalar R4.2 ADD_ONLY; ejecutar 21 tests Windows, `ValidateOnly`, `PrepareOnly`, AST PS5.1 de los dos helpers y launcher derivado y SHA reales del toolchain.
2. Revisar la frase SHA-bound R4.2; autorizar sólo el canary CH004 silencioso.
3. Ejecutar una vez; inspeccionar MP4, recibo, logs, frames y consumo editorial/layout.

### H2 — Dispatcher común E1
Conectar el servicio E1/D9.9 a un dispatcher compartido GUI/CLI que enrute a los tres adapters existentes. Mantener paridad GUI/CLI; no duplicar procesos ni lógica de encode.

### H3 — Challenge seis selectores / Smoke18
Reutilizar contratos, definiciones, seeds, envelopes, pins y matrices aceptadas. No regenerar los 306 PNG. Completar seis filas visuales Challenge con la factoría C enriquecida.

### H4 — Loop y Drill
Conectar Loop LSEQ + compositor QImage y Drill Godot/FFmpeg + compositor QImage. Reusar E4B/E4C/E5 mientras las fuentes no cambien.

### H5 — D3 y mux musical
Conectar `music_seed` y pipeline D3 al dispatcher común. La prueba audible de música tendrá su propia especificación, hashes, límites, outputs y autorización. No inferirla del canario silencioso H1.

### H6 — Smoke18 final
Entregar 18/18 vídeos, 10.170 frames, validación FFprobe, audio final esperado, editorial/layout y revisión humana; después cerrar E6/Smoke18.

### H7 — Matrix101 y cutover
Ejecutar matriz completa y regresión E8 una vez con evidencias GUI/CLI y decisión formal. No promover sin aceptación humana y autoridad release.

## Reglas anti-bucle

- Una ejecución física canary por familia antes de Smoke18; cada intento tiene output root exclusivo.
- No repetir suites con pins idénticos; las suites nuevas cubren sólo el código cambiado.
- Ningún plan, hash, AST o receipt de preparación equivale a vídeo físico aceptado.
- C11-C permanece congelada; integración D+E por wrappers/adapters.
