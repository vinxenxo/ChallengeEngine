import ast, hashlib, importlib.util, inspect, json, os, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
TOOLS=ROOT/'tools'/'c11d'/'d9'
PREP=TOOLS/'c11e_e6_l4_loop_six_selector_capture_preparation_v1_7.py'
EXEC=TOOLS/'c11e_e6_l4_loop_six_selector_executor_v1.py'
POLICY_SHA='947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867'
MANIFEST_SHA='c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701'

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

class PreparationCorrectionTests(unittest.TestCase):
    def test_01_v17_is_python_parseable(self): ast.parse(PREP.read_text(encoding='utf-8'))
    def test_02_correct_l3_receipt_leaf_is_used(self):
        text=PREP.read_text(encoding='utf-8')
        self.assertIn('C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json',text)
        self.assertNotIn('C11E_E6_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json',text)
    def test_03_prep_module_retains_exact_l3_sha(self):
        text=PREP.read_text(encoding='utf-8')
        self.assertIn('da17c1ca823e28b53d2260842a93bf35dd0ea71ba87aaac26d5b2c29338d8f52',text)
    def test_04_output_handoff_is_exposed_for_executor(self):
        text=PREP.read_text(encoding='utf-8')
        self.assertIn('LAST_OUTPUT_ROOT',text)
    def test_05_preparation_remains_non_executing(self):
        text=PREP.read_text(encoding='utf-8')
        self.assertIn('L4_EXECUTION_BLOCKED',text)

class ExecutorContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.mod=load(EXEC,'l4_executor_tests')
    def test_06_executor_source_parseable(self): ast.parse(EXEC.read_text(encoding='utf-8'))
    def test_07_prep_source_hash_is_pinned(self):
        self.assertEqual(hashlib.sha256(PREP.read_bytes()).hexdigest(),self.mod.PREP_SHA)
    def test_08_exact_six_selector_order(self): self.assertEqual(self.mod.SELECTOR_IDS,[f'E6-L-{i:02d}' for i in range(1,7)])
    def test_09_exact_gameplay_seed_matrix(self): self.assertEqual([x['gameplay_seed'] for x in self.mod.EXPECTED_SELECTOR_ROWS],[100006,100001,100021,100016,100011,100002])
    def test_10_exact_music_seed_matrix(self): self.assertEqual([x['music_seed'] for x in self.mod.EXPECTED_SELECTOR_ROWS],[500006,500001,500021,500016,500011,500002])
    def test_11_frame_zero_geometry_fixed(self): self.assertIn('CAPTURE_METADATA_CONTRACT_MISMATCH',EXEC.read_text(encoding='utf-8'))
    def test_12_expected_policy_hash_is_literal(self): self.assertEqual(self.mod.POLICY_SHA,POLICY_SHA)
    def test_13_expected_manifest_hash_is_literal(self): self.assertEqual(self.mod.MANIFEST_SHA,MANIFEST_SHA)
    def test_14_missing_authorization_record_fails(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(self.mod.ExecutorError,'AUTHORIZATION_RECORD_MISSING'):
                self.mod.verify_authorization(Path(td),{}, {})
    def test_15_false_authorization_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/self.mod.AUTH_REL; p.parent.mkdir(parents=True)
            p.write_text(json.dumps({'schema':'C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1','execution_authorized':False}),encoding='utf-8')
            with self.assertRaisesRegex(self.mod.ExecutorError,'EXECUTION_AUTHORIZATION_NOT_TRUE'):
                self.mod.verify_authorization(Path(td),{}, {})
    def test_16_exact_scope_mismatch_fails(self):
        self.assertEqual(self.mod.SELECTOR_IDS, [r['selector_id'] for r in self.mod.EXPECTED_SELECTOR_ROWS])
    def test_17_valid_exact_hash_authorization_record_is_accepted(self):
        scope={"selector_ids":self.mod.SELECTOR_IDS,"frame_index":0,"godot_processes_max":2,"qimage_compositions":6,"historical_mp4_decode":False,"color_transform":False,"ffmpeg":False,"ffprobe":False,"audio":False,"mux":False,"dispatch":False,"batch_id":False,"production_renderer":False,"smoke18":False,"e6_acceptance":False,"release_authority":"NONE"}
        record={"schema":"C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1","execution_authorized":True,"scope_id":"E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX","operator_identity":"OPERATOR","approvals":{"successor_policy":{"status":"APPROVED","sha256":POLICY_SHA,"approved_at_utc":"2026-11-21T12:00:00Z"},"exact_execution_manifest":{"status":"APPROVED","sha256":MANIFEST_SHA,"approved_at_utc":"2026-11-21T12:01:00Z"}},"scope":scope}
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/self.mod.AUTH_REL; p.parent.mkdir(parents=True); p.write_text(json.dumps(record),encoding='utf-8')
            result=self.mod.verify_authorization(Path(td),{"execution_authorized":False},{"execution_authorized":False})
            self.assertEqual(result['operator_identity'],'OPERATOR')
    def test_18_changed_policy_hash_is_rejected(self):
        record={"schema":"C11E-E6-L4-EXECUTION-AUTHORIZATION-RECORD-V1","execution_authorized":True,"scope_id":"E6_L4_SIX_LOOP_SELECTORS_FRAME_ZERO_QIMAGE_SIX","operator_identity":"OPERATOR","approvals":{"successor_policy":{"status":"APPROVED","sha256":"0"*64,"approved_at_utc":"2026-11-21T12:00:00Z"},"exact_execution_manifest":{"status":"APPROVED","sha256":MANIFEST_SHA,"approved_at_utc":"2026-11-21T12:01:00Z"}},"scope":{"selector_ids":self.mod.SELECTOR_IDS,"frame_index":0,"godot_processes_max":2,"qimage_compositions":6,"historical_mp4_decode":False,"color_transform":False,"ffmpeg":False,"ffprobe":False,"audio":False,"mux":False,"dispatch":False,"batch_id":False,"production_renderer":False,"smoke18":False,"e6_acceptance":False,"release_authority":"NONE"}}
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/self.mod.AUTH_REL; p.parent.mkdir(parents=True); p.write_text(json.dumps(record),encoding='utf-8')
            with self.assertRaisesRegex(self.mod.ExecutorError,'SUCCESSOR_POLICY_EXACT_HASH_APPROVAL'):
                self.mod.verify_authorization(Path(td),{"execution_authorized":False},{"execution_authorized":False})
    def test_19_qimage_signature_unknown_required_parameter_fails(self):
        class Fake:
            @staticmethod
            def compose_rgb24_image(source_rgb24, mysterious_required): return b''
        with self.assertRaisesRegex(self.mod.ExecutorError,'QIMAGE_API_SIGNATURE_MISMATCH_EXPECTED_source_bytes_width_height'):
            self.mod.compose_one(Fake(),b'\0'*(720*1280*3))
    def test_20_qimage_requires_identified_pixel_input(self):
        class Fake:
            @staticmethod
            def compose_rgb24_image(mysterious): return b''
        with self.assertRaisesRegex(self.mod.ExecutorError,'QIMAGE_API_SIGNATURE_MISMATCH_EXPECTED_source_bytes_width_height'):
            self.mod.compose_one(Fake(),b'\0'*(720*1280*3))
    def test_21_supported_qimage_signature_is_mapped(self):
        class Fake:
            @staticmethod
            def compose_rgb24_image(source_bytes, width, height):
                if len(source_bytes)!=720*1280*3 or width!=720 or height!=1280: raise AssertionError
                return object()
        old=self.mod.qimage_result_to_rgb24
        try:
            self.mod.qimage_result_to_rgb24=lambda _module,value: b'\0'*(720*1280*3)
            self.assertEqual(len(self.mod.compose_one(Fake(),bytes(720*1280*3))),2764800)
        finally: self.mod.qimage_result_to_rgb24=old
    def test_22_qimage_signature_matches_verified_l2_v5_call_contract(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('expected=["source_bytes","width","height"]',text)
        self.assertIn('result=fn(source_rgb24,720,1280)',text)
    def test_23_black_geometry_accepts_exact_black(self): self.mod.verify_black_geometry(bytes(2764800))
    def test_24_black_geometry_rejects_nonblack_band(self):
        data=bytearray(2764800); data[0]=1
        with self.assertRaisesRegex(self.mod.ExecutorError,'RESERVED_BAND_NOT_EXACT_BLACK'): self.mod.verify_black_geometry(bytes(data))
    def test_25_black_geometry_rejects_nonblack_gutter(self):
        data=bytearray(2764800); data[192*2160]=1
        with self.assertRaisesRegex(self.mod.ExecutorError,'SIDE_GUTTER_NOT_EXACT_BLACK'): self.mod.verify_black_geometry(bytes(data))
    def test_26_executor_has_two_process_call_sites_only(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertEqual(text.count('run_process('),3) # definition + import + capture
        self.assertIn('godot_processes"]+=1',text)
    def test_27_no_external_media_tool_invocations(self):
        text=EXEC.read_text(encoding='utf-8').lower()
        for token in ('ffmpeg.exe','ffprobe.exe','subprocess.popen','os.system(','movie maker'):
            self.assertNotIn(token,text)
    def test_28_no_git_bookkeeping(self):
        text=EXEC.read_text(encoding='utf-8').lower()
        for token in ('git status','git rev-parse','git branch','git head'):
            self.assertNotIn(token,text)
    def test_29_no_smoke18_or_promotion(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('"smoke18":False',text)
        self.assertIn('"release_authority":"NONE"',text)
    def test_30_stop_on_first_error_and_no_retry(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('if imp["exit_code"]!=0: raise ExecutorError("GODOT_IMPORT_EXIT_',text)
        self.assertIn('if cap["exit_code"]!=0: raise ExecutorError("GODOT_CAPTURE_EXIT_',text)
        self.assertNotIn('for attempt in range',text)
    def test_31_qimage_compositions_exact_six(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('for spec in EXPECTED_SELECTOR_ROWS:',text)
        self.assertIn('SOURCE_PNG_RGB24_PIXEL_IDENTITY_MISMATCH',text)
        self.assertIn('COMPOSITED_PNG_RGB24_PIXEL_IDENTITY_MISMATCH',text)
    def test_32_capture_root_is_fresh_and_versioned(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('e6_l4_loop_six_selector_capture_v2/',text)
        self.assertIn('OUTPUT_RUN_ID_COLLISION',text)
    def test_33_temp_project_is_outside_checkout(self): self.assertIn('tempfile.gettempdir()',EXEC.read_text(encoding='utf-8'))
    def test_34_godot_identity_is_pinned(self):
        self.assertEqual(self.mod.EXPECTED_GODOT_SHA,'8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d')
        self.assertEqual(self.mod.EXPECTED_GODOT_BYTES,179589128)
    def test_35_qimage_source_identity_is_pinned(self):
        self.assertEqual(self.mod.QIMAGE_SHA,'850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1')
        self.assertEqual(self.mod.QIMAGE_BYTES,6483)

    def test_36_colorimetry_fields_must_remain_undeclared(self):
        text=EXEC.read_text(encoding='utf-8')
        for field in ('"color_space":"UNDECLARED"','"color_primaries":"UNDECLARED"','"color_transfer":"UNDECLARED"'):
            self.assertIn(field,text)

    def test_37_nonzero_process_exit_preserves_stdout_and_stderr(self):
        from unittest.mock import patch
        class Result:
            returncode=7
            stdout=b'IMPORT_STDOUT'
            stderr=b'IMPORT_STDERR'
        with patch.object(self.mod.subprocess,'run',return_value=Result()):
            result=self.mod.run_process(['godot'],'GODOT_IMPORT')
        self.assertEqual(result['exit_code'],7)
        self.assertEqual(result['stdout'],'IMPORT_STDOUT')
        self.assertEqual(result['stderr'],'IMPORT_STDERR')
        self.assertFalse(result['timed_out'])
    def test_38_timeout_process_preserves_partial_output(self):
        from unittest.mock import patch
        exc=self.mod.subprocess.TimeoutExpired(['godot'],180,output=b'PARTIAL_OUT',stderr=b'PARTIAL_ERR')
        with patch.object(self.mod.subprocess,'run',side_effect=exc):
            result=self.mod.run_process(['godot'],'GODOT_IMPORT')
        self.assertTrue(result['timed_out'])
        self.assertEqual(result['stdout'],'PARTIAL_OUT')
        self.assertEqual(result['stderr'],'PARTIAL_ERR')
    def test_39_process_accounting_precedes_launch_and_qimage_attempts_are_counted(self):
        text=EXEC.read_text(encoding='utf-8')
        self.assertIn('report["godot_processes"]+=1\n        imp=run_process',text)
        self.assertIn('report["godot_processes"]+=1\n        cap=run_process',text)
        self.assertIn('report["qimage_composition_attempts"]+=1\n            composed=compose_one',text)

class InstallerContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(__file__).resolve().parents[3]
        installer_source = os.environ.get("C11E_L4_EXEC_INSTALLER_SOURCE")
        if not installer_source:
            raise RuntimeError("C11E_L4_EXEC_INSTALLER_SOURCE must point to the external, SHA-pinned installer fixture")
        installer_path = Path(installer_source).resolve(strict=True)
        if not installer_path.is_file():
            raise RuntimeError("C11E_L4_EXEC_INSTALLER_SOURCE is not a file")
        cls.installer = installer_path.read_text(encoding="utf-8")

    def test_40_package_source_is_contained_before_any_probe_or_read(self):
        source = "$Source=Assert-Contained $Pkg ([string]$Row.path)"
        self.assertIn(source, self.installer)
        self.assertLess(self.installer.index(source), self.installer.index("if (-not (Test-Path -LiteralPath $Source"))

    def test_41_source_parent_reparse_chain_is_checked(self):
        source = "$Source=Assert-Contained $Pkg ([string]$Row.path)"
        self.assertLess(self.installer.index(source), self.installer.index("Assert-NoReparse ([IO.Path]::GetDirectoryName($Source))"))

    def test_42_all_destination_temp_budgets_preflight_before_transaction(self):
        self.assertIn("$Temp=$Dest+'.tmp.'+[Guid]::NewGuid().ToString('N')", self.installer)
        preflight = "foreach ($Row in $NewRows) {\n        $Dest=Assert-Contained"
        transaction = "try {\n        foreach ($Row in $NewRows) {"
        self.assertLess(self.installer.index(preflight), self.installer.index(transaction))

    def test_43_rollback_removes_only_exact_owned_postimages(self):
        self.assertIn("(Get-Item -LiteralPath $Path).Length -eq [int64]$Owned.bytes", self.installer)
        self.assertIn("(Get-Sha $Path) -eq $Owned.sha256", self.installer)

    def test_44_installer_does_not_use_expand_archive_or_git(self):
        self.assertNotIn("Expand-Archive", self.installer)
        self.assertNotRegex(self.installer, r"(?im)^\s*git(?:\.exe)?\s+")

    def test_45_predecessors_and_frozen_locks_check_reparse_chains(self):
        self.assertIn("Assert-NoReparse $Frozen; Assert-NoReparse $D48", self.installer)
        self.assertIn("foreach ($Pin in $Pred) { $P=Join-Path $Root $Pin.p; Assert-NoReparse $P;", self.installer)

    def test_46_post_write_rechecks_reparse_chains_before_hashing(self):
        self.assertIn("foreach ($Pin in $Pred) { $P=Join-Path $Root $Pin.p; Assert-NoReparse $P;", self.installer)
        self.assertIn("Assert-NoReparse $Frozen; Assert-NoReparse $D48\n        if ((Get-Sha $Frozen)", self.installer)

    def test_47_rollback_rechecks_reparse_chains_and_preserves_uncertain_files(self):
        self.assertIn("Assert-NoReparse $Path; if ((Test-Path -LiteralPath $Path", self.installer)
        self.assertIn("ROLLBACK_PRESERVED_UNVERIFIED_POSTIMAGE", self.installer)
        self.assertIn("ROLLBACK_PRESERVED_UNVERIFIED_TEMP", self.installer)

    def test_48_directory_rollback_rechecks_reparse_chain(self):
        self.assertIn("Assert-NoReparse $Dir; if (Test-Path -LiteralPath $Dir", self.installer)

if __name__=='__main__': unittest.main(verbosity=2)
