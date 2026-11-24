from __future__ import annotations
import hashlib, pathlib, re, unittest, json, py_compile
HERE=pathlib.Path(__file__).resolve().parent
PACKAGE=HERE.parents[3]
ADAPTER=HERE/'c11e_e6_l4_attempt5_execution_launch_v5.py'
RUNNER=(HERE.parent/'RUN_C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5.ps1').read_text(encoding='utf-8')
INSTALLER=(PACKAGE/'INSTALL_C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5.ps1').read_text(encoding='utf-8')
CODE=ADAPTER.read_text(encoding='utf-8')
ACK='ACKNOWLEDGE_ATTEMPT5_V4_REPAIR_FOUND_AND_FIXED_V3_PREDECESSOR_RUNNER_PIN_MISMATCH_NO_GODOT_LAUNCH_OCCURRED'
CONSENT='AUTHORIZE_ATTEMPT5_EXECUTION_LAUNCH_V5_L4_SIX_LOOP_FRAME_ZERO_QIMAGE_ONLY'
POLICY='1027b4482ddc2ba0824b00941ec2688f2b34b7e0670addfb23d2e7602fd27535'
MANIFEST='9b0a5b071276e00c81d0cfa883185f2fd583ccd21b4eefeb379e9a064034fb7e'
class RunnerV5Tests(unittest.TestCase):
    def test_adapter_compiles(self):
        py_compile.compile(str(ADAPTER),doraise=True)
    def test_runner_has_required_mandatory_parameters(self):
        for p in ['ProjectRoot','PythonExe','GodotExe']:
            self.assertRegex(RUNNER,rf'\[Parameter\(Mandatory=\$true\)\]\[string\]\${p}')
    def test_runner_requires_windows_powershell_51(self):
        self.assertIn("$PSVersionTable.PSVersion.Minor -ne 1",RUNNER)
        self.assertIn('Parser]::ParseFile',RUNNER)
    def test_runner_uses_new_v5_adapter_only(self):
        self.assertIn('c11e_e6_l4_attempt5_execution_launch_v5.py',RUNNER)
        self.assertNotIn('RUN_C11E_E6_L4_ATTEMPT5_PIN_CORRECTION_V3.ps1',RUNNER)
    def test_runner_pins_v5_adapter_exactly(self):
        self.assertIn('__ADAPTER_SHA__', 'placeholder') if False else None
        m=re.search(r"\$ExpectedAdapterSha='([0-9a-f]{64})'",RUNNER)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1),hashlib.sha256(ADAPTER.read_bytes()).hexdigest())
        self.assertIn(f"$ExpectedAdapterBytes={ADAPTER.stat().st_size}",RUNNER)
    def test_v4_adapter_predecessor_hash_is_checked_by_installer(self):
        self.assertIn('f87422bdbf08e42942d2bf4fddec6d06b29546f430a8c3977452a2bb3d9ceee1',INSTALLER)
        self.assertIn('39232',INSTALLER)
    def test_policy_manifest_hashes_exact(self):
        self.assertIn(POLICY,RUNNER); self.assertIn(MANIFEST,RUNNER)
        self.assertIn(POLICY,INSTALLER); self.assertIn(MANIFEST,INSTALLER)
    def test_v5_consent_same_in_runner_and_adapter(self):
        self.assertIn(CONSENT,RUNNER); self.assertIn("expected_consent='"+CONSENT+"'",CODE)
    def test_ack_is_v4_installer_predecessor_pin_failure(self):
        self.assertIn(ACK,RUNNER)
    def test_user_token_inputs_are_trimmed(self):
        self.assertIn('function Read-Token',RUNNER)
        self.assertIn('(Read-Host $Prompt).Trim()',RUNNER)
    def test_read_only_evidence_audit_runs_before_interactive_prompts(self):
        self.assertIn('--mode audit-evidence',RUNNER)
        self.assertLess(RUNNER.index('--mode audit-evidence'),RUNNER.index('$Ack=Read-Token'))
    def test_audit_failure_prevents_authorization_and_godot(self):
        block=RUNNER[RUNNER.index('--mode audit-evidence'):RUNNER.index('$Ack=Read-Token')]
        self.assertIn('Stop-Run',block)
        self.assertIn('NO_AUTHORIZATION; NO_GODOT',block)
    def test_v5_auth_target_is_unique_and_used(self):
        target='C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5.json'
        self.assertIn(target,CODE); self.assertIn(target,RUNNER); self.assertNotIn('ATTEMPT5_EVIDENCE_CONTRACT_V4.json',CODE)
    def test_v5_auth_record_id_is_unique(self):
        self.assertIn('C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_EXECUTION_LAUNCH_V5',CODE)
    def test_v5_auth_is_written_after_full_preflight_and_executor_patch(self):
        self.assertLess(CODE.index('identity=verify_preflight(root,godot)'),CODE.index('auth_sha=build_auth_record(root,args.operator)'))
        self.assertLess(CODE.index('patch_executor(root,executor)'),CODE.index('auth_sha=build_auth_record(root,args.operator)'))
    def test_runner_refuses_existing_auth_records(self):
        self.assertIn('ATTEMPT5_V5_AUTH_RECORD_ALREADY_EXISTS_NO_OVERWRITE',RUNNER)
        self.assertIn('ATTEMPT5_V4_AUTH_RECORD_EXISTS_REVIEW_BEFORE_V5',RUNNER)
    def test_godot_pin_is_checked_before_prompt(self):
        self.assertIn('8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d',RUNNER)
        self.assertIn('179589128',RUNNER)
        self.assertLess(RUNNER.index('GODOT_BINARY_PIN_MISMATCH'),RUNNER.index('$Ack=Read-Token'))
    def test_python_and_pyside_runtime_pins(self):
        self.assertIn("$PyVersion -ne '3.13.14'",RUNNER)
        self.assertIn("$PySide -ne '6.11.2'",RUNNER)
    def test_runner_invokes_v5_adapter_execute_with_exact_parameters(self):
        for x in ['--mode execute','--project-root $Root','--python-exe $Python','--godot-exe $Godot','--operator $Operator','--policy-approval $PolicyApproval','--manifest-approval $ManifestApproval','--consent $Consent']:
            self.assertIn(x,RUNNER)
    def test_runner_and_installer_disable_python_bytecode_writes(self):
        self.assertIn('& $Python -B $Adapter --mode audit-evidence',RUNNER)
        self.assertIn('& $Python -B $Adapter --mode execute',RUNNER)
        self.assertIn("'-B -m unittest -v test_attempt5_execution_launch_v5'",INSTALLER)
        self.assertIn("Invoke-PythonBounded $Python $Package ('-B",INSTALLER)
    def test_runner_checks_exit_immediately(self):
        self.assertIn('$RunExit=$LASTEXITCODE',RUNNER)
        self.assertIn('ATTEMPT5_EXECUTION_LAUNCH_V5_FAILED',RUNNER)
    def test_scope_prohibitions_remain_explicit(self):
        for x in ['SMOKE18=FALSE','FULL_DURATION=FALSE','AUDIO=0','FFMPEG=0','FFPROBE=0','MUX=0','DISPATCH=0','BATCH_ID=0']:
            self.assertIn(x,RUNNER)
        for x in ["'ffmpeg':False","'ffprobe':False","'audio':False","'mux':False","'smoke18':False"]:
            self.assertIn(x,CODE)
    def test_no_git_commands(self):
        self.assertNotRegex(RUNNER+INSTALLER+CODE,r'(?i)git\s+(status|rev-parse|branch|log|diff|head)')
    def test_adapter_semantic_runtime_logs_not_raw_hashes(self):
        for mapping in ['ATT3_DIAGNOSTIC_PINS','ATT4_DIAGNOSTIC_PINS']:
            self.assertIn(mapping,CODE)
        for bad in ['godot_capture.stdout.log','godot_capture.stderr.log','godot_capture.live.log','godot_capture_launch.json']:
            # names may occur in semantic marker tables, but must not be dictionary keys in immutable pin maps
            self.assertNotIn(f'\"{bad}\":',CODE[CODE.index('ATT3_DIAGNOSTIC_PINS'):CODE.index('ATT3_RUNTIME_MARKERS')])
            self.assertNotIn(f'\"{bad}\":',CODE[CODE.index('ATT4_DIAGNOSTIC_PINS'):CODE.index('ATT3_DIAGNOSTIC_PINS')])
    def test_source_closure_nine_plus_49_plus_one(self):
        self.assertIn('len(entries)!=49',CODE)
        self.assertIn('len(C11C_EXT)!=9',CODE)
        self.assertIn("'total_members':59",CODE)
    def test_namespace_contract_matches_policy_manifest(self):
        self.assertIn('artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1',CODE)
        self.assertIn("man.get('output',{}).get('root') != CAPTURE_NAMESPACE+'/<RUN_ID>'",CODE)
    def test_attempt3_attempt4_mutable_logs_use_semantics(self):
        self.assertIn('semantic_runtime_log(root',CODE)
        self.assertIn('validate_launch_record(root',CODE)
        self.assertNotIn('ATT3_RUNTIME_LOG_PINS',CODE)
        self.assertNotIn('ATT4_RUNTIME_LOG_PINS',CODE)
    def test_installer_self_and_payload_sidecars_are_case_insensitive(self):
        self.assertIn('[StringComparison]::OrdinalIgnoreCase',INSTALLER)
        self.assertIn('PACKAGE_MANIFEST_SIDECAR_MISMATCH',INSTALLER)
    def test_installer_drains_both_test_streams_concurrently(self):
        self.assertIn('ReadToEndAsync()',INSTALLER)
        self.assertIn('WaitForExit($TimeoutMs)',INSTALLER)
        self.assertIn(' 120000 ',INSTALLER)
    def test_installer_runs_read_only_audit_before_copy(self):
        self.assertIn('--mode audit-evidence',INSTALLER)
        self.assertLess(INSTALLER.index('--mode audit-evidence'),INSTALLER.index('Copy-Item -LiteralPath $src -Destination $dest'))
    def test_installer_add_only_no_overwrite(self):
        self.assertIn('ADD_ONLY_DESTINATION_CONFLICT',INSTALLER)
        self.assertIn('INSTALL_STATUS=PASS_ADD_ONLY',INSTALLER)
    def test_installer_payload_count_constant(self):
        self.assertIn('$Payload.files.Count -ne 19',INSTALLER)
    def test_v4_install_receipt_is_pinned(self):
        self.assertIn('73fb0ab830861cf313d1baeb523b3b7af51ea0e4a1e2fe428a7ee74e1d78ce84',INSTALLER)
        self.assertIn('ATT5EVIDENCEV4INST_20261124T155013Z_646521F5',INSTALLER)
    def test_no_nullable_bytes_and_no_case_sensitive_startswith(self):
        self.assertNotIn('[Nullable[long]]',INSTALLER)
        self.assertNotIn('.StartsWith(',INSTALLER)
    def test_payload_target_count_is_19(self):
        manifest=json.loads((PACKAGE/'PACKAGE_PAYLOAD_MANIFEST.json').read_text(encoding='utf-8'))
        self.assertEqual(len(manifest['files']),19)
    def test_history_records_operator_feedback_without_blame(self):
        hist=PACKAGE/'docs/history/c11e/overlays/C11E_E6_L4_ATTEMPT5_EXECUTION_LAUNCH_V5_20261124/02_OPERATOR_FEEDBACK_AND_PROJECT_IMPACT.md'
        text=hist.read_text(encoding='utf-8')
        self.assertIn('mala ostia',text.lower())
        self.assertIn('no es un defecto en el operador',text.lower())
if __name__=='__main__': unittest.main(verbosity=2)
