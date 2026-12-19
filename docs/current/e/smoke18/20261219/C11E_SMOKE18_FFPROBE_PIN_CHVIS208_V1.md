# FFprobe binary pin — CHVIS208 V1 — 19-12-2026

The active-checkout CHVIS207 audit found and hashed the sibling executable without launching it:

- Path: `C:\Users\vinxe\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin\ffprobe.exe`
- Bytes: `222044160`
- SHA-256: `51e0780cd881f83749b029ed716cbb841c2eac6289f418050f2f2961b158896b`
- Package directory: `ffmpeg-9.0-full_build`
- Historical accepted E4A.7 tool banner: `ffprobe version 9.0-full_build-www.gyan.dev Copyright (c) 2007-2026 the FFmpeg developers`

`FileVersionInfo.FileVersion` and `ProductVersion` were empty. The candidate records release-family corroboration from the versioned WinGet package directory and the E4A.7 receipt, while the exact live binary identity is pinned by bytes and SHA-256. No current `ffprobe.exe -version` call was made. This is a candidate toolchain pin, not authority to execute FFprobe, FFmpeg, D3, mux, video encode or G5.

Machine record: `docs/current/e/smoke18/20261219/C11E_SMOKE18_FFPROBE_BINARY_PIN_CHVIS208_V1.json`. SHA-256: `aab48cd313a405962b29e02650d175a66504184bbe640cf9190a02e1979611b8`.
