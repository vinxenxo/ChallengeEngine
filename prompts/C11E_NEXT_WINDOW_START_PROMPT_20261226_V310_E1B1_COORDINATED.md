# C11E Next Window Start Prompt V310 — E1B1 coordinated candidate

Continue from Master Handover V85. First complete Windows validation of `C11DE_E1_COORDINATED_INTEGRATION_20261226_V1.zip`; candidate is not installed.

1. Verify the exact ZIP SHA published with the artifact and extract to a fresh folder outside `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.
2. Run the full 36-test suite under pinned Python 3.13.14. The 36/36 result so far is construction-container Python 3.13.5 only.
3. Verify `RUN_C11DE_E1B1_COORDINATED_PREFLIGHT_20261226_V1.ps1` SHA and parse with the PowerShell 5.1 AST before execution.
4. Run its read-only preflight. Confirm six bundle files, twelve stable/protected project pins, three coordinated replacement pre-states, three ADD_ONLY destinations and H4 protected-pin supplement receipt + sidecar.
5. Review the resulting receipt and sidecar. Do not install or replace source files until separately authorized for the exact package SHA and all three replacement SHAs.

Architecture: one C11-C factory with D+E, one E1 lifecycle/process owner, three family-specific bindings. E1 creates/validates the adjacent binding; signed intent stays NOT_CONNECTED_E1. GUI/CLI use the same pinned E1 service and H2 V1 remains unchanged but is no longer used by the new live E1 path. Drill A/V GUI/CLI entrypoints are hard-held; standalone legacy executor remains untouched and must not be invoked.

No adapter, dispatch, E1 request runtime, GUI/CLI launch, multimedia, audio, mux, capture, encode, Godot, FFmpeg, FFprobe, D9 or G5. No C++, no second dispatcher/factory/process owner. E6=0/18; release NONE. Do not edit `CONTINUE.md`.
