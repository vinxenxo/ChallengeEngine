# Runbook — Make_zip AI Work Snapshot V3

**Versión:** V3 · 29-11-2026  
**Modo normal:** `Representative` · **Presupuesto:** 256 MiB máximo (límite binario de 256 × 1.048.576 bytes), tanto payload como ZIP final.

## Uso normal

Desde la raíz del checkout, en Windows PowerShell 5.1:

```powershell
.\tools\maintenance\Make_zip.ps1
```

No necesita argumentos. El valor predeterminado genera el perfil `Representative`.

## Salida esperada

La ejecución debe mostrar, como mínimo:

```text
POWERSHELL_51_AST_PARSE=PASS/MAKE_ZIP_AI_WORK_SNAPSHOT_V3
SNAPSHOT_MEDIA_MODE=Representative
C11E_SCOPED_MP4_WAV_PAYLOADS_INCLUDED=6
REPRESENTATIVE_MEDIA_SAMPLES=6
ALL_SCOPED_MEDIA_PAYLOADS=0
ZIP_REOPEN_AND_ENTRY_REHASH=PASS
SNAPSHOT_STATUS=PASS_AI_WORK_SNAPSHOT_CREATED_AND_ARCHIVE_REHASHED
```

Los contadores reales pueden variar si el checkout cambió; el modo normal siempre debe incluir exactamente las seis muestras fijadas. El inventario cubre medios bajo `artifacts/production/c11e/`, `artifacts/tests/c11e/` y `artifacts/evidence/smoke18/` que estén dentro de los límites de ruta. En el listado del 29/11 se detectaron siete MP4/WAV con rutas superiores a 240 caracteres: aparecen como omisiones de longitud y no tienen SHA en el inventario V3. El límite de tamaño sigue siendo obligatorio.

## Archivos que se deben subir

Subir a la Biblioteca estos tres ficheros que produce la herramienta:

1. ZIP `*_AI_WORK_*.zip`.
2. Sidecar `*.zip.sha256`.
3. Recibo `*.zip.receipt.json`.

No comprimir el ZIP dentro de otro ZIP ni renombrarlo después de generar el sidecar.

## Si falla

- `POWERSHELL_51_AST_PARSE` distinto de PASS: detenerse; no ejecutar otra herramienta.
- `REPRESENTATIVE_MEDIA_SAMPLE_MISSING`: detenerse y devolver el error. Significa que la ruta de muestra fijada no coincide con el checkout actual; no se debe eliminar la guarda ni sustituir la ruta por intuición.
- `SNAPSHOT_PAYLOAD_BUDGET_EXCEEDED` o `SNAPSHOT_ARCHIVE_SIZE_BUDGET_EXCEEDED`: no elevar el límite automáticamente. Devolver recibo/salida y revisar qué contenido creció.
- `PROTECTED_ANCHOR_SHA256_MISMATCH`: detenerse; no regenerar ni modificar los anclajes.
- Cualquier salida `SNAPSHOT_STATUS=FAILED_CLOSED`: no subir restos temporales como si fueran un snapshot válido.

## Modos alternativos

Solo cuando exista una razón explícita:

```powershell
# Sin bytes MP4/WAV; conserva el inventario hash completo.
.\tools\maintenance\Make_zip.ps1 -MediaMode None
```

`AllScoped` no es adecuado para una carga normal a la Biblioteca. El límite de 256 MiB lo rechazará antes de publicar el ZIP. No elevarlo como solución automática.

## Límites

El snapshot es una copia de contexto para auditoría, no una copia productiva ni una autorización de ejecución. La lista `REPOSITORY_FILE_LISTING_20261129.txt`, el recibo V2 que originó el problema y el análisis de selección quedan preservados dentro de `docs/evidence/smoke18/20261129/maintenance/`. Los seis medios incluidos son muestras históricas. El resto de los medios se conserva en el checkout y se representa por sus rutas, tamaños y SHA-256. No se repiten Challenge G2, Loop LSEQ o Drill E4C; no se generan medios; G4 sigue bloqueado y G5 no autorizado.
