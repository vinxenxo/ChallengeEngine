# Evidencia de validación — 28/11/2026

## Código

- Python: 3.13.5 Linux.
- `py_compile` del runner y test: PASS, sin stderr.
- Suite: 24/24 PASS, dos procesos independientes.
- Logs completos: `evidence/tests/ORCHESTRATOR_TEST_PASS1.log` y `...PASS2.log`.

## READINESS Run 1

- Run ID: `E6SMK18ORCHV1_20261128T100235Z_2815C656`.
- Receipt SHA-256: `920182b741377891df5303b041119a55279bea6d5789c00ee036663efed43adc`.
- Policy draft SHA-256: `231b8d216a4c7ddad03e178cb047e6c1bf7fdc770c210f1b072680de047554df`.
- Manifest draft SHA-256: `2412bc11f11dc018408c14ae42a074e6bf79f4be1dce3b9d99c36dc3851d7401`.

## READINESS Run 2

- Run ID: `E6SMK18ORCHV1_20261128T100243Z_5A637D62`.
- Receipt SHA-256: `196de06e2b5030fe7e29d08fcaefb1bd060b2666fcbfa21a27d19a0beb593ebd`.
- Policy draft SHA-256: `231b8d216a4c7ddad03e178cb047e6c1bf7fdc770c210f1b072680de047554df`.
- Manifest draft SHA-256: `bca76f21a5b8c4102486852cb5bf700adb41f593326082d036546855f7deb0fa`.

Ambos READINESS: V2 audit 268/268; seis filas Challenge, seis Loop y seis Drill; ready=0; todos los rows bloqueados; G4 BLOCKED; G5 NOT_AUTHORIZED; E6 accepted 0/18; external processes/media 0. Incluye los receipts/plan files V2 PLAN_ONLY que respaldan cada lectura.

## Límites

Los tests son unitarios/de integración del coordinador con procesos sintéticos; no son una producción Smoke18. La rama Windows Job Object no se ha ejecutado en Windows nativo. Godot, FFmpeg, FFprobe, renderer, audio y mux no se ejecutaron.
