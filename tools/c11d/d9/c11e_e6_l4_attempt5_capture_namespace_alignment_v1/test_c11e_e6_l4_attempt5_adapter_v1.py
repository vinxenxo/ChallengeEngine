import json, hashlib, unittest, re, struct
from pathlib import Path

BASE=Path(__file__).resolve().parents[4] if False else None

class Attempt5ContractTests(unittest.TestCase):
    def test_predecessor_closure_entries_are_sha256_pinned(self):
        import tempfile
        from c11e_e6_l4_attempt5_adapter_v1 import pin_predecessor_closure, sha_file, Attempt5Error
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); entries=[]
            for i in range(49):
                rel=f"closure/file_{i:02d}.gd"
                p=root/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_text("extends Node\n",encoding='utf-8')
                entries.append({'path':rel,'bytes':p.stat().st_size,'sha256':sha_file(p)})
            pinned=pin_predecessor_closure(root,entries)
            self.assertEqual(len(pinned),49)
            (root/'closure/file_00.gd').write_text('tampered',encoding='utf-8')
            with self.assertRaises(Attempt5Error): pin_predecessor_closure(root,entries)
    def test_predecessor_closure_count_must_be_exact(self):
        import tempfile
        from c11e_e6_l4_attempt5_adapter_v1 import pin_predecessor_closure, Attempt5Error
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(Attempt5Error): pin_predecessor_closure(Path(td),[])
    def test_nine_dependencies_are_unique_and_exact_cardinality(self):
        from c11e_e6_l4_attempt5_adapter_v1 import C11C_EXT
        self.assertEqual(len(C11C_EXT),9)
        self.assertEqual(len({x['path'] for x in C11C_EXT}),9)
    def test_attempt5_harness_has_fail_fast_script_guard(self):
        p=Path(__file__).parent/'CaptureLoopSelectorsAttempt5.gd'
        t=p.read_text(encoding='utf-8')
        self.assertIn('SOURCE_SCRIPT_NOT_ATTACHED_OR_PARSE_FAILED',t)
        self.assertIn('typeof(seed_value) != TYPE_INT',t)
        self.assertNotIn('int(scene_instance.get("_seed"))',t)
    def test_capture_builder_uses_windowed_renderer_not_headless(self):
        from c11e_e6_l4_attempt5_adapter_v1 import make_capture_argv
        argv=make_capture_argv(['godot','--headless','--path','C:/temp/project','--script','old.gd'],Path('C:/run/live.log'))
        self.assertNotIn('--headless',argv)
        self.assertIn('--display-driver',argv); self.assertIn('windows',argv)
        self.assertIn('--rendering-method',argv); self.assertIn('gl_compatibility',argv)
        self.assertIn('--audio-driver',argv); self.assertIn('Dummy',argv)
        self.assertIn('--windowed',argv); self.assertEqual(argv[argv.index('--resolution')+1],'320x240')
    def test_capture_builder_uses_attempt5_script(self):
        from c11e_e6_l4_attempt5_adapter_v1 import make_capture_argv, ATT5_CAPTURE_REL
        argv=make_capture_argv(['godot','--path','p','--script','old.gd'],Path('l.log'))
        self.assertIn('res://'+ATT5_CAPTURE_REL,argv)
    def test_fatal_script_log_marker_detected(self):
        from c11e_e6_l4_attempt5_adapter_v1 import contains_fatal_marker
        self.assertEqual(contains_fatal_marker('SCRIPT ERROR: Parse Error'), 'SCRIPT ERROR:')
    def test_fatal_missing_resource_marker_detected(self):
        from c11e_e6_l4_attempt5_adapter_v1 import contains_fatal_marker
        self.assertEqual(contains_fatal_marker('ERROR: Failed to load resource'), 'ERROR: Failed to load resource')
    def test_fatal_invalid_call_marker_detected(self):
        from c11e_e6_l4_attempt5_adapter_v1 import contains_fatal_marker
        self.assertEqual(contains_fatal_marker('ERROR: Invalid call.'), 'ERROR: Invalid call.')
    def test_nonfatal_log_returns_none(self):
        from c11e_e6_l4_attempt5_adapter_v1 import contains_fatal_marker
        self.assertIsNone(contains_fatal_marker('OpenGL API 3.3.0 - Compatibility'))
    def test_flat_grey_rejected(self):
        from c11e_e6_l4_attempt5_adapter_v1 import validate_rgb_content, Attempt5Error
        raw=bytes([128,128,128])*(720*1280)
        with self.assertRaises(Attempt5Error): validate_rgb_content(raw)
    def test_blank_rejected(self):
        from c11e_e6_l4_attempt5_adapter_v1 import validate_rgb_content, Attempt5Error
        raw=bytes(720*1280*3)
        with self.assertRaises(Attempt5Error): validate_rgb_content(raw)
    def test_chromatic_gradient_accepted(self):
        from c11e_e6_l4_attempt5_adapter_v1 import validate_rgb_content
        buf=bytearray()
        for i in range(720*1280):
            x=i%720; y=(i//720)%1280
            buf.extend((x%256,y%256,(x*3+y*7)%256))
        result=validate_rgb_content(bytes(buf))
        self.assertGreaterEqual(result['unique_rgb_samples'],16)
        self.assertGreaterEqual(result['chromatic_samples'],50)
    def test_v4_policy_and_manifest_drafts_stay_unarmed(self):
        pkg=Path(__file__).resolve().parents[4]
        policy=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json').read_text())
        manifest=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json').read_text())
        self.assertFalse(policy['execution_authorized']); self.assertFalse(manifest['execution_authorized'])
        self.assertIn('NOT_EXECUTION_AUTHORIZED',policy['status'])
        self.assertIn('PENDING',manifest['status'])
    def test_manifest_import_is_headless_capture_is_not(self):
        pkg=Path(__file__).resolve().parents[4]
        m=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json').read_text())
        self.assertIn('--headless',m['process_plan']['godot_import']['argv'])
        cap=m['process_plan']['godot_capture']['argv']
        self.assertNotIn('--headless',cap); self.assertIn('--windowed',cap)
    def test_manifest_carries_nine_dependency_pins(self):
        pkg=Path(__file__).resolve().parents[4]
        m=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json').read_text())
        self.assertEqual(len(m['source_dependencies']['attempt5_additional_frozen_c11c_transitive_source_pins']),9)
    def test_contract_has_strict_media_prohibitions(self):
        pkg=Path(__file__).resolve().parents[4]
        c=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_ATTEMPT5_EXECUTION_CONTRACT_V1.json').read_text())
        f=c['forbidden']
        for k in ['full_duration_render','audio','ffmpeg','ffprobe','mux','dispatch','batch_id','smoke18','e6_acceptance','C11C_mutations','D4_8_mutations']:
            self.assertFalse(f[k],k)
        self.assertEqual(f['release_authority'],'NONE')
    def test_attempt3_source_png_hash_is_in_prep_contract(self):
        from c11e_e6_l4_attempt5_adapter_v1 import ATT3_DIAGNOSTIC_PINS
        self.assertEqual(ATT3_DIAGNOSTIC_PINS['captures/E6-L-01/source_frame.png'],'39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908')
    def test_no_git_commands_in_runner_source(self):
        p=Path(__file__).resolve().parents[1]/'RUN_C11E_E6_L4_ATTEMPT5_CAPTURE_NAMESPACE_ALIGNMENT_V1.ps1'
        t=p.read_text(encoding='utf-8')
        self.assertNotRegex(t,r'(?im)\bgit\s+(status|branch|rev-parse|log|diff)\b')
    def test_dependency_names_are_loop_family_renderer_assets(self):
        from c11e_e6_l4_attempt5_adapter_v1 import C11C_EXT
        paths='\n'.join(x['path'] for x in C11C_EXT)
        for family in ['geometric_waves','invisible_forces','living_particles','sacred_symmetry']:
            self.assertIn(family,paths)
    def test_no_auth_record_exists_in_source_package(self):
        pkg=Path(__file__).resolve().parents[4]
        auth=pkg/'definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_NAMESPACE_ALIGNMENT_V1.json'
        self.assertFalse(auth.exists())
    def test_dynamic_authoring_path_is_not_static_dependency(self):
        from c11e_e6_l4_attempt5_adapter_v1 import is_dynamic_res_reference
        self.assertTrue(is_dynamic_res_reference('artifacts/prototypes/generated_%d_authoring.json'))
    def test_static_reference_validator_fails_closed_on_missing_path(self):
        from c11e_e6_l4_attempt5_adapter_v1 import validate_static_res_dependencies, Attempt5Error
        with self.assertRaises(Attempt5Error): validate_static_res_dependencies({'a.gd'},['res://missing/Renderer.gd'])


    def test_executor_and_harness_share_exact_attempt5_namespace(self):
        from c11e_e6_l4_attempt5_adapter_v1 import CAPTURE_NAMESPACE, CAPTURE_NAMESPACE_CHECK, patch_run_namespace
        pkg=Path(__file__).resolve().parents[4]
        harness=(pkg/'tools/c11d/d9/c11e_e6_l4_attempt5_capture_namespace_alignment_v1/CaptureLoopSelectorsAttempt5.gd').read_text()
        self.assertIn('.contains("'+CAPTURE_NAMESPACE_CHECK+'")',harness)
        self.assertNotIn('e6_l4_loop_six_selector_capture_v2/',harness)
        original='relative=f"artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/{run_id}"'
        patched=patch_run_namespace(original)
        self.assertIn(CAPTURE_NAMESPACE+'/{run_id}',patched)
        self.assertNotIn('e6_l4_loop_six_selector_capture_v2/',patched)

    def test_namespace_patch_requires_one_exact_executor_path(self):
        from c11e_e6_l4_attempt5_adapter_v1 import patch_run_namespace, Attempt5Error
        with self.assertRaises(Attempt5Error): patch_run_namespace('no approved path here')
        with self.assertRaises(Attempt5Error): patch_run_namespace('artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/a artifacts/tests/c11e/e6_l4_loop_six_selector_capture_v2/b')

    def test_fresh_consent_token_is_attempt5_specific(self):
        from c11e_e6_l4_attempt5_adapter_v1 import FRESH_CONSENT_TOKEN
        self.assertEqual(FRESH_CONSENT_TOKEN,'AUTHORIZE_ATTEMPT_5_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY')
        self.assertNotEqual(FRESH_CONSENT_TOKEN,'AUTHORIZE_ATTEMPT_4_L4_SIX_SELECTOR_FRAME_ZERO_QIMAGE_ONLY')

    def test_policy_manifest_and_contract_pin_same_namespace(self):
        pkg=Path(__file__).resolve().parents[4]
        policy=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SUCCESSOR_POLICY_DRAFT_V4.json').read_text())
        manifest=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V4.json').read_text())
        contract=json.loads((pkg/'definitions/c11e/test_only/C11E_E6_L4_ATTEMPT5_EXECUTION_CONTRACT_V1.json').read_text())
        from c11e_e6_l4_attempt5_adapter_v1 import CAPTURE_NAMESPACE
        self.assertEqual(policy['namespace_contract']['single_authorized_namespace'],CAPTURE_NAMESPACE)
        self.assertEqual(manifest['capture_output_namespace'],CAPTURE_NAMESPACE)
        self.assertEqual(manifest['output']['root'],CAPTURE_NAMESPACE+'/<RUN_ID>')
        self.assertEqual(contract['namespace_alignment']['namespace'],CAPTURE_NAMESPACE)
        self.assertFalse(policy['execution_authorized']); self.assertFalse(manifest['execution_authorized'])



class FinalInstallerEvidencePolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pkg=Path(__file__).resolve().parents[4]
        cls.installer=(cls.pkg/'INSTALL_C11E_E6_L4_ATTEMPT5_FINAL_CONSOLIDATED_V3.ps1').read_text(encoding='utf-8')
        cls.pin_block=cls.installer.split('$Pins=@(',1)[1].split('\n)',1)[0]

    def test_mutable_godot_runtime_logs_are_not_raw_sha_pins(self):
        for name in ['godot_capture.live.log','godot_capture.stdout.log','godot_capture.stderr.log','godot_capture_launch.json']:
            self.assertNotIn(name,self.pin_block)

    def test_seventeen_immutable_predecessor_pins_are_declared(self):
        entries=re.findall(r"@\('([^']+)'",self.pin_block)
        self.assertEqual(len(entries),17)

    def test_runtime_evidence_semantics_are_checked(self):
        for needle in ['Assert-LogContains','Assert-LaunchContract','OpenGL API 3.3.0',
                       'C11E_L4_SELECTOR_CAPTURE=PASS/E6-L-01',
                       'GeometricWavesRenderer.gd',
                       'C11E_L4_CAPTURE=BLOCKED/CAPTURE_OUTPUT_ROOT_OUTSIDE_APPROVED_TEST_ONLY_NAMESPACE',
                       '.NET: Failed to load project assembly']:
            self.assertIn(needle,self.installer)

    def test_attempt3_and_attempt4_launch_records_are_both_checked(self):
        self.assertIn("Assert-LaunchContract ($Att3Root+'\\godot_capture_launch.json') 'e6_l4_loop_six_selector_capture_v2'",self.installer)
        self.assertIn("Assert-LaunchContract ($Att4Root+'\\godot_capture_launch.json') 'e6_l4_attempt4_transitive_renderer_closure_v1'",self.installer)

    def test_policy_and_manifest_hashes_remain_unchanged(self):
        self.assertIn('1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535',self.installer)
        self.assertIn('9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e',self.installer)

    def test_installer_keeps_add_only_install_semantics(self):
        self.assertIn('ADD_ONLY_DESTINATION_CONFLICT',self.installer)
        self.assertIn('Copy-Item -LiteralPath $src -Destination $dest',self.installer)
        self.assertNotIn('Remove-Item',self.installer)

    def test_installer_drains_stdout_and_stderr_asynchronously(self):
        self.assertIn('$outTask=$proc.StandardOutput.ReadToEndAsync()', self.installer)
        self.assertIn('$errTask=$proc.StandardError.ReadToEndAsync()', self.installer)
        self.assertLess(self.installer.index('$outTask=$proc.StandardOutput.ReadToEndAsync()'), self.installer.index('$finished=$proc.WaitForExit(120000)'))
        self.assertLess(self.installer.index('$errTask=$proc.StandardError.ReadToEndAsync()'), self.installer.index('$finished=$proc.WaitForExit(120000)'))

    def test_installer_does_not_use_sequential_blocking_readtoend(self):
        self.assertNotIn('$proc.StandardOutput.ReadToEnd()', self.installer)
        self.assertNotIn('$proc.StandardError.ReadToEnd()', self.installer)

    def test_installer_has_bounded_focused_test_timeout(self):
        self.assertIn('$finished=$proc.WaitForExit(120000)', self.installer)
        self.assertIn("$proc.Kill()", self.installer)
        self.assertIn('FOCUSED_TESTS_TIMEOUT_120S', self.installer)

    def test_installer_collects_both_async_stream_tasks(self):
        self.assertEqual(self.installer.count('.GetAwaiter().GetResult()'), 4)
        self.assertIn('$out=$outTask.GetAwaiter().GetResult()', self.installer)
        self.assertIn('$err=$errTask.GetAwaiter().GetResult()', self.installer)

    def test_installer_reports_test_runner_start_before_wait(self):
        self.assertLess(self.installer.index('FOCUSED_TESTS_RUNNING=TRUE'), self.installer.index('$finished=$proc.WaitForExit(120000)'))


if __name__=='__main__': unittest.main(verbosity=2)
