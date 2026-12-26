# C11DE E1B1 Installer V2 — Operator Guide

1. Retain the V1 transaction receipt and all three V1 external backups.
2. Download the V2 installation ZIP and verify its SHA-256 and sidecar exactly.
3. Extract V2 into a new, empty Downloads directory, outside the project.
4. Verify the installer runner SHA-256 and parse it with the Windows PowerShell 5.1 AST parser before invocation.
5. Close Producer GUI/CLI instances manually; the installer does not stop or inspect processes.
6. Supply the original V1.2 read-only preflight receipt, H4 supplement receipt and V1 failed-install receipt paths.
7. Verify the V2 runner reports `ATOMIC_REPLACE_API_PROBE=PASS` before any project modification.
8. On success, preserve the external transaction directory and inspect the V2 receipt and its sidecar.

Do not re-run V1. The V2 install is source/documentation only and never launches GUI, CLI, E1 service, adapters, Godot, FFmpeg or FFprobe. It does not create media, audio or mux outputs.
