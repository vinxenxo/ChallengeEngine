# C11-E Master Handover V72 — factoría única C+D+E

## Estado confirmado al 20-12-2026

- Checkout activo: `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
- H1 V2 R3 instalado; las cuatro suites Windows fueron confirmadas por el operador en 106/106 PASS. No repetir sin drift.
- R4 quedó bloqueado por errores de contrato E1 (semillas y enlace byte-bound de `E1_INTENT_V1.json`).
- R4.1 instalado en Windows; 20/20 tests, `ValidateOnly` y `PrepareOnly` (14 metadatos) PASS. Los dos helpers PS1 pasaron AST, pero el launcher derivado falló con `DuplicateKeyInHashLiteral` para `color_range`. R4.1 no debe autorizarse ni ejecutarse. La frase R4.1 queda obsoleta.
- Causa comprobada: el manifiesto del launcher base R3 ya declara `color_range='tv'`; la transformación R4.1 añadió una segunda declaración al insertar `video_profile='high'`.
- R4.2 ADD_ONLY corrige la transformación: preserva `color_range` existente y añade sólo `video_profile`. Incorpora guard de cardinalidad y test de regresión. Staging 21/21 PASS; Windows install/tests/AST/PrepareOnly pendientes.
- Runtime sigue NOT_INVOKED; media 0; autorización R4.2 no creada.

## Misión

Una sola factoría basada en C, enriquecida con editorial/layout/música D+E. C conserva Godot Movie Maker, FFmpeg, FFprobe y launcher. D+E aportan consumers/adapters existentes para Challenge, Loop y Drill.

## Próxima acción única

Instalar bundle R4.2 ADD_ONLY; ejecutar suite 21 tests, `ValidateOnly`, `PrepareOnly`, parsear ambos helpers y launcher derivado mediante AST PowerShell 5.1 con rutas absolutas y verificar los SHA reales de Godot/FFmpeg/FFprobe. Revisar únicamente la frase `required_approval_text` R4.2. No reutilizar la frase R4.1.

## Canario H1 y música

Canario H1 limitado a CHALLENGE_004 REVIEW_720: gameplay seed 314159, music seed 840001, 900 frames a 60 fps → 450 a 30 fps; output test-only. Godot 1, FFmpeg 1, FFprobe 2; timeouts 900/900/120 s. Salida H.264 High, 720×1280, `yuv420p/tv`, un vídeo/cero audio. Audio, D3 y mux permanecen OFF en H1.

Tras el canario visual aceptado y su inspección, fase D3/G5 audible separada, con pins, contratos, límites, outputs y autorización propios. Después H2 dispatcher GUI/CLI; H3 Challenge 6 filas; H4 Loop/Drill; H5 D3/mux; H6 Smoke18 18/18 + revisión humana; H7 Matrix101/E8/cutover.

No tocar el freeze C11-C, D4.8 V2, launcher C, `GeneradorMaestro.gd`, `Main.tscn`, `AGENTS.md` ni `CONTINUE.md`. No repetir E4B/E4C/E5 ni regenerar los 306 PNG sin drift. No instalar CHVIS213.
