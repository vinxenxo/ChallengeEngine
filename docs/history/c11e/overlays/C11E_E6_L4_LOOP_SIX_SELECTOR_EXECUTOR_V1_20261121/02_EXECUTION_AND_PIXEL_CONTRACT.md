# L4 V1 execution and pixel contract

- Selectors: exactly E6-L-01 through E6-L-06 in order, with the immutable gameplay/music seed pairs already in the V2 manifest.
- Source: direct C11-C scene viewport recapture at frame 0, not historical MP4 decode.
- Source pixels: 720×1280 RGBA8, all alpha 255; RGB24 extracted byte-exactly, stride 2160, total 2764800 bytes.
- QImage: exactly six `PYSIDE6_QIMAGE_CPP_SMOOTH_TRANSFORMATION_V1` compositions; output 720×1280 RGB24, stride 2160, byte count 2764800.
- Reserved geometry: `[108,192,504,896]` content rectangle; top/bottom reserved bands and left/right gutters must be exact black.
- Color: no color transform; colorimetry remains undeclared; no BT.709 assumption.
- Processes: one Godot import/class scan plus one Godot capture invocation; no more than two Godot processes. QImage executes in-process.
- Stop: first failed hash, path, version, metadata, pixel or tool check stops execution; preserve partial evidence; no automatic retry.

Output is TEST_ONLY frame evidence, not a video render or release artifact.
