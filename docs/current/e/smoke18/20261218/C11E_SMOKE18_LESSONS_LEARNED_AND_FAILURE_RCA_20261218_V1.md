# Smoke18 — lecciones aprendidas y registro de causa raíz — V1 — 18-12-2026

Este registro se conserva como guía de ingeniería. No modifica ni invalida los recibos de ejecuciones fallidas. El objetivo es que la siguiente ventana no vuelva a resolver errores ya diagnosticados.

## 1. Fallos técnicos observados y correcciones

| Clase de fallo | Síntoma | Causa técnica | Corrección / regla futura |
|---|---|---|---|
| Identidad Godot | Bloqueo de versión antes de capturar | Se comparó una cadena de versión compuesta de Godot con un campo que no representaba la misma identidad (el hash Git es un campo separado) | Validar major/minor/patch/status/build y hash ejecutable por campos estructurados. No autorizar por comparación parcial de una cadena decorativa. |
| Canonicalización Windows/Godot | `RUNTIME_AUTHORIZATION_TEXT_MISMATCH` | El token conservaba `\` mientras el consumidor normalizaba `/` | Canonicalizar ambos lados con la misma función antes de generar hashes y comparar texto. No sustituir barras a mano en una sola capa. |
| Root runtime desfasado | `OUTPUT_PATH_OUTSIDE_EXACT_CHVIS190_ALLOWLIST` | El runner/controlador conservó un root versionado anterior aunque P13/argv ya apuntaban al sucesor | El preflight debe comparar controller, descriptor, candidato P13, aprobación y argv contra un único `RuntimeOutputRootRel`. |
| JSON numérico de Godot | Muestra entera rechazada como no entera | El parser devuelve valores JSON numéricos como `TYPE_FLOAT`, incluso si matemáticamente son enteros | Validar finitud, integralidad, rango y unicidad numérica; no depender solo de la clase runtime del valor. Rechazar booleanos, fracciones, negativos y duplicados. |
| Ruta de envelope | `D_ENVELOPE_PATH_DIFFERS_FROM_INVOCATION_DESCRIPTOR` | Una ruta relativa se comparó con una ruta `res://` sin aplicar idéntica normalización | Normalizar a `res://` antes de comparar; verificar de forma cruzada 18/18 argv y envelopes. |
| QImage / memoryview | `'memoryview' object has no attribute 'setsize'` | PySide6 expuso un buffer memoryview sin método SIP `.setsize()` esperado por el compositor | Adaptar en la frontera runtime/importación; no editar el compositor D-only pinneado si se puede resolver sin alterar su identidad. Testear todas las llamadas de buffer, no solo la primera. |
| Formato QImage / regiones | Error al normalizar frame completo o comparar recortes Drill | Las operaciones de normalización de imagen completa y las comparaciones de regiones no son contratos intercambiables | Mantener separados full-frame y crop-region; enumerar todas las comparaciones por fase (PRE_ROLL=4; GAME=2) y probarlas exactamente. |
| Path containment | Recibo Challenge con path relativo rechazado | La validación aceptaba absolutos o relativos, pero no la combinación segura de ambos dentro del checkout | Resolver siempre contra root, comprobar la ruta final bajo root y bloquear traversal, drive-relative y escapes. No exigir absoluto si el contrato permite checkout-relative. |
| Identidad manifest/run | `G4_MANIFEST_ID_OR_SCOPE_INVALID` | Se trató `manifest_id` como si fuera el `RUN_ID` del ejecutor | Identidades separadas, campos separados y bindings explícitos. No reutilizar un identificador semántico como identidad de ejecución. |
| Pin de política D4.8 | Fallo de integridad en instalador sucesor | Hash transcrito con longitud/valor incorrecto | Derivar el hash directamente del archivo del baseline confirmado, verificar longitud/bytes y repetir la comparación contra el checkout vivo. Nunca copiar un hash de un log truncado. |

## 2. Incidentes de proceso

- Algunos sucesores llegaron a ejecución con un preflight insuficiente. La solución no es añadir más auditorías globales sin objetivo, sino garantizar que cada gate compruebe exactamente los campos que consume el runtime.
- El consumo de un one-shot no autoriza reintentos. La evidencia de un intento fallido debe quedar inmutable; se corrige en un sucesor con manifest/ID/root nuevos.
- Hubo paquetes cuyo instalador o test falló antes de probar el contenido funcional (colisión de nombre de prompt ya existente; llamada incorrecta al harness de unittest; prueba no empaquetada). La validación del paquete debe confirmar que cada test/prompt realmente aparece en el ZIP y que ningún destino ya existe.
- Un instalador de preparación no debe crear señales de runtime, marcadores de one-shot ni output folders de medios.
- No repetir en cada sucesor auditorías base ya aceptadas: Matrix V5, D9.10, P08, G0/G1/G2/E4C/G3 y evidencias de Drill/Loop deben permanecer reutilizadas salvo drift específico.
- El ZIP de snapshot es evidencia, nunca destino de extracción sobre checkout. La instalación siempre contra el checkout activo, dos pasadas directas y sin clon.

## 3. Lecciones de diseño

1. **Un contrato no demuestra su consumo.** Diferenciar aprobación del mapping, consumo real por runtime, receipt de output y revisión humana.
2. **Una evidencia parcial puede ser reutilizable si se valida su exactitud.** CHVIS197 dejó 18 invocaciones, 117 pares y 234 PNG antes de fallar en una etapa posterior; los recibos permitieron importarla en modo read-only. No se repitió el capture.
3. **La compatibilidad tiene que probarse con los tipos reales de la librería.** QImage `bits()` puede producir memoryview; no asumir que es un puntero SIP.
4. **Los hashes y path roots son datos ejecutables.** Se deben derivar de fuentes vivas, no copiar fragmentos parciales.
5. **Las decisiones musicales son parámetros de producto, no defaults técnicos.** El perfil chiptune no implica BPM; la duración del juego no implica duración de la música; el default CLI no implica autoridad.
6. **Separar etapas reduce el riesgo.** Preflight read-only → decisión de parámetros → manifest G5 → aprobación exacta → one-shot → QA → revisión humana. No mezclar todos estos pasos en un único script.
7. **Conservar historia, no reescribirla.** Los recibos de fallos y los estados pendientes son válidos como evidencia de ese momento. Registrar después una aceptación humana o una corrección en un documento distinto.

## 4. Cómo usar este RCA en la siguiente ventana

- Antes de editar, revisar el índice de continuidad V1 y el handover V66.
- Ejecutar solo el preflight de CHVIS205 después de instalar el overlay.
- Si falla, detenerse en el primer error, recopilar el path/hash/campo exacto y construir un sucesor mínimo. No repetir G4.
- Si pasa, tratar los parámetros de música como el único bloqueo funcional conocido. Obtener decisión explícita y versionada.
- No elevar G5 a runtime sin un manifiesto final con hash y consentimiento one-shot.
