# C11E Master Handover V79 — C+ D+E como una sola factoría, sin C++

**Fecha:** 24-12-2026. **Este documento es un handover correctivo de continuidad; no supersede freezes ni policies protegidas.**

## Misión

Completar D+E como factoría sucesora extendiendo C11-C. C11-C sigue siendo la única autoridad productiva hasta E8, freeze independiente y cutover/rollback formal.

## Decisión crítica de arquitectura

No necesitamos compilar C++ para producir primero MP4 silenciosos y después añadir música. La factoría C ya tiene `-NoSound`, FFmpeg `-map 0:v:0 -an`, MP4 silencioso y D9.14 documenta D3 V5 WAV + mux FFmpeg posterior. La ruta G3 MovieWriter es candidata a prohibición de PCM en cualquier intermedio, no una dependencia de audio ni de la arquitectura D+E.

**G3-B0/B1/B2/B3 queda aparcado y fuera de la ruta obligatoria. No instalar compilador, Windows SDK C++, SCons ni godot-cpp.** El registro de toolchain del 24-12 es investigación no adoptada. No compilar ni cargar la scaffold C++.

## Estado aceptado que no se repite

- H2 GUI/CLI wiring aplicado; receipts ya preservados.
- H1 Challenge R4.3 PrepareOnly 6/6; H3 cinco prepares reutilizados; 72 payloads y 48 límites pares.
- H2/H3/H4/L4 V3.4.3 HF1 reconciliado.
- Loop WAV 12/12 y Drill WAV 18/18 verificados; reuso-only si los pins no cambian.
- G4 visual 306 PNG aceptado por el operador; no regenerar ni repetir.
- Matrix V5 y C11-C/D4.8 protegidos.

## Estado H4 vigente

La reconciliación H4 es `PASS_SOURCE_CONTRACT_RECONCILIATION_WITH_OPEN_INTEGRATION_GAPS`, no runtime PASS:

- `adapter_invoked=0`;
- `universal_adapter_dispatch_proven=false`;
- `single_factory_runtime=false`.

Challenge: H2 conserva referencia de prepare R4.2 mientras Smoke18 usa R4.3; route binding y transporte de envelope pendientes.

Loop: LSEQ 3.990 fuentes; reconciliar V1.7/V1.8; colorimetría y full-sequence review pendientes.

Drill: 4.380 QImage composiciones en memoria aceptadas; falta writer visual MP4 silencioso. No usar E4C A/V executor.

## Camino de ejecución corregido

1. Source closure read-only; revisar C launcher `-NoSound` y D9.14; no volver a generar Godot API metadata.
2. H4: binding versionado de los tres family adapters bajo el único E1/H2, sin editar sus pins protegidos.
3. Challenge: reutilizar launcher C, enlazar el envelope D y cerrar 60→30/frame identity/argv; MP4 silencioso final por FFmpeg `-an`.
4. Loop/Drill: reutilizar QImage D-only y materializar las imágenes mediante Python/PySide6 + FFmpeg rawvideo stdin, sin PNG por frame ni C++.
5. Corregir el draft CHVIS210 para definir `zero_audio_streams` sobre el MP4 D9 final y aclarar el AVI temporal interno; obtener policy approval, no tocar D4.8 V2.
6. Hacer manifest D9 18 filas, rutas exactas, process bounds, argv, timeouts, frame counts/parity, allowlist y SHA. One-shot approval independiente.
7. Ejecutar D9 una vez; validar 18 MP4 y 10.170 frames; revisión visual/editorial final por hash.
8. G5 independiente: 18 D3 Challenge + 12 WAV Loop + 18 WAV Drill; parameters decision, mux y QA. 48 slots candidatos.
9. E6 acceptance 18/18; luego E7 Matrix101; luego E8 52-video corpus + Challenge histórico + Longforms.
10. Freeze E8, cutover y rollback separados. Solo entonces retirar C11-C como autoridad.

## Invariantes

- No Git/HEAD/status/branch; commits operator-managed.
- No clones ni extracción de ZIP sobre checkout.
- `CONTINUE.md` no es archivo del proyecto; no editarlo.
- PowerShell 5.1 AST antes de cualquier runner; path budget <=220; ADD_ONLY/idempotencia.
- No runtime Godot/FFmpeg/FFprobe/D3/audio/mux/dispatch sin gate y manifiesto SHA-bound.
- No cambiar C11-C freeze, D4.8 V2, Matrix V5, H2 resolver, E1 service, D9.10 o D-only QImage V3.
- No reabrir pruebas aceptadas si no hay drift.

## Autoridad

D9/G5 sin aprobación de ejecución; E6 final todavía no aceptado; E7/E8 posteriores; `release_authority=NONE`.
