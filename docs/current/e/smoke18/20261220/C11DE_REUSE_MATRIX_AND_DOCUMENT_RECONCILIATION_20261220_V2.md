# C11DE — matriz de reutilización y reconciliación documental V2

| Área | Recurso vigente | Uso en la factoría unificada | No hacer |
|---|---|---|---|
| Chasis de producción | C11-C 2.19.12, launchers por familia y tests de contrato | Backend físico común de cada family adapter | No reemplazar por un renderer D nuevo ni modificar freeze |
| Challenge Godot | `Main.tscn`, `GeneradorMaestro.gd`, `run_c11c_challenge_production.ps1` | Movie Maker 60 fps y AVI temporal; H1 V2 deriva una copia temporal mínima para enlazar envelope y 30 fps | No parchear el launcher congelado ni crear otro runner completo |
| Challenge editorial | `C11EChallengeLiveEditorialConsumer.gd`, envelope E4A.6 generalizado en H1 V2 | Título/subtítulo/CTA y layout D1.5 en la captura C | No promover pixel-seam TEST_ONLY; no dibujar player/label bloqueados |
| Challenge decimación | Timebase de seis selectores: 60 fps, límites de fase pares | Selección `2*k` y entrega 30 fps con un solo encode desde AVI | No usar PNG por frame ni `fps=30` en una prueba textual sin frame count |
| Loop | Launcher C + LSEQ_DIRECT_CAPTURE + D9.10/P08 + P09 QImage V3 | Captura/fuente y composición D ya implementadas y aceptadas en alcance E4B | No cambiar a FFmpeg como fuente, no inferir colorimetría, no repetir LSEQ/QImage aceptados |
| Drill | Launcher C/Godot + E4C native video-only + D-only QImage/R6 | Reutilizar la captura y composición ya aceptadas en E4C | No Media Foundation/Phase B; no reconstruir el compositor |
| Música Challenge | D3 V5 | Integrar después del video silencioso por `music_seed` y parámetros aprobados | No ejecutar ahora; no mezclar con `gameplay_seed` |
| Música Loop/Drill | FAMILY_MUSIC_V4 | Mantener el proveedor por familia mientras el contrato siga vigente | No migrar automáticamente a un contrato universal |
| Orquestación | D9.9 / E1 y GUI/CLI parity de preparación | Fuente de solicitudes y datos; debe conectarse al dispatch común | No declarar `renderer_dispatch_invoked` ni producción por un `PrepareOnly` |
| QA y continuidad | CHVIS212 PASS, G4 306 PNG, E4B/E4C/E5 aceptados | Reutilizar evidencia y reabrir solo por drift | No regenerar review ni repetir gates cerrados sin regresión concreta |

## Separación de estados

- **Diseño/contrato:** define lo que se espera.
- **PrepareOnly:** verifica y genera metadata, sin procesos externos.
- **Runtime:** arranca el launcher C/consumidor y produce medios.
- **Producto físico:** MP4 con FFprobe y receipt.
- **Aceptación:** revisión visual/editorial/A-V humana y gate formal.
- **Cutover:** decisión separada posterior a E8.

Un estado verde no se promueve automáticamente al siguiente.
