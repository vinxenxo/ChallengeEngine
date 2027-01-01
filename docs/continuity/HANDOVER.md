# HANDOVER — punto obligatorio de reanudación

## 1. Primero leer

En cada sesión, leer estos ocho archivos completos desde `docs/continuity/`, en este orden:

1. `CURRENT_STATE.md`
2. `DECISIONS_AND_ADRS.md`
3. `OPEN_ISSUES.md`
4. `VALIDATION_REGISTER.md`
5. `EXECUTION_LOG.md`
6. `NEXT_ACTIONS.md`
7. `HANDOVER.md`
8. `NEXT_SESSION_PROMPT.md`

Esta carpeta pasa a ser la fuente narrativa obligatoria de continuidad. Los recibos, políticas, manifests, definiciones y código originales siguen siendo las fuentes probatorias; estos ocho documentos no sustituyen esos artefactos.

## 2. Autoridad de la información

Orden de prioridad:

1. Bytes actuales del checkout activo y receipts/sidecars rehashados para esos mismos bytes.
2. Políticas, manifests y contratos protegidos con sus SHA exactos.
3. Evidencia aceptada en `docs/current/e/smoke18/` (especialmente 18, 26, 28, 30 y 31 diciembre) y documentación de C11-C.
4. Estos documentos de continuidad, que resumen y enlazan lo anterior.
5. Handovers/prompts antiguos, sólo como contexto histórico si no contradicen lo más reciente.

No asumir que `docs/current/e/` es una fuente cronológica uniforme: contiene muchas revisiones sucesivas y decisiones supersedidas. El milestone 31-12 V6.1.1 tiene prioridad para la base de política Smoke18. Su policy SHA exacto se identifica en dos artefactos de aprobación; el payload/ZIP no se ha recuperado aún (OI-001). La continuidad 01-01 añade la reconciliación Matrix V5 → LSEQ direct source y la revisión G1 6/6 ya aceptada.

## 3. Contexto técnico inmutable

- Checkout: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- Descargas: `%USERPROFILE%\Downloads` únicamente.
- Snapshots ZIP: evidencia/contexto; nunca extraerlos sobre el checkout.
- Un solo C11-C/RAMA C; mejoras D+E aditivas; E1 único owner de procesos.
- No Git/HEAD/status/branch; `COMMITS=OPERATOR_MANAGED`.
- PowerShell 5.1 AST antes de cualquier runner `.ps1`; Python AST/compile antes de importar/ejecutar código de proyecto.
- ADD_ONLY, SHA/sidecars, receipts, idempotencia, path budget ≤220.
- Ningún cambio a `.continue/rules/CONTINUE.md`.
- Sin C++/GDExtension/MSVC/SCons/godot-cpp/MovieWriter nativo; no Media Foundation/Phase B.
- El D-only E4C Drill visual consumer no es un writer final; el wrapper E4C A/V está excluido.

## 4. No repetir

Salvo drift objetivo, no repetir:

- C11-C 2.19.12 acceptance / 52-video review.
- Smoke18 G4 306 PNG y revisión humana aceptada.
- LSEQ Loop full timebase: 3.990 source + 3.990 QImage compositions y review full-sequence PASS 6/6; WAV source readbacks, R1V/L06 y auditorías aceptadas.
- 4,380-frame QImage Drill composition/readback histórico.
- D9 E1VP4 PREPARE_ONLY de 30-12: cuatro llamadas / dos pares de paridad.
- DR-01 real MP4→QImage→MP4 diagnostic.
- D-only live audit y source export V1.1 (11/11 pins).

Primero comparar los hashes actuales con los pins de receipts. Sólo drift abre una nueva validación de la pieza afectada.

## 5. Próximo tramo

Challenge static qualification PASS está respaldado por receipt/sidecar rehashados; no repetir. Loop: Matrix V5 ya declara LSEQ `source_frames` como entrada D canónica; G1 full-timebase review PASS 6/6; no repetir captura/QImage/review. Los huecos actuales son recuperar el payload aprobado V6, actualizar en un successor ADD_ONLY el policy binding del compositor QImage (V3 lleva hash anterior), resolver colorimetría SubViewport/PNG y enlazar la composición a E1/D9 sin dispatch. La discrepancia V1.7/V1.8 sólo condiciona reutilizar el lane histórico L4 frame-zero, no LSEQ. Después Drill: especificar sink silencioso dedicado y límites exactos usando DR-01 existente; no repetir diagnóstico ni usar E4C A/V. Editorial y G5 después de que exista un recorrido de vídeo que consuma su contract.

## 6. Instalación/actualización de la continuidad

La versión de continuidad V1 se preparó en el turno anterior; V2 incluye una actualización documental controlada y dos artefactos técnicos bajo `docs/current/e/smoke18/20270101_loop_source_reconciliation/`. El overlay V2 debe verificar preimages de continuidad (V1 exacto o destino ausente) y postimages; cualquier contenido distinto es STOP. Conservar V1. No cambia fuentes del proyecto ni anclas. El ZIP no está instalado en el checkout local por ChatGPT.

Después de cada acción: añadir entrada a `EXECUTION_LOG.md`; actualizar `CURRENT_STATE.md`, `VALIDATION_REGISTER.md`, `OPEN_ISSUES.md` y `NEXT_ACTIONS.md`; actualizar ADR sólo si cambia una decisión; refrescar `HANDOVER.md` y `NEXT_SESSION_PROMPT.md`. No esperar a que un handover antiguo se vuelva incoherente.
