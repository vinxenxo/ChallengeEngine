# Attempt 5 installer and governance

The installer is an independent PowerShell 5.1 ADD_ONLY installer. It performs no Godot launch and does not create authorization. It verifies frozen C11-C and D4.8 pins, Attempt 3 preparation/authorization evidence, Attempt 4 install/runtime diagnostic pins, nine additional frozen C11-C dependencies, package file hashes, Python 3.13.14, PySide6 6.11.2 and focused Attempt 5 tests.

Policy V4 and Execution Manifest V4 remain drafts/unarmed in the package. The runner asks for five pieces of information: acknowledge the Attempt 4 namespace rejection; operator identity; exact Policy V4 hash approval; exact Manifest V4 hash approval; and fresh Attempt 5 consent. Prior Attempt 3/4 approvals do not carry forward.

No Git checks are performed. Operator manages commits. Install is ADD_ONLY, and any destination hash conflict stops before that file is overwritten.
