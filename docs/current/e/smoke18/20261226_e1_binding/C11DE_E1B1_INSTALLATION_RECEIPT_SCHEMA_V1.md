# C11DE E1B1 Installation Receipt Schema V1

The installer writes `E1B1_INSTALL_RECEIPT.json` and `E1B1_INSTALL_RECEIPT.json.sha256` beneath the external transaction directory, never in the project checkout.

Expected top-level fields:

- `schema`: `C11DE_E1B1_INSTALL_RECEIPT_V1`
- `transaction_id`, `created_at_local`, `result`
- `package_sha256`, `project_root`, `bundle_root`, `approval_scope_id`
- `prior_preflight_receipt_sha256`, `h4_receipt_sha256`
- `replacement_count`, `replacement_results`
- `runtime_add_only_count`, `runtime_add_only_results`
- `documentation_add_only_count`, `documentation_add_only_results`
- `protected_pin_count`, `protected_pin_pass`
- `project_file_writes`, `created_directories`
- `backup_root`, `backup_results`
- `rollback_attempted`, `rollback_results`, `rollback_complete`
- `process_invocations`, `multimedia_invocations`, `adapter_invocations`

Possible results:

- `PASS_INSTALLED_AND_VERIFIED`
- `PASS_ALREADY_IDENTICAL`
- `BLOCKED_PRECONDITION`
- `FAILED_ROLLED_BACK`
- `FAILED_ROLLBACK_INCOMPLETE`

No result other than `PASS_INSTALLED_AND_VERIFIED` or `PASS_ALREADY_IDENTICAL` is installation acceptance. The sidecar hash must match the JSON receipt's SHA-256.
