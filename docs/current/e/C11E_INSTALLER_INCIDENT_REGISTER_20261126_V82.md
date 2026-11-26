# C11-E Installer and Runtime Incident Register V82 — 2026-11-26

## 1. Challenge runtime editor import timeout — root cause bounded

Evidence: `E6CHALLENGERB_20261125T222517Z_C84328B3`, report SHA `05f2b4d783baa9fb5bb73497f75c91891e174b1784740a5b2c96ff188ef3ec6f`.

The one-shot executor launched one Godot headless editor-import process. It did not finish within the fixed 300-second timeout and was killed (`EXIT_NONZERO:-9`). Completed processes were 0/19; all 18 runtime probes remained unstarted. The log showed 8,230 scan/reimport steps and ended while processing LSEQ frame PNGs. `artifacts` inventory showed 10,301 PNG, 951 WAV, 357 JPG, 3,932 TXT, 3,818 logs, 3,470 `.import`, 1,823 MP4 and other evidence assets, with no `.gdignore`. Stderr included CSV translation locale warnings for `operator` and `reviewed`.

The one-shot authorization SHA `df606d4efaf5acbb47a6260008067154f4c76cba076747da94eda4a4e8359d50` is consumed and retired. Never retry it.

## 2. Integrated V1 corrective control — empty artifacts/.gdignore

Godot 4.7 official documentation specifies an empty `.gdignore` inside a folder to prevent Godot importing that folder's contents. It is not a pattern file; its contents are ignored and it must be zero bytes. The V1 overlay adds `artifacts/.gdignore`, pinned to SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The current Challenge consumer opens envelope and sidecar paths with absolute `FileAccess.file_exists()` / `FileAccess.open()`. The updated prep helper scans active Godot source/resource files and fails on static `res://artifacts` references; the executor rechecks the empty `.gdignore` and policy/manifest/authorization binding before one-shot consumption. The approval gate checks exact path, zero bytes, SHA and draft binding before and immediately before issuing authorization.

This is one root-level folder exclusion, not a broad glob, not a source-media deletion, not an `.import` cleanup, and not a timeout increase. No Godot process runs during installation.

## 3. Installer controls required

- PowerShell 5.1 native AST parse before writes.
- Package/installer/manifest/payload SHA and byte pins; path traversal, duplicates, reparse points and protected-path rejection.
- Python 3.13.14 exact runtime; in-memory compile; 27 preparation +6 preserved argv-comparator +10 scan-exclusion tests before writes.
- Three exact replacements only: prep helper, runtime executor, approval gate. Fourteen additions: `.gdignore`, one new focused test and twelve documents/prompts.
- Exact C11-C/D4.8 and root protected-file hashes plus a complete `.continue/` tree snapshot. No Git calls.
- Atomic temp/replace operations; rollback only exact transaction postimages. Keep all logs and a receipt.

## 4. Preserved unrelated incidents

- LSEQ compact exporter wrapper pin fix is installed; actual compact export remains pending. Do not regenerate sequences.
- PowerShell native stderr must be captured separately; `unittest -v` writes normal progress to stderr. Judge actual child exit code.
- Do not create repeated correction packages for each small defect; validate the integrated payload/tests/installer as one unit.

## 5. Governance

C11-C frozen; D4.8 V2 unchanged/BLOCKED; E1 PREPARE_ONLY; renderer OFF; dispatch/media OFF; E6 accepted 0; release authority NONE.
