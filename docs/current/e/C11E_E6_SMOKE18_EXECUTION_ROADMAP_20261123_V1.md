# E6 Smoke18 Execution Roadmap V1

## Matriz
18 top-level rows: 6 Challenge, 6 Visual Loop, 6 Visual Drill. Challenge A/B_REPEAT/C_CHANGED_MUSIC_SEED son subruns anidados. CH_008/009 HOLD (11s declarado vs 12s sumados); CH_003 excluido de muestra por conflicto de seeds con CH_004. Cinco A/V Challenge nuevos; CH004 condicional; seis Loop D composites; seis Drill readbacks. 13 historical reuse candidates, cero E6 accepted.

## Gates
**S0 Baseline:** source pins y C11-C frozen manifest; no repetir suites aceptadas.  
**S1 Preview:** revisar tres previews V2.7; registrar decisión resampler por hash.  
**S2 Loop source closure:** para cada selector, input/path/selector, frame index/order, PTS/timebase, dimensiones, pixel format, RGB24 byte order/stride y color metadata, todos hash-linked.  
**S3 Loop D consumer:** seam D existente; C11-C inmutable. Policy TEST_ONLY + manifest separados, primero frame acotado, negativos, source identity, geometría/bandas/gutters, pixel/body identity y revisión humana; luego seis filas.  
**S4 Challenge:** runtime readback autorizado; cinco A/V frescos; CH004 solo tras requalification y aceptación humana. Separar gameplay seed y music seed.  
**S5 Drill:** runtime readback autorizado; seis filas con editorial readback, predicates, hashes y revisión.  
**S6 Matrix freeze:** exactamente 18 filas, cada una con ID/familia/selector/sources/seeds/params/duración/music profile/outputs/hashes/tests/result/reviewer.  
**S7 Authorization:** policy + manifest Smoke18 exclusivos; rehash toolchain, binarios, versiones, argv, paths, límites, outputs y cleanup. Aprobar hashes exactos y obtener autorización explícita.  
**S8 Execution:** ejecutar solo filas autorizadas. FFprobe/audio QA/mux solo si policy los incluye. Validar duración, frames/fps, codecs, pixel format, audio, drift y checksums según contrato; revisión humana completa.  
**S9 Close:** 18/18 con receipts y aceptación humana. Si falta una fila, E6 sigue abierto.

No usar Godot, FFmpeg, FFprobe, audio, mux o producción sin autorización explícita. Smoke18 no concede release authority.
