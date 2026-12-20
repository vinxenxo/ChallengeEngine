# Smoke18 H2/H3/H4 V3.3 — corrección de esquema y continuación activa

Fecha: 20-12-2026. Estado al construir este paquete: V3.2 instaló correctamente ocho documentos ADD_ONLY y validó los 15 pins protegidos y 12 pins de herramientas/fixtures. Se detuvo antes de H2/H3/H4 activos, al aplicar una expresión regular demasiado estricta sobre el código R4.1.

## Diagnóstico V3.2

El runner buscaba el fragmento `intent]["seed_domains"]...`, pero el código Python literal contiene `base_prepared["intent"]["seed_domains"]["gameplay"]["value"]` y su equivalente `music`. La comilla de cierre de `intent` forma parte del texto y no estaba contemplada por la expresión regular del runner. No es un fallo del adaptador ni deriva de un cambio de contrato.

Comprobación independiente sobre los archivos de código publicados y fijados por SHA:
- R4.1: `c7b2915b02320927267774a72432dc1e54b3183d191f3b549ad283b8be369296`; las lecturas `seed_domains.gameplay.value` y `seed_domains.music.value` están presentes.
- R4.2: `9a9f34dd5a5707fb71a2b0654796d24898bb90abd4a48548a5d26b65179c1069`; ambas lecturas están presentes.
- R4.1/R4.2 permanecen sin modificaciones. El fallo corresponde exclusivamente a la condición PowerShell del runner V3.2.

## Estado heredado comprobado

- V3.2: AST PS5.1 PASS; 15/15 pins protegidos; 8/8 documentos ADD_ONLY instalados y postimages verificadas; 12/12 pins de herramientas/fixtures.
- V3.2 se detuvo antes de ejecutar Python H2/H3/H4 o L4/H3 PrepareOnly.
- Suite V2 histórica: 98 tests; 14 errores/fallos confinados al adaptador R4 sin sufijo; 78 tests de alcance actual pasaron y no se repiten.
- G4 y revisión humana de 306 PNG continúan cerrados. No repetir.

## Corrección V3.3

V3.3 reemplaza la comprobación defectuosa por una búsqueda literal de los dos segmentos exactos ` ["seed_domains"]["gameplay"]["value"] ` y ` ["seed_domains"]["music"]["value"] ` en las dos fuentes R4 sucesoras, manteniendo los pins SHA antes de inspeccionar texto. Verifica los ocho postimages documentales V3.2 y no reinstala ni reescribe esos archivos. Añade estos documentos/prompts V3.3 con política ADD_ONLY.

Después revalida la evidencia V2, los 15 pins protegidos, 12 pins de herramientas/fixtures y los seis ficheros de tests vigentes por SHA/cantidad de métodos. No vuelve a ejecutar unittest. Ejecuta H2 route preflight, H3 ValidateOnly y H4 source inventory sobre el checkout activo, con stdout/stderr separados y recibos externos. Solo si los tres exit codes son cero y H4 devuelve `PASS_READ_ONLY_SOURCE_INVENTORY`, y si no existen resultados previos, inicia L4 v1.8 PrepareOnly y H3 Challenge PrepareOnly.

## Límites

- Checkout directo `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`; no clonar; no Git/HEAD/branch/status.
- ZIPs solo como entrega/evidencia; nunca extraer sobre checkout.
- Windows PowerShell 5.1 y AST nativo obligatorio; ADD_ONLY, sin reemplazos, paths <=220.
- No ejecutar Godot, FFmpeg, FFprobe, D3, audio, PCM, mux, video encode, dispatch, BatchId ni renderer de producción en esta fase.
- C11-C freeze, D4.8 V2, Matrix V5, G4 y revisión humana de 306 PNG permanecen protegidos/cerrados.
- `release_authority=NONE`; Smoke18 sigue 0/18 filas finales aceptadas.

El éxito de V3.3 solo cerrará inventario/preparaciones. No equivale a visuales silenciosos ni a aceptación Smoke18. El objetivo sigue siendo completar 18 vídeos silenciosos D-composited verificables, QA/revisión y después G5 con manifiesto final y aprobación one-shot independiente.
