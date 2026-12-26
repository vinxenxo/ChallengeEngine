# C11E First Prompt V65 — continuidad desde el estado corregido

Trabaja directamente sobre `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`, respetando el baseline activo.

La documentación histórica manda para cualquier duda. Reconstruye decisiones con el documento de arquitectura, el handover y los receipts; no conviertas una hipótesis de un ADR en requisito de todo el producto.

La factoría destino es C11-C ampliada con D+E. C++/GDExtension G3 no es obligatorio y queda aparcado. La captura silenciosa y el audio posterior ya están implementados en C: `-NoSound` → FFmpeg `-map 0:v:0 -an` → MP4 silencioso; G5 añade D3 V5/ WAV por FFmpeg. No instalar el toolchain C++.

Prioridad inmediata: H4 source-only binding y salida D9 por familia con herramientas existentes:
- Challenge: launcher C + D envelope, cerrar 60→30 y frame parity.
- Loop: LSEQ direct + QImage full 3.990 frames → Python/PySide6 → FFmpeg rawvideo stdin.
- Drill: E4C video-only inputs + QImage full 4.380 frames → Python/PySide6 → FFmpeg rawvideo stdin.

No crear una segunda factoría, servicio, renderer o GUI. No editar freeze, D4.8 V2, H2 resolver/E1 service, D9.10 ni QImage V3. No ejecutar runtime/media hasta los manifiestos y autorizaciones SHA-bound. Mantener aceptados G4/306 PNG, WAV y readbacks; no repetirlos.
