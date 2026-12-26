# C11E Master Handover V86 — E1B1 D4.8 pin correction

Date: 2026-12-26

## Accepted evidence

- H4 protected pin supplement: combined 25/25 PASS; the C11C freeze manifest and D4.8 policy both match the December 23 reference snapshot.
- E1 family adapter binding preflight: 21/21 tests PASS, 12/12 source pins PASS.
- E1B1 coordinated candidate V1: Windows Python 3.13.14 test suite 36/36 PASS; PowerShell 5.1 AST PASS; read-only coordinated preflight blocked at 11/12 stable pins.

## Root cause and correction

Inspection of the exact V1 archive identified the sole invalid protected source constant: the D4.8 policy SHA-256 was 63 characters, missing `d` after `ca28`. The verified SHA-256 remains `0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07`. This is a preflight-runner defect only. Do not edit or restore the protected D4.8 file.

V1.1 changes only the preflight runner, regression test, operator guide and documentation. The three coordinated runtime replacement sources and the binding helper are byte-identical to V1. V1.1 adds a guard requiring all 12 expected protected SHA literals to match `^[0-9a-f]{64}$`.

## Next operator action

Validate V1.1 ZIP SHA, run 37 tests under Python 3.13.14 from an isolated extraction, parse the runner with Windows PowerShell 5.1 AST, and execute its read-only preflight. Expected: 6/6 bundle files, 12/12 stable protected pins, hash-length guard 12/12, 3/3 coordinated replacement prestates, 3/3 ADD_ONLY, H4 receipt PASS, zero project writes and process invocations.

Do not install. The three replacements require separate explicit one-shot approval. No dispatch, capture, runtime, Godot, FFmpeg, FFprobe, audio, mux, D9 or G5. E6 remains 0/18; release authority NONE.
