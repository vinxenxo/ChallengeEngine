# C11-E Smoke18 — handover de AI Work Snapshot V3

**Fecha:** 29-11-2026  
**Autoridad:** este handover describe la herramienta de snapshot; no es una autorización de ejecución Smoke18.

## Objetivo del siguiente intercambio

El operador necesita entregar un snapshot que podamos inspeccionar en Biblioteca sin intentar cargar varios gigabytes de medios históricos. El snapshot V3 está diseñado para transportar el código y la evidencia textual, conservar hashes del material audiovisual C11-E dentro del alcance y llevar solo seis medios de referencia. El objetivo es que, una vez recibidos ZIP, sidecar y recibo V3, pueda auditarse el checkout real y decidir el siguiente trabajo con fundamento.

## Estado de la herramienta

- Archivo sustituido: `tools/maintenance/Make_zip.ps1`.
- Versión: `AI_WORK_SNAPSHOT_V3`.
- Preimagen exigida por el overlay: SHA-256 V2 `1bdc5fb18adefedd3c8fe18a44624eed9581ea99d363d6b72a8bbb41e7d7ca7c`.
- SHA-256 V3 empaquetado: `9c81ec41b9b0faa1b0d635a902a625088e45d1cea1c353ba2a68e58bc00bd964`.
- Modo por defecto: `Representative`.
- Seis muestras multimedia exactas; el resto de medios C11-E dentro de rutas válidas solo en inventario SHA/bytes.
- Presupuesto doble: 256 MiB de payload sin comprimir y 256 MiB de ZIP final. Si supera cualquiera, `FAILED_CLOSED` sin publicar archivos finales.
- Modos opcionales: `None` y `AllScoped`; `AllScoped` no es adecuado para subir a Biblioteca.
- Sin scripts de instalación ni patchers en este overlay. El operador extrae el ZIP directamente.

## Procedimiento del operador

1. Comprobar el sidecar del overlay.
2. Descomprimir el overlay en la raíz del checkout. La única sobrescritura deliberada es `tools/maintenance/Make_zip.ps1`; ningún otro destino debe pedir reemplazo.
3. Desde PowerShell 5.1 y la raíz del proyecto ejecutar:

```powershell
.\tools\maintenance\Make_zip.ps1
```

4. Confirmar en la salida `POWERSHELL_51_AST_PARSE=PASS/MAKE_ZIP_AI_WORK_SNAPSHOT_V3`, `SNAPSHOT_MEDIA_MODE=Representative`, `REPRESENTATIVE_MEDIA_SAMPLES=6`, `ALL_SCOPED_MEDIA_PAYLOADS=0`, `ZIP_REOPEN_AND_ENTRY_REHASH=PASS` y `SNAPSHOT_STATUS=PASS_AI_WORK_SNAPSHOT_CREATED_AND_ARCHIVE_REHASHED`.
5. Subir a Biblioteca los tres artefactos generados: ZIP, `.zip.sha256` y `.zip.receipt.json`.

Si hay `FAILED_CLOSED`, no subir temporales ni inferir que el ZIP se creó. No aumentar el límite para forzar la subida; revisar los archivos y el presupuesto reportados.

## Trabajo posterior al snapshot

Cuando se reciba el snapshot V3:

1. Revalidar la identidad del archivo, sidecar, manifiesto interno y hashes de cada entrada.
2. Leer el Master Handover/autoridad del propio checkout antes de modificar decisiones o código.
3. Auditar que las fuentes y evidencias aceptadas siguen presentes, diferenciando checkout vivo, snapshot y receipts históricos.
4. Usar el inventario multimedia para seleccionar referencias de análisis o solicitar, solo cuando sea imprescindible, un medio concreto adicional.
5. Reconciliar los tres ejecutores de familia y preparar Smoke18 CLI-first sin repetir ensayos terminales.

## Límites que siguen vigentes

- C11-C freeze manifest inmutable: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2 inmutable: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07`.
- No Git/HEAD/status/branch/commit checks; commits operator-managed.
- No repetir G0, Challenge G2, Loop LSEQ ni Drill E4C aceptados.
- No producir medios durante la fase de snapshot.
- `E6_ACCEPTED=0/18`; matriz V4 candidata, no congelada; `G4=BLOCKED`; `G5=NOT_AUTHORIZED`; `release_authority=NONE`.

## Validación pendiente

El contenido del script se inspeccionó estáticamente y sus selectores se reconciliaron contra `listado_recursivo.txt`. Este entorno no dispone del parser nativo de Windows PowerShell 5.1, ni del checkout vivo; por tanto la línea `POWERSHELL_51_AST_PARSE=PASS` y la creación real del ZIP V3 deben proceder de la ejecución local del operador.
