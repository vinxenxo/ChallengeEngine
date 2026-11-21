# 03 — Process, installer and rollback safety

The installer is ADD_ONLY and transactionally bounded. It self-parses with the Windows PowerShell 5.1 AST before writes, validates ZIP CRC/inventory/member hashes, validates package/patch manifests against the ZIP entries, verifies the running installer is byte-identical to the ZIP member, preflights immutable C11-C/D4.8 and all predecessor evidence, validates every destination and path budget before the first payload write, then writes with short sibling temporary names and a receipt directory created first.

Rollback removes only additions from the current invocation whose current SHA-256 still equals that invocation's expected postimage. It never deletes a user-modified file, never rolls back predecessor artifacts, and never touches C11-C/D4.8. No Git checks are run.

The read-only auditor imports no subprocess/os.system and never invokes Godot or media tools. Its QImage module import check makes no image/composition call. A subsequent execution overlay must carry its own installer and approvals.
