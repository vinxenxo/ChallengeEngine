from __future__ import annotations
import hashlib, importlib.util, json, pathlib, re, unittest
HERE=pathlib.Path(__file__).resolve().parent
ADAPTER_PATH=HERE/'c11e_e6_l4_attempt5_runtime_evidence_contract_v4.py'
spec=importlib.util.spec_from_file_location('attempt5_evidence_contract_v4_under_test',ADAPTER_PATH)
A=importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
PACKAGE_ROOT=HERE.parents[3]
RUNNER=(PACKAGE_ROOT/'tools/c11d/d9/RUN_C11E_E6_L4_ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4.ps1').read_text(encoding='utf-8')
INSTALLER=(PACKAGE_ROOT/'INSTALL_C11E_E6_L4_ATTEMPT5_RUNTIME_EVIDENCE_CONTRACT_V4.ps1').read_text(encoding='utf-8')
HARNESS=(PACKAGE_ROOT/'predecessor/CaptureLoopSelectorsAttempt5.gd').read_bytes()
class EvidenceContractTests(unittest.TestCase):
    def test_capture_harness_digest_and_bytes_match(self):
        self.assertEqual(hashlib.sha256(HARNESS).hexdigest(),A.CAPTURE_SHA)
        self.assertEqual(len(HARNESS),A.CAPTURE_BYTES)
    def test_attempt3_diagnostic_pins_are_immutable_only(self):
        self.assertEqual(set(A.ATT3_DIAGNOSTIC_PINS),{'receipt.json','captures/E6-L-01/source_frame.png'})
    def test_attempt4_diagnostic_pins_are_immutable_only(self):
        self.assertEqual(set(A.ATT4_DIAGNOSTIC_PINS),{'receipt.json','report.json','project_closure_manifest.json'})
    def test_no_mutable_runtime_logs_in_any_raw_sha_pin_map(self):
        maps=[A.ATT3_DIAGNOSTIC_PINS,A.ATT4_DIAGNOSTIC_PINS]
        bad={'godot_capture.stdout.log','godot_capture.stderr.log','godot_capture.live.log','godot_capture_launch.json'}
        for m in maps: self.assertTrue(bad.isdisjoint(m))
    def test_no_old_attempt4_stdout_digest_remains(self):
        text=ADAPTER_PATH.read_text(encoding='utf-8')
        self.assertNotIn('9a7f34a8bd16608418dfc34a543afc6d706dc5ecc741cc7c1fa9d624e94dc414',text)
        self.assertNotIn('9a7f34a8bd16608418dfc34a543afc6d706dc5ecc741cc7f1fa9d624e94dc414',text)
    def test_attempt3_runtime_marker_contract_is_present(self):
        self.assertIn('C11E_L4_SELECTOR_CAPTURE=PASS/E6-L-01',A.ATT3_RUNTIME_MARKERS['godot_capture.stdout.log'])
        self.assertIn('GeometricWavesRenderer.gd',A.ATT3_RUNTIME_MARKERS['godot_capture.stderr.log'])
        self.assertIn("Invalid call. Nonexistent 'int' constructor.",A.ATT3_RUNTIME_MARKERS['godot_capture.live.log'])
    def test_attempt4_runtime_marker_contract_is_present(self):
        self.assertIn('C11E_L4_CAPTURE=BLOCKED/CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE',A.ATT4_RUNTIME_MARKERS['godot_capture.stdout.log'])
        self.assertIn('.NET: Failed to load project assembly',A.ATT4_RUNTIME_MARKERS['godot_capture.stderr.log'])
    def test_runtime_log_helper_does_not_hash_bytes(self):
        code=__import__('inspect').getsource(A.semantic_runtime_log)
        self.assertIn('SEMANTIC',code)
        self.assertNotIn('sha_file(',code)
    def _write_launch_fixture(self, root, run_rel, schema, script, prefix):
        run=root/run_rel; run.mkdir(parents=True,exist_ok=True)
        launch={'schema':schema,'headless':False,'display_driver':'windows','rendering_method':'gl_compatibility','audio_driver':'Dummy',
                'argv':['godot.exe','--windowed','--rendering-method','gl_compatibility','--audio-driver','Dummy','--script',script],
                'live_log':prefix+'fixture/godot_capture.live.log','scope':'SIX_LOOP_SELECTOR_FRAME_ZERO_ONLY_NO_SMOKE18_NO_MEDIA_AUDIO_MUX_DISPATCH'}
        (run/'godot_capture_launch.json').write_text(json.dumps(launch),encoding='utf-8')
        return run
    def test_capture_namespace_constant_matches_manifest_namespace(self):
        self.assertEqual(A.CAPTURE_NAMESPACE,'artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1')
        self.assertEqual(A.CAPTURE_NAMESPACE_CHECK,'/'+A.CAPTURE_NAMESPACE+'/')
    def test_namespace_guard_accepts_the_pinned_harness(self):
        import tempfile, shutil
        with tempfile.TemporaryDirectory() as td:
            root=pathlib.Path(td); target=root/A.ATT5_CAPTURE_REL; target.parent.mkdir(parents=True); shutil.copyfile(PACKAGE_ROOT/'predecessor/CaptureLoopSelectorsAttempt5.gd',target)
            result=A.verify_namespace_contract(root)
            self.assertEqual(result['harness_allowlist'],'PASS_EXACT_ONE')
    def test_executor_namespace_patch_is_exact(self):
        src='def run():\n    output = "artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/"\n    return output\n'
        patched=A.patch_run_namespace(src)
        self.assertIn(A.CAPTURE_NAMESPACE+'/',patched)
        self.assertNotIn('e6_l4_loop_six_selector_capture_v2/',patched)
        with self.assertRaises(A.Attempt5Error): A.patch_run_namespace(patched)
    def test_attempt3_launch_contract_accepts_expected_runtime_settings(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            root=pathlib.Path(td)
            self._write_launch_fixture(root,A.ATT3_RUN_REL,'C11E-E6-L4-ATTEMPT3-GODOT-CAPTURE-LAUNCH-V1','res://tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd','artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/')
            result=A.validate_launch_record(root,A.ATT3_RUN_REL,'res://tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd','artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/','C11E-E6-L4-ATTEMPT3-GODOT-CAPTURE-LAUNCH-V1')
            self.assertEqual(result['renderer'],'gl_compatibility')
    def test_attempt3_full_runtime_semantic_contract(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            root=pathlib.Path(td); run=self._write_launch_fixture(root,A.ATT3_RUN_REL,'C11E-E6-L4-ATTEMPT3-GODOT-CAPTURE-LAUNCH-V1','res://tools/c11d/d9/c11e_e6_l4_loop_six_selector_capture_v2/CaptureLoopSelectors.gd','artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/')
            for name,markers in A.ATT3_RUNTIME_MARKERS.items(): (run/name).write_text('\n'.join(markers),encoding='utf-8')
            result=A.verify_attempt3_runtime_evidence(root)
            self.assertEqual(result['runtime_logs_semantic'],3)
    def test_attempt4_full_runtime_semantic_contract(self):
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            root=pathlib.Path(td); run=self._write_launch_fixture(root,A.ATT4_RUN_REL,'C11E-E6-L4-ATTEMPT4-GODOT-CAPTURE-LAUNCH-V1','res://tools/c11d/d9/c11e_e6_l4_attempt4_transitive_renderer_closure_v1/CaptureLoopSelectorsAttempt4.gd','artifacts/tests/c11e/e6_l4_attempt4_transitive_renderer_closure_v1/')
            for name,markers in A.ATT4_RUNTIME_MARKERS.items(): (run/name).write_text('\n'.join(markers),encoding='utf-8')
            result=A.verify_attempt4_runtime_evidence(root)
            self.assertEqual(result['runtime_logs_semantic'],3)
            self.assertEqual(result['dotnet_assembly_warning'],'RECORDED_NON_FATAL')
    def test_package_tests_are_self_contained_without_container_paths(self):
        code=(HERE/'test_c11e_e6_l4_attempt5_runtime_evidence_contract_v4.py').read_text(encoding='utf-8')
        self.assertIn('HERE=pathlib.Path(__file__).resolve().parent',code)
        self.assertIn('tempfile.TemporaryDirectory()',code)
        self.assertEqual(HERE.name, 'c11e_e6_l4_attempt5_runtime_evidence_contract_v4')
    def test_audit_mode_exists_and_has_no_execution_arguments(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        self.assertIn("choices=['audit-evidence','execute']",code)
        self.assertIn("if args.mode=='audit-evidence'",code)
        self.assertIn('return 0',code)
    def test_audit_mode_checks_frozen_extension_namespace_and_full_closure(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        block=code[code.index("if args.mode=='audit-evidence':"):code.index("if not all([args.python_exe")]
        for marker in ['verify_frozen_extension(root)','verify_namespace_contract(root)','verify_executor_namespace_patch(root)','verify_static_res_closure(root)','POLICY_OR_MANIFEST_MUST_REMAIN_UNARMED']:
            self.assertIn(marker,block)
    def test_installation_audit_checks_executor_namespace_patch(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        self.assertIn('NAMESPACE_AND_EXECUTOR_PATCH=PASS/ONE_EXACT_OCCURRENCE',code)
    def test_installation_audit_reports_nine_and_59_closure(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        self.assertIn('FROZEN_C11C_TRANSITIVE_DEPENDENCIES=PASS/9_OF_9; SOURCE_CLOSURE=PASS/59',code)
    def test_installer_validates_payload_manifest_sidecar_before_parsing(self):
        self.assertIn("$PayloadSidecar=Get-Content -LiteralPath ($PayloadPath+'.sha256') -Raw",INSTALLER)
        self.assertIn('PACKAGE_MANIFEST_SIDECAR_MISMATCH',INSTALLER)
        self.assertLess(INSTALLER.index('PACKAGE_MANIFEST_SIDECAR_MISMATCH'),INSTALLER.index('$Payload=Get-Content -LiteralPath $PayloadPath -Raw | ConvertFrom-Json'))
    def test_installer_runs_read_only_evidence_audit_before_copy(self):
        self.assertIn('--mode audit-evidence',INSTALLER)
        self.assertLess(INSTALLER.index('--mode audit-evidence'),INSTALLER.index('Copy-Item -LiteralPath $src -Destination $dest'))
    def test_installer_tests_are_bounded_and_streams_drained(self):
        self.assertIn('$proc.StandardOutput.ReadToEndAsync()',INSTALLER)
        self.assertIn('$proc.StandardError.ReadToEndAsync()',INSTALLER)
        self.assertIn('$proc.WaitForExit(120000)',INSTALLER)
    def test_runner_uses_new_adapter(self):
        self.assertIn('c11e_e6_l4_attempt5_runtime_evidence_contract_v4.py',RUNNER)
    def test_policy_and_manifest_v4_hashes_unchanged(self):
        for h in [A.POLICY_SHA,A.MANIFEST_SHA]:
            self.assertIn(h,RUNNER)
            self.assertIn(h,ADAPTER_PATH.read_text(encoding='utf-8'))
    def test_new_consent_token_is_attempt5_v4_specific(self):
        self.assertIn('AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY',RUNNER)
    def test_runner_and_adapter_require_identical_v4_consent_token(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        token='AUTHORIZE_ATTEMPT_5_RUNTIME_EVIDENCE_CONTRACT_V4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY'
        self.assertIn(token,RUNNER)
        self.assertIn("expected_consent='"+token+"'",code)
    def test_new_acknowledgement_names_actual_v3_adapter_failure(self):
        self.assertIn('ACKNOWLEDGE_ATTEMPT_5_V3_ADAPTER_RAW_RUNTIME_LOG_HASH_MISMATCH_NO_GODOT_LAUNCH',RUNNER)
    def test_runner_acknowledgement_prompt_is_not_duplicated(self):
        self.assertNotIn('Acknowledge Acknowledge',RUNNER)
        self.assertIn('Acknowledge Attempt 5 V3 adapter still raw-pinned mutable runtime logs',RUNNER)
    def test_authorization_after_full_preflight_and_module_patch(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        self.assertLess(code.index('identity=verify_preflight(root,godot)'),code.index('auth_sha=build_auth_record(root,args.operator)'))
        self.assertLess(code.index('patch_executor(root,executor)'),code.index('auth_sha=build_auth_record(root,args.operator)'))
    def test_attempt5_authorization_record_is_new_and_not_overwritten(self):
        self.assertIn('ATTEMPT5_EVIDENCE_CONTRACT_V4',ADAPTER_PATH.read_text(encoding='utf-8'))
        self.assertIn('ATTEMPT5_EVIDENCE_V4_AUTH_RECORD_ALREADY_EXISTS_NO_OVERWRITE',INSTALLER)
    def test_scope_prohibitions_still_hold(self):
        code=ADAPTER_PATH.read_text(encoding='utf-8')
        for x in ["'ffmpeg':False","'ffprobe':False","'audio':False","'mux':False","'smoke18':False"]: self.assertIn(x,code)
    def test_no_git_commands(self):
        self.assertNotRegex(ADAPTER_PATH.read_text(encoding='utf-8')+RUNNER+INSTALLER,r'(?i)git\s+(status|rev-parse|branch|log|diff|head)')
    def test_c11c_and_d48_frozen_pins_unchanged(self):
        self.assertIn('e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953',ADAPTER_PATH.read_text(encoding='utf-8'))
        self.assertIn('0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07',ADAPTER_PATH.read_text(encoding='utf-8'))
if __name__=='__main__': unittest.main(verbosity=2)
