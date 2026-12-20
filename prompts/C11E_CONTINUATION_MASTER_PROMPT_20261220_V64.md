# C11-E Continuation Master V64

Retomar en `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS` desde H1 V2 R3 instalado y pruebas del operador 106/106 PASS. El hito documental Factory Recovery ya está instalado.

R4 es un overlay ADD_ONLY preparado contra el baseline R3. Añade un adaptador de preparación que reutiliza el módulo R3 por SHA exacto y genera un derivado temporal del launcher C con binarios Godot/FFmpeg/FFprobe fijados por ruta+SHA, timeouts Godot 900 s / FFmpeg 900 s / FFprobe 120 s, conteos 1/1/2, verificación de un stream de vídeo y cero audio y aprobación SHA-bound por frase exacta.

Primero instalar R4, correr 20 tests y `ValidateOnly`/`PrepareOnly` CH004. Parsear instalador, helper de autorización, wrapper canary y launcher derivado con PowerShell 5.1 AST. Comprobar los SHA reales de los ejecutables; si drift, parar, no actualizar automáticamente.

No crear autorización aprobada ni ejecutar runtimes hasta aprobación explícita de `required_approval_text`. El único canary permitido será CH004 REVIEW 900→450, salida test-only y sin audio/D3/mux. No reintentar un output parcial.

Tras el canary: conectar E1 al dispatcher común GUI/CLI, reutilizar adapters Loop/Drill, integrar D3/mux, cerrar Smoke18, Matrix101 y regresión E8. Mantener C11-C freeze intacto. No editar `AGENTS.md`, `CONTINUE.md` ni carpetas externas de reglas.
