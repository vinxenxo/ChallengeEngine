# Registro de documentos retenidos por referencias — V2

## V228 — retenido

| Campo | Valor |
|---|---|
| Documento | `docs/current/e/C11E_CURRENT_AUTHORITY_20261124_V228.md` |
| Bytes | 3.246 |
| SHA-256 | `43b754bbe518015ef45c283671a16d1f0856655cbf6b42c1828c4c82156cb9a0` |
| Sucesor de navegación | `docs/current/e/C11E_CURRENT_AUTHORITY_20261127_V240.md` |
| Clasificación | `RETAINED_REFERENCED_HISTORICAL_COMPATIBILITY` |
| Decisión | Mantener en su ruta actual; no mover ni editar el recibo que lo referencia. |

**Referencia entrante observada en el checkout real:**

`artifacts/tests/c11e/e6_l4_attempt5_qimage_recovery_v6_package_closure_v1_install/QIMGCLSV1INST_20261124T182421Z_F713FD5E/C11E_E6_L4_ATTEMPT5_QIMAGE_RECOVERY_V6_PACKAGE_CLOSURE_V1_INSTALL_RECEIPT.json`, línea 21, literal `C11E_CURRENT_AUTHORITY_20261124_V228.md`.

El archivo recibo no estaba incluido como payload en el AI-work snapshot V3: su ruta supera el umbral de longitud de ruta configurado por Make_zip V3. El manifiesto de snapshot registró su ruta como omitida, pero no incluyó sus bytes ni su SHA-256. Por eso el `Plan` vivo fue la primera comprobación que pudo resolver la dependencia real. La herramienta V2 verifica en el checkout la existencia, línea y hash del recibo, y escribe los valores medidos en los recibos de ejecución.

## Política

- No mover V228 mientras esta referencia exista.
- No editar ni reescribir el recibo histórico.
- Si la referencia se migra en el futuro, hacerlo mediante una operación independiente, con actualización referencial explícita, preflight y hashes; no como parte de esta limpieza documental.
- Cualquier nueva referencia a alguno de los 186 candidatos bloquea la reorganización. No se aceptan excepciones implícitas.
