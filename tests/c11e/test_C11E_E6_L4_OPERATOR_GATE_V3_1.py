from pathlib import Path
import hashlib, os, re, unittest, json

STAGE = Path(os.environ.get("C11E_G31_STAGE_ROOT", Path(__file__).resolve().parents[3]))
PAYLOAD = STAGE / "payload"
RUNNER = PAYLOAD / "tools/c11d/d9/RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3_1.ps1"
INSTALLER = STAGE / "INSTALL_C11E_E6_L4_OPERATOR_GATE_V3_1.ps1"
MANIFEST = STAGE / "PACKAGE_MANIFEST_V3_1.json"

class GateV31Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runner = RUNNER.read_text(encoding="utf-8")
        cls.installer = INSTALLER.read_text(encoding="utf-8")
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_01_runner_identity_is_versioned_v31(self):
        self.assertIn("PASS/GATE_V3_1", self.runner)
        self.assertIn("RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3_1.ps1", self.runner)

    def test_02_installed_gate_v3_source_is_not_replaced(self):
        self.assertIn("RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3.ps1", self.installer)
        self.assertIn("d47364472950a182ffde9169cfb7e279dd06e6cfc0a3efca32bbc5f3d257cd80", self.installer)
        self.assertNotIn("REPLACE-PINNED", self.installer.upper())

    def test_03_normalizer_exists(self):
        self.assertRegex(self.runner, r"function Normalize-ChildOutput\(\[string\]\$Text\)")

    def test_04_normalizer_replaces_crlf_before_cr(self):
        self.assertIn('.Replace("`r`n","`n").Replace("`r","`n")', self.runner)
        sample = "PYTHON=3.13.14\r\nPYSIDE6=6.11.2\r\n"
        normalized = sample.replace("\r\n", "\n").replace("\r", "\n")
        self.assertEqual(normalized, "PYTHON=3.13.14\nPYSIDE6=6.11.2\n")

    def test_05_probe_stdout_normalized(self):
        self.assertIn("$ProbeOutText = Normalize-ChildOutput $ProbeOutTextRaw", self.runner)

    def test_06_probe_stderr_normalized(self):
        self.assertIn("$ProbeErrText = Normalize-ChildOutput $ProbeErrTextRaw", self.runner)

    def test_07_executor_stdout_normalized(self):
        self.assertIn("$ExecutorOutText = Normalize-ChildOutput $ExecutorOutTextRaw", self.runner)

    def test_08_executor_stderr_normalized(self):
        self.assertIn("$ExecutorErrText = Normalize-ChildOutput $ExecutorErrTextRaw", self.runner)

    def test_09_probe_markers_checked_after_normalization(self):
        self.assertLess(self.runner.index("$ProbeOutText = Normalize-ChildOutput"), self.runner.index("RUNTIME_PREFLIGHT_FAILED"))

    def test_10_executor_status_checked_after_normalization(self):
        self.assertLess(self.runner.index("$ExecutorOutText = Normalize-ChildOutput"), self.runner.index("L4_EXECUTOR_SUCCESS_STATUS_MARKER_MISSING"))

    def test_11_output_root_parsed_after_normalization(self):
        self.assertLess(self.runner.index("$ExecutorOutText = Normalize-ChildOutput"), self.runner.index("OUTPUT_ROOT=(.+)"))

    def test_12_lf_markers_match(self):
        data = "L4_EXECUTOR_STATUS=PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW\nOUTPUT_ROOT=C:\\repo\\artifacts\\x\n"
        self.assertRegex(data, r"(?m)^L4_EXECUTOR_STATUS=PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW$")
        self.assertRegex(data, r"(?m)^OUTPUT_ROOT=(.+)$")

    def test_13_crlf_markers_match_after_normalization(self):
        data = "L4_EXECUTOR_STATUS=PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW\r\nOUTPUT_ROOT=C:\\repo\\artifacts\\x\r\n"
        data = data.replace("\r\n", "\n").replace("\r", "\n")
        self.assertRegex(data, r"(?m)^L4_EXECUTOR_STATUS=PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW$")
        self.assertRegex(data, r"(?m)^OUTPUT_ROOT=(.+)$")

    def test_14_raw_stream_hashes_precede_decoding(self):
        self.assertLess(self.runner.index("$ExecutorStdoutSha=Get-Sha $Stdout"), self.runner.index("$ExecutorOutTextRaw ="))
        self.assertLess(self.runner.index("$ExecutorStderrSha=Get-Sha $Stderr"), self.runner.index("$ExecutorErrTextRaw ="))

    def test_15_exact_policy_pin_unchanged(self):
        self.assertIn("947801b99814b2e2d10b53b1c73672ec4ad050c5887f662aea87a05e405d5867", self.runner)

    def test_16_exact_manifest_pin_unchanged(self):
        self.assertIn("c214466f858784b03b3a10b6c581221337430326ce1e52b2c5deb6244f294701", self.runner)

    def test_17_separate_policy_token_is_required(self):
        self.assertIn("APPROVE_POLICY_", self.runner)
        self.assertIn("SUCCESSOR_POLICY_APPROVAL_NOT_GIVEN_OR_TOKEN_MISMATCH", self.runner)

    def test_18_separate_manifest_token_is_required(self):
        self.assertIn("APPROVE_MANIFEST_", self.runner)
        self.assertIn("EXECUTION_MANIFEST_APPROVAL_NOT_GIVEN_OR_TOKEN_MISMATCH", self.runner)

    def test_19_final_l4_only_consent_is_required(self):
        self.assertIn("CREATE_AND_RUN_L4_FRAME_ZERO_ONLY", self.runner)

    def test_20_exact_six_selector_scope(self):
        for selector in ["E6-L-01","E6-L-02","E6-L-03","E6-L-04","E6-L-05","E6-L-06"]:
            self.assertIn(selector, self.runner)

    def test_21_frame_zero_scope(self):
        self.assertIn("frame_index = 0", self.runner)

    def test_22_two_godot_and_six_qimage_scope(self):
        self.assertIn("godot_processes_max = 2", self.runner)
        self.assertIn("qimage_compositions = 6", self.runner)

    def test_23_smoke18_false(self):
        self.assertIn("smoke18 = $false", self.runner)

    def test_24_no_e6_acceptance_or_release(self):
        self.assertIn("e6_acceptance = $false", self.runner)
        self.assertIn("release_authority = 'NONE'", self.runner)

    def test_25_no_ffmpeg_ffprobe_audio_or_mux(self):
        for t in ["ffmpeg = $false","ffprobe = $false","audio = $false","mux = $false"]:
            self.assertIn(t, self.runner)

    def test_26_gate_v31_receipt_schema_count(self):
        self.assertIn("payload_count -ne 16", self.runner)
        self.assertIn("PASS_ADD_ONLY", self.runner)

    def test_27_gate_v31_runner_postimage_is_receipt_bound(self):
        self.assertIn("GATE_V3_1_RUNNER_POSTIMAGE", self.runner)

    def test_28_l4_executor_install_receipt_pin_preserved(self):
        self.assertIn("fdb5874c15d9d6c48c6704e5750ccf98294e9c6890aeca3c773d11b05c6505a5", self.runner)

    def test_29_l4_executor_receipt_sidecar_pin_preserved(self):
        self.assertIn("afbd929f32be974e3c199c7a8cc4ad4a3f949b250983cb9fd5b18608c10c5915", self.runner)

    def test_30_runner_self_ast_before_prompt(self):
        self.assertLess(self.runner.index("Parser]::ParseFile"), self.runner.index("Read-Host"))

    def test_31_immediate_executor_exit_capture_before_logs(self):
        self.assertLess(self.runner.index("$ExecutorExitCode = [int]$Process.ExitCode"), self.runner.index("$ExecutorStdoutSha=Get-Sha"))

    def test_32_separate_stdout_stderr_files(self):
        self.assertIn("-RedirectStandardOutput $Stdout -RedirectStandardError $Stderr", self.runner)

    def test_33_no_no_new_window_redirection(self):
        self.assertNotIn("-NoNewWindow", self.runner)

    def test_34_report_receipt_and_sidecar_validated(self):
        self.assertIn("L4_FINAL_RECEIPT_OR_REPORT_MISSING", self.runner)
        self.assertIn("L4_FINAL_RECEIPT_SIDECAR_INVALID", self.runner)

    def test_35_all_twelve_pngs_are_dimension_checked(self):
        self.assertIn("Assert-Png720x1280", self.runner)
        self.assertIn("PNGS=12", self.runner)

    def test_36_rgb24_exact_byte_count_checked(self):
        self.assertIn("2764800", self.runner)

    def test_37_no_git_or_smoke18_execution(self):
        self.assertNotRegex(self.runner, r"(?im)^\s*(?:git\s|git\.exe)")
        self.assertIn("SMOKE18=FALSE", self.runner)

    def test_38_installer_source_gate_v3_preimage_pin(self):
        self.assertIn("d47364472950a182ffde9169cfb7e279dd06e6cfc0a3efca32bbc5f3d257cd80", self.installer)

    def test_39_installer_pins_gate_v3_receipt(self):
        self.assertIn("dd8333e0996ba9715dbbaa67571f1a530ed1bd81aff9725b1b19b2f300a26082", self.installer)

    def test_40_installer_pins_style_v39(self):
        self.assertIn("9c334111d47f5d87d66dd622afd62eb9007e2d80a3cf82ae706fddd51bddc244", self.installer)

    def test_41_installer_pins_apply_standard(self):
        self.assertIn("b0a0dd071a27eaa9b44870b60b254a05e5740806d0a9d86d9a6a87d0b887ddb8", self.installer)

    def test_42_installer_uses_only_add_only(self):
        self.assertIn("ADD_ONLY", self.installer)
        self.assertNotIn("Replace-Pinned", self.installer)

    def test_43_installer_requires_existing_parents(self):
        self.assertIn("DESTINATION_PARENT_MISSING", self.installer)
        self.assertNotIn("Directory]::CreateDirectory($parent", self.installer)

    def test_44_installer_aggregates_all_collisions(self):
        self.assertIn("DESTINATION_COLLISIONS", self.installer)
        self.assertIn("$Problems.Add", self.installer)

    def test_45_installer_checks_reparse_chain(self):
        self.assertIn("Assert-NoReparseChain", self.installer)

    def test_46_installer_enforces_220_path_budget(self):
        self.assertIn("$MaxPathChars = 220", self.installer)

    def test_47_installer_uses_create_new_flush_move(self):
        self.assertIn("FileMode]::CreateNew", self.installer)
        self.assertIn("Flush($true)", self.installer)
        self.assertIn("[IO.File]::Move", self.installer)

    def test_48_installer_atomic_io_seven_checks(self):
        self.assertIn("ATOMIC_IO=PASS; TESTS=7/7; TEMP_ONLY=TRUE", self.installer)

    def test_49_installer_precommit_plan_and_journal(self):
        self.assertIn("PRECOMMIT_PLAN=", self.installer)
        self.assertIn("PRECOMMIT_JOURNAL=", self.installer)

    def test_50_installer_owned_postimage_rollback(self):
        self.assertIn("ROLLBACK_STATUS=PASS", self.installer)
        self.assertIn("POSTIMAGE_MISMATCH_PRESERVED", self.installer)

    def test_51_installer_does_not_create_checkout_directories(self):
        self.assertNotIn("[IO.Directory]::CreateDirectory($ProjectRoot", self.installer)

    def test_52_bootstrap_staged_tests_before_install(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertLess(boot.index("STAGED_UNITTEST=PASS"), boot.index("INSTALLER_CHILD_BEGIN"))

    def test_53_bootstrap_captures_exit_immediately(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertLess(boot.index("$exit=[int]$proc.ExitCode"), boot.index("$outSha=Get-Sha $Stdout"))

    def test_54_bootstrap_verifies_all_postimages(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("INSTALL_RECEIPT_VERIFIED=PASS", boot)
        self.assertIn("POSTIMAGE_SHA256", boot)

    def test_55_bootstrap_does_not_emit_pass_outside_success(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS=PASS", boot)
        self.assertIn("if ($install.ExitCode -ne 0)", boot)

    def test_56_docs_include_smoke18_g0_blocker(self):
        authority = (PAYLOAD / "docs/current/e/C11E_CURRENT_AUTHORITY_20261122_V217.md").read_text(encoding="utf-8")
        self.assertIn("PASS_SINGLE_POINTER_LINEAGE_RECONCILIATION", authority)
        self.assertIn("G0 as BLOCKED", authority)

    def test_57_docs_keep_smoke18_distinct(self):
        for f in [PAYLOAD/"docs/current/e/C11D_TO_C11E_FULL_FAMILY_ROADMAP_20261122_V147.md", PAYLOAD/"docs/current/e/C11E_E6_NEXT_GATES_20261122_V28.md"]:
            t=f.read_text(encoding="utf-8")
            self.assertIn("six Challenge, six Loop, six Drill",t)
            self.assertIn("separate",t.lower())

    def test_58_style_v42_carries_v39_and_crlf_contract(self):
        p = PAYLOAD / "docs/current/e/C11E_POWERSHELL_RUNNER_STYLE_GUIDE_20261122_V42.md"
        t = p.read_text(encoding="utf-8")
        self.assertIn("V39 addendum",t)
        self.assertIn("V40 addendum",t)
        self.assertIn("V41 addendum",t)
        self.assertIn("V42 addendum",t)
        self.assertIn("CRLF-to-LF",t)
        self.assertIn("parenthesized command invocations",t)

    def test_59_prompts_are_v220_and_first_v109(self):
        self.assertTrue((PAYLOAD/"prompts/C11E_CONTINUATION_MASTER_PROMPT_V223.md").exists())
        self.assertTrue((PAYLOAD/"prompts/C11E_NEXT_WINDOW_START_PROMPT_20261122_V223.md").exists())
        self.assertTrue((PAYLOAD/"prompts/C11E_FIRST_PROMPT_20261122_V112.md").exists())

    def test_60_no_root_level_payload(self):
        self.assertTrue(all("/" in item["path"] for item in self.manifest["payloads"]))

    def test_61_payload_count_and_unique_paths(self):
        paths=[x["path"].lower() for x in self.manifest["payloads"]]
        self.assertEqual(len(paths),16)
        self.assertEqual(len(paths),len(set(paths)))

    def test_62_payload_hashes(self):
        for x in self.manifest["payloads"]:
            b=(PAYLOAD/x["path"]).read_bytes()
            self.assertEqual(len(b),x["bytes"],x["path"])
            self.assertEqual(hashlib.sha256(b).hexdigest(),x["sha256"],x["path"])

    def test_63_all_payloads_are_add_only(self):
        self.assertTrue(all(x["disposition"]=="ADD_ONLY" for x in self.manifest["payloads"]))

    def test_64_package_manifests_are_identical(self):
        self.assertEqual((STAGE/"PACKAGE_MANIFEST_V3_1.json").read_bytes(),(STAGE/"PATCH_MANIFEST_V3_1.json").read_bytes())

    def test_65_runner_preserves_authorization_template_and_policy_unarmed(self):
        self.assertIn("SOURCE_POLICY_AND_MANIFEST_MUST_REMAIN_UNARMED", self.runner)
        self.assertIn("AUTHORIZATION_RECORD_ALREADY_EXISTS", self.runner)

    def test_66_runner_requires_pinned_godot_and_runtime(self):
        self.assertIn("8ec33ba6a6a953226170cda2a56a58810f6617261a71d6bd6d6ba7cce5e7b79d",self.runner)
        self.assertIn("PYTHON=3\\.13\\.14",self.runner)
        self.assertIn("PYSIDE6=6\\.11\\.2",self.runner)

    def test_67_installer_checks_plan_receipt_preflight_files(self):
        self.assertIn("INSTALL_RECEIPT",self.installer)
        self.assertIn("PLAN",self.installer)
        self.assertIn("JOURNAL",self.installer)

    def test_68_installer_sidecars_and_postimages(self):
        self.assertIn(".sha256",self.installer)
        self.assertIn("POSTIMAGE_SHA256",self.installer)

    def test_69_installer_no_git_or_runtime_launch(self):
        self.assertNotRegex(self.installer,r"(?im)^\s*(?:git\s|git\.exe)")
        self.assertNotIn("godot.exe",self.installer.lower())

    def test_70_runner_normalizes_only_in_memory(self):
        self.assertIn("Normalize-ChildOutput",self.runner)
        self.assertIn("$ExecutorStdoutSha=Get-Sha $Stdout",self.runner)

    def test_71_original_v3_runner_is_only_read_as_pin(self):
        self.assertIn("V3 runner preimage",self.installer)
        self.assertNotIn("RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3.ps1' -Destination",self.installer)

    def test_72_smoke18_is_never_authorized_by_l4(self):
        self.assertIn("smoke18 = $false",self.runner)
        self.assertIn("L4 authorization never allows Smoke18",(PAYLOAD/"prompts/C11E_CONTINUATION_MASTER_PROMPT_V223.md").read_text(encoding="utf-8"))


    def test_73_manifest_has_thirteen_exact_source_pins(self):
        self.assertEqual(len(self.manifest["source_pins"]), 13)
        self.assertIn("MANIFEST_SOURCE_PIN_COUNT_MISMATCH", self.installer)
        self.assertIn("MANIFEST_SOURCE_PIN_MISMATCH", self.installer)

    def test_74_installer_preflights_evidence_sidecar_temps(self):
        for token in ["$PlanSidecar", "$JournalSidecar", "$ReceiptTemp", "$SideTemp"]:
            self.assertIn(token, self.installer)
        self.assertIn("$EvidencePaths", self.installer)

    def test_75_no_pass_receipt_if_final_sidecar_move_fails(self):
        self.assertIn("$ReceiptOwnedFinal = $true", self.installer)
        self.assertIn("$SideOwnedFinal = $true", self.installer)
        self.assertIn("RECEIPT_FINAL_POSTIMAGE_MISMATCH_PRESERVED", self.installer)
        self.assertIn("INSTALL_RECEIPT_SIDECAR_CONTENT_INVALID", self.installer)

    def test_76_bootstrap_uses_windows_argument_quoting_without_backslash_duplication(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("function Quote-WindowsArgument", boot)
        self.assertNotIn(".Replace('\\\\','\\\\\\\\')", boot)
        self.assertIn("python-version-probe.py", boot)

    def test_77_bootstrap_normalizes_installer_child_output_in_memory(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("$outText=Normalize-ChildOutput $outRaw", boot)
        self.assertIn("$exit=[int]$proc.ExitCode", boot)

    def test_78_target_docs_do_not_require_new_directory(self):
        self.assertEqual(readme_path if 'readme_path' in globals() else "", "") if False else None
        self.assertTrue((PAYLOAD / "docs/history/c11e/C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_README.md").exists())
        self.assertTrue((PAYLOAD / "docs/history/c11e/C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_RUNBOOK.md").exists())

    def test_79_runner_checks_v31_receipt_schema_and_not_v3_preimage(self):
        self.assertIn("C11E-L4-OPERATOR-GATE-V3_1-INSTALL-RECEIPT", self.runner)
        self.assertIn("RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3_1.ps1", self.runner)
        self.assertIn("GATE_V3_1_INSTALL_RECEIPT_STATUS_OR_COUNT_INVALID", self.runner)

    def test_81_bootstrap_hashes_raw_streams_before_normalization(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertLess(boot.index("$outSha=Get-Sha $Stdout"), boot.index("$outRaw=[IO.File]::ReadAllText($Stdout)"))
        self.assertIn("Normalize-ChildOutput $outRaw", boot)

    def test_82_runner_rel_is_v31_and_v3_receipt_is_not_used(self):
        self.assertIn("$RunnerRel = 'tools/c11d/d9/RUN_C11E_E6_L4_OPERATOR_AUTHORIZATION_GATE_V3_1.ps1'", self.runner)
        self.assertNotIn("GATE_V3_INSTALL_RECEIPT_STATUS_OR_COUNT_INVALID", self.runner)

    def test_83_create_new_precomputes_expected_hash_and_exact_cleanup(self):
        self.assertIn("$expectedSha = Get-ShaBytes $Bytes", self.installer)
        self.assertIn("CREATE_NEW_UNCERTAIN_POSTIMAGE_PRESERVED", self.installer)
        self.assertIn("CREATE_NEW_EXACT_TEMP_CLEANUP_FAILED", self.installer)

    def test_84_receipt_temp_hash_known_before_create_new(self):
        self.assertLess(self.installer.index("$ReceiptTempSha = Get-ShaBytes $ReceiptBytes"), self.installer.index("Write-CreateNew $ReceiptTemp $ReceiptBytes"))
        self.assertLess(self.installer.index("$SideTempSha = Get-ShaBytes $SideBytes"), self.installer.index("Write-CreateNew $SideTemp $SideBytes"))

    def test_85_bootstrap_suite_count_matches_final_contract_suite(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("Ran 91 tests", boot)
        self.assertIn("TESTS=91/91", boot)
        self.assertNotIn("Ran 80 tests", boot)

    def test_86_build_validation_records_exact_suite_count(self):
        p = PAYLOAD / "docs/history/c11e/C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALLER_GUARD_BUILD_VALIDATION.txt"
        t = p.read_text(encoding="utf-8")
        self.assertIn("91/91 PASS", t)
        self.assertNotIn("pending final package build", t.lower())

    def test_87_committed_postimage_is_journaled_before_verification(self):
        moved = self.installer.index("[IO.File]::Move($action.temp,$action.destination)")
        journaled = self.installer.index("$Committed.Add([pscustomobject]@{path=$action.destination")
        verified = self.installer.index("POSTIMAGE_VERIFY_FAILED")
        self.assertLess(moved, journaled)
        self.assertLess(journaled, verified)

    def test_88_bootstrap_verifies_plan_journal_and_sidecars(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("PRECOMMIT_PLAN_JOURNAL_AND_SIDECARS_VERIFIED=PASS", boot)
        self.assertIn("PRECOMMIT_EVIDENCE_SIDECAR_INVALID", boot)

    def test_89_runner_header_is_v31(self):
        self.assertIn("=== C11-E L4 OPERATOR APPROVAL GATE V3.1 ===", self.runner)

    def test_90_v31_installer_has_rollback_exact_postimage_only(self):
        self.assertIn("POSTIMAGE_MISMATCH_PRESERVED", self.installer)
        self.assertIn("Assert-NoReparseChain $owned.path", self.installer)

    def test_80_bootstrap_preserves_raw_streams_but_normalizes_parsed_text(self):
        boot = (STAGE / "RUN_C11E_E6_L4_OPERATOR_GATE_V3_1_INSTALL_AND_TESTS_20261122.ps1").read_text(encoding="utf-8")
        self.assertIn("$outRaw=[IO.File]::ReadAllText($Stdout)", boot)
        self.assertIn("$outText=Normalize-ChildOutput $outRaw", boot)
    def test_91_installer_receipt_collision_uses_parenthesized_test_path_invocations(self):
        self.assertIn("if ((Test-Path -LiteralPath $ReceiptPath) -or (Test-Path -LiteralPath $ReceiptSidecar))", self.installer)
        self.assertNotRegex(self.installer, r"Test-Path\s+-LiteralPath\s+\$ReceiptPath\s+-or\s+Test-Path")


if __name__ == "__main__":
    unittest.main(verbosity=2)
