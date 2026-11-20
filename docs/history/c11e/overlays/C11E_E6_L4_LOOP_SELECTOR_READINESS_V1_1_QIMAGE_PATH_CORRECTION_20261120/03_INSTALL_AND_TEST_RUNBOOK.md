# L4 V1.1 install and test sequence

1. Verify the package ZIP sidecar and exact SHA-256 shown in the delivery message. Extract it only to a fresh temporary directory, never over the checkout.
2. Run `INSTALL_C11E_E6_L4_LOOP_SELECTOR_READINESS_V1_1.ps1` with Windows PowerShell 5.1 and the active checkout path. The installer preflights C11-C, D4.8 V2, the L4 V1 install receipt, V5 source manifest, and the nested QImage module before writing. It is ADD_ONLY, transactional, and verifies all postimages.
3. Run the focused suite with Python 3.13.14. Set `C11E_L4_V1_1_INSTALLER_SOURCE` to the extracted package installer during unittest and clear it in `finally`.
4. Run `RUN_C11E_E6_L4_LOOP_SELECTOR_READINESS_V1_1.ps1` with both `-ProjectRoot` and `-PythonExe`.

The Python audit only reads source and predecessor receipts, then writes a report/receipt under `artifacts/tests/c11e/e6_l4_loop_selector_readiness_v1_1/<RUN_ID>/`. It invokes zero Godot, QImage, FFmpeg, FFprobe, audio, mux, media or dispatch processes. Do not run a six-selector capture from this readiness result.
