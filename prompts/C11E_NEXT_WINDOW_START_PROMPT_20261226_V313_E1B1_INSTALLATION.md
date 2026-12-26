# C11E Next Window Start Prompt V313 — E1B1 Installation

Resume from the coordinated E1B1 V1.2 installation package and the external install receipt. First establish whether the installation receipt is `PASS_INSTALLED_AND_VERIFIED`, `PASS_ALREADY_IDENTICAL`, `FAILED_ROLLED_BACK` or `FAILED_ROLLBACK_INCOMPLETE`; verify its sidecar SHA-256. Do not assume the installer was executed.

The authorized scope was exactly three replacements (`c11e_production_service.py`, Producer `main.py`, `c11e_production_cli.py`), three runtime/test `ADD_ONLY` files, and the documentation overlay `ADD_ONLY`. Backups and receipts are outside the checkout. The installer must never launch runtime processes.

If installed and verified: confirm 12 protected pins still match, then run only the 38 synthetic tests in Python 3.13.14 if not already evidenced after install. Do not launch GUI or CLI. Then plan the next static review of family-specific prepare contracts. Adapter dispatch, visual capture, encoding, audio and mux all require distinct authorization.
