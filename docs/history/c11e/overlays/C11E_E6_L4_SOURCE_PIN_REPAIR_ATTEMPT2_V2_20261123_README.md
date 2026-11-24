# C11-E L4 source-pin repair — Attempt 2 V2 overlay

This overlay carries the same in-memory source-pin/L3-shape compatibility repair as Attempt 2 V1. It does not edit the original L4 executor, L4 V1.7 preparation module, renderer source or L3 receipt.

V1 installer incident: PowerShell 5.1 converted Python unittest stderr into a terminating `NativeCommandError` under `$ErrorActionPreference='Stop'`, before any project destination writes. V2 replaces PowerShell native invocation capture in both installer and runner with .NET `System.Diagnostics.Process` stream capture and explicit exit-code/test-summary checks.

The payload remains add-only. L4 `Prepare` starts no Godot/QImage. Optional `Execute` remains the exact one-shot six Loop frame-zero operation and does not authorize Smoke18.
