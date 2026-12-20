# C11-E Next Window Start V296

Continuar desde R3 instalado y tests Windows 106/106 PASS. El objetivo no cambia: actualizar la factoría C con D+E, no construir otra.

R4 añade el hardening necesario para un canary CH004 único: ejecutables fijados por SHA, timeouts 900/900/120 s, invocaciones exactas 1/1/2, QC de un stream vídeo y cero audio, y un autorización SHA-bound con frase exacta. R4 está en staging; instalar, testear y preparar antes de pedir aprobación física.

No ejecutar Godot/FFmpeg/FFprobe ni crear autorización aprobada sin la aprobación explícita de `required_approval_text`. No lanzar de nuevo si existe output parcial. No tocar `AGENTS.md`, `CONTINUE.md`, C11-C freeze ni los 306 PNG históricos.

Después del canary: H2 dispatcher común E1/GUI/CLI; H3 Challenge Smoke18; H4 adapters Loop/Drill; H5 D3/mux; H6 Smoke18 18/18 y revisión humana; H7 Matrix101/E8/cutover.
