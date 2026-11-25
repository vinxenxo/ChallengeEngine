from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import unittest
from pathlib import Path

PAYLOAD_ROOT = Path(__file__).resolve().parents[3]
PACKAGE_ROOT = Path(__file__).resolve().parents[4]
INSTALLER_PATH = PACKAGE_ROOT / 'I.ps1'
RUNNER_PATH = PAYLOAD_ROOT / "tools/c11d/d9/c11e_e6_loop_full_timebase_sequence_v1.py"
CAPTURE_PATH = PAYLOAD_ROOT / "tools/c11d/d9/c11e_e6_loop_full_timebase_sequence_v1/CaptureLoopFullSequence.gd"
POLICY_PATH = PAYLOAD_ROOT / "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_SUCCESSOR_POLICY_DRAFT_V1.json"
MANIFEST_PATH = PAYLOAD_ROOT / "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_MANIFEST_DRAFT_V1.json"
AUTH_TEMPLATE_PATH = PAYLOAD_ROOT / "definitions/c11e/test_only/C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_AUTHORIZATION_TEMPLATE_V1.json"

spec = importlib.util.spec_from_file_location("loop_full_timebase_runner_test_subject", RUNNER_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("RUNNER_IMPORT_SPEC_FAILED")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class LoopFullTimebaseSequenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.capture = CAPTURE_PATH.read_text(encoding="utf-8")
        cls.manifest = read_json(MANIFEST_PATH)
        cls.policy = read_json(POLICY_PATH)
        cls.template = read_json(AUTH_TEMPLATE_PATH)

    def test_01_six_selector_rows(self):
        self.assertEqual(len(runner.EXPECTED_SELECTORS), 6)

    def test_02_total_frames_exactly_3990(self):
        self.assertEqual(runner.FRAME_TOTAL, 3990)

    def test_03_selector_ids_unique_and_ordered(self):
        ids = [x["selector_id"] for x in runner.EXPECTED_SELECTORS]
        self.assertEqual(ids, ["E6-L-01", "E6-L-02", "E6-L-03", "E6-L-04", "E6-L-05", "E6-L-06"])
        self.assertEqual(len(ids), len(set(ids)))

    def test_04_frame_counts_match_durations(self):
        for row in runner.EXPECTED_SELECTORS:
            self.assertEqual(row["frame_count"], row["duration_seconds"] * 30)

    def test_05_each_row_uses_30_fps(self):
        self.assertTrue(all(row["fps"] == 30 for row in runner.EXPECTED_SELECTORS))

    def test_06_each_row_uses_pts_step_512(self):
        self.assertTrue(all(row["pts_step"] == 512 for row in runner.EXPECTED_SELECTORS))

    def test_07_each_row_uses_time_base(self):
        self.assertTrue(all(row["time_base"] == "1/15360" for row in runner.EXPECTED_SELECTORS))

    def test_08_pts_endpoints_match_frame_count(self):
        for row in runner.EXPECTED_SELECTORS:
            self.assertEqual((row["frame_count"] - 1) * row["pts_step"], (row["frame_count"] - 1) * 512)

    def test_09_gameplay_and_music_seeds_are_distinct_domains(self):
        self.assertTrue(all(x["gameplay_seed"] != x["music_seed"] for x in runner.EXPECTED_SELECTORS))

    def test_10_c11c_frozen_manifest_pin(self):
        self.assertEqual(runner.C11C_SHA, "e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953")

    def test_11_d48_immutable_pin(self):
        self.assertEqual(runner.D48_SHA, "0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07")

    def test_12_qimage_module_sha_pin(self):
        self.assertEqual(runner.QIMAGE_SHA, "850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1")

    def test_13_l4_acceptance_pin(self):
        self.assertEqual(runner.ACCEPTANCE_SHA, "140ff35c3aaa90c4995751700b93490a5f51bbd6cd5f2ae7bc5ebbea932c18e3")

    def test_14_l4_frame_zero_hashes_exist_for_all_rows(self):
        self.assertEqual(set(runner.FRAME_ZERO_ACCEPTED), {x["selector_id"] for x in runner.EXPECTED_SELECTORS})
        for row in runner.FRAME_ZERO_ACCEPTED.values():
            for digest in row.values():
                self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_15_l02_composite_hash_exact(self):
        self.assertEqual(runner.FRAME_ZERO_ACCEPTED["E6-L-02"]["composite_rgb24_sha256"], "86022df7144fcb520ca156ff2b2f8fe06bf4571d9b57e80e80ee2ae46c8f2358")

    def test_16_source_closure_is_59_members(self):
        self.assertEqual(runner.CLOSURE_SHA, "2173bfa58e1cc9981ecebe49c46786e40c02533df53b384ca9c9ca16e8717188")
        self.assertEqual(runner.CLOSURE_BYTES, 15380)

    def test_17_source_capture_uses_manual_frame_index(self):
        self.assertIn('scene_instance.set("_frame_index", frame_index)', self.capture)
        self.assertIn('renderer.call("set_frame", frame_index, expected_frames, seed_phase, loop_cycles)', self.capture)

    def test_18_root_process_is_disabled(self):
        self.assertIn("scene_instance.set_process(false)", self.capture)
        self.assertIn("scene_instance.set_physics_process(false)", self.capture)

    def test_19_editorial_layer_uses_frame_index(self):
        self.assertIn('editorial_model["editorial_frame_index"] = frame_index', self.capture)
        self.assertIn('editorial_layer.call("apply_render_model", editorial_model)', self.capture)

    def test_20_each_frame_waits_for_render_completion(self):
        self.assertIn("SubViewport.UPDATE_ONCE", self.capture)
        self.assertIn("await RenderingServer.frame_post_draw", self.capture)

    def test_21_capture_origin_is_not_historical_mp4_decode(self):
        self.assertIn("C11C_SCENE_DIRECT_SUBVIEWPORT_CAPTURE_NOT_HISTORICAL_MP4_DECODE", self.capture)
        self.assertFalse(self.manifest["output"]["contains_mp4"])

    def test_22_colorimetry_is_not_invented(self):
        self.assertIn('"colorimetry":"UNDECLARED"', self.capture)
        self.assertIn("UNDECLARED", self.policy["acceptance_criteria"]["colorimetry"])

    def test_23_policy_and_manifest_remain_unarmed(self):
        self.assertFalse(self.policy["execution_authorized"])
        self.assertFalse(self.manifest["execution_authorized"])
        self.assertIn("DRAFT", self.policy["status"])
        self.assertIn("DRAFT", self.manifest["status"])

    def test_24_manifest_pins_runner_and_capture(self):
        self.assertEqual(self.manifest["python_runner"]["sha256"], sha(RUNNER_PATH))
        self.assertEqual(self.manifest["capture_script"]["sha256"], sha(CAPTURE_PATH))

    def test_25_manifest_and_policy_hash_link(self):
        self.assertEqual(self.policy["execution_manifest_sha256"], sha(MANIFEST_PATH))

    def test_26_manifest_pins_unarmed_authorization_template(self):
        self.assertFalse(self.template["execution_authorized"])
        self.assertEqual(self.manifest["authorization_template"]["sha256"], sha(AUTH_TEMPLATE_PATH))

    def test_27_policy_and_manifest_bind_exact_scope(self):
        self.assertEqual(self.policy["scope_id"], runner.SCOPE_ID)
        self.assertEqual(self.manifest["scope_id"], runner.SCOPE_ID)

    def test_28_authorization_scope_excludes_media(self):
        scope = self.template["scope"]
        for name in ("historical_mp4_decode", "ffmpeg", "ffprobe", "audio", "mux", "dispatch", "batch_id", "production_renderer", "smoke18", "e6_acceptance"):
            self.assertIs(scope[name], False)

    def test_29_path_guard_rejects_traversal(self):
        self.assertFalse(runner.safe_relative("../outside.txt"))
        self.assertFalse(runner.safe_relative("C:\\outside.txt"))
        self.assertFalse(runner.safe_relative("a//b"))
        self.assertTrue(runner.safe_relative("tools/c11d/example.py"))

    def test_30_storage_preflight_is_conservative(self):
        self.assertEqual(self.manifest["storage_preflight"]["minimum_free_gib"], 32)

    def test_31_godot_process_count_is_capped_at_three(self):
        self.assertEqual(self.manifest["execution_processes"]["godot_invocation_limit"], 3)
        self.assertEqual([x["id"] for x in self.manifest["execution_processes"]["invocations"]],
                         ["godot_import", "godot_script_check", "godot_capture"])

    def test_32_capture_uses_the_proven_windowed_gl_compatibility_mode(self):
        invocations = self.manifest["execution_processes"]["invocations"]
        self.assertIn("--headless", invocations[0]["argv"])
        check_argv = invocations[1]["argv"]
        self.assertIn("--headless", check_argv)
        self.assertIn("--check-only", check_argv)
        self.assertNotIn("--windowed", check_argv)
        capture_argv = invocations[2]["argv"]
        self.assertNotIn("--headless", capture_argv)
        self.assertIn("--display-driver", capture_argv)
        self.assertIn("windows", capture_argv)
        self.assertIn("--rendering-method", capture_argv)
        self.assertIn("gl_compatibility", capture_argv)
        self.assertIn("--audio-driver", capture_argv)
        self.assertIn("Dummy", capture_argv)
        self.assertIn("--windowed", capture_argv)
        self.assertIn("320x240", capture_argv)

    def test_33_capture_mode_is_bound_to_the_l4_launch_evidence(self):
        context = self.manifest["capture_render_context"]
        self.assertIs(context["headless_capture"], False)
        self.assertEqual(context["display_driver"], "windows")
        self.assertEqual(context["rendering_method"], "gl_compatibility")
        self.assertEqual(context["audio_driver"], "Dummy")
        self.assertEqual(context["resolution"], "320x240")
        self.assertEqual(context["provenance"]["launch_record_sha256"], "80970fd0f1c98681db0a622f1d0fabf39d723251768af797c7e47020daa41a4e")
        self.assertIn("MANIFEST_CAPTURE_RENDER_CONTEXT_PROVENANCE_MISMATCH", RUNNER_PATH.read_text(encoding="utf-8"))

    def test_34_exact_frame_zero_mismatch_fails_closed(self):
        self.assertIn("ACCEPTED_FRAME_ZERO_PIXEL_IDENTITY_NOT_REPRODUCED", RUNNER_PATH.read_text(encoding="utf-8"))

    def test_35_output_is_png_sequence_only(self):
        self.assertEqual(self.manifest["output"]["format"], "PNG image sequences; lossless still frames")
        self.assertFalse(self.manifest["output"]["contains_mp4"])
        self.assertFalse(self.manifest["output"]["contains_audio"])

    def test_36_no_git_state_access(self):
        source = RUNNER_PATH.read_text(encoding="utf-8").lower()
        self.assertNotIn("git status", source)
        self.assertNotIn("rev-parse", source)
        self.assertNotIn("subprocess.run([\"git\"", source)

    def test_37_installer_runs_only_new_v7_regressions(self):
        source = INSTALLER_PATH.read_text(encoding="utf-8")
        self.assertIn("$TestOutput = @(& $PythonExe -B -m unittest", source)
        self.assertIn("test_43_source_rgb24_is_explicitly_typed_as_packed_byte_array", source)
        self.assertIn("test_52_runbook_consent_matches_exact_manifest_consent", source)
        self.assertIn("$TestExit = $LASTEXITCODE", source)
        self.assertIn("$TestExit -ne 0", source)
        self.assertIn("Ran\\s+10\\s+tests?", source)

    def test_38_installer_summary_regex_contains_no_control_character(self):
        source = INSTALLER_PATH.read_text(encoding="utf-8")
        self.assertNotIn(chr(8), source)
        self.assertIn("[regex]::IsMatch($TestText, '(?m)^Ran\\s+10\\s+tests?(?:\\s+in\\s+\\S+)?\\s*$')", source)
        self.assertIn("[regex]::IsMatch($TestText, '(?m)^OK\\s*$')", source)

    def test_39_install_receipt_matches_v7_repair_location(self):
        source = INSTALLER_PATH.read_text(encoding="utf-8")
        self.assertIn("repair_v7/LSEQV7_REPAIR_RECEIPT.json", source)
        self.assertIn("targeted_tests = 'PASS_10_OF_10'", source)
        self.assertIn("LSEQV7_REPAIR_RECEIPT.json", source)

    def test_40_capture_script_pin_resolves_nested_manifest_object(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            rel = runner.CAPTURE_GD_REL
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            payload = b"pinned capture script fixture"
            target.write_bytes(payload)
            manifest = {"capture_script": {
                "path": rel,
                "sha256": hashlib.sha256(payload).hexdigest(),
                "bytes": len(payload),
            }}
            self.assertEqual(runner.resolve_capture_script(root, manifest), target)



    def test_41_installer_qimage_anchor_matches_runner_pin(self):
        installer = INSTALLER_PATH.read_text(encoding="utf-8")
        match = re.search(r"sha='([0-9a-f]{64})';bytes=(\d+);label='QIMAGE'", installer)
        self.assertIsNotNone(match, "QIMAGE_INSTALLER_ANCHOR_MISSING")
        self.assertEqual(match.group(1), runner.QIMAGE_SHA)
        self.assertEqual(int(match.group(2)), runner.QIMAGE_BYTES)

    def test_42_installer_uses_non_null_file_replace_backup(self):
        installer = INSTALLER_PATH.read_text(encoding="utf-8")
        self.assertIn('[IO.File]::Replace($temp, $Destination, $swapBackup)', installer)
        self.assertNotIn('[IO.File]::Replace($temp, $Destination, $null)', installer)
        self.assertIn('ATOMIC_IO_PREFLIGHT=PASS/6_OF_6', installer)

    def test_43_source_rgb24_is_explicitly_typed_as_packed_byte_array(self):
        self.assertIn("var source_rgb24: PackedByteArray = rgb_image.get_data()", self.capture)

    def test_44_rgb_image_duplicate_is_explicitly_typed_and_guarded(self):
        self.assertIn("var rgb_image: Image = image.duplicate() as Image", self.capture)
        self.assertIn("if rgb_image == null or rgb_image.is_empty():", self.capture)

    def test_45_manifest_has_import_parse_check_capture_order(self):
        calls = self.manifest["execution_processes"]["invocations"]
        self.assertEqual(self.manifest["execution_processes"]["godot_invocation_limit"], 3)
        self.assertEqual([x["id"] for x in calls], ["godot_import", "godot_script_check", "godot_capture"])
        check = calls[1]["argv"]
        self.assertIn("--headless", check)
        self.assertIn("--check-only", check)
        self.assertIn("--script", check)
        self.assertNotIn("--windowed", check)

    def test_46_runner_consumes_authorization_after_script_check(self):
        source = RUNNER_PATH.read_text(encoding="utf-8")
        script_pos = source.index('script_check = run_streamed(')
        consume_pos = source.index('marker = consume_authorization_once(root, auth, run_id)', script_pos)
        capture_pos = source.index('cap = run_streamed(capture_argv', consume_pos)
        self.assertLess(script_pos, consume_pos)
        self.assertLess(consume_pos, capture_pos)
        self.assertIn('GODOT_GDSCRIPT_PARSE_CHECK=PASS', source)

    def test_47_authorization_scope_and_consent_bind_three_process_contract(self):
        self.assertEqual(self.template["scope"]["godot_processes_max"], 3)
        self.assertEqual(runner.FINAL_CONSENT, self.manifest["one_shot_authorization"]["final_consent"])
        self.assertTrue(self.manifest["one_shot_authorization"]["preconsumption_preflight_retry_allowed"])
        self.assertEqual(self.manifest["one_shot_authorization"]["consumption_point"],
                         "AFTER_GODOT_IMPORT_AND_GDSCRIPT_PARSE_CHECK_BEFORE_CAPTURE")

    def test_48_manifest_pins_updated_gdscript_and_runner_bytes(self):
        self.assertEqual(self.manifest["capture_script"]["sha256"], sha(CAPTURE_PATH))
        self.assertEqual(self.manifest["capture_script"]["bytes"], CAPTURE_PATH.stat().st_size)
        self.assertEqual(self.manifest["python_runner"]["sha256"], sha(RUNNER_PATH))
        self.assertEqual(self.manifest["python_runner"]["bytes"], RUNNER_PATH.stat().st_size)


    def test_49_approval_gate_binds_three_process_parse_preflight(self):
        gate_path = PACKAGE_ROOT / "payload/tools/c11d/d9/APPROVE_C11E_E6_LOOP_FULL_TIMEBASE_SEQUENCE_V1.ps1"
        source = gate_path.read_text(encoding="utf-8")
        self.assertIn("APPROVAL_GODOT_PROCESS_LIMIT_MISMATCH", source)
        self.assertIn("godot_import,godot_script_check,godot_capture", source)
        self.assertIn("GODOT<=3_IMPORT+PARSE_CHECK+CAPTURE", source)
        self.assertIn("$ParentPath = $Parent", source)



    def test_50_package_manifest_preimage_sha256_values_are_64_lowercase_hex(self):
        package_manifest = read_json(PACKAGE_ROOT / "PACKAGE_MANIFEST.json")
        replacements = [x for x in package_manifest["payload"] if x.get("operation") == "REPLACE_EXACT"]
        self.assertEqual(len(replacements), 9)
        for item in replacements:
            self.assertRegex(item["expected_preimage_sha256"], r"^[0-9a-f]{64}$", item["path"])
        manifest_item = next(x for x in replacements if x["path"].endswith("C11E_E6_LOOP_FULL_TIMEBASE_EXECUTION_MANIFEST_DRAFT_V1.json"))
        self.assertEqual(manifest_item["expected_preimage_sha256"], "834cf1608d3709ae3492b26a7c43f7fde888804504a0a0c4bd5a9ec0a76ae9e0")

    def test_51_installer_validates_digest_width_before_any_preimage_comparison(self):
        installer = INSTALLER_PATH.read_text(encoding="utf-8-sig")
        self.assertIn("PACKAGE_DIGEST_WIDTH_PREFLIGHT", installer)
        self.assertIn("^[0-9a-f]{64}$", installer)
        self.assertLess(installer.index("PACKAGE_DIGEST_WIDTH_PREFLIGHT"), installer.index("Assert-Pinned $rel"))

    def test_52_runbook_consent_matches_exact_manifest_consent(self):
        runbook_path = PACKAGE_ROOT / "payload/docs/current/e/C11E_E6_LOOP_FULL_TIMEBASE_SEQUENCE_V8_RUNBOOK.md"
        runbook = runbook_path.read_text(encoding="utf-8")
        expected = self.manifest["one_shot_authorization"]["final_consent"]
        self.assertEqual(runner.FINAL_CONSENT, expected)
        self.assertIn(expected, runbook)


    def test_53_package_manifest_declares_exact_payload_operation_cardinality(self):
        package_manifest = read_json(PACKAGE_ROOT / "PACKAGE_MANIFEST.json")
        self.assertEqual(package_manifest["payload_count"], 29)
        self.assertEqual(len(package_manifest["payload"]), 29)
        operations = [x["operation"] for x in package_manifest["payload"]]
        self.assertEqual(operations.count("REPLACE_EXACT"), 9)
        self.assertEqual(operations.count("ADD_ONLY"), 20)
        self.assertEqual(package_manifest["operation_counts"], {"REPLACE_EXACT": 9, "ADD_ONLY": 20})

    def test_54_package_root_and_member_inventory_are_nonduplicated(self):
        package_manifest = read_json(PACKAGE_ROOT / "PACKAGE_MANIFEST.json")
        self.assertEqual([x["path"] for x in package_manifest["root_files"]], ["I.ps1", "README.md"])
        expected = {"PACKAGE_MANIFEST.json", "PACKAGE_MANIFEST.json.sha256", "I.ps1", "README.md"}
        expected.update("payload/" + x["path"] for x in package_manifest["payload"])
        actual = set()
        for path in PACKAGE_ROOT.rglob("*"):
            if path.is_file(): actual.add(path.relative_to(PACKAGE_ROOT).as_posix())
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 33)

    def test_55_installer_count_guards_match_package_manifest(self):
        installer = INSTALLER_PATH.read_text(encoding="utf-8-sig")
        self.assertIn("$DigestPayloadCount -ne 29", installer)
        self.assertIn("$ReplacementPlan.Count -ne 9 -or $AddPlan.Count -ne 20", installer)
        self.assertIn("$ExpectedFiles.Count -ne 33", installer)
        self.assertIn("TARGETED_REGRESSION_TESTS=PASS/13_OF_13", installer)
        self.assertIn("PACKAGE_PAYLOAD=PASS/29; PACKAGE_ROOT=PASS/2; PACKAGE_MEMBERS=PASS/33", installer)
        self.assertIn("LSEQV8_REPAIR=PASS", installer)


if __name__ == "__main__":
    unittest.main(verbosity=2)
