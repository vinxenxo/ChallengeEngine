# C11-E First Prompt V57

Sigue el roadmap de factoría única C+D+E. C conserva la factoría física: Producer, launcher PowerShell, Godot Movie Maker, AVI temporal, FFmpeg, FFprobe y QA. D+E aportan editorial/layout/música y consumers/adapters para Challenge, Loop y Drill. No crear una segunda factoría.

Estado: R3 está instalado en Windows y sus suites dieron 106/106. R4 fue instalado idempotentemente, pero su suite posterior detectó un fallo de contrato E1 (seeds) y ausencia de path-bound E1 hash checks. No se acepta R4. Sucesor R4.1 ADD_ONLY preparado; 20/20 tests PASS en staging. Aún requiere instalación, AST PS5.1 y ejecución controlada ValidateOnly/PrepareOnly en Windows.

Próximo paso: instalar R4.1, correr 20 tests, ValidateOnly y PrepareOnly; verificar AST PS5.1 de los helpers y launcher derivado con rutas absolutas y SHA reales de Godot/FFmpeg/FFprobe. No crear autorización ni ejecutar canary hasta aprobación exacta de la frase SHA-bound.

El único canary previsto es CH004 REVIEW, seeds gameplay 314159/music 840001, 900→450 frames, MP4 silencioso H.264 High 720×1280/30, `yuv420p/tv`, un vídeo/cero audio, salida test-only. Sin `-ExecuteCanary`, no hay runtime.
