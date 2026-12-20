# C11DE — Roadmap factoría única C+D+E V179

## Misión

Conservar C como backend de producción física y añadirle las capas D+E ya demostradas de editorial, layout y música. No construir otro renderer, otro capturador ni otra factoría de procesos.

## Estado 20-12-2026

- C11DE milestone V1 y H1 V2 R3 instalados.
- R3: Windows PS5.1 AST e instalación/idempotencia PASS; tests 15/15 + 17/17 + 38/38 + 36/36 = 106/106 según salida del operador.
- R4 preparado en staging: 20/20 tests propios PASS, derivados de C con toolchain SHA, timeout y process-count guards; pendiente de instalación en checkout.
- H1 R4 prepara un único canary CH004 900→450 frames; runtime no autorizado.
- CHVIS213 no es ruta de producción y no debe instalarse.
- Smoke18 continúa 0/18 aceptación final; preservar 306 PNG existentes y los resultados E4B/E4C/E5 ya aceptados.

## Secuencia finita

### H1 — Challenge
1. Instalar/preparar R4; verificar parser PS5.1 y SHA toolchain.
2. Ejecutar una única captura física CH004 REVIEW con aprobación SHA-bound.
3. Inspeccionar el MP4 y el consumer editorial. Si PASS, cerrar el cableado de captura Challenge; si FAIL, corregir únicamente el defecto concreto que revele el artefacto.

### H2 — Dispatcher común E1
Conectar el servicio E1/D9.9 a un dispatcher compartido GUI/CLI que enrute a los tres adapters existentes. Mantener el comportamiento GUI/CLI idéntico. No duplicar `QProcess`, launchers o lógica de encode.

### H3 — Challenge seis selectores / Smoke18
Reutilizar los contratos, definiciones, seeds, envelopes, pins y matrices ya verificados. No repetir las 306 PNG ni regenerar resultados aceptados. Completar las seis filas visuales Challenge con la factoría C enriquecida.

### H4 — Loop y Drill
Conectar los adapters físicos ya existentes: Loop LSEQ + compositor QImage; Drill Godot/FFmpeg + compositor QImage. Reusar las aceptaciones E4B, E4C y E5 sin repetirlas si sus fuentes permanecen idénticas.

### H5 — D3 y mux
Conectar `music_seed` y el pipeline D3 ya existente con el dispatcher común. Mantener gameplay seed aislada. Ejecutar sólo tras el alcance de audio autorizado.

### H6 — Smoke18 final
Entregar 18/18 vídeos, 10.170 frames de entrega, validaciones FFprobe, audio final esperado, editorial/layout y revisión humana; después cerrar E6/Smoke18.

### H7 — Matrix101 y cutover
Ejecutar la matriz completa y regresión E8 una vez, con evidencias GUI/CLI y decisión formal de cutover. No promover mientras falte aceptación humana o release authority.

## Reglas anti-bucle

- Una ejecución física canary por familia es suficiente para validar cada adapter antes del Smoke18 completo.
- No repetir suites con pins idénticos; usar suites focalizadas cuando cambie el código correspondiente.
- No añadir fases de auditoría documental sin un defecto concreto de código/artefacto.
- Cada intento de runtime es único, con output root nuevo; nunca reintentar encima de un output parcial.
- Ningún test, plan, hash o receipt de preparación equivale a un vídeo físico aceptado.
- C11-C permanece congelada; integración D+E se hace con wrappers/adapters temporales o owned donde proceda, no editando el launcher congelado.
