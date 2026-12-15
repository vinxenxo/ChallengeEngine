# D4.8 Smoke18 successor Policy V6 — change note

**Status:** exact-hash approval requested; not execution authority.

V6 is a versioned, Smoke18-only successor to exact-hash-approved Policy V5 `28198f9b25bed1c0f092dced8c8c44054a6dcdf0062986fb8ce4096c9127be57`. V5 remains immutable. D4.8 R1V V2 `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28cdcd59301c8f3208239c07` remains immutable.

The sole amendment is Drill G4 frame acquisition: use the established FFmpeg CLI video-only decode-to-RGB24-stdout/pipe route that was used by the accepted 4,380/4,380 Drill QImage full-frame test. No Foundation/Media Foundation, Qt Multimedia, PyAV or OpenCV alternative. The permission is narrow: six native MP4 inputs, one sequential decoder invocation per row, max concurrency 1, in-memory QImage only; no audio mapping/decoding/processing, FFprobe, encode, AAC, mux, dispatch, G5, production or release. Exact executable/version/SHA/argv must be bound in the final G4 manifest from the established runner.

This route selection does not authorize G4 itself. The QImage D-only consumer, Loop-specific text color/style, final exact manifest, 18 Challenge individual authorizations and separate G4 one-shot approval remain required. G5 remains separate.

Policy V6 SHA-256: `246cb8e5c47d747fabcf00ed4664349120527b0a79ef7383a28d36d6e9439a2d`. Output Contract V2 SHA-256: `cda5d5b71e3605eac991333bc71a2be0914b6f3a1b624704adb9fe22f33cbc5a`.
