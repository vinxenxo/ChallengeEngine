# Direct scene capture feasibility

The six pinned R1P receipts identify five existing prototype roots. Their prototype scripts expose the existing `C11C_SEED` and `C11C_VISUAL_GRAMMAR` environment overrides. The source audit verifies each locked grammar exists in the corresponding `GRAMMAR_IDS` list and that each `.tscn` scene references the R1P-pinned prototype script.

No C11-C file is changed. The proposed L4 capture script would set the existing environment overrides before instantiating each scene in a fixed 720x1280 SubViewport, validate `_seed` and `grammar_name`, capture frame 0 as opaque RGBA8 and extract RGB24 byte-exactly. This preparation audit launches no Godot process and does not claim that the six captures have occurred.
