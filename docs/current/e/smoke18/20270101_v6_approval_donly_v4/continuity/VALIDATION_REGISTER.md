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
| Challenge TEST_ONLY static qualification receipt V1 + sidecar (31-12/01-01 ingestión) | PASS verificado por bytes | 19.700-byte receipt rehash coincide con sidecar; seis Challenge selectors / 18 nested A-B-C variants / 3.600 source frames; `PASS_TEST_ONLY_STATIC_QUALIFICATION`. | Challenge-only; receipt declara whole Smoke18 false. No captura/runtime/render/media/audio/mux/dispatch/release. No repetir. |
| Loop/Drill TEST_ONLY qualification report+receipt (31-12; re-read 01-01) | BLOCKED (independent family statuses) | Loop: source lineage 6/6, 3.990 source frames + 3.990 historical QImage sequence compositions. Drill: 6/6 PLAN_ONLY, 4.380 planned frames; separate readback records 4.380 QImage compositions. | Stale pending review statement superseded by V9 25-Nov full-sequence visual review PASS 6/6. Loop still blocked by colorimetry and compositor/policy/E1 boundary. V1.7/V1.8 mismatch scoped to L4 frame-zero lane. Drill still blocked by silent writer. |
| Drill TEST_ONLY static qualification (01-01, operador comunicado) | BLOCKED | 6 PLAN_ONLY, 4.380 QImage refs; falta writer/sink silencioso y límites exactos; baseline representative contiene 1/6 source MP4. | No repetir full-frame QImage ni DR-01. La limitación 1/6 es del snapshot. |
| DR-01 real MP4→QImage→MP4 (01-01, operador run) | PASS diagnostic | 810/810 frames decode, QImage RGB24 byte identity; salida 720×1280 H.264, 30fps, 27s, 0 audio; output receipt disponible en la sesión. | H.264 lossy; no total video bit parity, no six-Drill writer, no D9/E6, no G5. No repetir. |
| D-only live source audit V1 (01-01, operador run) | PASS 14/14 source pins; 8/8 AST | Identidad de fuentes y static parser. | Descubrió Drill visual consumer; no runtime ni media. No repetir. |
| D-only source export V1.1 PINFIX (01-01, operador run) | PASS 11/11 pins; 0 missing/mismatch | Exportó módulos D-only y dependencias seleccionadas; ZIP hash/sidecar validados en host del operador. | No exportó GUI/CLI/launcher C11-C actuales; no prueba su call graph ni writer integrado. No repetir export. |
| Baseline snapshot integrity (31-12, verificado en esta sesión) | PASS | ZIP hash recalculado desde bytes, CRC 32.415 miembros, 4.265 documentos listados, 0 docs path skips. | Snapshot media mode Representative; no contiene todos los MP4/WAV binarios. |
| Eight-doc continuity package V1 (01-01, generado en esta sesión) | Pending operator installation | Documentos sincronizados, inventario exhaustivo de `docs/`, package manifest, ZIP and SHA sidecar. | ChatGPT no ha modificado el checkout Windows ni aplicado el overlay. Requiere ADD_ONLY install. |

## No repetir sin drift

C11-C 52-video review; Smoke18 G4 306 PNG; LSEQ fulltimebase; Loop/Drill WAV source readback; full Drill QImage 4.380 composition; E1VP4 D9 PREPARE_ONLY; DR-01 transport test; D-only source audit/export. Para abrir una excepción, documentar el SHA que cambió, el receipt afectado y el impacto técnico.


| 2027-01-01 | Challenge static qualification receipt and sidecar | **PASS bytes + sidecar** | Receipt SHA (computed from bytes): `515d866ed9f53c3e08b12a5771920ad89ee448ad1cdb672e92bc7009ed99955c`; adjacent sidecar exact match; 6 selectors / 18 nested variants; no runtime/media. | No capture, no A/V, no G5/E6/release; don't rerun. |
| 2027-01-01 | LSEQ full-sequence review supersession — incident register V9 | **PASS 6/6** | Incident register bytes from latest baseline hash to `13f62bc1efa697eb19a727615925b334bb7eb707c61ebdc1741288313a1f9257`; records full-timebase run 3.990 source PNG + 3.990 QImage and operator review PASS 6/6. | G1 only; not Smoke18 D9 output/E6 acceptance. Do not repeat LSEQ/review. |
| 2027-01-01 | Matrix V5 source-branch crosswalk | **PASS static reconciliation** | Matrix file SHA `aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f`; six Loop rows all `LSEQ_DIRECT_CAPTURE`, `canonical_D_input=source_frames`; excluded inputs per row captured in `LOOP_EVIDENCE_CROSSWALK_V1.json`. | Matrix still not frozen; no active-checkout live rehash; no D composition executed. |
| 2027-01-01 | SubViewport capture/QImage compositor pin comparison | **PASS static finding / STOP for V3 use** | Capture source SHA `f7faa999f2136749b81c2e48501dd55a7160d9f083118d79b4add80d70671f89`; QImage compositor V3 SHA `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`; V3 embedded policy SHA `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d` differs from approved V6 SHA `ee81773173890f31c8e8dfc4758da3cf41d2bcdf7682739ba81ef98fe6946587` in the two approval artifacts. | No QImage runtime; no media; don't execute V3 under V6. New policy-bound successor requires V6 payload. |
| 2027-01-01 | Smoke18 Loop reconciliation overlay V2 | Pending operator installation | Adds eight updated continuity docs, row crosswalk, and source/evidence reconciliation report; package pins/CRC/sidecar verified at build. | Documentation/metadata only. No project source changes, no runtime, no checkout install. |

## 2027-01-01 — Gate A approval and D-only V4 technical increment

| Evidence | Result | What it proves | What it does not prove |
|---|---|---|---|
| V6 review ZIP | PASS: ZIP CRC, 6 members; 5 manifest payload hashes/bytes match | Exact V6 policy/contract/template bytes recovered | Does not authorize Gate B/C or execution |
| Operator Gate A approval | APPROVED_POLICY_BASE_ONLY | Explicit approval bound to the exact V6 JSON and review ZIP hashes | Not qualification, runtime, media, G5, E6 or release |
| D-only source bundle V1.1 | PASS: 24 members, CRC; 23/23 payload manifest pins match | Captured source lineage for D9.10, V3, E1, E4C and Matrix V5 | Not current live re-read of Windows checkout |
| D9.10→V3 semantic request seam | PASS_STATIC | D9.10 OUTPUT_SCHEMA/STATUS match compositor validate_binding_request; request remains PREPARATION_ONLY | Not renderer-native input, dispatch or pixel composition |
| QImage compositor V4 | PASS_AST_COMPILE; ADD_ONLY candidate | V6 policy/approval binding, family-scoped future Gate C contract, Loop colorimetry fail-closed requirement | Not executed/imported; no QImage pixels, no media, no E1 batch integration |
| RGB24 pipe sink | 7/7 synthetic sink unit tests PASS in BytesIO; 11/11 isolated/static V4 contract assertions PASS in the isolated build tests | Frame order, exact byte cardinality, partial writes, poison/no retry, E1 owner assertion, no stream closure | Not MP4 writer, no FFmpeg process, no media file, not yet integrated into E1 |
| Gate B qualification | NOT_PASSED / PREQUALIFICATION_ONLY | Partial static source review and fail-closed gates documented | Not `PASS_TEST_ONLY_STATIC_QUALIFICATION` |
| Gate C / G5 / E6 / release | NOT_ISSUED / NOT_AUTHORIZED / 0/18 / NONE | Explicit authority boundary preserved | No execution or release claim |

## 2027-01-01 — Corrección V4 tras preflight ADD_ONLY

El instalador V3 se detuvo correctamente antes de escribir al detectar que `docs/continuity/CURRENT_STATE.md` ya existía con bytes distintos. El preflight de colisiones se ejecuta completo antes de la primera escritura y el recibo de operador confirmó que no se instaló ningún archivo. Los comandos de pruebas posteriores fallaron porque sus rutas no llegaron a crearse. No borrar ni reemplazar los documentos preexistentes.

Para preservar ADD_ONLY, esta revisión conserva los ocho documentos de continuidad como snapshots versionados bajo `docs/current/e/smoke18/20270101_v6_approval_donly_v4/continuity/`. Deben leerse como la actualización de continuidad de este hito; los ocho archivos canónicos preexistentes en `docs/continuity/` permanecen intactos.

