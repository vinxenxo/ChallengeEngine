# ChallengeEngine repository inventory — decisiones para AI Work Snapshot V3

**Fecha de la lista:** 29-11-2026 10:37:29 (hora local indicada en el propio listado)  
**Resultado:** `MEDIA_POLICY_REDUCED_AND_BOUNDED; FULL_LIST_PRESERVED`  
**Fuente:** `docs/evidence/smoke18/20261129/maintenance/REPOSITORY_FILE_LISTING_20261129.txt`  
**SHA-256 de la lista:** `57fdb1b196be971f71557a6304470356326cc7891edd90aca64f8eb2a259d4a1`

## 1. Dimensión observada

El listado contiene **56.287 archivos** con un tamaño agregado declarado de **35.371.875.814 bytes**. `artifacts/` concentra **37.118 archivos y 33.845.788.249 bytes**. Los mayores tipos globales son MP4 (1.824 / 20.993.836.114 bytes), WAV (951 / 3.838.945.556), AVI (296 / 3.462.060.354), PNG (10.301 / 2.987.574.209) y ZIP (70 / 2.272.547.607).

El snapshot V2 recorrió 43.931 ficheros porque la política de exclusión no atraviesa `.git`, `.godot`, caches y otras carpetas bloqueadas. No es un error de recuento: el listado del operador es deliberadamente más amplio que el árbol que Make_zip empaqueta.

## 2. De dónde procedía el tamaño excesivo

El recibo V2 acredita 2.517.434.971 bytes de ZIP, 2.654.280.138 bytes de payload y 29.826 ficheros incluidos. Transportó 450 MP4/WAV C11-E con 2.460.606.810 bytes. Eso explica la práctica totalidad del tamaño: no era necesario volver a transportar todos esos medios históricos para poder revisar la ingeniería, porque sus rutas, tamaños y hashes se pueden conservar en un inventario.

El análisis de la lista encuentra 8.686 medios dentro de las rutas C11-E seleccionadas, con 5.385.549.879 bytes. De ellos, 457 son MP4/WAV (2.479.827.065 bytes) y 8.229 son otros medios, principalmente secuencias PNG, imágenes y payloads visuales/audio auxiliares. Siete de los 457 MP4/WAV superan los 240 caracteres del límite de ruta: 19.220.255 bytes quedan fuera del recorrido de hash de Make_zip y aparecen como path skips. No se debe afirmar que esos siete tengan SHA revalidado.

## 3. Política que implementa V3

- El código, fuentes, definiciones, tests, configuración, documentación, prompts, manifiestos, recibos, logs y evidencia textual siguen incluidos según la política de extensiones V2.
- Para medios C11-E bajo `artifacts/production/c11e/`, `artifacts/tests/c11e/` y `artifacts/evidence/smoke18/`, V3 calcula SHA-256 y tamaño cuando la ruta está dentro del límite de 240 caracteres.
- Embebe solo seis muestras históricas completas (MP4 + WAV por familia Challenge, Loop y Drill); todas las demás entradas mediáticas elegibles permanecen en el inventario con `included_in_zip=false`.
- Los siete archivos C11-E que exceden 240 caracteres permanecen visibles en `path_limit_skips`, pero no tienen SHA calculado por esta versión.
- No copia en bloque prototipos, producción, QA o cuarentena C11-C; tampoco copia las secuencias PNG de 7.980 frames. Sus fuentes documentales y rutas siguen en el snapshot y el contenido de medios C11-E se inventaría por hash.
- El archivo de listado recursivo se guarda dentro del checkout como evidencia. Así la próxima instantánea tendrá tanto el análisis estructurado como el listado original utilizado para decidir la política.

## 4. Selección de seis muestras

Los seis ficheros se han comprobado contra ruta y tamaño en el listado del operador. Suman 13.668.811 bytes: Challenge E4A CH004 D-composited MP4 + A_raw WAV; Loop22 R25 A AV MP4 + native WAV; Drill E4C Saccade T1 gameplay MP4 + family_music_A WAV. Son muestras de ingeniería histórica, no entregables E6 aceptados.

La muestra Drill es Saccade T1. No se escogió Peripheral Scan T1 porque su ruta mide 244 caracteres y el script lo omitiría. La alternativa Saccade T1 mide 220.

## 5. Presupuesto

La estimación del payload V3 antes de añadir las pequeñas notas de esta entrega es **226.031.761 bytes**, calculada como: payload V2 menos MP4/WAV elegibles previamente incluidos, más las seis muestras, más el listado recursivo completo y el crecimiento de `Make_zip.ps1` de V2 a V3. El límite duro es 268.435.456 bytes (256 MiB), tanto para payload sin comprimir como para el ZIP final.

Este cálculo es solo una estimación a partir de la lista y el recibo V2. La herramienta recalcula cada fichero en el checkout real; no publicará ZIP/sidecar/recibo si el payload o el ZIP final exceden el límite. Por tanto el siguiente recibo V3, y no esta estimación, será el dato autoritativo.

## 6. Limitaciones conocidas

1. La lista se generó antes de instalar esta nueva versión V3; contiene el estado de las 10:37:29 y no prueba cambios posteriores.
2. El listado aporta rutas, tamaños, marcas de tiempo y atributos; no contiene hashes de los ficheros listados.
3. Los siete archivos de ruta larga no entran en el inventario SHA V3.
4. El inventario V3 cubre el ámbito C11-E indicado, no todos los medios de C11-C/D del árbol. La política no equivale a una auditoría de todos los archivos binarios del repositorio.
5. No se ejecutó aquí Windows PowerShell 5.1. El parser AST y la generación real del snapshot deben confirmarse en el equipo del operador.

## 7. Uso para las decisiones de Smoke18

El snapshot que se suba debe permitir auditar código y contratos, cronología y recibos, identidad y hashes de fuentes audiovisuales, así como conocer la existencia de medios no transportados. No debe usarse la muestra para inferir la validez de una entrega ni volver a ejecutar Challenge G2, Loop LSEQ o Drill E4C. El estado permanece `E6_ACCEPTED=0/18`, matriz candidata sin freeze, G4 bloqueado y G5 no autorizado.
