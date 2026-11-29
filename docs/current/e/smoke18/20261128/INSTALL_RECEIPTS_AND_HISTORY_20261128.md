# Historial de instalador/harness y reglas del nuevo overlay

## R1 V1.1.3 anterior

El operador confirmó `POWERSHELL_51_AST_PARSE=PASS/INSTALLER`, `OVERLAY_STATUS=PASS_PREFLIGHT_ONLY_NOT_INSTALLED`, y posteriormente `HARNESS_STATUS=PASS_APPLY_POSTIMAGE_ROLLBACK_VERIFIED`. El harness creó 31 payloads, verificó 31 postimages, pasó el negative control, retiró 31 postimages y declaró `LIVE_CHECKOUT_WRITES=0`.

Los intentos posteriores de rollback independiente no usaron un receipt de Apply válido (placeholder, receipt de harness y receipt de preflight). Se cerraron fail-closed; el harness ya había revertido su sandbox. No hubo instalación en el checkout real y no hay rollback pendiente.

## Versiones retiradas

- V1: interpolación PowerShell `"$relative:$actual"` causó `ParserError`.
- V1.2: colisiones ADD_ONLY en rutas ya existentes.
- V1.1.2: enlace obligatorio de parámetro `Bytes` con `byte[]` vacío falló por ausencia de `AllowEmptyCollection`.
- V1.1.3 R1: harness pasó en TEMP; rollback manual posterior fue invocado con receipts no compatibles.

## Este overlay

El instalador nuevo utiliza `$PSScriptRoot` para encontrar el ZIP y su módulo Python adyacente; nunca rastrea Downloads ni pide rutas de ficheros individuales. El root del proyecto se descubre recorriendo solo el directorio actual y sus padres hasta el marcador C11-C. El modo predeterminado es preflight sin escribir. `-Harness` ensaya Apply/postimage/negative-control/rollback en TEMP. El modo `-Apply` exige el SHA-256 exacto del ZIP y valida anclas, manifest, parents, collisions y preimages antes de cualquier escritura. Rollback automático retira solo archivos nuevos de esta transacción y solo tras validar todos los postimages.

La rama PowerShell 5.1 AST no puede ejecutarse en el entorno de construcción; el script la analiza localmente con el parser nativo antes de llamar a Python.


## Overlay V2 del 28/11/2026

El nuevo paquete consolida runner, auditorías y revisiones en `docs/current/e/smoke18/20261128/` y `docs/evidence/smoke18/20261128/`. El instalador detecta el checkout desde CWD/ancestros o una ruta fija conocida; busca el ZIP por nombre exacto en `%USERPROFILE%\Downloads` y no hace búsquedas recursivas ni solicita rutas de recibos. `Verify` ejecuta AST nativo PS 5.1, SHA/CRC/manifest/anchors y harness aislado. `Apply` exige el hash exacto del ZIP y reejecuta Verify; `Rollback` descubre por sí mismo el último receipt válido de Apply.

La validación del código integrado V2 obtuvo 57/57 tests en dos procesos independientes sobre un clon aislado con el overlay instalado. El paquete contiene 136 archivos de proyecto ADD_ONLY y 140 miembros ZIP en total. Los resultados detallados del harness de paquete se entregan junto al ZIP, porque añadir el resultado de verificación del ZIP dentro del propio ZIP alteraría su SHA.

El parser de PowerShell 5.1 está implementado en el launcher, pero su ejecución nativa de la versión V2 sigue pendiente en Windows; no se confunde el `py_compile` ni las pruebas Python con ese AST.
