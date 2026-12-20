# C11-E First Prompt V58

Continúa el proyecto de factoría única C+D+E. C conserva la factoría física: Producer, launcher PowerShell, Godot Movie Maker, AVI temporal, FFmpeg, FFprobe y QA. D+E enriquecen editorial, layout y música mediante los consumers/adapters existentes de Challenge, Loop y Drill. No crear un renderer/factoría paralelos.

Estado: R3 instalado y 106/106 pruebas Windows aceptadas. R4 bloqueado por contrato E1. R4.1 se instaló y pasó 20 tests + ValidateOnly/PrepareOnly, pero su launcher derivado no pasó AST PS5.1 por clave `color_range` duplicada. La causa es que R3 ya aporta esa clave y R4.1 la insertó por segunda vez.

R4.2 es el sucesor ADD_ONLY; mantiene R3, elimina la segunda clave y añade guard/test para exactamente una `color_range='tv'`. Staging 21/21 PASS. Falta instalar R4.2 en el checkout, probar en Windows, `ValidateOnly`, `PrepareOnly`, AST PS5.1 de los tres scripts y confirmar SHA del toolchain.

No ejecutar la autorización R4.1 ni usar su frase. Para R4.2, esperar AST nativo limpio y revisar su nueva frase SHA-bound. El canario H1 es sólo CH004 silencioso; la prueba audible de música se reserva a D3/G5 separado con su propia autorización.
