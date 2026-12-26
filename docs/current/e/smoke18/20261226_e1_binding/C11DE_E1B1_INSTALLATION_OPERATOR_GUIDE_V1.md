# C11DE E1B1 Installation Operator Guide V1

## Before running

- Use the exact installation ZIP and sidecar supplied with this overlay.
- Extract into a fresh folder under Downloads, not into the project checkout.
- Keep the V1.2 preflight receipt and H4 supplement receipt at their recorded paths.
- Close any Producer GUI or CLI instance manually before installing; the installer does not attempt to stop processes.
- Confirm the checkout path is `C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS`.

## Run

1. Verify the ZIP and sidecar SHA-256.
2. Verify the install runner SHA-256.
3. Parse the runner with the PowerShell 5.1 AST parser before execution.
4. Under `RemoteSigned`, use `Unblock-File` only on this exact runner. Do not change execution policy.
5. Execute with the exact approval ID, V1.2 preflight receipt and H4 receipt arguments.
6. Inspect the terminal status and external JSON receipt.

## Success criteria

- Three coordinated replacements reach their exact candidate hashes.
- Three runtime/test `ADD_ONLY` files reach their exact candidate hashes.
- Every documentation file is either added or already byte-identical.
- All twelve protected pins remain unchanged.
- Receipt status is `PASS_INSTALLED_AND_VERIFIED` (or `PASS_ALREADY_IDENTICAL` for an idempotent rerun).
- Process, multimedia and adapter invocation counts are all zero.

## After installation

The installation alone does not run tests or launch the Producer. A separately executed, no-media synthetic test command may be used after the installation receipt is reviewed. Do not launch GUI, CLI, adapters, Godot or multimedia as part of this installation step.
