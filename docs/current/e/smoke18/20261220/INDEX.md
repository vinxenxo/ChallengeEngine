# C11DE — índice del hito de recuperación H1 V2 R3 (20-12-2026)

Punto de entrada para actualizar la factoría C con las capas D+E y completar Smoke18 sin reconstruir subsistemas aceptados.

## Documentos de esta fase

1. `C11DE_ARCHITECTURE_RECOVERY_MILESTONE_20261220_V2.md` — misión, evidencia, H1 y límites.
2. `C11DE_H1_V1_FAILURES_AND_H1_V2_CORRECTIVE_RECORD_20261220_V1.md` — fallos de H1 V1 y correcciones H1 V2.
3. `C11DE_H1_V2_INSTALLER_REPAIR_R3_20261220_V1.md` — causa exacta de la instalación R2 fallida y validación R3.
4. `C11DE_REUSE_MATRIX_AND_DOCUMENT_RECONCILIATION_20261220_V2.md` — qué conservar de C y D+E.
5. `C11DE_SINGLE_FACTORY_ROADMAP_20261220_V178.md` — ruta finita hasta Smoke18, E7 y E8.
6. `C11DE_H1_V2_OPERATOR_INSTALL_GUIDE_20261220_V2.md` — nombres inequívocos, instalador R3 y pruebas posteriores.

## Prompts vigentes

- `prompts/C11E_MASTER_HANDOVER_20261220_V69.md`
- `prompts/C11E_CONTINUATION_MASTER_PROMPT_20261220_V63.md`
- `prompts/C11E_FIRST_PROMPT_20261220_V55.md`
- `prompts/C11E_NEXT_WINDOW_START_PROMPT_20261220_V295.md`
- `prompts/README_C11E_PROMPT_ENTRYPOINTS_20261220_V7.md`

## Orden de instalación

1. Documentación R3 (12 payloads, ADD_ONLY).
2. Código H1 V2 R3 (12 documentos idénticos, 8 archivos nuevos y 2 replacements SHA-preimage).
3. Tests focalizados, seis ValidateOnly, PrepareOnly CH004 y AST del launcher derivado.

## Estado

`R3_PACKAGES_BUILT_AND_STAGING_VALIDATED; CHECKOUT_INSTALLATION_PENDING; RUNTIME_HELD`. Los intentos R2 fallaron antes de cualquier escritura; sus marcadores manuales `PASS` posteriores no son recibos.

No se modifican `CONTINUE.md`, archivos `.continue`, C11-C freeze, D4.8 V2, Matrix V5, D9.10, P08/P09 ni medios. Sin runtime, D3, audio o mux.
