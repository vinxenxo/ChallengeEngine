from __future__ import annotations
import hashlib, pathlib, re, unittest
HERE=pathlib.Path(__file__).resolve().parent
ADAPTER=(HERE/'c11e_e6_l4_attempt5_pin_correction_v3.py').read_text(encoding='utf-8')
HARNESS=(HERE.parent.parent.parent.parent/'predecessor'/'CaptureLoopSelectorsAttempt5.gd')
# In package execution tests, predecessor reference is located at PackageRoot/predecessor.
PACKAGE_ROOT=HERE.parents[3]
HARNESS=PACKAGE_ROOT/'predecessor'/'CaptureLoopSelectorsAttempt5.gd'
RUNNER=(PACKAGE_ROOT/'tools'/'c11d'/'d9'/'RUN_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1').read_text(encoding='utf-8')
INSTALLER=(PACKAGE_ROOT/'INSTALL_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1').read_text(encoding='utf-8')

class PinCorrectionTests(unittest.TestCase):
    def test_capture_sha_constant_matches_exact_harness_bytes(self):
        digest=re.search(r'\bCAPTURE_SHA\s*=\s*"([0-9a-f]{64})"',ADAPTER).group(1)
        self.assertEqual(hashlib.sha256(HARNESS.read_bytes()).hexdigest(),digest)
    def test_capture_harness_byte_count_is_pinned(self):
        count=int(re.search(r'\bCAPTURE_BYTES\s*=\s*(\d+)',ADAPTER).group(1))
        self.assertEqual(len(HARNESS.read_bytes()),count)
    def test_corrected_hash_replaces_known_bad_digest(self):
        self.assertNotIn('c70cf6106bd53af76aca4695b2e11ada8dec7971e7e4f3735afbb53bea5b05d6',ADAPTER)
        self.assertIn('80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e',ADAPTER)
    def test_attempt5_harness_path_is_exact_and_existing(self):
        self.assertIn('CaptureLoopSelectorsAttempt5.gd',ADAPTER)
        self.assertTrue(HARNESS.is_file())
    def test_namespace_is_still_exactly_v4_approved_namespace(self):
        self.assertIn('e6_l4_attempt5_capture_namespace_alignment_v1',ADAPTER)
        self.assertIn('e6_l4_attempt5_capture_namespace_alignment_v1',HARNESS.read_text(encoding='utf-8'))
    def test_policy_and_manifest_sha_remain_v4_exact(self):
        self.assertIn('1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535',ADAPTER)
        self.assertIn('9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e',ADAPTER)
    def test_fresh_consent_token_is_correction_specific(self):
        self.assertIn('AUTHORIZE_ATTEMPT_5_PIN_CORRECTION_V3_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY',RUNNER)
    def test_acknowledgement_records_pre_godot_pin_failure(self):
        self.assertIn('ACKNOWLEDGE_ATTEMPT_5_PIN_CORRECTION_V2_INSTALLER_NULLABLE_LONG_FALSE_MISMATCH_BEFORE_PAYLOAD_COPY',RUNNER)
    def test_authorization_is_created_after_executor_patch(self):
        patch=ADAPTER.index('patch_executor(root,executor)')
        auth=ADAPTER.index('auth_sha=build_auth_record(root,args.operator)')
        launch=ADAPTER.index('rc=executor.run(root,Path(args.python_exe).resolve(),godot)')
        self.assertLess(patch,auth); self.assertLess(auth,launch)
    def test_executor_module_pin_occurs_before_authorization(self):
        pin=ADAPTER.index('exec_path=pin_file(root,EXEC_REL,EXEC_SHA,EXEC_BYTES)')
        auth=ADAPTER.index('auth_sha=build_auth_record(root,args.operator)')
        self.assertLess(pin,auth)
    def test_preflight_verifies_harness_before_authorization(self):
        preflight=ADAPTER.index('identity=verify_preflight(root,godot)')
        auth=ADAPTER.index('auth_sha=build_auth_record(root,args.operator)')
        self.assertLess(preflight,auth)
    def test_runner_points_to_new_adapter(self):
        self.assertIn('c11e_e6_l4_attempt5_pin_correction_v3.py',RUNNER)
        self.assertNotIn('c11e_e6_l4_attempt5_adapter_v1.py',RUNNER)
    def test_runner_still_uses_exact_v4_policy_manifest(self):
        self.assertIn('1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535',RUNNER)
        self.assertIn('9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e',RUNNER)
    def test_no_git_checks_or_commands(self):
        self.assertNotRegex(RUNNER+r'\n'+ADAPTER,r'(?i)(git\s+(status|rev-parse|branch|log|diff|head))')
    def test_media_scope_is_still_off(self):
        for needle in ['ffmpeg\':False','ffprobe\':False','audio\':False','mux\':False','smoke18\':False']:
            self.assertIn(needle,ADAPTER)
    def test_installer_has_add_only_conflict_behavior(self):
        self.assertIn('ADD_ONLY_DESTINATION_CONFLICT',INSTALLER)
        self.assertIn('INSTALL_STATUS=PASS_ADD_ONLY',INSTALLER)
    def test_installer_drains_both_streams_async(self):
        self.assertIn('$proc.StandardOutput.ReadToEndAsync()',INSTALLER)
        self.assertIn('$proc.StandardError.ReadToEndAsync()',INSTALLER)
    def test_installer_has_bounded_test_timeout_before_copy(self):
        self.assertIn('$proc.WaitForExit(120000)',INSTALLER)
        self.assertLess(INSTALLER.index('$proc.WaitForExit(120000)'),INSTALLER.index('Copy-Item -LiteralPath $src -Destination $dest'))
    def test_installer_refuses_preexisting_auth_record(self):
        self.assertIn('ATTEMPT5_AUTH_RECORD_ALREADY_EXISTS_NO_OVERWRITE',INSTALLER)
    def test_installer_verifies_existing_harness_hash(self):
        self.assertIn('80e03f99f98bb8a4f14a1800dcf05bcf7b523df4a87f01c0b62e1b076c787c1e',INSTALLER)
    def test_installer_self_sidecar_is_checked(self):
        self.assertIn("$SelfSidecar=Get-Content -LiteralPath ($Self+'.sha256') -Raw",INSTALLER)
        self.assertIn('INSTALLER_SELF_SIDECAR_MISMATCH',INSTALLER)

    def test_installer_does_not_use_nullable_long_for_byte_pins(self):
        self.assertNotIn('[Nullable[long]]', INSTALLER)
        self.assertIn('[long]$Bytes=-1', INSTALLER)
        self.assertNotIn('$Bytes.Value', INSTALLER)

    def test_installer_compares_byte_pin_as_numeric_long(self):
        self.assertIn('$Bytes -ge 0 -and [long](Get-Item -LiteralPath $p).Length -ne $Bytes', INSTALLER)
        self.assertIn("Assert-Pin 'release\\C11C_FREEZE_PACKAGE_MANIFEST.json'", INSTALLER)
        self.assertIn(' 796318', INSTALLER)

    def test_installer_pin_helper_uses_minus_one_only_as_absent_sentinel(self):
        self.assertIn('[long]$Bytes=-1', INSTALLER)
        self.assertIn('if ($Bytes -ge 0', INSTALLER)

    def test_installer_no_git_checks(self):
        self.assertNotRegex(INSTALLER,r'(?i)git\s+(status|rev-parse|branch|log|diff|head)')

if __name__=='__main__': unittest.main(verbosity=2)
