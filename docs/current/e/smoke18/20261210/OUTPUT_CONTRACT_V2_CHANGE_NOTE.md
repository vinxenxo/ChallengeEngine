# Smoke18 Output Contract V2 — change note

**Status:** exact-hash approval requested; not execution authority.

Predecessor V1 remains unchanged and was approved by exact SHA-256 `c7e1644068d916a2bbf97ea6885eea50814abe9ff4b66fb834961887c9f869de`. V2 changes one technical decision: Drill G4 returns to the established FFmpeg CLI video-only decode to RGB24 stdout/pipe, then in-memory PySide6/QImage composition. The accepted output frame format, row counts, phase ownership, source preservation, 54 Drill review PNGs, 18 Loop review PNGs, receipts, and G4/G5 boundary are retained.

No Media Foundation, Qt Multimedia decoder, PyAV, OpenCV, FFprobe, video encoding, audio decode/playback/generation, AAC extraction or mux is included in G4. Exact FFmpeg path/version/SHA/argv must be taken from the established runner and pinned in the final G4 manifest; do not invent them.

Historical proof retained: `DRILLE6FULLFRAME_20261201T213314Z_349D64B4`, 4,380/4,380 QImage compositions, 6 decode-only FFmpeg invocations, report `4a34fdec60755bac1d6900cbe05796da8563aae902ededf1cff1ba3ba4f1439a`, receipt `ca2a7fe41b86fa58605072a74dbda2f96569ebb1dd64633b550f971158c75a6c`. This does not itself accept Matrix V5 E6 rows.

Output contract V2 SHA-256: `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a`.
