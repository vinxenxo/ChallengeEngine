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

No asumir que `docs/current/e/` es una fuente cronológica uniforme: contiene muchas revisiones sucesivas y decisiones supersedidas. El milestone 31-12 V6.1.1 tiene prioridad para la base de política Smoke18, con las limitaciones anotadas en OI-001.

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
- LSEQ Loop full timebase/QImage/review, WAV source readbacks, R1V/L06 y auditorías ya aceptadas.
- 4,380-frame QImage Drill composition/readback histórico.
- D9 E1VP4 PREPARE_ONLY de 30-12: cuatro llamadas / dos pares de paridad.
- DR-01 real MP4→QImage→MP4 diagnostic.
- D-only live audit y source export V1.1 (11/11 pins).

Primero comparar los hashes actuales con los pins de receipts. Sólo drift abre una nueva validación de la pieza afectada.

## 5. Próximo tramo

Challenge static qualification se comunicó PASS el 01-01, pendiente de añadir y rehashar su receipt/sidecar. La siguiente cualificación familiar es Loop: cerrar el mismatch preparer V1.8/executor V1.7, colorimetría/resampler y secuencia completa; preparar paquete acotado y solicitar one-shot TEST_ONLY antes de ejecutarlo. Después Drill: especificar sink silencioso dedicado y límites exactos usando la evidencia DR-01 existente, sin volver a correr diagnóstico ni usar E4C A/V. Editorial y G5 vienen después de que exista un recorrido de vídeo real que los consuma.

## 6. Instalación/actualización de la continuidad

La versión de este ZIP aún no está aplicada al checkout local. Instalar en `docs/continuity/` como overlay ADD_ONLY, sólo si destinos ausentes o byte-idénticos; cualquier colisión distinta es STOP. La actualización futura de estos mismos ocho ficheros se realiza como overlay documental controlado: registrar preimage SHA, nueva versión, sidecars y receipt; conservar copia/registro de la versión reemplazada. Nunca cambiar otras anclas para “hacer coincidir” la continuidad.

Después de cada acción: añadir entrada a `EXECUTION_LOG.md`; actualizar `CURRENT_STATE.md`, `VALIDATION_REGISTER.md`, `OPEN_ISSUES.md` y `NEXT_ACTIONS.md`; actualizar ADR sólo si cambia una decisión; refrescar `HANDOVER.md` y `NEXT_SESSION_PROMPT.md`. No esperar a que un handover antiguo se vuelva incoherente.
