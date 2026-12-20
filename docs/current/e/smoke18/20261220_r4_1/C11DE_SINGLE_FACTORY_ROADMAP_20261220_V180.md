# C11DE — Roadmap factoría única C+D+E V180

## Misión

Conservar C como backend de producción física y añadirle las capas D+E demostradas de editorial, layout y música. No construir otro renderer, otro capturador ni otra factoría de procesos.

## Estado 20-12-2026

- H1 V2 R3 instalado en Windows; operador confirmó las suites focalizadas 106/106 PASS. No repetirlas si no hay drift.
- R4 instalado correctamente (9 docs + 5 code, con idempotencia y recibos), pero la verificación posterior detectó 13 errores y 1 fallo: acceso incorrecto a `gameplay_seed` y enlace de ruta E1 incompleto. R4 queda como historial, no como puerta aceptada.
- R4.1 es sucesor ADD_ONLY en rutas nuevas. Corrige el contrato E1 usando `seed_domains`, fija `e1_intent_relative_path` y verifica archivo E1 + sidecar + hash semántico antes del primer proceso. Suite R4.1 en staging 20/20 PASS; instalación y AST PS5.1 en Windows aún pendientes.
- Ningún runtime ejecutado; no media; no autorización aprobada. CHVIS213 no es ruta de producción.
- Smoke18 continúa 0/18 aceptación final. Preservar 306 PNG existentes y resultados E4B/E4C/E5 aceptados.

## Secuencia finita

### H1 — Challenge
1. Instalar y validar R4.1, ejecutar sus 20 pruebas, `ValidateOnly`, `PrepareOnly`, AST nativo PS5.1 y SHA de toolchain.
2. Revisar la frase SHA-bound y solicitar decisión explícita separada para el único canary CH004.
3. Si se autoriza, ejecutar una sola vez; inspeccionar MP4, recibo y consumer editorial antes de aceptar.

### H2 — Dispatcher común E1
Conectar el servicio E1/D9.9 a un dispatcher compartido GUI/CLI que enrute a los tres adapters existentes. Mantener el comportamiento GUI/CLI idéntico. No duplicar `QProcess`, launchers ni lógica de encode.

### H3 — Challenge seis selectores / Smoke18
Reutilizar contratos, definiciones, seeds, envelopes, pins y matrices ya verificados. No repetir las 306 PNG ni regenerar resultados aceptados. Completar las seis filas visuales Challenge con la factoría C enriquecida.

### H4 — Loop y Drill
Conectar los adapters físicos ya existentes: Loop LSEQ + compositor QImage; Drill Godot/FFmpeg + compositor QImage. Reusar las aceptaciones E4B, E4C y E5 mientras sus fuentes sigan idénticas.

### H5 — D3 y mux
Conectar `music_seed` y el pipeline D3 ya existente con el dispatcher común. Mantener gameplay seed aislada. Ejecutar sólo tras el alcance de audio autorizado.

### H6 — Smoke18 final
Entregar 18/18 vídeos, 10.170 frames de entrega, validaciones FFprobe, audio final esperado, editorial/layout y revisión humana; después cerrar E6/Smoke18.

### H7 — Matrix101 y cutover
Ejecutar la matriz completa y regresión E8 una vez, con evidencias GUI/CLI y decisión formal de cutover. No promover mientras falte aceptación humana o release authority.

## Reglas anti-bucle

- Una ejecución física canary por familia antes de Smoke18; cada intento tiene un output root exclusivo.
- No repetir suites con pins idénticos; las suites nuevas cubren sólo el código modificado.
- Ningún test, plan, hash o receipt de preparación equivale a un vídeo físico aceptado.
- C11-C permanece congelada; integración D+E por wrappers/adapters, sin editar el launcher protegido.
