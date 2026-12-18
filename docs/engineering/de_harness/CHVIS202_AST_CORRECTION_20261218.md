# CHVIS201 — corrección del materializador V2

Fecha: 2026-12-18

## Causa raíz

El materializador CHVIS201 V1 codificó el pin SHA-256 de D4.8 R1V V2 con 63 caracteres: omitió una `d` después de `ca28`. El checkout del operador y el snapshot base del 2026-12-14 contienen los mismos 12.996 bytes y el hash íntegro de 64 caracteres:

`0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`

El pin C11C Freeze coincidía. El bloqueo sucedió en ValidateOnly/Apply antes de crear archivos; no se modificaron anclas ni payloads en el checkout. No se debe cambiar D4.8 para acomodar el error del instalador.

## Corrección V2

- Se corrige únicamente el digest hardcodeado del ancla D4.8.
- Se añade comprobación de formato SHA-256 (exactamente 64 caracteres hexadecimales) para todos los pins antes de validarlos contra el checkout.
- Se corrige en el README el comando de pruebas a `python -m unittest discover -s tests\c11e -p test_chvis201_drill_region_compat.py -v`.
- Se mantiene el ZIP funcional CHVIS201, mismo runner, mismo manifest de ejecución, mismo P14, mismo run `CH201_8E3A29C7F1044BD08C2F61A9B7D5E403`, mismo scope y mismas aprobaciones. No se regeneran escenarios, semillas, argumentos, capturas, editorial ni composición.
- Modo ADD_ONLY, dos pasadas directas sobre checkout activo, runtime no iniciado por el materializador.

## Restricciones

C11C Freeze y D4.8 R1V V2 siguen protegidos e inmutables. No reejecutar CHVIS200, Challenge ni Loop. No borrar `v15`; `v16` se crea solo por la ejecución CHVIS201. No G5, audio, FFprobe, mux, encode, dispatch ni release.


---

## Actualización autoritativa — 2026-12-18 — CHVIS202

### Causa de CHVIS201 V2 preflight

La inspección de `compose_drill_frame()` (líneas 628–752 del fichero protegido) mostró seis comparaciones de recortes, no cuatro: PRE_ROLL compara body_before/body_after y footer_before/footer_after (4 llamadas); GAME compara body_before/body_after (2 llamadas). Los nombres body se repiten entre fases. CHVIS201 V2 contó los cuatro nombres únicos como si fueran cuatro llamadas y bloqueó el preflight. El one-shot CHVIS201 no se ejecutó y no consumió marcador.

### CHVIS202 preparado

- Run: `CH202_8F2B51C7E9A64D0FB2C4A7D163E5B908`.
- P14: `P14-SMOKE18-G4-ONE-SHOT-20261218-CHVIS202`.
- Runner: `tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis202_v1.py`.
- Manifest: `artifacts/tests/c11e/e6_g4_smoke18_visual_v17_control/G4_EXECUTION_MANIFEST_FINAL_V1.json`.
- Output nuevo: `artifacts/tests/c11e/e6_g4_smoke18_visual_v17`.
- D-only V3 SHA pin: `89b1cecefab10a1494b3fb033ec33feb1de93d66a176f9b7f365825d4a6c00ae`.
- AST exacto: dos grupos de condiciones, PRE_ROLL=4 llamadas y GAME=2; se valida que todas y solo esas seis se transformen. Cualquier llamada candidata fuera de esos grupos provoca fallo cerrado.
- Se preservan las cinco protecciones `setsize`, el helper full-frame y las llamadas de fotograma completo. El compositor D-only V3 no se modifica en disco.

### Estado que se hereda

CHVIS200 completó y dejó reutilizables Challenge (18/18, 117 pares, 234 PNG) y Loop (6/6, 3.990 fotogramas, 18 PNG). CHVIS201 V2 materializador pasó en el checkout activo (24/24, Apply 1=24 nuevos, Apply 2=24 idénticos y test previo 10/10), pero el preflight del runner detuvo antes de la ejecución al encontrar la cardinalidad seis. No hay un one-shot CHVIS201 consumido. CHVIS202 reutilizará esas evidencias en solo lectura y solo ejecutará Drill (4.380 composiciones, 54 PNG).

### Próximos pasos

Aplicar el paquete CHVIS202 con ValidateOnly + dos Apply directos al checkout activo; ejecutar su unittest discover; hacer `--preflight-only`; y ejecutar `--execute` una única vez solo tras preflight PASS. No limpiar v15/v16 ni repetir CHVIS200/201. G5/audio, FFprobe, mux, encode, dispatch y release continúan no autorizados. E6 permanece 0/18 hasta revisión humana.
