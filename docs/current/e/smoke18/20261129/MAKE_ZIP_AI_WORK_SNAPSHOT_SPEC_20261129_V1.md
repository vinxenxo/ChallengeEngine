# Make_zip — especificación AI_WORK_SNAPSHOT_V2 (2026-11-29)

## 1. Decisión

El archivo `tools/maintenance/Make_zip.ps1` se sustituye por `AI_WORK_SNAPSHOT_V2`. La versión anterior estaba limitada a excluir carpetas/archivos y crear un ZIP sin sidecar, receipt ni inventario de hashes. La nueva versión crea un snapshot orientado a continuidad de ingeniería y lo verifica antes de publicarlo.

Preimagen observada en el snapshot de checkout 27/11:

- Ruta: `tools/maintenance/Make_zip.ps1`.
- Tamaño: 3.576 bytes.
- SHA-256: `2f4f94eebf0c8de72021e05fa909271e68798b31d2a84e85c769246c0dfd9414`.

La preimagen se conserva en `docs/evidence/smoke18/20261129/maintenance/Make_zip_preimage_20261127.ps1.txt`.

Postimagen construida para este overlay: **30595 bytes**, SHA-256 `1bdc5fb18adefedd3c8fe18a44624eed9581ea99d363d6b72a8bbb41e7d7ca7c`.

## 2. Qué incorpora al snapshot

- Reglas raíz y continuidad: `AGENTS.md`, `.continue/rules/CONTINUE.md` y configuración del proyecto.
- Código fuente, scripts, definiciones, schemas, tests, documentos y prompts.
- Evidencia textual bajo `artifacts`: JSON, JSONL, logs, receipts, manifests, sidecars SHA-256 y archivos textuales admitidos.
- Medios C11-E ya existentes de tipo MP4/WAV solo bajo el ámbito `artifacts/production/c11e`, `artifacts/tests/c11e` y `artifacts/evidence/smoke18`, cuando la ruta identifica E4C/E6/L4/LSEQ/Smoke18/Loop/Drill/Challenge.
- Imágenes de referencia bajo documentación C11-E relevante (incluida la ruta `docs/history/c11e/`) y fuentes de `assets/fonts/`.
- Inventario SHA-256 de medios visuales/frames relevantes bajo artifacts (PNG/JPG/WEBP/GIF, etc.), aunque sus bytes no se incrusten. El inventario da ruta relativa, extensión, bytes y SHA-256.
- Un README y un manifest autocontenidos dentro del ZIP. El manifest enumera cada archivo incluido con tamaño y SHA-256.

## 3. Qué excluye

- `.git`, `.godot`, `.mono`, import/cache de Godot, caches Python, virtualenvs, node_modules, `bin/obj`, scratch y temp.
- ZIP/RAR/7z/TAR anidados, para evitar snapshots recursivos y evidencia empaquetada duplicada. Se conservan sidecars SHA-256 y referencias documentales.
- Credenciales y secretos (`.env` excepto example/sample, directorios de credenciales de usuario, claves privadas, certificados/keystores y nombres de archivo secret/credential/password/token, también en plural).
- Compilados, binarios de build y medios fuera del ámbito Smoke18/C11-E.
- Bytes de secuencias/frame PNG/JPG/WEBP/GIF bajo los árboles `artifacts`: se conserva inventario SHA, no toda la carga binaria. Las imágenes de referencia pequeñas bajo documentación C11-E sí se incluyen.

## 4. Anclas y seguridad

La herramienta exige e incluye estas dos anclas, comprobando hashes exactos antes de crear el ZIP:

- C11-C freeze: `e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953`.
- D4.8 V2: `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`.

También requiere `project.godot`, `AGENTS.md`, `.continue/rules/CONTINUE.md` y el propio `Make_zip.ps1`. Rechaza destinos de salida dentro del checkout, no sigue reparse points, detecta colisiones case-insensitive y no sobrescribe snapshots previos. Omite conservadoramente archivos/directorios cuya ruta completa supere 240 caracteres y los enumera en el manifest para no fallar por límites Win32.

Antes de publicar, reabre el ZIP, verifica el conjunto/cantidad de entradas y vuelve a hashear cada archivo incluido contra su hash de pre-scan. Produce:

- `ChallengeEngineV01_STATELESS_AI_WORK_<timestamp>_<id>.zip`
- `...zip.sha256`
- `...zip.receipt.json`

Los tres se crean al lado del checkout (o en un directorio externo explícito) y el checkout no se modifica.

## 5. Qué no hace

No ejecuta Git, Godot, FFmpeg, FFprobe, renderer, dispatch, generación de audio, mux ni creación de medios. No modifica productores, fuentes, definiciones, políticas, manifests protegidos ni `release_authority`.

## 6. Contrato para la siguiente sesión

Subir a la Biblioteca el ZIP generado y, preferentemente, su sidecar `.sha256` y su `.receipt.json`. El ZIP contiene su propio manifest y README; el sidecar verifica el hash externo y el receipt ayuda a comprobar que el proceso local concluyó. La siguiente sesión debe rehashear el ZIP recibido antes de usarlo, contrastar las anclas y leer este handover/registro antes de proponer cualquier prueba.

## 7. Límite de validación de esta entrega

El entorno de construcción no ejecuta Windows PowerShell 5.1 y, por tanto, no declara el AST nativo de esta versión del script como PASS. El script invoca `System.Management.Automation.Language.Parser` sobre sí mismo y falla antes de explorar/crear el ZIP si el parser encuentra errores. La validación nativa queda pendiente de la primera ejecución del operador, no se presume.
