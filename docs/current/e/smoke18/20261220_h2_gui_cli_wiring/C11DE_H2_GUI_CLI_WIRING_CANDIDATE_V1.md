# C11-E H2 GUI/CLI route wiring — candidate V1

**Status:** `CANDIDATE_ONLY_VALIDATE_ONLY_NOT_APPLIED`  
**Baseline:** `ChallengeEngineV01_STATELESS_AI_WORK_20261220_220459_504_e0d8ca39.zip`  
**Snapshot SHA-256:** `3314951cba1e071e668d96850839e58214fd62007607c343debbd8fb1805eb51`

## Resultado de inspección

La snapshot confirma que H2 ya dispone de `prepare_family_route()` y `validate_gui_cli_parity()`, pero las entradas GUI y CLI todavía llamaban directamente al servicio E1 y no devolvían/guardaban el plan H2. La propuesta hace que ambas entradas utilicen el mismo facade H2, valide el hash propio del plan y exija que las diferencias de origen GUI/CLI no alteren la semántica de la ruta.

La integración permanece expresamente en `PREPARE_ONLY`: el resolver no invoca el adapter, no emite entrada al renderer y mantiene cerrados Godot, FFmpeg, FFprobe, D3, audio, mux, medios y release.

## Evidencia reproducida en la snapshot

| Familia | Adapter resuelto | Pins GUI / CLI | Paridad semántica |
|---|---|---:|---|
| Challenge | `C11DE_H1_V2_CHALLENGE_FACTORY` | 3 / 3 | PASS |
| Loop | `C11DE_LSEQ_P09_LOOP_VISUAL_PIPELINE` | 6 / 6 | PASS |
| Drill | `C11DE_E4C_DRILL_VISUAL_QIMAGE_PIPELINE` | 4 / 4 | PASS |

Prueba con fixtures reales existentes E5: `CHALLENGE-A.json`, `LOOP-A.json`, `DRILL-A.json`. Resultado repetido en el entorno de análisis: `PASS_H2_GUI_CLI_ROUTE_PARITY_PREPARE_ONLY`; los hashes de los planes son distintos entre GUI y CLI porque la identidad registra `request_origin`, pero el comparador H2 confirma igualdad semántica de `schema`, familia, clave de selección, adapter, identidad semántica, source pins y gobernanza.

Se exige que Loop aporte un `selection.subtype_id` explícito. Un fixture legado sin subtipo no debe activar `auto` ni fallback; el contrato falla cerrado.

## Cambios propuestos

Solo dos reemplazos de fuentes existentes:

- `c11c-suite/c11c-producer/main.py` — base SHA-256 `86eeca0c3fc37105c1202295db3f27e6dc249f4eafdcb48c5709cd2d76164393`; candidato `b92abb4f37a805a3760addc316d6063c9f8c8ce37b38d669940fd6be041a03b4`.
- `c11c-suite/c11c-producer/c11e_production_cli.py` — base SHA-256 `3e530e535accc31455207d1e8e3253140c95b390348b4ee252ec8b5ee140869a`; candidato `5a43a1173f11c7e61c687d0d86b77b9646130cf300240d051d5517de97f1ed64`.

No se reemplazan `c11e_production_service.py` (`e5dbf9...dce87`) ni `c11de_family_dispatcher_h2_v1.py` (`36f7b8...3b597`). Se preservan también el freeze C11-C, D4.8 V2, Matrix V5, manifiesto/recibo P14 y recibos H1 R4.2.

El archivo de test nuevo se propone como ADD_ONLY en `tests/c11de/test_c11de_h2_gui_cli_wiring_v1.py`. La documentación y los cuatro prompts se añaden con nombres versionados nuevos, sin reemplazar archivos anteriores.

## R4.2 y CH004: corrección de continuidad

El checkout incluye los recibos de instalación de código y documentación R4.2 (`PASS_INSTALLED_FINAL_STATE`) y el recibo canario `PASS_PHYSICAL_REVIEW_VIDEO_QC`, MP4 SHA-256 `3512c66b6876235c3424e7c8dc2c2e83feb28b2af2ac6c958694f32dd1697c66`. El campo `human_review` del recibo sigue `PENDING`; no se afirma aprobación humana formal. El texto V181/V72/V66/V58/V298 que los sitúa como pendientes de instalación/canario es obsoleto y queda corregido en los sucesores versionados de este paquete.

## Validación de operador

El runner `RUN_H2_GUI_CLI_WIRING_VALIDATE_ONLY_V1.ps1`:

1. valida su propio AST con PowerShell 5.1 antes de operar;
2. comprueba SHA-256 de las dos fuentes base, E1 service, H2 resolver, pines protegidos, recibos R4.2 y Python 3.13;
3. analiza ambas fuentes candidatas y ejecuta diez tests estáticos;
4. repite preparación E1 y paridad H2 GUI/CLI de los tres fixtures existentes;
5. emite el recibo únicamente en `OutputRoot`, que debe estar fuera del checkout.

Ambas fuentes candidatas fijan el SHA del resolver H2 antes de importarlo y rechazan rutas que escapen del checkout. No instala archivos, no contiene acción Apply, no escribe dentro del checkout, no ejecuta GUI, Godot, FFmpeg, FFprobe ni herramientas de audio y no crea medios.

## Autorización posterior

La sustitución de `main.py` y `c11e_production_cli.py` requiere aprobación explícita ligada a ambos pares de hashes indicados arriba. No se debe ejecutar Apply hasta disponer de esa autorización. El paquete no contiene instalador Apply.

La aprobación H2 no autoriza H3/H4 de producción, D9, D3/G5, audio, PCM, mux, dispatch real, BatchId, promoción o release.
