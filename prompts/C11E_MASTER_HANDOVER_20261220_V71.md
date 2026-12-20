# C11-E Master Handover V71 — factoría única C+D+E

## Estado confirmado

- Checkout activo: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- H1 V2 R3 instalado en Windows; operador confirmó las cuatro suites 106/106 PASS.
- R4 instalado correctamente en Windows (9 documentos + 5 archivos de código, segunda aplicación idempotente, recibos PASS), pero la suite posterior falló con 13 errores y 1 fallo por dos defectos de contrato: lectura de semilla desde `intent.request` en vez de `intent.seed_domains`, y falta de `e1_intent_relative_path`/verificación E1 byte-bound en el launcher derivado. R4 no se considera aceptado.
- R4.1 sucesor ADD_ONLY preparado en staging; 20/20 tests PASS. Añade cinco archivos nuevos con paths exclusivos. Instalación, AST PS5.1 y PrepareOnly en Windows pendientes.
- No se ejecutó runtime, no se generó media y no existe autorización aprobada.

## Misión

Una sola factoría basada en C, enriquecida con editorial/layout/música D+E. C conserva Godot Movie Maker, FFmpeg, FFprobe y su patrón de launcher. D+E aportan consumers y adapters ya existentes de Challenge, Loop y Drill.

## Próxima acción única

Instalar el bundle R4.1 ADD_ONLY, ejecutar 20 tests, `ValidateOnly`, `PrepareOnly`, parsear helpers y launcher derivado con AST PowerShell 5.1 usando rutas absolutas, y comprobar SHA de toolchain. Mostrar `required_approval_text`. No crear autorización ni ejecutar `-ExecuteCanary` sin aprobación específica posterior.

## Alcance del canary previsto

CHALLENGE_004, REVIEW_720, gameplay seed 314159, music seed 840001, 900 frames a 60 fps → 450 a 30 fps; salida test-only. Godot 1, FFmpeg 1, FFprobe 2; timeouts 900/900/120 s. Audio, D3, mux, producción y release excluidos.

Después del canary aceptado y revisión humana: H2 dispatcher común E1/GUI/CLI; H3 Challenge Smoke18; H4 Loop/Drill; H5 audio D3/mux; H6 Smoke18 final; H7 Matrix101/E8/cutover.

No editar `AGENTS.md`, `CONTINUE.md` ni archivos protegidos. No instalar CHVIS213. No repetir E4B/E4C/E5 ni las 306 PNG sin drift.
