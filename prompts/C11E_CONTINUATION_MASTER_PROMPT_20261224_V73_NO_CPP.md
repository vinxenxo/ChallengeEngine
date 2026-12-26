# C11E Continuation Master Prompt V73 — una factoría C+D+E, no C++

Continúa `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Regla de partida

Antes de resolver cualquier duda, consulta la documentación histórica y la autoridad vigente del checkout/snapshot. No inferir desde una sola nota antigua. El proyecto busca extender la factoría C11-C existente con D+E, no construir una factoría nueva.

## Decisión obligatoria sobre native build

No introducir C++, GDExtension, MovieWriter, Visual Studio Build Tools, MSVC, Windows SDK de C++, SCons ni `godot-cpp` como requisitos de esta ruta. La compilación nativa queda aparcada. C ya tiene captura, `-NoSound`, FFmpeg `-an`, MP4 silencioso y mux posterior con D3/FFmpeg. La ruta G3 solo abordaba la prohibición adicional de PCM en cualquier AVI intermedio; no es necesaria para añadir audio después.

## Documentación que debes leer primero

1. `docs/current/e/C11E_MASTER_HANDOVER_20261224_V79_C_PLUS_DE_NO_CPP.md`
2. `docs/current/e/smoke18/20261224_c_plus_de_no_cpp/C11DE_SMOKE18_NO_NATIVE_BUILD_ARCHITECTURE_CORRECTION_V1.md`
3. `.../C11DE_C11C_SILENT_VIDEO_AND_AUDIO_PIPELINE_RECONCILIATION_V1.md`
4. `.../C11DE_H4_D9_FAMILY_ADAPTER_EXECUTION_PLAN_V1.md`
5. `.../C11DE_E7_E8_REGRESSION_AND_CUTOVER_PLAN_V1.md`
6. `docs/current/e/smoke18/20261222_full_launch_control/SMOKE18_FULL_LAUNCH_CONTROL_V1.md`
7. `docs/current/e/smoke18/20261222_g3_moviewriter/SMOKE18_G3_MOVIEWRITER_ARCHITECTURE_DECISION_RECORD_V1.md` (solo para entender el candidato aparcado y no revivirlo).
8. `docs/current/e/C11E_MASTER_HANDOVER_20261217_V54.md` y `docs/current/e/C11D_TO_C11E_FULL_FAMILY_ROADMAP_V165_20261212.md` para antecedentes de familia y gates.

Consulta además C11-C current docs y el handover vigente del checkout. No editar `CONTINUE.md`.

## Arquitectura

- Una factoría base C11-C, sus escenas/generadores/family contracts y FFmpeg/FFprobe existentes.
- Un único E1 service y GUI/CLI adapters finos.
- D-owned editorial/layout/compositor en el seam existente.
- Challenge usa la ruta visual C `-NoSound`, luego D3 V5 WAV + FFmpeg mux en G5.
- Loop conserva `LSEQ_DIRECT_CAPTURE` + QImage full sequence; G5 reutiliza 12 WAV A/B existentes.
- Drill conserva E4C video-only source + QImage; G5 reutiliza 18 WAV A/B/C existentes.
- Loop/Drill rawvideo final sink puede ser Python/PySide6 → FFmpeg stdin, sin PNG por frame y sin C++.

## Próxima tarea

Source-only H4 closure: mapear H2 façade a Challenge R4.3, reconciliar Loop prep V1.7/V1.8 y cerrar colorimetría/full-timebase, enlazar Drill QImage a un writer visual-only. Demostrar que el único E1 dispatch invoca el adapter correspondiente; H4 actual solo tiene source/contract PASS, `adapter_invoked=0` y `single_factory_runtime=false`.

No ejecutar media. No modificar H2 resolver/E1 service/freeze/D4.8 V2. Si se necesita una route version, agregar binding versionado y receipts.

Después: corregir CHVIS210 draft para aplicar el requisito de silencio al MP4 final D9, manteniendo el AVI como posible scratch interno no distribuible; aprobar policy; emitir D9 manifest/authorization; ejecutar D9 una vez; visual review; manifest/authorization G5 independiente; E6 18/18; E7 101; E8 52-video historical regression + cutover/rollback.

## Límites

No repetir G4/306 PNG, H1 R4.3, H2 wiring, H3, L4 accepted, Drill 4.380 readback, WAV 12/12 + 18/18, ni los recibos ya aceptados sin drift. No Godot/FFmpeg/FFprobe/D3/audio/mux/runtime sin exact authority SHA-bound. No Git. ADD_ONLY, PS 5.1 AST, <=220 path, receipts e idempotencia.
