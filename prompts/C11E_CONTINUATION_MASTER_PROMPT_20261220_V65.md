# C11-E Continuation Master V65

Retomar en `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` desde H1 V2 R3 instalado y pruebas confirmadas 106/106 PASS.

R4 se instaló correctamente, pero su suite posterior reveló un defecto de lectura de seeds y un enlace de identidad E1 incompleto. No continuar usando R4. R4.1 es un sucesor ADD_ONLY en nombres y rutas nuevos; corrige la lectura desde `intent.seed_domains`, fija `e1_intent_relative_path` en autorización y LaunchSpec y hace que el launcher derivado verifique SHA del archivo E1, sidecar e `intent_sha256` antes de iniciar cualquier proceso. Suite R4.1 en staging 20/20 PASS.

Siguiente paso: instalar R4.1, validar Windows PS5.1 AST del orquestador/instaladores/helpers/launcher derivado, ejecutar 20 tests, `ValidateOnly` y `PrepareOnly` CH004, comprobar hashes reales del toolchain. Rutas para ParseFile siempre absolutas con `Join-Path $Project`.

No crear autorización aprobada ni ejecutar runtimes hasta aprobación explícita de `required_approval_text`. Canary único previsto: CH004 REVIEW 900→450, salida test-only y sin audio/D3/mux. No reintentar output parcial.

Tras el canary: dispatcher común E1 GUI/CLI, adapters Loop/Drill, D3/mux, Smoke18 final, Matrix101 y regresión E8. Mantener C11-C freeze intacto. No editar `AGENTS.md`, `CONTINUE.md` ni reglas externas.
