from __future__ import annotations
import hashlib, json, os, re, unittest, zipfile
from pathlib import Path

PAYLOAD_ROOT = Path(__file__).resolve().parents[2]
PACKAGE_ROOT_ENV = 'C11E_L4_GATE_V3_PACKAGE_ROOT'
INSTALLER_ENV = 'C11E_L4_GATE_V3_INSTALLER_SOURCE'
ZIP_ENV = 'C11E_L4_GATE_V3_ZIP_SOURCE'
BOOTSTRAP_ENV = 'C11E_L4_GATE_V3_BOOTSTRAP_SOURCE'

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

class GateV3ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.package_root = Path(os.environ[PACKAGE_ROOT_ENV])
        cls.installer = Path(os.environ[INSTALLER_ENV]).read_text(encoding='utf-8')
        cls.zip_path = Path(os.environ[ZIP_ENV])
        cls.bootstrap = Path(os.environ[BOOTSTRAP_ENV]).read_text(encoding='utf-8')
        cls.runner_path = PAYLOAD_ROOT / 'tools/c11d/d9/RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3.ps1'
        cls.runner = cls.runner_path.read_text(encoding='utf-8')
        cls.manifest = json.loads((cls.package_root/'PACKAGE_MANIFEST_V3.json').read_text(encoding='utf-8'))
        cls.patch = json.loads((cls.package_root/'PATCH_MANIFEST_V3.json').read_text(encoding='utf-8'))

    def test_01_manifest_schema_version(self): self.assertEqual(self.manifest['schema'],'C11E-L4-OPERATOR-GATE-PACKAGE-MANIFEST-V3')
    def test_02_patch_manifest_same_identity(self): self.assertEqual(self.patch,self.manifest)
    def test_03_payload_count_is_exact(self): self.assertEqual(len(self.manifest['payloads']),16)
    def test_04_every_payload_is_add_only(self): self.assertTrue(all(x['disposition']=='ADD_ONLY' for x in self.manifest['payloads']))
    def test_05_payload_paths_unique_case_insensitive(self):
        p=[x['path'].lower() for x in self.manifest['payloads']]; self.assertEqual(len(p),len(set(p)))
    def test_06_no_repository_root_payload(self): self.assertTrue(all('/' in x['path'] for x in self.manifest['payloads']))
    def test_07_no_generic_root_build_validation(self): self.assertNotIn('BUILD_VALIDATION.txt',[x['path'] for x in self.manifest['payloads']])
    def test_08_all_payload_files_exist(self): self.assertTrue(all((self.package_root/x['path']).is_file() for x in self.manifest['payloads']))
    def test_09_all_payload_bytes_and_hashes_match(self):
        for x in self.manifest['payloads']:
            b=(self.package_root/x['path']).read_bytes(); self.assertEqual(len(b),x['bytes']); self.assertEqual(sha(b),x['sha256'])
    def test_10_archive_exists_and_has_crc(self):
        with zipfile.ZipFile(self.zip_path) as z: self.assertIsNone(z.testzip())
    def test_11_archive_inventory_equals_manifest(self):
        with zipfile.ZipFile(self.zip_path) as z:
            wanted={x['path'] for x in self.manifest['payloads']}|{'PACKAGE_MANIFEST_V3.json','PATCH_MANIFEST_V3.json'}
            self.assertEqual(set(z.namelist()),wanted)
    def test_12_no_new_parent_directories_in_snapshot_contract(self):
        allowed={'docs/current/e','docs/master-prompts','docs/history/c11e','prompts','tools/c11d/d9'}
        for x in self.manifest['payloads']:
            if x['path'].startswith('tests/c11e/'): allowed.add('tests/c11e')
            self.assertIn('/'.join(x['path'].split('/')[:-1]),allowed)
    def test_13_predecessor_count(self): self.assertEqual(len(self.manifest['predecessor_pins']),10)
    def test_14_l4_executor_pin(self): self.assertEqual(next(x['sha256'] for x in self.manifest['predecessor_pins'] if x['path'].endswith('c11e_e6_l4_loop_six_selector_executor_v1.py')),'4c9c0aa552e48af49c957f63106d2f6987ca2175975ba9409b4d39aba7af4249')
    def test_15_policy_pin(self): self.assertIn('947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867',self.runner)
    def test_16_manifest_pin(self): self.assertIn('c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701',self.runner)
    def test_17_auth_template_pin(self): self.assertIn('d02ac24feb71399277005d8df740931cc214cf729f5b3ca0895597e8b97610b8',self.runner)
    def test_18_c11c_frozen_pin(self): self.assertIn('e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953',self.runner)
    def test_19_d48_block_pin(self): self.assertIn('0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07',self.runner)
    def test_20_exact_separate_policy_prompt(self): self.assertIn('Separate approval 1/2',self.runner)
    def test_21_exact_separate_manifest_prompt(self): self.assertIn('Separate approval 2/2',self.runner)
    def test_22_operator_identity_required(self): self.assertIn('Operator identity to record',self.runner)
    def test_23_identity_length_bounded(self): self.assertIn('$OperatorIdentity.Length -gt 200',self.runner)
    def test_24_exact_final_l4_consent(self): self.assertIn('CREATE_AND_RUN_L4_FRAME_ZERO_ONLY',self.runner)
    def test_25_scope_is_exact_six(self): self.assertIn("@('E6-L-01','E6-L-02','E6-L-03','E6-L-04','E6-L-05','E6-L-06')",self.runner)
    def test_26_scope_frame_zero(self): self.assertRegex(self.runner,r'frame_index\s*=\s*0')
    def test_27_scope_godot_limit(self): self.assertRegex(self.runner,r'godot_processes_max\s*=\s*2')
    def test_28_scope_qimage_exact_six(self): self.assertRegex(self.runner,r'qimage_compositions\s*=\s*6')
    def test_29_smoke18_prohibited(self): self.assertRegex(self.runner,r'smoke18\s*=\s*\$false')
    def test_30_e6_acceptance_prohibited(self): self.assertRegex(self.runner,r'e6_acceptance\s*=\s*\$false')
    def test_31_release_authority_none(self): self.assertIn("release_authority = 'NONE'",self.runner)
    def test_32_no_git_or_ffmpeg_launch(self):
        for x in ('git status','git rev-parse','ffmpeg.exe','ffprobe.exe'): self.assertNotIn(x,self.runner.lower())
    def test_33_runner_self_ast_before_prompt(self): self.assertLess(self.runner.index('Parser]::ParseFile'),self.runner.index('Separate approval 1/2'))
    def test_34_runner_start_process_has_separate_logs(self):
        self.assertIn('-RedirectStandardOutput $Stdout',self.runner); self.assertIn('-RedirectStandardError $Stderr',self.runner)
    def test_35_runner_captures_exit_immediately(self):
        p=self.runner.index('$Process = Start-Process'); q=self.runner.index('$ExecutorExitCode = [int]$Process.ExitCode'); self.assertLess(p,q); self.assertLess(q,self.runner.index('$ExecutorOutText ='))
    def test_36_runner_does_not_use_no_new_window(self): self.assertNotIn('-NoNewWindow',self.runner)
    def test_37_runner_checks_final_receipt_sidecar(self): self.assertIn('L4_FINAL_RECEIPT_SIDECAR_INVALID',self.runner)
    def test_38_runner_checks_12_pngs_dimensions(self): self.assertIn('Assert-Png720x1280',self.runner); self.assertIn('PNGS=12',self.runner)
    def test_39_runner_checks_selector_receipts(self): self.assertIn('selector_receipts',self.runner)
    def test_40_runner_stops_on_nonzero_executor(self): self.assertIn('L4_EXECUTOR_FAILED:$ExecutorExitCode',self.runner)
    def test_41_installer_checks_native_ps51_ast(self): self.assertIn('Parser]::ParseFile',self.installer)
    def test_42_installer_uses_only_add_only(self): self.assertIn('ADD_ONLY',self.installer); self.assertNotIn('File]::Replace',self.installer)
    def test_43_installer_create_new_flush_move(self):
        self.assertIn('FileMode]::CreateNew',self.installer); self.assertIn('Flush($true)',self.installer); self.assertIn('[IO.File]::Move',self.installer)
    def test_44_installer_no_directory_creation_in_transaction(self): self.assertNotIn('Directory]::CreateDirectory',self.installer)
    def test_45_installer_requires_existing_parent_container(self): self.assertIn('DESTINATION_PARENT_MISSING_OR_NOT_CONTAINER',self.installer)
    def test_46_installer_aggregates_collisions(self): self.assertIn('NONIDENTICAL_DESTINATION_COLLISIONS_PREFLIGHT_FAILED',self.installer)
    def test_47_installer_has_all_ancestor_reparse_checks(self): self.assertIn('Assert-NoReparse',self.installer); self.assertIn('ROLLBACK_POSTIMAGE_PRESERVED',self.installer)
    def test_48_installer_220_path_budget(self): self.assertIn('$MaxPath = 220',self.installer)
    def test_49_installer_precommit_plan_and_journal(self): self.assertIn('PLAN_SHA256=',self.installer); self.assertIn('JOURNAL_SHA256=',self.installer)
    def test_50_installer_uses_accepted_l4_install_receipt_pin(self): self.assertIn('fdb5874c15d9d6c48c6704e5750ccf98294e9c6890aeca3c773d11b05c6505a5',self.installer)
    def test_51_installer_pins_style_guide_v38(self): self.assertIn('7e31f6d805ad67325173f8d88c5ae4524f7db3f9da7096399013921f518f3e60',self.installer)
    def test_52_installer_pins_apply_standard(self): self.assertIn('b0a0dd071a27eaa9b44870b60b254a05e5740806d0a9d86d9a6a87d0b887ddb8',self.installer)
    def test_53_prompt_master_included(self): self.assertTrue((self.package_root/'prompts/C11E_CONTINUATION_MASTER_PROMPT_V217.md').is_file())
    def test_54_prompt_start_included(self): self.assertTrue((self.package_root/'prompts/C11E_NEXT_WINDOW_START_PROMPT_20261122_V217.md').is_file())
    def test_55_first_prompt_included(self): self.assertTrue((self.package_root/'prompts/C11E_FIRST_PROMPT_20261122_V106.md').is_file())
    def test_56_master_handover_included(self): self.assertTrue((self.package_root/'docs/master-prompts/C11E_MASTER_HANDOVER_20261122_V18.md').is_file())
    def test_57_incident_register_updated(self): self.assertTrue((self.package_root/'docs/current/e/C11E_INSTALLER_INCIDENT_REGISTER_20261122_V74.md').is_file())
    def test_58_style_guide_v39_carries_v38_and_v39(self):
        s=(self.package_root/'docs/current/e/C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261122_V39.md').read_text(encoding='utf-8'); self.assertIn('V38 additions',s); self.assertIn('V39 addendum',s)
    def test_59_v2_withdrawal_is_documented(self): self.assertTrue((self.package_root/'docs/history/c11e/C11E_E6_L4_OPERATOR_GATE_V2_WITHDRAWAL_20261122.md').is_file())
    def test_60_no_unapproved_smoke18_execution_in_gate_runner(self): self.assertIn('SMOKE18=FALSE',self.runner); self.assertNotIn('smoke18',self.runner.lower().split('smoke18=')[1].splitlines()[0] if 'smoke18=' in self.runner.lower() else '')
    def test_61_all_evidence_sidecar_temps_preflighted(self):
        for x in ("$PlanPath+'.sha256.tmp'", "$JournalPath+'.sha256.tmp'", "$ReceiptPath+'.sha256.tmp'"):
            self.assertIn(x,self.installer)
    def test_62_manifest_backslash_rejected_as_one_character(self): self.assertIn("$rel.Contains([string][char]92)",self.installer)
    def test_63_staging_probes_exact_pyside_version(self): self.assertIn('PYSIDE6=6\\.11\\.2',self.bootstrap)
    def test_64_staging_env_is_restored(self): self.assertIn('$PriorPkgRoot=$env:C11E_L4_GATE_V3_PACKAGE_ROOT',self.bootstrap); self.assertIn('$env:C11E_L4_GATE_V3_PACKAGE_ROOT=$PriorPkgRoot',self.bootstrap)
    def test_65_bootstrap_captures_process_exit_before_logs(self):
        p=self.bootstrap.index('$proc=Start-Process'); q=self.bootstrap.index('$code=[int]$proc.ExitCode'); self.assertLess(p,q); self.assertLess(q,self.bootstrap.index('$out=[IO.File]::ReadAllText'))
        self.assertIn('STDOUT_SHA256=$outSha',self.bootstrap); self.assertIn('STDERR_SHA256=$errSha',self.bootstrap)
    def test_66_staged_tests_run_before_install_start(self): self.assertLess(self.bootstrap.index('STAGED_UNITTEST=PASS'),self.bootstrap.index('$InstallProcess=Start-Process'))
    def test_67_bootstrap_verifies_install_receipt_and_postimages(self):
        self.assertIn('INSTALL_RECEIPT_SIDECAR_INVALID',self.bootstrap); self.assertIn('INSTALLED_POSTIMAGE_MISMATCH',self.bootstrap)
    def test_68_runner_validates_rgb24_bytes_and_hashes(self): self.assertIn('RGB24_BYTES_OR_SHA_MISMATCH',self.runner)
    def test_69_runner_validates_png_hashes_against_selector_receipts(self): self.assertIn('SOURCE_PNG_SHA_MISMATCH',self.runner); self.assertIn('COMPOSITE_PNG_SHA_MISMATCH',self.runner)
    def test_70_runner_cross_checks_report_process_and_qimage_counts(self): self.assertIn('L4_REPORT_PROCESS_OR_QIMAGE_COUNT_INVALID',self.runner)
    def test_71_runner_creates_log_root_before_authorization(self): self.assertLess(self.runner.index('EXECUTION_LOG_ROOT_PREFLIGHT=PASS'),self.runner.index('Separate approval 1/2')); self.assertLess(self.runner.index('EXECUTION_LOG_ROOT_PREFLIGHT=PASS'),self.runner.index('AUTHORIZATION_RECORD_CREATED=')); self.assertIn('L4_EXECUTOR_STDOUT_SHA256=',self.runner); self.assertIn('L4_EXECUTOR_STDERR_SHA256=',self.runner); self.assertIn('RUNTIME_PROBE_STDOUT_SHA256=',self.runner)
    def test_72_installer_has_native_atomic_io_7_of_7_prewrite(self):
        self.assertIn('ATOMIC_IO=PASS; TESTS=7/7; TEMP_ONLY=TRUE; CHECKOUT_WRITES=0',self.installer)
        self.assertLess(self.installer.index('ATOMIC_IO=PASS'),self.installer.index('Write-AtomicArtifact $PlanPath'))
        self.assertIn('$AtomicSourceOwned = $false',self.installer); self.assertIn('$AtomicDestinationOwned = $false',self.installer); self.assertIn('$AtomicCollisionSourceOwned = $false',self.installer)
        self.assertIn('if ($ownedItem.owned -and (Test-Path -LiteralPath $ownedItem.path -PathType Leaf))',self.installer)
        atomic=self.installer.split('$AtomicPassed = 0',1)[1].split('# Immutable plan and journal',1)[0]
        self.assertIn('$AtomicOwned = @(',atomic)
        self.assertNotIn('foreach ($ap in @(',atomic)

if __name__ == '__main__': unittest.main(verbosity=2)
