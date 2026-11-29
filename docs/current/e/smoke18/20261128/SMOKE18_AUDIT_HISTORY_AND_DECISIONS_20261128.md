# Smoke18 — historial de auditorías, revisiones y decisiones (28/11/2026)

## 1. Alcance y fuentes

Esta consolidación une: (a) el checkout ZIP aportado por el operador el 27/11, (b) los recibos y paquetes históricos ya presentes en la Biblioteca, (c) los ensayos de runner/readiness del 28/11, y (d) el transcript PowerShell aportado por el operador el 28/11 a las 10:53. No se modificó el checkout activo durante la construcción de este overlay.

El checkout ZIP referenciado por la matriz V4 tiene SHA-256 `0e8e6f76499031912b2b85c3b74dacf98ee649d2310530015811a014bf6e6675`. La matriz conserva ese snapshot identity. El snapshot no contiene todos los medios de ejecución; el checkout local sí, como demuestra el transcript operador `PASS_SOURCE_MEDIA_REVALIDATION`. No confundir ambas fuentes.

## 2. Matriz de autoridad

- Conteo: 18 filas superiores, 6 Challenge + 6 Loop + 6 Drill.
- 18/18 `row_identity_sha256` recalculados y conservados.
- SHA raíz de matriz V4 candidata: `ea7d8d33396e8953f1dc9e8cf8de32cddadad07c1097f3e5dfc5358fe006cfaa`.
- C11-C manifest: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07` (64 hex).
- La matriz no está congelada; la identidad raíz candidata es consistente con los row identities, pero la autoridad de freeze sigue en manos del gate.

### Errores de matriz que quedan archivados

- V1: D4.8 se transcribió con 65 caracteres (una `c` adicional); no válido como SHA-256.
- V2: el SHA D4.8 quedó corregido a 64 caracteres, pero el `matrix_identity_sha256` no fue recalculado.
- V4: candidato actual, ancla D4.8 de 64 caracteres, identidad raíz recalculada; no congelado. No volver a usar V1/V2 como matriz operativa.

## 3. Evidencia terminal de familia (no repetir)

### Challenge

`E6CHALLENGERB_20261126T162227Z_8A803EE5`; 18/18 probes runtime terminales `PASS_TEST_ONLY`, seis selectores por tres variantes. Receipt `cb4553fab3c37dfb98c4f485fe3125e8582c5b7b820082aea34e4ddaed768a94`. El G2 incluyó un import de editor y 18 lecturas runtime; no generó medios ni renderer input. Autorización one-shot consumida. No repetir G2.

### Loop

`LSEQFULLTIMEBASEV1_20261125T164231Z_FCF608BF`; 6 selectores, 3.990 source frames y 3.990 QImage composites. Receipt `054932ed26a2af1ee349a51376c799e5e8bafb1ba577179061fc48cc3c66823f`; report `6895cd90001e9098d998741eb74141a846cf42cc55db33bceb3dcbd4b20e9fb6`. No audio, MP4 final ni mux. No repetir LSEQ.

### Drill

Readback E4C seis recibos, 91 source pins por fila y 1.680 controles históricos. Receipt de readback `04ea287ac6043a12de7aa2e0b7d0dee5847ed0dd69e3ebd534fe15b289f52867`. No repetir E4C; reutilizar gameplay/WAV tras rehash en checkout activo.

### G0/G3

- G0 `G0A3_20261127T164951Z_CE264929`: receipt `a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4`; cerrado PASS.
- G3 `G3CLI_20261127T205708Z_1D456212`: receipt `f34b9b7fbd9fc822e686e82f0567b4a2d0e30bd1dd3ad76a8a1b55e08b488e9e`; cerrado PASS. Preparación/readback CLI de familias, no producción A/V.

## 4. Reconciliación de medios: corrección de un diagnóstico anterior

El auditor V1 corrió contra el checkout local el 28/11 y devolvió `PASS_SOURCE_MEDIA_REVALIDATION`, exit 0, `blockers=[]`. Su reporte muestra:

- Loop: 6/6 MP4 fuente rehasheados; 12/12 manifests; 3.990 + 3.990 records; 7.980 PNG references; 7.980 archivos presentes y SHA válido; 0 missing, 0 mismatch.
- Drill: 6/6 receipts; 6/6 MP4 gameplay; 18/18 WAV A/B/C.
- Sin procesos externos, medios nuevos ni escrituras: 0/0/0.

**El primer resumen que declaraba ausentes los medios era incorrecto para el checkout local.** Se basaba solo en el ZIP de snapshot, que no contenía las fuentes binarias. Se corrige y queda supersedido por la revalidación local. El transcript original se preserva en `docs/evidence/smoke18/20261128/operator/`.

## 5. Defecto del auditor Drill V1

V1 comparaba campos incompatibles:

- Receipt E4C: `native_source.mp4`, `native_source.mp4_sha256`, `native_source.mp4_bytes`.
- Matriz Smoke18: `historical_E4C_evidence.native_source.path`, `.sha256`, `.bytes`.

V1 no normalizaba esos tres nombres; por ello marcaba `native_receipt_matrix_consistency=false` en las seis filas aunque sus archivos nativos y WAV fueran encontrados y rehasheados. Además, el estado global no propagaba ese bloqueo a partir de todos los estados por fila. V2 corrige ambos defectos: normalización explícita de campos y gate global `rows_pass == 6 && rows_blocked == 0`. Incluye test negativo que impide PASS global si queda una fila bloqueada.

La comparación estructural independiente de los seis JSON E4C contra la matriz da 6/6 recibos idénticos, 6/6 mappings de MP4 idénticos y 18/18 mappings WAV idénticos. Report SHA `2774bc378a3fd0c5788ced6b6aa1f172d680b491959bbc363847981767471a11`.

## 6. Challenge: semilla y auditor histórico

La semilla de gameplay procede de cada definición canónica y no debe fijarse globalmente a 314159. El nuevo `c11e_e6_smoke18_challenge_seed_binding_v1.py` compara selector, hash de definición y seed de matriz; expande 18 relaciones A/B/C en plan-only. No crea intents E1 ni ejecuta Godot/audio/renderer. Semillas canónicas:

| Selector | Gameplay | Music A/B | Music C |
|---|---:|---:|---:|
| CH001 | 193847 | 840001 | 840002 |
| CH002 | 987654 | 840001 | 840002 |
| CH004 | 314159 | 840001 | 840002 |
| CH005 | 998877 | 840001 | 840002 |
| CH006 | 884422 | 840001 | 840002 |
| CH007 | 7770001 | 840001 | 840002 |

A/B repite gameplay y música; C conserva gameplay y cambia solo music seed. E1 tempo y duration permanecen null.

El experimento antiguo de cambiar solo el pin del auditor Challenge falló 8/2 porque el plan de binding histórico todavía fija el hash anterior del consumer. El archivo histórico se restauró byte a byte; los recibos históricos no se reescriben. V2 separa auditoría histórica G2 de la semilla canónica y del siguiente adaptador AV.

## 7. Runner y READINESS históricos

### PLAN Runner V2 anterior

Dos runs históricos `E6SMK18PLANV2_20261128T091114Z_AF988A87` y `E6SMK18PLANV2_20261128T091115Z_A66AB383`; cada uno 268/268, 22/22 pins, 5/5 receipts, Challenge 18/18, Loop 3.990+3.990, RGB24 18/18 y Drill 6/6 receipts/91 pins/1.680 checks. Receipt hashes: `bace4d46c4a76bb80eb8451533a058420aa8c03a9de39ff93852709f24809c89` y `533db1cb3f95f1d670ab83cee3ccb3803e1744422663796216d039906770895c`.

### Orchestrator V1 anterior

Runs `E6SMK18ORCHV1_20261128T100235Z_2815C656` y `E6SMK18ORCHV1_20261128T100243Z_5A637D62`; ambos emitieron 18 filas bloqueadas, 0 ready, 268 checks V2, G4 blocked, G5 not authorized, media 0. Eran lecturas del snapshot staged incompleto; el código V1 clasificó mal la disponibilidad local de Drill/Loop. Se conservan como histórico, no como verdad del checkout local y no se repiten.

## 8. Runner V2 consolidado de esta entrega

- Orquestador V2, auditor de medios V2, seed binding Challenge y dependencia PLAN runner V2.
- Suite final del overlay instalado en clon: 57/57 tests PASS en dos procesos independientes; ver `docs/evidence/smoke18/20261128/tests/`.
- Tests incluyen: receipt schema mapping Drill, fail-closed aggregate, hashes PNG, secuencia manifests, seeds 6/18, sidecar V2 correcto, READINESS draft no armado, supervisor de procesos, fail-fast y G5 one-shot sintetizado.
- Python de prueba del entorno de construcción: 3.13.5/Linux. No es Windows Python 3.13.14.
- PowerShell 5.1 AST del nuevo instalador no puede ejecutarse desde el entorno de construcción; el propio PS1 parsea su AST en el Windows de destino antes del preflight.

## 9. Incidentes de instalador/harness

R1 V1.1.3 del overlay anterior: el operador confirmó nativamente `POWERSHELL_51_AST_PARSE=PASS/INSTALLER`, preflight PASS, y harness `PASS_APPLY_POSTIMAGE_ROLLBACK_VERIFIED`: 31 creados, 31 postimages pass, control negativo pass, 31 retirados, `LIVE_CHECKOUT_WRITES=0`. Las invocaciones posteriores del rollback independiente fallaron porque se le pasaron (1) placeholder literal, (2) receipt del harness, (3) receipt de preflight. Ninguna era un receipt `PASS_INSTALLED_ADD_ONLY`; no hubo Apply en checkout real. No repetir ese rollback: el harness ya había revertido su sandbox.

Los instaladores documentales V1/V1.2/V1.1.2 previos tuvieron respectivamente interpolación `$var:` inválida, colisiones `ADD_ONLY`, y enlace de parámetro `Bytes` con arrays vacíos. Esas versiones están retiradas. Este overlay usa un instalador nuevo, versionado, con rutas fijas adyacentes y sin escaneo recursivo de Downloads.

## 10. Estado y prohibiciones

- E6: 0/18 aceptados.
- Matriz: candidata, no congelada.
- G4: BLOCKED. La policy/manifest V2 son drafts sin argv/ejecutables/salida/presupuesto de proceso final fijados.
- G5: NOT_AUTHORIZED. No consumir one-shot.
- No ejecutar medios de producción todavía. No rerun G2/LSEQ/E4C.
- El siguiente trabajo es implementar los tres adaptadores audiovisuales, revalidar el media audit V2 en el checkout local, finalizar especificación G4 y pedir las dos aprobaciones exactas por hash de forma separada.
