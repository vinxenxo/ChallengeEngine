# Revisión del instalador y suite Smoke18 — 28/11/2026

## Implementación

El overlay tiene un único launcher `INSTALL_SMOKE18_DAY28_OVERLAY_V2.ps1` y un helper Python de transacción. El launcher se parsea a sí mismo con `System.Management.Automation.Language.Parser` antes de invocar Python. El ZIP y su sidecar se localizan por nombre exacto en `%USERPROFILE%\Downloads`; no hay `Get-ChildItem -Recurse`, escaneo de Downloads, argumento de ruta manual ni placeholder de receipt. La raíz del proyecto se descubre desde el directorio actual/ancestros, con un único fallback convencional bajo `%USERPROFILE%\Projects\ChallengeEngineV01_STATELESS`.

El helper verifica SHA sidecar, CRC, conjunto exacto de miembros, manifest, tamaño/SHA de payloads, scripts extraídos vs ZIP, C11-C y D4.8 V2. Todas las rutas son relativas/canónicas, con colisiones case-insensitive y enlaces simbólicos prohibidos. La política es ADD_ONLY: destino ausente o NOOP byte-identical; nunca sobrescribe.

La publicación de cada archivo escribe primero un temporal hermano, verifica bytes y SHA y publica el destino mediante creación exclusiva. Un conflicto que aparece durante la escritura detiene el lote y revierte solo los postimages creados que todavía coinciden. El rollback valida la transacción completa antes de borrar, preserva NOOP_IDENTICAL y el modo Rollback descubre automáticamente el último receipt de Apply válido de este ZIP en TEMP.

## Harness de seguridad

`-Mode Verify` realiza preflight del checkout y un ensayo aislado: (1) preexistente idéntico NOOP, (2) Apply de los demás payloads, (3) segunda pasada idempotente, (4) colisión ADD_ONLY divergente antes de cualquier escritura parcial, (5) control negativo de rollback con un postimage alterado, (6) restauración y rollback exacto. El ensayo solo opera en TEMP y comprueba anclas intactas y `LIVE_CHECKOUT_WRITES=0`.

## Pruebas de código

La suite integrada del overlay, ejecutada desde un clon con el paquete instalado, tiene 57 tests y pasó en dos procesos independientes; ver `docs/evidence/smoke18/20261128/tests/SMOKE18_DAY28_TESTS_FINAL_PASS1.log` y `...PASS2.log`. Incluye auditoría media V2, normalización E4C, bloqueo por fila, seeds Challenge, Orchestrator READINESS/EXECUTE fail-closed y seis pruebas del instalador/harness. Las 57 pruebas se ejecutaron después de aplicar el overlay a un clon aislado con anclas inmutables; `PYTHONDONTWRITEBYTECODE=1` y `-p no:cacheprovider` evitan modificar los postimages durante el ensayo. `py_compile` también pasó; el runtime de esta construcción fue Python 3.13.5/Linux.

## Paquete y ensayo transaccional

El manifiesto final contiene 136 archivos ADD_ONLY, además de README, launcher, helper Python y manifiesto (140 miembros ZIP). El verificador independiente ejecuta preflight y harness sobre un clon aislado: Apply inicial (149 archivos nuevos + 1 NOOP idéntico), segunda pasada (136 NOOP), control de colisión, control negativo de rollback y retirada exacta. La instalación de ensayo sobre el clon se verifica además con la suite de 57 tests y se revierte automáticamente; solo quedan las dos anclas protegidas. Los logs de verificación del ZIP se entregan junto al paquete porque no se pueden auto-incluir sin cambiar el hash del propio ZIP.

## Límite de validación nativa

El entorno de construcción no dispone de Windows PowerShell 5.1. Por tanto, **no se declara pasado el AST nativo del nuevo launcher**. El primer `-Mode Verify` en Windows PowerShell 5.1 ejecuta el parser real; si hay un error sintáctico, falla antes del preflight y de cualquier write. La instalación Apply solo está permitida mediante `-Mode Apply` y vuelve a ejecutar preflight+harness, además de exigir el SHA aprobado exacto del ZIP.
