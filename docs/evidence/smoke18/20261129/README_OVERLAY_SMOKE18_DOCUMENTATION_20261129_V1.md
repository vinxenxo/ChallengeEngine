# Overlay documental C11-E Smoke18 — 2026-11-29 V1

Este ZIP está diseñado para descomprimirse directamente sobre la raíz del checkout. No contiene instalador ni script de instalación.

## Contenido

- Documentación y evidencia de Smoke18 del 28/11, preservadas bajo sus rutas del proyecto.
- Incorporación de los originales `SMOKE18_LAUNCH_GATE_AUDIT_20261128.md/.json`, que faltaban en el overlay anterior.
- Reconciliación/registro y handover actualizado a 29/11.
- Candidata de matriz V4 test-only (no congelada).
- Sustitución deliberada de `tools/maintenance/Make_zip.ps1` por AI_WORK_SNAPSHOT_V2.
- Copia de la preimagen del Make_zip anterior y manifest SHA-256 del propio overlay.

## Acción del operador

1. Descomprimir el ZIP sobre la raíz del checkout y aceptar reemplazar `tools/maintenance/Make_zip.ps1` cuando Windows solicite confirmación. El ZIP está construido para que ese sea el único destino existente esperado frente al snapshot de referencia; los demás destinos son adiciones. Si Windows pide sobrescribir cualquier otro archivo, no lo sobrescribas: detén la extracción y comunica la ruta para reconciliar el preimage del checkout vivo.
2. No ejecutar Smoke18 ni el instalador de overlays anterior.
3. Ejecutar la nueva opción `Maintenance -> Make_zip` desde la raíz/menú de mantenimiento. Si el menú no fija el working directory, la herramienta resuelve la raíz desde su propia ruta `tools/maintenance`.
4. La herramienta genera un ZIP AI_WORK, sidecar `.sha256` y receipt `.receipt.json` junto al directorio del checkout.
5. Subir los tres archivos a la Biblioteca y continuar desde el snapshot nuevo.

## Seguridad

La nueva herramienta no llama Git, Godot, FFmpeg ni FFprobe. No genera medios y no escribe dentro del checkout. Incluye MP4/WAV ya existentes en rutas C11-E/Smoke18 relevantes, imágenes de referencia de documentación C11-E y fuentes de `assets/fonts/`. Crea además un inventario SHA de medios visuales/frame bajo artifacts sin incrustar las miles de imágenes de secuencia. Las rutas de más de 240 caracteres se omiten y quedan listadas en el manifest.

La validación AST nativa PowerShell 5.1 de la nueva herramienta se ejecuta en el primer uso. No se afirma que haya sido ejecutada en Windows desde este entorno de construcción.
