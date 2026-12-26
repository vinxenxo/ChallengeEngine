# C11-D+E — E7 Matrix101, E8 regresión histórica y cutover

**Fecha:** 24-12-2026. **Estado:** alcance conservado; no concede aceptación ni autoridad de release.

## 1. Secuencia después de Smoke18

`H4 → D9 silencioso 18/18 → revisión MP4 final → G5 A/V 48 slots → E6 aceptación 18/18 → E7 Matrix101 → E8 regresión histórica → freeze independiente → cutover/rollback separado`.

No reordenar E7/E8 antes de completar E6. No reabrir G4, 306 PNG, LSEQ, H1/H2 o WAV accepted sin drift concreto.

## 2. E6 Smoke18

- 18 filas superiores: 6 Challenge, 6 Loop, 6 Drill.
- D9: 18 MP4 silenciosos, 10.170 frames total (Challenge 1.800; Loop 3.990; Drill 4.380), cada MP4 con un stream de vídeo y cero audio.
- Los 306 PNG G4 y la revisión humana ya aceptada se preservan; no regenerar ni repetir.
- Los nuevos MP4 D9 se revisan por su hash final para validar que el compositor/editorial/layout se consumió realmente.
- G5: 48 slots candidatos: 18 Challenge D3 V5 (A/B repeat/C changed seed); 12 Loop WAV A/B existentes; 18 Drill WAV A/B/C existentes.
- Challenge music seeds: A/B 840001; C 840002. Gameplay seed permanece constante entre variantes de cada selector.
- No D3 para Loop/Drill; conservar WAV byte-identical.
- D3 BPM/duración/variation deben estar fijados en una decisión final versionada antes del manifiesto G5. 104 BPM aparece en el launch control como candidato histórico, pero el handover V66 dejó BPM y duración sin resolver; no inferir defaults ni copiar el piloto CH004.

E6 solo se acepta 18/18 después de D9, G5, FFprobe, determinismo/seed isolation, editor/layout readback y revisión audiovisual humana de los productos finales.

## 3. E7 — Matrix101

Cobertura: 101 casos:

- 54 Challenge;
- 27 Visual Loop;
- 20 Visual Drill.

CH_008 y CH_009 permanecen HOLD mientras persista la discrepancia entre los 11 segundos declarados y los 12 segundos resultantes de sumar fases. La cobertura total Matrix101 no debe usarse para ocultar el estado individual; 99 son provisionalmente ejecutables bajo la reconciliación histórica, y los dos casos siguen retenidos.

Reutilizar resultados Smoke18/E6 únicamente cuando coincidan exactamente identidad, source lineage, seeds, versión, adapter, toolchain, layout y hashes de salida. No volver a renderizar los mismos casos solo para completar una tabla si la evidencia exacta ya es elegible.

## 4. E8 — regresión integral C→D+E

E8 compara:

- baseline congelado C11-C 2.19.12; y
- el mismo backend/factoría C11-C con las capas D+E integradas.

No compara C con una factoría D+E independiente o un segundo renderer.

El corpus histórico completo de review de C11-C es de 52 vídeos:

- 27 Visual Loops;
- 20 Visual Drills;
- 5 Longforms.

Además, conservar la cobertura Challenge de los nueve IDs canónicos y la QA histórica asociada. Cada uno de los cinco Longforms debe terminar con estado `MIGRATED_AND_QUALIFIED` o `RETAINED_C_COMPATIBILITY`; no se permite que desaparezcan silenciosamente durante el cutover.

Dimensiones obligatorias E8:

- identity/family/variant, source lineage y seeds;
- frames, fps, duración, timebase y determinismo;
- layouts, safe areas, tipografía, clipping/overlap, editorial field consumption y locale;
- música por familia y dominio de music_seed, codecs, sample rate, loudness y A/V sync;
- FFmpeg/FFprobe, manifests, sidecars, logs, receipts y hashes;
- GUI/CLI parity a través del mismo E1 service;
- lifecycle, process ownership, errores, stop-first-failure, recuperación y preservación de outputs;
- revisión visual/audio humana y aceptación técnica independiente.

## 5. Freeze y transferencia productiva

E8 debe producir:

1. reporte regresivo independiente con excepciones trazables;
2. evidencia de paridad o diferencias deliberadas y aprobadas;
3. sucesor de freeze inmutable con manifest/sha;
4. plan de cutover con precondiciones y ventana de reversión;
5. plan de rollback probado documental y técnicamente;
6. transferencia explícita de autoridad productiva.

Hasta ese momento, C11-C 2.19.12 sigue siendo la única autoridad productiva. E6/E7 no sustituyen C y no crean release authority.

## 6. Guardas anti-regresión

No crear nueva GUI Producer, segunda factoría, segundo E1 service, binder paralelo, renderer paralelo ni compilación nativa. No modificar el freeze C11-C, D4.8 V2, H2/E1, D9.10, D-only QImage V3 ni Matrix V5. No rehacer 306 PNG, accepted Loop L4, Drill in-memory readback, WAV 12/12 y 18/18 ni receipts H1/H2/H3/H4 si los pins son idénticos.

## 7. Autoridad actual

La fuente de continuidad más reciente es la reconciliación Smoke18/H4 del 22-12 y Full Launch Control V1/V184. D9 y G5 continúan sin one-shot approval. E6 final no aceptado; Matrix101 y E8 son posteriores. `release_authority=NONE`.
