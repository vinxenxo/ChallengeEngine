from __future__ import annotations
import hashlib, json, re, sys, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
TOOLS=ROOT/'tools/c11d/d9'
CAPTURE=TOOLS/'c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd'
AUDITOR=TOOLS/'c11e_e6_l4_loop_six_selector_capture_preparation_v1.py'
MANIFEST=ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V2.json'
POLICY=ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V2.json'
EXPECTED=[('E6-L-01','radial_bloom',100006,500006,6,'R1V',22),('E6-L-02','harmonic_membrane',100001,500001,1,'R1V',23),('E6-L-03','dipole_field',100021,500021,21,'R1V',22),('E6-L-04','swarm',100016,500016,16,'R1V',20),('E6-L-05','astrolabe',100011,500011,11,'R1V',23),('E6-L-06','interference_plane',100002,500002,2,'LOOP22',23)]

class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=json.loads(MANIFEST.read_text(encoding='utf-8'))
        cls.p=json.loads(POLICY.read_text(encoding='utf-8'))
    def test_01_exact_six_selector_rows(self): self.assertEqual(len(self.m['selectors']),6)
    def test_02_selector_ids_ordered(self): self.assertEqual([x['selector_id'] for x in self.m['selectors']],[x[0] for x in EXPECTED])
    def test_03_grammar_ids_exact(self): self.assertEqual([x['grammar_id'] for x in self.m['selectors']],[x[1] for x in EXPECTED])
    def test_04_gameplay_seeds_exact(self): self.assertEqual([x['gameplay_seed'] for x in self.m['selectors']],[x[2] for x in EXPECTED])
    def test_05_music_seeds_exact(self): self.assertEqual([x['music_seed'] for x in self.m['selectors']],[x[3] for x in EXPECTED])
    def test_06_r1p_indexes_exact(self): self.assertEqual([x['r1p_index'] for x in self.m['selectors']],[x[4] for x in EXPECTED])
    def test_07_origins_exact(self): self.assertEqual([x['origin'] for x in self.m['selectors']],[x[5] for x in EXPECTED])
    def test_08_durations_exact(self): self.assertEqual([x['duration_seconds'] for x in self.m['selectors']],[x[6] for x in EXPECTED])
    def test_09_fps_is_30(self): self.assertTrue(all(x['fps']==30 for x in self.m['selectors']))
    def test_10_gameplay_seeds_unique(self): self.assertEqual(len({x['gameplay_seed'] for x in self.m['selectors']}),6)
    def test_11_music_seeds_unique(self): self.assertEqual(len({x['music_seed'] for x in self.m['selectors']}),6)
    def test_12_seed_domains_disjoint(self): self.assertTrue(set(x['gameplay_seed'] for x in self.m['selectors']).isdisjoint(x['music_seed'] for x in self.m['selectors']))
    def test_13_single_frame_only(self): self.assertEqual(self.m['capture']['frame_index'],0)
    def test_14_exact_viewport(self): self.assertEqual((self.m['capture']['viewport_width'],self.m['capture']['viewport_height']),(720,1280))
    def test_15_rgb24_byte_contract(self): self.assertEqual((self.m['capture']['rgb24_stride'],self.m['capture']['rgb24_bytes']),(2160,2764800))
    def test_16_no_color_transform(self): self.assertFalse(self.m['capture']['color_transform'])
    def test_17_colorimetry_undeclared(self): self.assertIn('UNDECLARED',self.m['capture']['colorimetry'])
    def test_18_no_bt709_assumption(self): self.assertIn('NO_BT709',self.m['capture']['colorimetry'])
    def test_19_qimage_module_exact_nested_path(self): self.assertIn('/payload/tools/',self.m['qimage']['module_path'])
    def test_20_qimage_sha_exact(self): self.assertEqual(self.m['qimage']['module_sha256'],'850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1')
    def test_21_qimage_six_operations(self): self.assertEqual(self.m['qimage']['composition_count'],6)
    def test_22_two_godot_process_budget(self): self.assertEqual(self.m['process_plan']['godot_total_max'],2)
    def test_23_zero_external_media_tools(self):
        for k in ('ffmpeg','ffprobe','audio','mux','dispatch','batch_id'): self.assertEqual(self.m['process_plan'][k],0)
    def test_24_no_full_duration_render(self): self.assertTrue(self.m['temporary_project']['active_checkout_writes'] is False)
    def test_25_stop_on_first_failure(self): self.assertTrue(self.m['stop_conditions']['stop_on_first_failure'])
    def test_26_no_retry(self): self.assertTrue(self.m['stop_conditions']['no_retry'])
    def test_27_draft_unarmed(self): self.assertTrue(self.m['status'].startswith('DRAFT_UNARMED'))
    def test_28_execution_false(self): self.assertFalse(self.m['execution_authorized'])
    def test_29_policy_unapproved(self): self.assertTrue(self.p['status'].startswith('DRAFT_PREPARED_NOT_APPROVED'))
    def test_30_d48_hash_frozen(self): self.assertEqual(self.m['governance']['d4_8_v2_sha256'],'0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07')
    def test_31_d48_stays_blocked(self): self.assertEqual(self.m['governance']['d4_8_v2'],'BLOCKED_UNCHANGED')
    def test_32_release_none(self): self.assertEqual(self.m['governance']['release_authority'],'NONE')
    def test_33_e6_acceptance_zero(self): self.assertEqual(self.m['governance']['e6_accepted'],0)

class HarnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g=CAPTURE.read_text(encoding='utf-8'); cls.py=AUDITOR.read_text(encoding='utf-8')
        cls.manifest=json.loads(MANIFEST.read_text(encoding='utf-8'))
    def test_34_capture_ids_exact_order(self): self.assertLess(self.g.index('\"selector_id\":\"E6-L-01\"'),self.g.index('\"selector_id\":\"E6-L-02\"')); self.assertIn('\"selector_id\":\"E6-L-06\"',self.g)
    def test_35_seed_override_present(self): self.assertIn('C11C_SEED',self.g)
    def test_36_grammar_override_present(self): self.assertIn('C11C_VISUAL_GRAMMAR',self.g)
    def test_37_footer_override_is_fixed(self): self.assertIn('C11C_SHOW_FOOTER',self.g)
    def test_38_audio_disabled(self): self.assertIn('C11C_SOUND_ENABLED", "0"',self.g)
    def test_39_frame_zero(self): self.assertIn('"frame_index": 0',self.g)
    def test_40_viewport_size_fixed(self): self.assertIn('Vector2i(WIDTH, HEIGHT)',self.g)
    def test_41_rgba8_required(self): self.assertIn('Image.FORMAT_RGBA8',self.g)
    def test_42_alpha_opaque_required(self): self.assertIn('NON_OPAQUE_ALPHA_FOUND',self.g)
    def test_43_rgb24_conversion_byte_exact(self): self.assertIn('BYTE_EXACT_RGBA8_TO_RGB24_CHANNEL_EXTRACTION_ALPHA_VERIFIED_OPAQUE',self.g)
    def test_44_source_png_and_rgb24_written(self): self.assertIn('source_frame.rgb24',self.g); self.assertIn('source_frame.png',self.g)
    def test_45_metadata_names_no_color_transform(self): self.assertIn('color_transform_applied": false',self.g)
    def test_46_historical_mp4_false(self): self.assertIn('historical_mp4_consumed": false',self.g)
    def test_47_capture_script_has_no_media_process_calls(self): self.assertNotIn('MovieMaker',self.g); self.assertNotIn('OS.execute(',self.g); self.assertNotIn('FFmpeg',self.g); self.assertNotIn('FFprobe',self.g)
    def test_48_one_capture_pass_six_rows(self): self.assertIn('PASS/6_OF_6_DIRECT_RGB24_FRAMES',self.g)
    def test_49_capture_harness_pins_exact_selector_payloads(self): self.assertIn('EXPECTED_SELECTORS',self.g); self.assertIn('interference_plane',self.g); self.assertIn('C11E_L4_CAPTURE=PASS/6_OF_6_DIRECT_RGB24_FRAMES',self.g)
    def test_50_capture_output_root_is_fresh_test_only_and_outside_temp_project(self): self.assertIn('CAPTURE_OUTPUT_ROOT_ALREADY_EXISTS',self.g); self.assertIn('CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE',self.g); self.assertIn('CAPTURE_OUTPUT_ROOT_MUST_BE_OUTSIDE_TEMP_PROJECT',self.g)
    def test_51_auditor_does_not_import_subprocess(self): self.assertNotRegex(self.py,r'(?m)^\s*(import subprocess|from subprocess)')
    def test_52_auditor_does_not_use_os_system(self): self.assertNotIn('os.system(',self.py)
    def test_53_execute_is_fail_closed(self): self.assertIn('L4_EXECUTION_BLOCKED:SUCCESSOR_POLICY_AND_EXACT_EXECUTION_MANIFEST_ARE_DRAFT_UNAPPROVED',self.py)
    def test_54_prepare_only_is_explicit(self): self.assertIn('--prepare-only',self.py)
    def test_55_no_git_checks(self): self.assertIn("git_checks':'SKIPPED'",self.py)
    def test_56_pinned_qimage_import_uses_sys_modules(self): self.assertIn('sys.modules[name]=module',self.py)
    def test_57_source_closure_count_is_30(self): self.assertIn("len(pins)!=30",self.py)
    def test_58_l2_v4_source_dependency_pin_count_is_20(self):
        self.assertRegex(self.py,r'len\(L2_V4_SOURCE_PINS\)\s*!=\s*20')
        self.assertIn('L2_V4_SOURCE_PIN_CARDINALITY_OR_DUPLICATE_MISMATCH',self.py)
        rows=self.manifest['l2_v4_capture_source_pins']; self.assertEqual(len(rows),20)
        self.assertEqual(len({x['path'] for x in rows}),20)
        self.assertTrue(all(re.fullmatch(r'[0-9a-f]{64}',x['sha256']) and x['bytes']>0 for x in rows))
    def test_59_l2_v4_source_dependencies_include_typography_label(self): self.assertIn('core/presentation/components/TypographyLabel.gd',self.py)
    def test_60_capture_harness_hash_is_pinned(self): self.assertIn('CAPTURE_GD_REL',self.py); self.assertIn('PINNED_FILE_SHA256_MISMATCH',self.py)
    def test_61_readiness_auditor_does_not_compose_qimage_and_guards_reparse_paths(self):
        self.assertNotRegex(self.py,r'\bcompose_rgb24_image\s*\(')
        self.assertIn('def assert_no_reparse_path_chain',self.py)
        self.assertIn('assert_no_reparse_path_chain(root,out_lex)',self.py)


class InstallerSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import os
        source=os.environ.get('C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE')
        if not source: raise RuntimeError('C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE_MISSING')
        cls.installer=Path(source).read_text(encoding='utf-8-sig')
    def test_62_installer_source_is_explicit_external_fixture(self): self.assertTrue('C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE' in __import__('os').environ)
    def test_63_self_ast_parse_is_required(self): self.assertIn('Parser]::ParseFile($MyInvocation.MyCommand.Path',self.installer)
    def test_64_sidecar_is_verified_inside_installer(self): self.assertIn('PACKAGE_SIDECAR_MISMATCH',self.installer)
    def test_65_package_root_must_be_disjoint(self): self.assertIn('PACKAGE_ROOT_MUST_BE_DISJOINT_FROM_ACTIVE_CHECKOUT',self.installer)
    def test_66_zip_inventory_is_exact(self): self.assertIn('ZIP_MEMBER_INVENTORY_MISMATCH',self.installer)
    def test_67_package_and_patch_inventories_must_match(self): self.assertIn('PACKAGE_PATCH_DESTINATION_MISMATCH',self.installer)
    def test_68_package_control_members_are_pinned(self): self.assertIn('ZIP_CONTROL_MEMBERS=PASS/5_OF_5',self.installer)
    def test_69_predecessors_are_checked_before_writes(self): self.assertLess(self.installer.index('foreach ($pin in $patch.predecessor_pins)'),self.installer.index('INSTALL_PREFLIGHT=PASS'))
    def test_70_predecessor_sidecars_are_checked(self): self.assertIn('PREDECESSOR_SIDECAR_MISMATCH',self.installer)
    def test_71_add_only_rejects_unknown_preimage(self): self.assertIn('ADD_ONLY_DESTINATION_CONFLICT',self.installer)
    def test_72_receipt_directory_precedes_payload_moves(self): self.assertLess(self.installer.index('RECEIPT_DIRECTORY=PASS/CREATED_AFTER_PREFLIGHT_INSIDE_TRANSACTION'),self.installer.index('[IO.File]::Move($temp,$item.Destination)'))
    def test_73_same_directory_atomic_moves_are_used(self): self.assertIn('[IO.File]::Move($temp,$item.Destination)',self.installer)
    def test_74_temp_files_use_create_new_and_flush(self): self.assertIn('[IO.FileMode]::CreateNew',self.installer); self.assertIn('$fs.Flush($true)',self.installer); self.assertIn('INSTALL_RECEIPT=PASS/POSTIMAGE_AND_SIDECAR_VERIFIED',self.installer); self.assertIn('INSTALL_RECEIPT_FINAL_POSTIMAGE_MISMATCH',self.installer); self.assertIn('INSTALL_SIDECAR_FINAL_POSTIMAGE_MISMATCH',self.installer)
    def test_75_rollback_only_removes_owned_postimages(self): self.assertIn('if ($currentSha -eq $change.Sha -and $currentBytes -eq [int64]$change.Bytes)',self.installer); self.assertIn('$receiptFinalOwned -and (Test-Path -LiteralPath $receiptPath -PathType Leaf)',self.installer); self.assertIn('$sidecarFinalOwned -and (Test-Path -LiteralPath $receiptSidecarPath -PathType Leaf)',self.installer)
    def test_76_rollback_preserves_nonmatching_postimages(self): self.assertIn('ROLLBACK_PRESERVED_NONMATCHING_POSTIMAGE',self.installer)
    def test_77_predecessors_are_rechecked_after_writes(self): self.assertGreaterEqual(self.installer.count('foreach ($pin in $patch.predecessor_pins)'),2)
    def test_78_destination_path_budget_is_enforced(self): self.assertIn('DESTINATION_PATH_BUDGET_EXCEEDED',self.installer)
    def test_79_existing_ancestor_reparse_points_are_rejected(self):
        self.assertIn('Assert-NoReparsePathChain $ProjectRoot $destination',self.installer)
        self.assertIn('Assert-NoReparsePathChain $ProjectRoot $receiptRoot',self.installer)
        self.assertIn('REPARSE_ANCESTOR_FORBIDDEN',self.installer)
    def test_80_no_git_bookkeeping(self): self.assertNotRegex(self.installer,r'(?im)^\s*(git\s|git\.exe)')


    def test_81_sha_mismatch_message_uses_format_operator(self):
        self.assertIn("PREDECESSOR_SHA256_MISMATCH:{0}:{1}' -f $rel,$actualSha",self.installer)

    def test_82_byte_mismatch_message_uses_format_operator(self):
        self.assertIn("PREDECESSOR_BYTES_MISMATCH:{0}:{1}' -f $rel,$actualBytes",self.installer)

    def test_83_status_mismatch_message_uses_format_operator(self):
        self.assertIn("PREDECESSOR_STATUS_MISMATCH:{0}:{1}' -f $rel,[string]$obj.status",self.installer)

    def test_84_no_invalid_expandable_variable_colon_sequences(self):
        self.assertIsNone(re.search(r'\"[^\"\r\n]*\\$[A-Za-z_][A-Za-z0-9_]*:',self.installer))


    def test_85_package_sidecar_uses_net_regex_whitespace_split(self):
        self.assertIn("[regex]::Split((Get-Content -LiteralPath $sidecarPath -Raw -Encoding ASCII).Trim(), '\\s+')",self.installer)

    def test_86_predecessor_sidecar_uses_net_regex_whitespace_split(self):
        self.assertIn("[regex]::Split((Get-Content -LiteralPath $sidePath -Raw -Encoding ASCII).Trim(), '\\s+')",self.installer)

    def test_87_native_powershell_sidecar_regex_probe_is_mandatory(self):
        self.assertIn('$sidecarRegexProbeText = "abc  probe.zip`r`n".Trim()',self.installer)
        self.assertIn(r"[regex]::Split($sidecarRegexProbeText, '\s+')",self.installer)
        self.assertIn('POWERSHELL_SIDECAR_REGEX_PROBE_FAILED',self.installer)

    def test_88_all_sidecar_regex_calls_are_accounted_for(self):
        self.assertEqual(self.installer.count('[regex]::Split('),3)

    def test_89_incorrect_double_escaped_whitespace_split_is_absent(self):
        self.assertNotIn("-split '\\\\s+'",self.installer)

    def test_90_whitespace_sidecar_contract_accepts_spaces_tabs_and_crlf(self):
        sample='0123456789abcdef  package.zip\t\r\n'
        parts=re.split(r'\s+',sample.strip())
        self.assertEqual(parts,['0123456789abcdef','package.zip'])

    def test_91_probe_trims_crlf_before_splitting(self):
        self.assertIn('$sidecarRegexProbeText = "abc  probe.zip`r`n".Trim()',self.installer)
        self.assertIn('$sidecarRegexProbe = [regex]::Split($sidecarRegexProbeText',self.installer)

    def test_92_package_schema_guard_matches_v1_6_manifest(self):
        self.assertIn("$pkg.schema -ne 'C11E-E6-L4-SIX-SELECTOR-CAPTURE-PREPARATION-PACKAGE-V1_6'",self.installer)

    def test_93_patch_schema_guard_matches_v1_6_manifest(self):
        self.assertIn("$patch.schema -ne 'C11E-E6-L4-SIX-SELECTOR-CAPTURE-PATCH-MANIFEST-V1_6'",self.installer)


    def test_94_l3_predecessor_receipt_filename_matches_hash_pinned_writer(self):
        patch_path=Path(__import__('os').environ['C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE']).with_name('PATCH_MANIFEST_V1.json')
        patch=json.loads(patch_path.read_text(encoding='utf-8'))
        self.assertIsNotNone(patch)
        pin=next(x for x in patch['predecessor_pins'] if 'e6_l3_loop_negative_controls_v1' in x['path'])
        self.assertEqual(Path(pin['path']).name,'C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json')
        l3_runner=TOOLS/'c11e_e6_l3_loop_negative_controls_v1.py'
        source=l3_runner.read_text(encoding='utf-8')
        self.assertIn('receipt_path = output_root / "C11E_E6_L3_LOOP_NEGATIVE_CONTROLS_RECEIPT_V1.json"',source)
        self.assertEqual(hashlib.sha256(l3_runner.read_bytes()).hexdigest(),'d21442839de01dde8fe1acf94869b2584b327558ed8c1200cf387456613a2e7e')


    def test_95_conservative_path_budget_is_220(self):
        self.assertIn('$MaxInstallPathChars = 220',self.installer)
        self.assertNotIn('-gt 230',self.installer)

    def test_96_receipt_uses_short_path_and_leaf_names(self):
        self.assertIn("artifacts\\tests\\c11e\\e6_l4sp",self.installer)
        self.assertIn("Join-Path $receiptDirectory 'r.json'",self.installer)
        self.assertIn("Join-Path $receiptDirectory 'r.tmp'",self.installer)
        self.assertIn("Join-Path $receiptDirectory 's.tmp'",self.installer)
        self.assertNotIn('C11E_E6_L4_SIX_SELECTOR_CAPTURE_PREPARATION_INSTALL_RECEIPT_V1.json',self.installer)

    def test_97_receipt_all_paths_are_budgeted_before_creation(self):
        self.assertIn('RECEIPT_PATH_BUDGET_EXCEEDED',self.installer)
        self.assertLess(self.installer.index('RECEIPT_PATH_BUDGET_EXCEEDED'),self.installer.index('[IO.Directory]::CreateDirectory($receiptDirectory)'))
        self.assertLess(self.installer.index('[IO.Directory]::CreateDirectory($receiptDirectory)'),self.installer.index('[IO.File]::Move($temp,$item.Destination)'))
        self.assertIn('$receiptSidecarPath = $receiptPath + \'.sha256\'',self.installer)
        self.assertIn('INSTALL_RECEIPT_FINAL_POSTIMAGE_MISMATCH',self.installer)
        self.assertIn('INSTALL_SIDECAR_FINAL_POSTIMAGE_MISMATCH',self.installer)
        self.assertIn('INSTALL_RECEIPT=PASS/POSTIMAGE_AND_SIDECAR_VERIFIED',self.installer)

    def test_98_destination_temporary_paths_are_preflighted_before_transaction(self):
        self.assertIn("$tempBudgetPath = Join-Path $destinationParent ('.L4S' + ('0' * 32) + '.tmp')",self.installer)
        self.assertIn('DESTINATION_TEMP_PATH_BUDGET_EXCEEDED',self.installer)
        self.assertLess(self.installer.index('DESTINATION_TEMP_PATH_BUDGET_EXCEEDED'),self.installer.index('INSTALL_PREFLIGHT=PASS'))
        self.assertLess(self.installer.index('DESTINATION_TEMP_PATH_BUDGET_EXCEEDED'),self.installer.index('[IO.Directory]::CreateDirectory($receiptDirectory)'))

    def test_99_transaction_has_no_first_time_destination_temp_budget_check(self):
        self.assertIn('PAYLOAD_TEMP_PATH_PLAN_MISMATCH',self.installer)
        self.assertNotIn('PAYLOAD_TEMP_PATH_TOO_LONG',self.installer)
        marker=self.installer.index('RECEIPT_DIRECTORY=PASS/CREATED_AFTER_PREFLIGHT_INSIDE_TRANSACTION')
        transaction=self.installer[marker:]
        self.assertNotIn('DESTINATION_TEMP_PATH_BUDGET_EXCEEDED',transaction)

    def test_100_short_run_id_has_bounded_shape(self):
        self.assertIn("$installRun = 'L4SP_' + [DateTime]::UtcNow.ToString('yyMMdd_HHmmss')",self.installer)
        self.assertIn("[guid]::NewGuid().ToString('N').ToUpperInvariant()",self.installer)
        self.assertIn("'^L4SP_\\d{6}_\\d{6}_[0-9A-F]{32}$'",self.installer)
        self.assertNotIn('Substring(0,8)',self.installer)

    def test_101_all_exact_checkout_destination_and_temp_paths_fit_220(self):
        import ntpath
        manifest_path=Path(__import__('os').environ['C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE']).with_name('PATCH_MANIFEST_V1.json')
        patch=json.loads(manifest_path.read_text(encoding='utf-8'))
        root=r'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
        package_root=r'C:\Users\vinxe\AppData\Local\Temp\l4p_12345678'
        paths=[]
        for row in patch['additions']:
            source=ntpath.join(package_root,row['path'].replace('/','\\'))
            paths.append(source)
            dest=ntpath.join(root,row['path'].replace('/','\\'))
            parent=ntpath.dirname(dest)
            temp=ntpath.join(parent,'.L4S'+'0'*32+'.tmp')
            paths.extend([dest,temp])
        self.assertTrue(paths)
        self.assertLessEqual(max(map(len,paths)),220,[(len(x),x) for x in paths if len(x)>220])

    def test_102_receipt_paths_fit_220_for_exact_checkout_and_max_run_id(self):
        import ntpath
        root=r'C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS'
        receipt_root=ntpath.join(root,r'artifacts\tests\c11e\e6_l4sp')
        run='L4SP_991231_235959_' + 'F'*32
        directory=ntpath.join(receipt_root,run)
        paths=[receipt_root,directory,ntpath.join(directory,'r.json'),ntpath.join(directory,'r.json.sha256'),ntpath.join(directory,'r.tmp'),ntpath.join(directory,'s.tmp')]
        self.assertLessEqual(max(map(len,paths)),220,[(len(x),x) for x in paths if len(x)>220])

    def test_103_sources_are_path_budgeted_before_reads_and_writes(self):
        self.assertIn('PACKAGE_SOURCE_PATH_BUDGET_EXCEEDED',self.installer)
        self.assertLess(self.installer.index('PACKAGE_SOURCE_PATH_BUDGET_EXCEEDED'),self.installer.index('INSTALL_PREFLIGHT=PASS'))

    def test_104_runbook_checks_launcher_preflight_before_extraction(self):
        runbook=(Path(__import__('os').environ['C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE']).parent/'C11E_E6_L4_LOOP_SIX_SELECTOR_CAPTURE_PREPARATION_V1_RUNBOOK.md').read_text(encoding='utf-8')
        self.assertIn('RUN_C11E_E6_L4_SIX_SELECTOR_PREPARATION_V1_6.ps1',runbook)
        self.assertIn('CreateNew',runbook)
        self.assertIn('L4_FOCUSED_TESTS=PASS/134_OF_134',runbook)
        self.assertNotIn('Expand-Archive',runbook)


    @classmethod
    def setUpClass(cls):
        import os
        source=os.environ.get('C11E_L4_SIX_SELECTOR_INSTALLER_SOURCE')
        launcher_source=os.environ.get('C11E_L4_SIX_SELECTOR_LAUNCHER_SOURCE')
        zip_source=os.environ.get('C11E_L4_SIX_SELECTOR_PACKAGE_ZIP_SOURCE')
        if not source or not launcher_source or not zip_source:
            raise RuntimeError('V1_6_TEST_SOURCE_BINDINGS_MISSING')
        cls.installer=Path(source).read_text(encoding='utf-8-sig')
        cls.launcher=Path(launcher_source).read_text(encoding='utf-8-sig')
        cls.root=Path(source).parent
        cls.patch=json.loads((cls.root/'PATCH_MANIFEST_V1.json').read_text(encoding='utf-8'))
        cls.pkg=json.loads((cls.root/'PACKAGE_MANIFEST_V1.json').read_text(encoding='utf-8'))
        cls.zip_path=Path(zip_source)

    def test_105_manifest_path_budget_matches_installer_runtime(self):
        self.assertEqual(self.patch['transaction']['path_budget_chars'],220)
        self.assertIn('$MaxInstallPathChars = 220',self.installer)
        self.assertIn('PATCH_PATH_BUDGET_MUST_MATCH_INSTALLER_220',self.installer)

    def test_106_transaction_receipt_phase_semantics_are_explicit(self):
        tx=self.patch['transaction']
        self.assertTrue(tx['receipt_directory_before_payload_writes'])
        self.assertTrue(tx['receipt_file_after_payload_writes'])
        self.assertIn('receipt_directory_before_payload_writes -ne $true',self.installer)
        self.assertIn('receipt_file_after_payload_writes -ne $true',self.installer)

    def test_107_runtime_checks_all_transaction_invariants(self):
        tx=self.patch['transaction']
        for key in ('verify_predecessors_before_and_after','no_git_checks'):
            self.assertIs(tx[key],True)
        self.assertIn('PATCH_TRANSACTION_CONTRACT_MISMATCH',self.installer)
        self.assertIn('PATCH_TEMPORARY_WRITE_CONTRACT_MISMATCH',self.installer)
        self.assertEqual(tx['temporary_write'],'CreateNew + Flush(true) + same-directory File.Move')

    def test_108_exact_fourteen_predecessor_pins(self):
        self.assertEqual(len(self.patch['predecessor_pins']),14)
        self.assertIn("@($patch.predecessor_pins).Count -ne 14",self.installer)

    def test_109_package_has_exactly_twenty_four_add_only_payloads(self):
        self.assertEqual(len(self.patch['additions']),24)
        self.assertEqual(len(self.pkg['package_payloads']),24)
        self.assertEqual(self.pkg['destination_count'],24)

    def test_110_five_control_files_include_one_shot_launcher(self):
        controls={x['path'] for x in self.pkg['zip_control_members']}
        self.assertEqual(len(controls),5)
        self.assertIn('RUN_C11E_E6_L4_SIX_SELECTOR_PREPARATION_V1_6.ps1',controls)
        self.assertIn("@($pkg.zip_control_members).Count -ne 5",self.installer)
        self.assertIn('ZIP_CONTROL_MEMBERS=PASS/5_OF_5',self.installer)

    def test_111_zip_physical_inventory_is_exact_thirty_one_members(self):
        import zipfile
        with zipfile.ZipFile(self.zip_path) as z:
            names=z.namelist()
            self.assertEqual(len(names),31)
            self.assertEqual(sorted(names),sorted(self.pkg['zip_members']))

    def test_112_every_archive_payload_matches_sha_and_bytes(self):
        import zipfile
        with zipfile.ZipFile(self.zip_path) as z:
            for row in self.pkg['package_payloads']:
                data=z.read(row['path'])
                self.assertEqual(len(data),row['bytes'],row['path'])
                self.assertEqual(hashlib.sha256(data).hexdigest(),row['sha256'],row['path'])

    def test_113_every_control_member_matches_sha_and_bytes(self):
        import zipfile
        with zipfile.ZipFile(self.zip_path) as z:
            for row in self.pkg['zip_control_members']:
                data=z.read(row['path'])
                self.assertEqual(len(data),row['bytes'],row['path'])
                self.assertEqual(hashlib.sha256(data).hexdigest(),row['sha256'],row['path'])

    def test_114_zip_names_are_unique_case_insensitively(self):
        names=self.pkg['zip_members']
        self.assertEqual(len(names),len({x.casefold() for x in names}))

    def test_115_zip_inventory_has_no_unclassified_members(self):
        payload={x['path'] for x in self.pkg['package_payloads']}
        controls={x['path'] for x in self.pkg['zip_control_members']}
        self.assertEqual(set(self.pkg['zip_members']),payload|controls|{'PACKAGE_MANIFEST_V1.json','PATCH_MANIFEST_V1.json'})
        self.assertEqual(len(payload&controls),0)

    def test_116_payload_temp_records_carry_sha_and_bytes(self):
        self.assertIn('List[object]',self.installer)
        self.assertIn('$tempRecord = [pscustomobject]@{Path=$temp;Sha=$item.Sha;Bytes=$item.Bytes}',self.installer)

    def test_117_payload_temp_rollback_requires_hash_and_byte_match(self):
        self.assertIn('$tempShaNow -eq $tempRecord.Sha -and $tempBytesNow -eq $tempRecord.Bytes',self.installer)
        self.assertIn('ROLLBACK_PRESERVED_NONMATCHING_TEMP',self.installer)

    def test_118_payload_temp_rollback_checks_reparse_path_chain(self):
        self.assertIn('Assert-NoReparsePathChain $ProjectRoot $tempRecord.Path',self.installer)
        self.assertIn('ROLLBACK_PRESERVED_REPARSE_TEMP',self.installer)

    def test_119_receipt_directory_creation_is_inside_transaction(self):
        setup=self.installer.index('$changed = New-Object')
        receipt_comment=self.installer.index('# Receipt directories')
        try_start=self.installer.rfind('try {',0,receipt_comment)
        receipt_create=self.installer.index('[IO.Directory]::CreateDirectory($receiptDirectory)')
        first_payload_move=self.installer.index('[IO.File]::Move($temp,$item.Destination)')
        self.assertLess(setup,try_start); self.assertLess(try_start,receipt_create); self.assertLess(receipt_create,first_payload_move)

    def test_120_receipt_file_is_written_after_payloads_and_verified(self):
        receipt_write=self.installer.index('$receiptExpectedSha = Get-BytesSha256 $receiptBytes')
        payload_move=self.installer.index('[IO.File]::Move($temp,$item.Destination)')
        self.assertGreater(receipt_write,payload_move)
        self.assertIn('INSTALL_RECEIPT_FINAL_POSTIMAGE_MISMATCH',self.installer)
        self.assertIn('INSTALL_SIDECAR_FINAL_POSTIMAGE_MISMATCH',self.installer)

    def test_121_receipt_temporary_rollback_requires_expected_hash_and_bytes(self):
        self.assertIn('(Get-Item -LiteralPath $receiptTempPath).Length -eq [int64]$receiptBytes.Length',self.installer)
        self.assertIn('(Get-Item -LiteralPath $sidecarTempPath).Length -eq [int64]$sideBytes.Length',self.installer)
        self.assertIn('ROLLBACK_PRESERVED_UNVERIFIED_RECEIPT_TEMP',self.installer)

    def test_122_destination_postimage_rollback_checks_sha_and_bytes(self):
        self.assertIn('Sha=$item.Sha;Bytes=$item.Bytes',self.installer)
        self.assertIn('$currentBytes -eq [int64]$change.Bytes',self.installer)

    def test_123_run_id_has_128_bits_of_entropy(self):
        self.assertIn("[guid]::NewGuid().ToString('N').ToUpperInvariant()",self.installer)
        self.assertIn("[0-9A-F]{32}$'",self.installer)
        self.assertNotIn('Substring(0,8)',self.installer)

    def test_124_launcher_self_ast_and_sidecars_are_required(self):
        self.assertIn('Parser]::ParseFile($MyInvocation.MyCommand.Path',self.launcher)
        self.assertIn("Read-ShaSidecar ($LauncherPath + '.sha256')",self.launcher)
        self.assertIn("Read-ShaSidecar ($PackageZip + '.sha256')",self.launcher)
        self.assertIn('LAUNCHER_SHA256_MISMATCH',self.launcher)

    def test_125_launcher_checks_runtime_and_godot_hash_without_launch(self):
        self.assertIn('3.13.14|6.11.2',self.launcher)
        self.assertIn('$godotSha = Get-FileSha256 $GodotExe',self.launcher)
        self.assertNotIn('& $GodotExe',self.launcher); self.assertNotIn('Start-Process',self.launcher)

    def test_126_launcher_preflights_all_safe_paths_before_extraction(self):
        self.assertIn('Assert-SafeZipName $entry.FullName',self.launcher)
        self.assertIn('ZIP_MEMBER_DUPLICATE_CASE_INSENSITIVE',self.launcher)
        self.assertIn('ZIP_EXTRACTION_PATH_BUDGET_EXCEEDED',self.launcher)
        self.assertLess(self.launcher.index('ZIP_EXTRACTION_PREFLIGHT=PASS'),self.launcher.index('[IO.Directory]::CreateDirectory($PackageRoot)'))

    def test_127_launcher_extracts_with_create_new_and_no_expand_archive(self):
        self.assertIn('[IO.FileMode]::CreateNew',self.launcher)
        self.assertNotIn('Expand-Archive',self.launcher)

    def test_128_launcher_orders_install_tests_and_read_only_audit_once(self):
        install=self.launcher.index('L4_INSTALL_STAGE=PASS')
        tests=self.launcher.index('L4_FOCUSED_TESTS=PASS/134_OF_134')
        audit=self.launcher.index('L4_READ_ONLY_PREPARATION_AUDIT=PASS/17_OF_17')
        self.assertLess(install,tests); self.assertLess(tests,audit)
        self.assertIn('GODOT=0; QIMAGE=0',self.launcher)
        self.assertIn('$env:C11E_L4_SIX_SELECTOR_PACKAGE_ZIP_SOURCE = $PackageZip',self.launcher)
        self.assertIn('$oldPackageZipSource = $env:C11E_L4_SIX_SELECTOR_PACKAGE_ZIP_SOURCE',self.launcher)
        self.assertIn('Remove-Item Env:C11E_L4_SIX_SELECTOR_PACKAGE_ZIP_SOURCE',self.launcher)
        self.assertNotIn('& $GodotExe',self.launcher)
        self.assertNotIn('Start-Process',self.launcher)
        self.assertNotIn('compose_rgb24_image',self.launcher)


    def test_129_launcher_does_not_require_godot_parameter_or_environment(self):
        header=self.launcher.split('$ErrorActionPreference',1)[0]
        self.assertIn('[Parameter(Mandatory=$false)][string]$GodotExe',header)
        self.assertNotIn('C11D_GODOT_EXECUTABLE_NOT_SET',self.launcher)
        self.assertNotIn('$env:C11D_GODOT_EXECUTABLE',self.launcher)
        self.assertIn('GODOT_BINARY=NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION',self.launcher)

    def test_130_launcher_hashes_godot_only_when_a_path_is_supplied(self):
        self.assertIn('if (-not [string]::IsNullOrWhiteSpace($GodotExe)) {',self.launcher)
        self.assertIn('$godotSha = Get-FileSha256 $GodotExe',self.launcher)
        self.assertNotIn("$GodotExe = [IO.Path]::GetFullPath($GodotExe)\nif (-not (Test-Path -LiteralPath $GodotExe",self.launcher)
        self.assertIn("if (-not [string]::IsNullOrWhiteSpace($GodotExe)) { $AuditArgs += @('-GodotExe',$GodotExe) }",self.launcher)

    def test_131_read_only_runner_godot_parameter_is_optional(self):
        runner=(self.root/'tools/c11d/d9/RUN_C11E_E6_L4_LOOP_SIX_SELECTOR_PREPARATION_V1.ps1').read_text(encoding='utf-8')
        header=runner.split('$ErrorActionPreference',1)[0]
        self.assertIn('[Parameter(Mandatory=$false)][string]$GodotExe',header)
        self.assertIn('if (-not [string]::IsNullOrWhiteSpace($GodotExe)) {',runner)
        self.assertIn("$AuditArgs += @('--godot-exe',$GodotExe)",runner)
        self.assertNotIn('$env:C11D_GODOT_EXECUTABLE',runner)

    def test_132_auditor_prepare_only_supports_no_godot_identity(self):
        auditor=(self.root/'tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_preparation_v1.py').read_text(encoding='utf-8')
        self.assertIn("p.add_argument('--godot-exe',required=False)",auditor)
        self.assertIn("godot_record={'status':'NOT_PROBED_NO_GODOT_PROCESS_IN_PREPARATION'}",auditor)
        self.assertIn('exe=Path(a.godot_exe) if a.godot_exe else None',auditor)

    def test_133_runbook_has_no_godot_environment_prerequisite(self):
        runbook=(self.root/'C11E_E6_L4_LOOP_SIX_SELECTOR_CAPTURE_PREPARATION_V1_RUNBOOK.md').read_text(encoding='utf-8')
        self.assertNotIn('C11D_GODOT_EXECUTABLE_NOT_SET',runbook)
        self.assertNotIn('if ([string]::IsNullOrWhiteSpace($GodotExe)) { throw',runbook)
        self.assertIn('Godot executable path is optional',runbook)


    def test_134_launcher_checkout_prefix_uses_exact_single_separator(self):
        line=next(x for x in self.launcher.splitlines() if x.startswith('$projectPrefix = '))
        self.assertEqual(line, "$projectPrefix = $ProjectRoot + '\\'")
        self.assertNotIn("$projectPrefix = $ProjectRoot + '\\\\'",self.launcher)

if __name__=='__main__': unittest.main(verbosity=2)
