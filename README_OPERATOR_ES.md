# Smoke18 CHVIS192 G4 authorized execution bundle V2 — corrective APPLY

Este overlay agrega al checkout activo las 18 aprobaciones P13 CHVIS192, recibo P14, binding hash-bound del manifiesto G4, runner CHVIS192, dos tests y documentación actualizada. No reinstala los 122 archivos V4.

**V2 corrige el fallo de lookup P13 del APPLY V1.** El manifiesto de paquete usa rutas `/`; V1 construyó la clave con `\\`. La V2 usa una clave `/`, verifica path+SHA+sidecar de cada aprobación y diferencia archivo ausente de hash distinto. El V1 no creó journal, receipt ni postimages y no debe reutilizarse.

Run ID: `CH192_F1A69E6DDED9204903F32E07DCB8DE43`
P14 ID: `P14-SMOKE18-G4-ONE-SHOT-20261215-CHVIS192`
G4 manifest SHA-256: `83bb4d8819c1f1aae8c0deeff8e83c8be44f672373ae0b4c6bcc3d64ae269e1d`
P14 final binding SHA-256: `5f514ccfdcecddee90f33e4410847b5e52af1d2d74592f7fd2fd5d74715b9f4f`
Runner SHA-256: `8deee8b8d3ab8fa9b3908c1f4afc529523293a1779ffed784fae27b7f36bb142`

**Aplicación:** coloca ZIP + sidecar y V2 installer + sidecar juntos en Downloads. PowerShell 5.1 nativo desde la raíz del checkout. Ejecuta `-ValidateOnly` en una fase separada; no avances tras excepción ni uses variables de salida antiguas. Solo con el marcador exacto del current call ejecuta `-Apply` pass 1. Solo tras su PASS ejecuta el mismo `-Apply` pass 2 en el mismo checkout. No clones, no staging checkout ni extracción manual.

Tras instalación ejecuta:

```powershell
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_g4_authorized_bundle_v2.py
py -3.13 .\tests\c11e\test_c11e_smoke18_chvis192_installer_source_contract_v2.py --installer-path $Installer
```

Luego runner `--preflight-only`; solo con PASS ejecutar `--execute` una sola vez. El one-shot no está consumido por el fallo de instalación V1.

Scope: 18 filas; 18 Godot windowed Challenge invocations; 3.990 Loop LSEQ direct/QImage SmoothTransformation; 4.380 Drill video-only FFmpeg RGB24 stdout pipe/QImage; 8.370 composiciones; 306 review PNG. Challenge → Loop → Drill; concurrency 1; STOP_FIRST_FAILURE; 180 s por Challenge. Audio, WAV mutation, D3, FFprobe, mux, encode, dispatch, G5 y release prohibidos. `E6_ACCEPTED=0/18` hasta revisión visual humana. CHVIS191 se preserva; nunca retry.
