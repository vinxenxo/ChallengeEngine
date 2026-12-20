# Smoke18 H2/H3/H4 V3.2 — conciliación y continuación activa

Fecha: 20-12-2026. La ejecución activa V3.2 está pendiente.

## Hallazgo V2 verificado

El ZIP de evidencia V2 tiene SHA-256 `d921ef9af56a99e737fc7f765df3d68f6dd09cb431a13dccf422c9562f250900`. El log registra `Ran 98 tests`, `FAILED (failures=1, errors=13)` y `EXIT_CODE=1`. Los 14 bloques están confinados al test module y adaptador histórico H1 V2 R4 sin sufijo de sucesor.

- Trece errores son `KeyError: 'gameplay_seed'`: el adaptador R4 histórico intenta leer `intent.request.gameplay_seed`, mientras que el contrato E1 de la rama vigente usa `intent.seed_domains.gameplay.value` y `intent.seed_domains.music.value`.
- Un test falla por discordancia del literal de error: el test espera `R4_REQUEST_ID_MUST_USE_R4_CH004_NAMESPACE`, pero el adaptador emite `R4_REQUEST_ID_MUST_MATCH_FIXED_CH004_REVIEW_CANARY`.
- Los otros 78 tests pasaron en aquella misma ejecución: H1 base 15, R4.1 20, R4.2 21, H2 11, paquete H2/H3 7 y H4 4. No se repiten; se validan sus fuentes por SHA exacto antes de continuar.

No se corrige ni reemplaza el adaptador R4 histórico. Se conserva su fuente y sus 20 tests. R4.1/R4.2 son los sucesores activos y sus suites ya pasaron.

## Incidente V3.1 y corrección V3.2

V3.1 pasó el AST PowerShell 5.1 y se detuvo inmediatamente al buscar `SMOKE18_H2_H3_H4_V3_PAYLOAD_MANIFEST_V1.json`. El ZIP realmente contiene `SMOKE18_H2_H3_H4_V3_1_PAYLOAD_MANIFEST_V1.json` y `SMOKE18_H2_H3_H4_V3_1_BUNDLE_MANIFEST_V1.json`. La ejecución se produjo antes de validar payloads, escribir documentos o iniciar procesos Python; por tanto V3.1 no hizo escrituras en el checkout ni consumió preparaciones.

V3.2 elimina los nombres codificados. Localiza exactamente un `*_BUNDLE_MANIFEST_V1.json`, lee de él el nombre del manifiesto de payload, exige que sea un nombre de archivo sin rutas, valida el nombre del runner/version y después verifica su SHA. Esto evita que el identificador de versión del ZIP y el nombre del manifiesto vuelvan a divergir. Mantiene declarada la ruta `$h4Receipt` y el guard de outputs que ya se había corregido en V3.1.

## Alcance del runner

1. Verifica los cuatro logs V2 originales y sus hashes, incluyendo la firma exacta 98/98 y los 14 bloques legacy.
2. Revalida por SHA los 15 pins protegidos, 12 herramientas/fixtures y los seis ficheros de tests actuales (78 métodos). No repite `unittest` ni la instalación previa 29/29.
3. Añade ocho documentos/prompts V3.2 mediante ADD_ONLY, sin replacements y con límite de ruta 220 caracteres.
4. Ejecuta H2 route preflight, H3 ValidateOnly y H4 source inventory sobre el checkout activo, con stdout/stderr separados y recibos externos.
5. Solo si los tres procesos salen con código 0 y H4 informa `PASS_READ_ONLY_SOURCE_INVENTORY`, comprueba ausencia de outputs anteriores y ejecuta L4 v1.8 PrepareOnly seguido de H3 Challenge PrepareOnly.

Si H2/H3/H4 no pasan, no se invoca L4 ni H3 PrepareOnly. Si ya hay un root L4 o cualquiera de los cinco roots de request Challenge, las preparaciones se omiten para impedir duplicados.

## Límites

- Checkout directo `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; no clonar; no Git/HEAD/branch/status.
- ZIPs solo como entrega/evidencia; nunca extraer sobre checkout.
- Windows PowerShell 5.1 y AST nativo obligatorio; ADD_ONLY, sin reemplazos, paths <=220.
- Sin Godot, FFmpeg, FFprobe, D3, audio, PCM, mux, video encode, dispatch, BatchId ni renderer de producción en esta fase.
- C11-C freeze, D4.8 V2, Matrix V5, G4 y revisión humana de 306 PNG permanecen protegidos/cerrados.
- `release_authority=NONE`; Smoke18 sigue 0/18 filas finales aceptadas.

El resultado positivo de V3.2 solo cerrará conciliación, preflights activos y preparaciones de metadatos. No equivale a visuales silenciosos ni a aceptación Smoke18. El objetivo sigue siendo completar las 18 filas con visuales silenciosos verificables, QA y revisión requerida, y después G5 con manifiesto final y aprobación one-shot independiente.
