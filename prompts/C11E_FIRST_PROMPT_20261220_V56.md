# C11-E First Prompt V56

Sigue el roadmap de factoría única C+D+E. C ya tiene la factoría física: Producer, launcher PowerShell, Godot Movie Maker, AVI temporal, FFmpeg, FFprobe y QA. D+E aportan editorial/layout/música y consumers/adapters para Challenge, Loop y Drill. No crear una segunda factoría.

Estado: R3 está instalado en Windows y sus suites focalizadas dieron 106/106. H1 R4 (staging) cierra dos puntos antes del canary: pins SHA exactos para Godot/FFmpeg/FFprobe y límites de proceso 900/900/120 s con conteos 1/1/2. R4 limita runtime a una única captura CH004 REVIEW, seeds gameplay 314159/music 840001, 900→450 frames, MP4 silencioso H.264 High 720×1280/30, `yuv420p/tv`, un vídeo/cero audio, salida test-only.

Próximo paso: instalar R4 ADD_ONLY, ejecutar 20 tests y preparar CH004. Verificar AST PS5.1 de todos los PS1 nuevos y los SHA reales del toolchain. No aprobar ni ejecutar el canary hasta que el operador apruebe la frase exacta que contiene hashes del intento. Sin `-ExecuteCanary`, no hay runtime.
