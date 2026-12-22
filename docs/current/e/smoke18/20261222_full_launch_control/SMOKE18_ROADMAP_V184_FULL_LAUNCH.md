# C11E Single Factory Roadmap V184 — Full Smoke18 launch control

Fecha: 22-12-2026. Esta versión consolida el objetivo Full Smoke18 en una secuencia verificable y evita abrir carriles paralelos o repetir gates ya aceptados.

## Cerrado
- H2 GUI/CLI wiring aplicado: 2 reemplazos, 8 altas ADD_ONLY, 13 post-pins; recibos SHA-bound presentes.
- H1 R4.3 Challenge PrepareOnly: seis selectores, 72 payloads, 48 límites pares, cinco H3 reutilizados y CH004 in-memory; nueve ADD_ONLY.
- H2/H3/H4/L4 prepare-only reconciliado en V3.4.3 HF1; L4 3/3 directorios válidos y ZIP paired duplicate.
- WAV Loop 12/12 y Drill 18/18 verificados en el preflight CHVIS207 del operador. No rehash sin drift.
- G4 y 306 PNG conservados. No repetir G4 ni revisión ya aceptada.

## Full Smoke18 target
18 filas (6 Challenge, 6 Loop, 6 Drill); D9 = 18 MP4 silenciosos / 10.170 fotogramas; G5 = 48 slots A/V candidatos (18 Challenge D3, 12 Loop A/B existentes, 18 Drill A/B/C existentes); editorial = 30 objetivos; layouts familiares separados.

## Secuencia de roadmap
1. H4 binding contract: mapear H2 facade al R4.3 Challenge prepare route y a los adapters Loop/Drill sin modificar H2 resolver, E1 service, freeze ni D4.8. No runtime.
2. Challenge source path: implementar/probar captura full-frame PCM-free; resolver el incidente AVI PCM de E4A.6. Adoptar la política de timebase mediante gobernanza, no inferirla de la aritmética.
3. Loop sequence: preservar LSEQ_DIRECT_CAPTURE, cerrar colorimetría y argv/timeouts/process count; recomposición full 3.990 frames con hash parity exacta.
4. Drill silent writer: preservar video-only source decode y D QImage consumer; crear writer E6 silencioso específico, no usar E4C A/V engine ni Media Foundation.
5. FFprobe QA: contrato de solo lectura y exact argv/assertions/timeouts/toolchain pin.
6. D9: E6 scoped visual exception + aprobación de gobernanza + final manifest 18 filas + approval SHA-bound; one-shot secuencial, stop-first-failure.
7. D9 closeout: 18/18 MP4, 10.170 frames, 1 video/0 audio stream, frame hash parity, exact receipts, final-video visual review contra hashes.
8. G5 policy: E6-specific D3/mux governance, final G5 manifest con paths exactos para 48 slots, toolchain re-pin y separate SHA-bound one-shot.
9. G5 execution: D3 solo Challenge; Loop/Drill WAV preservados; mastering/mux QA, loudness, duración, stream map, sync, editorial/layout readback. Sequential, no retry.
10. E6 acceptance / later Matrix101 and E8 regression only after 18/18 + 48-slot QA + separate release approval.

## No-go guards
- CHVIS210 is draft; CHVIS212 is PREPARE_ONLY.
- D4.8 V2 remains byte-for-byte unchanged and is not superseded by this roadmap.
- CHVIS213 is retired; no `Image.save_png()` production substitute.
- No Godot/FFmpeg/FFprobe/D3/audio/PCM/mux/dispatch/video encoder until exact per-stage policy and SHA-bound one-shot exists.
- Existing 306 PNGs, H2/R4.3, L4 and Drill receipts remain preserved; no repeat of their accepted runs.
- Current release authority: NONE.
