# C11DE — roadmap de una sola factoría V178

**Fecha:** 20-12-2026  
**Misión:** terminar Smoke18 y actualizar C con D+E.  
**Estado:** `H1_V2_R3_PACKAGES_REBUILT_STAGING_VALIDATED; CHECKOUT_INSTALLATION_PENDING; RUNTIME_HELD`.

## Principio rector

Una sola factoría normalizada, construida sobre C y enriquecida con D+E. C conserva sus backends físicos por familia; D+E aporta solicitud, editorial, layout/presentación y música. No se construye renderer universal ni captura paralela.

## Estado de entrada

- C11-C 2.19.12 y freeze permanecen inmutables y autoritativos.
- Hito documental Factory Recovery V1 instalado; CHVIS212 PASS en Windows.
- H1 V1 retirado antes de instalación.
- H1 V2 R2 no fue instalado: ambos instaladores fallaron bajo StrictMode por variable SHA no declarada. Los marcadores manuales posteriores al error no cuentan.
- H1 V2 R3 reconstruido con instaladores únicos; staging sobre el snapshot exacto pasó 106/106 pruebas focalizadas, seis ValidateOnly y PrepareOnly CH004.
- El contrato E6 ahora pinnea hashes reales para consumer GDScript y builder E4A.6; son dos replacements explícitos con preimage SHA.
- E1 continúa PREPARE_ONLY; dispatcher GUI/CLI común aún no conectado.
- G4/306 PNG, E4B, E4C y E5 se conservan; no repetir sin drift.

## H1 — Challenge: puente mínimo C + consumer D existente

1. Instalar el overlay documental R3 y después el code overlay R3 usando el orquestador único; exigir AST PS 5.1, recibos y segunda aplicación idempotente.
2. Ejecutar H1 15/15, envelope E4A.6 17/17, readback 38/38 y contrato E6 36/36 una sola vez.
3. Ejecutar ValidateOnly de los seis Challenge y PrepareOnly CH004 (14 metadata files).
4. Parsear AST del launcher C derivado. Revisar once transformaciones ancladas y preservación del launcher original.
5. No ejecutar Godot ni medios aún.

## H1-R — un único canary físico

Una ejecución CH004, no seis canaries. Sólo tras autorización operativa exacta: selector, seeds, envelope SHA, derived launcher SHA, salida review, Godot Movie Maker, FFmpeg final video y FFprobe QC. Debe validar el MP4 silencioso 30 fps/450 frames y cero audio. Sin D3 ni mux en este canary.

## H2 — dispatcher común E1 para GUI y CLI

Conectar el servicio E1 existente a un único dispatcher. La resolución de request, seed domains, editorial efectiva, perfil y receipt no deben tener implementaciones distintas entre GUI y CLI. Selección de adapter por familia. `PREPARE_ONLY` nunca implica permiso de ejecución.

## H3 — adapters existentes de Loop y Drill

- Loop: launcher C + fuente LSEQ directa + D9.10/P08 + compositor P09 QImage V3.
- Drill: launcher C/Godot + E4C video-only + consumidor/compositor QImage D-only R6.
- Reutilizar pruebas, fuentes y recibos aceptados. No rehacer Loop/Drill ni repetir E4B/E4C salvo drift.

## H4 — música y entrega A/V común

- Challenge: D3 V5 con contrato de tempo/duración y mastering aprobado.
- Loop/Drill: FAMILY_MUSIC_V4 según contratos actuales.
- `gameplay_seed` y `music_seed` independientes; A/B misma seed musical y C distinta.
- Audio y mux sólo después de autorización; FFprobe valida streams, formato, duración y sincronía.

## H5 — Smoke18 final

Una pasada final coordinada de 18 filas (6 Challenge, 6 Loop, 6 Drill) usando la factoría integrada. Reutilizar G4/306 PNG y revisiones E4B/E4C/E5 si sus source pins no cambiaron. Producir los MP4 A/V exigidos por la matriz vigente, FFprobe y receipts por fila; completar QA editorial, visual, audio y sync; obtener revisión humana final. E6 no se cierra con preflight: requiere evidencia física y aceptación.

## H6 — Matrix101 y cutover

E7 Matrix101: 54 Challenge + 27 Loop + 20 Drill = 101 nominal; 008/009 bloqueados hasta resolver el conflicto 11s/12s. E8 compara factoría C histórica contra C+D+E, ejecuta regresión final, valida GUI/CLI y A/V, recibe aceptación independiente y prepara cutover formal. C sigue autoritativo hasta decisión.

## Presupuesto finito de pruebas

| Momento | Ejecutar una vez | No repetir |
|---|---|---|
| H1 R3 install | AST de los dos instaladores, ValidateOnly/Apply/Apply y recibos | No volver a probar instaladores antiguos R1/R2 |
| H1 tests | 15+17+38+36, seis ValidateOnly, PrepareOnly CH004, AST derivado | Auditorías globales, 29 CHVIS212, G4 |
| H1-R | Un canary CH004 autorizado | Cinco canaries adicionales sin causa |
| H2 | `self_test.py`, GUI contract y parity GUI/CLI tras dispatcher | E1 prep tests inalterados |
| H3 | Tests del adapter modificado; un output integrado por familia en Smoke18 final | E4B/E4C suites aceptadas |
| H4 | Seed isolation, D3 y mux focalizados | Repetir pruebas históricas de audio sin drift |
| H5 | QA/FFprobe/visual/audio para 18 filas finales | Regenerar las 306 PNG |
| H6 | Una regresión E8 tras estabilización | Reabrir auditorías aceptadas sin drift |

## Condiciones de parada

- SHA, preimage o pin falla: detener; no Apply parcial.
- AST PS 5.1 falla: detener y corregir antes de instalar.
- Un test falla: corregir raíz y repetir sólo el test afectado y la suite cuyo código cambió.
- Derivado C se desvía de once transformaciones: detener; no ejecutar.
- Autorización one-shot consumida: no reusar.
- No modificar C11-C freeze, D4.8 V2, Matrix V5, D9.10, P08 ni P09 por conveniencia.
