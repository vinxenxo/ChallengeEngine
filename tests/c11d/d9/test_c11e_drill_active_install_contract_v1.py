import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INSTALLER_NAME = 'C11E_DRILL_E6_ADAPTER_DIRECT_CHECKOUT_INSTALLER_V1_1_3_20261201.ps1'
INSTALLER = (ROOT / INSTALLER_NAME).read_text(encoding='utf-8')
MANIFEST = json.loads((ROOT / 'OVERLAY_MANIFEST.json').read_text(encoding='utf-8'))
CONTRACT = json.loads((ROOT / 'docs/history/c11e/overlays/DRILL_E6_INSTALL_V113/C11E_DRILL_ACTIVE_INSTALL_AUTHORITY_CONTRACT_V1_20261130.json').read_text(encoding='utf-8'))
README = (ROOT / 'README_C11E_SMOKE18_DRILL_E6_ADAPTER_OVERLAY_V1_1_3_20261201.md').read_text(encoding='utf-8')


class DirectActiveInstallContractTests(unittest.TestCase):
    def test_manifest_declares_direct_active_only_contract(self):
        contract = MANIFEST['installation_contract']
        self.assertEqual(contract['schema'], 'C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1')
        self.assertIs(contract['full_checkout_copy_allowed'], False)
        self.assertIs(contract['staged_checkout_allowed'], False)
        self.assertEqual(contract['active_checkout']['root'], MANIFEST['active_project_root'])

    def test_no_clone_copy_or_staging_commands_exist(self):
        lowered = INSTALLER.lower()
        for forbidden in ('robocopy', 'copy-item', 'checkoutroot', 'staged_rehearsal', 'clone', 'mirror', 'packageroot'):
            self.assertNotIn(forbidden, lowered)
        self.assertIn('full_checkout_copy_performed = $false', INSTALLER)
        self.assertIn('staged_checkout_created = $false', INSTALLER)

    def test_one_canonical_active_checkout_is_compiled(self):
        self.assertIn("$activeRoot = 'C:\\Users\\vinxe\\Projects\\ChallengeEngineV01_STATELESS'", INSTALLER)
        self.assertIn('PROJECT_ROOT_MUST_BE_THE_SINGLE_ACTIVE_CHECKOUT', INSTALLER)
        self.assertIn('ACTIVE_ROOT_CONFIRMATION_REQUIRED', INSTALLER)

    def test_modes_are_verify_apply_rollback_only(self):
        self.assertIn("[ValidateSet('Verify', 'Apply', 'Rollback')]", INSTALLER)
        self.assertIn("if ($Mode -eq 'Verify')", INSTALLER)
        self.assertIn("if ($Mode -eq 'Apply')", INSTALLER)
        self.assertIn("if ($Mode -eq 'Rollback')", INSTALLER)

    def test_verify_is_read_only_and_receipt_is_external(self):
        self.assertIn("project_checkout_mutated = $false", INSTALLER)
        self.assertIn('DIRECT_PREFLIGHT_RECEIPT_MUST_BE_OUTSIDE_CHECKOUT', INSTALLER)
        self.assertIn('INSTALLER_VERIFY=PASS_READ_ONLY', INSTALLER)
        self.assertIn('DIRECT_ACTIVE_PREFLIGHT_', INSTALLER)

    def test_verify_checks_nine_pins_and_21_destinations(self):
        self.assertIn("if (@($manifest.payloads).Count -ne 21)", INSTALLER)
        self.assertIn("if (@($manifest.protected_source_pins).Count -ne 9)", INSTALLER)
        self.assertIn('Assert-SourcePins', INSTALLER)
        self.assertIn('Get-DestinationPreflight', INSTALLER)

    def test_archive_members_are_hashed_without_extraction(self):
        self.assertIn('[System.IO.Compression.ZipFile]::OpenRead($Archive)', INSTALLER)
        self.assertIn('Get-ZipEntrySha256', INSTALLER)
        self.assertIn('RUNNING_INSTALLER_BYTES_DIFFER_FROM_ARCHIVE_MEMBER', INSTALLER)
        self.assertIn('RUNNING_INSTALLER_FILENAME_NOT_MANIFEST_BOUND', INSTALLER)
        self.assertIn('$inputStream = $entry[0].Open()', INSTALLER)
        self.assertNotIn('Expand-Archive', INSTALLER)
        self.assertNotIn('ExtractToDirectory', INSTALLER)

    def test_apply_streams_only_declared_payloads_to_primary_root(self):
        self.assertIn('SINGLE_ACTIVE_CHECKOUT_ONLY_NO_COPY_NO_STAGE', INSTALLER)
        self.assertIn("[System.IO.File]::Move($temp, $destination)", INSTALLER)
        self.assertIn('INSTALLER_TARGET=PRIMARY_CHECKOUT_ONLY', INSTALLER)
        self.assertIn('INSTALLER_APPLY=PASS_ADD_ONLY_DIRECT_ACTIVE_CHECKOUT', INSTALLER)

    def test_apply_requires_direct_preflight_receipt_and_manual_binding(self):
        self.assertIn('C11E-ACTIVE-INSTALL-DIRECT-PREFLIGHT-RECEIPT-V1', INSTALLER)
        self.assertIn('AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ADD_ONLY_V1|', INSTALLER)
        self.assertIn("$archiveSha + '|' + $activeRoot + '|' + $preflightSha", INSTALLER)

    def test_failure_rollback_is_transaction_owned_only(self):
        self.assertIn('Remove-OwnedPostimages', INSTALLER)
        self.assertIn('ROLLBACK_POSTIMAGE_DIVERGED', INSTALLER)
        self.assertIn('ROLLBACK_DIRECTORY_OUTSIDE_ACTIVE_ROOT', INSTALLER)

    def test_operator_rollback_uses_distinct_receipt_bound_token(self):
        self.assertIn('AUTHORIZE_C11E_DRILL_ADAPTER_DIRECT_ACTIVE_ROLLBACK_V1|', INSTALLER)
        self.assertIn("$receiptSha + '|' + $activeRoot", INSTALLER)

    def test_path_budget_remains_220_for_destination_and_temp(self):
        self.assertIn("[int]$manifest.max_path_chars -ne 220", INSTALLER)
        self.assertIn('TEMPORARY_PATH_BUDGET_EXCEEDED', INSTALLER)

    def test_docs_explicitly_forbid_full_checkout_copy(self):
        self.assertIn('No full-checkout copy', README)
        self.assertIn('no checkout-copy', README.lower())
        self.assertIn('ROBOCOPY_EXIT_9', README)

    def test_contract_json_matches_direct_installer(self):
        self.assertEqual(CONTRACT['schema'], 'C11E-DRILL-DIRECT-ACTIVE-INSTALL-CONTRACT-V1')
        self.assertIs(CONTRACT['full_checkout_copy_allowed'], False)
        self.assertEqual(CONTRACT['direct_installer'], INSTALLER_NAME)


if __name__ == '__main__':
    unittest.main()
