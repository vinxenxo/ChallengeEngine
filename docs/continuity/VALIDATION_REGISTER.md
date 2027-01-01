# VALIDATION_REGISTER — pruebas, resultados y evidencias

**Regla de lectura:** PASS significa exclusivamente el alcance de la columna «Qué prueba». «No prueba» es parte del resultado, no una nota opcional.

| Fecha / evidencia | Resultado | Qué prueba | Qué no prueba / reutilización |
|---|---|---|---|
| C11-C 2.19.12 workstation acceptance | PASS | Suite/Producer checks; C11-A.1 54/54; C10-C physical smoke/export; 52/52 complete video review. | No Smoke18. Preservar; no volver a ejecutar sin drift. Fuente: `docs/current/c11c/C11-C_2.19.12_ACCEPTANCE_EVIDENCE.md`. |
| D9.8–D9.10 tests and parity | PASS en los contracts registrados | Resolver/planificación/bridge PREPARE_ONLY para familias; bridge parity y negative tests según Suite tooling matrix. | Renderer input, dispatch y media permanecen false. |
| E1B1 coordinated install/postinstall static audit (26-12) | PASS estático | Tres reemplazos coordinados; ADD_ONLY helpers/tests/docs; pins protegidos; AST/compile. | No runtime/import/GUI/CLI/adapter/media. |
| Matrix V5 row identity reconciliation | PASS 18/18 identity (inventory 31-12) | Consistencia de identidades de fila y row root. | Inventory status sigue `CANDIDATE_NOT_FROZEN`; no declarar final freeze. |
| G4 Smoke18 306 PNG + operator attestation (18-12) | PASS / accepted human review | 234 Challenge +18 Loop +54 Drill PNGs; revisión visual humana. | No son 18 MP4; no audio/mux/G5/E6. No repetir salvo drift. |
| Challenge R4.3 PREPARE_ONLY | PASS 6/6; 72/72 payloads; 3.600 source frames | Preparación Challenge y envelope/pins. | No qualification, capture, renderer, video/audio ni 60→30. |
| D9 real E1VP4 PREPARE_ONLY (30-12), receipt en carpeta `20261230_d9_e1vp4_full_smoke18/evidence/` | PASS, 4 calls / 2 parity pairs | Cuatro preparaciones en memoria Loop/Drill desde GUI/CLI como origen; intent validation 4/4; parity 2/2; live source pins 123/123. | No entrypoints, adapter invocation, dispatch, subprocess, Godot/FFmpeg/QImage runtime, capture o media. Receipt vinculado al E1 service SHA de ese día, distinto del snapshot 31-12. |
| G4 closeout + 306 PNG human attestation | PASS review | El operador aceptó el conjunto visual G4. | No equivale al estado G4/qualification de cada family ni cierra el D9 media/ E6 final. |
| D4.8 Smoke18 V6.1.1 milestone + approval record (31-12) | APROBACIÓN DE BASE DE POLÍTICA | Aprobó V6 como base de excepción limitada, Challenge first, cualificaciones familiares independientes. | No TEST_ONLY run approval, runtime, media, G5, E6, release. El payload V6 no está identificado por bytes en el baseline; bloquea acciones dependientes hasta recuperarlo. |
| Challenge TEST_ONLY static qualification (01-01, operador comunicado) | PASS comunicado por operador | Seis selectors, 18 nested variants, 3.600 frames, sin render/media. | No está adjunto al baseline ni rehashado en este turno; no captura ni D9 media. Incorporar receipt/sidecar. |
| Loop TEST_ONLY static qualification (01-01, operador comunicado) | BLOCKED | Los huecos: prep V1.8/executor V1.7, colorimetría, review de secuencia completa. | No repetir LSEQ/source readback. Corregir sólo los huecos pendientes. |
| Drill TEST_ONLY static qualification (01-01, operador comunicado) | BLOCKED | 6 PLAN_ONLY, 4.380 QImage refs; falta writer/sink silencioso y límites exactos; baseline representative contiene 1/6 source MP4. | No repetir full-frame QImage ni DR-01. La limitación 1/6 es del snapshot. |
| DR-01 real MP4→QImage→MP4 (01-01, operador run) | PASS diagnostic | 810/810 frames decode, QImage RGB24 byte identity; salida 720×1280 H.264, 30fps, 27s, 0 audio; output receipt disponible en la sesión. | H.264 lossy; no total video bit parity, no six-Drill writer, no D9/E6, no G5. No repetir. |
| D-only live source audit V1 (01-01, operador run) | PASS 14/14 source pins; 8/8 AST | Identidad de fuentes y static parser. | Descubrió Drill visual consumer; no runtime ni media. No repetir. |
| D-only source export V1.1 PINFIX (01-01, operador run) | PASS 11/11 pins; 0 missing/mismatch | Exportó módulos D-only y dependencias seleccionadas; ZIP hash/sidecar validados en host del operador. | No exportó GUI/CLI/launcher C11-C actuales; no prueba su call graph ni writer integrado. No repetir export. |
| Baseline snapshot integrity (31-12, verificado en esta sesión) | PASS | ZIP hash recalculado desde bytes, CRC 32.415 miembros, 4.265 documentos listados, 0 docs path skips. | Snapshot media mode Representative; no contiene todos los MP4/WAV binarios. |
| Eight-doc continuity package V1 (01-01, generado en esta sesión) | Pending operator installation | Documentos sincronizados, inventario exhaustivo de `docs/`, package manifest, ZIP and SHA sidecar. | ChatGPT no ha modificado el checkout Windows ni aplicado el overlay. Requiere ADD_ONLY install. |

## No repetir sin drift

C11-C 52-video review; Smoke18 G4 306 PNG; LSEQ fulltimebase; Loop/Drill WAV source readback; full Drill QImage 4.380 composition; E1VP4 D9 PREPARE_ONLY; DR-01 transport test; D-only source audit/export. Para abrir una excepción, documentar el SHA que cambió, el receipt afectado y el impacto técnico.
