from __future__ import annotations

import ast
import json
import sys
import tempfile
import unittest
from unittest import mock
from subprocess import TimeoutExpired
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.c11e.g3_cli_plan_readback_v1 import FAMILIES, D48_POLICY_SHA256, EXPECTED_G3_TEST_COUNT, make_request, run_process, validate_cli_pair, atomic_write_receipt, acquire_one_shot_lock, ensure_external_temp, validate_delivery_provenance, resolve_project_relative_file, validate_hydration_v2_state

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_fixture(family: str, suffix: str):
    return json.loads((FIXTURES / f"{family}.{suffix}.json").read_text(encoding="utf-8"))


class G3PackageIntegrityContractTests(unittest.TestCase):
    def test_package_manifest_self_test_count_matches_suite(self):
        tree = ast.parse((ROOT / "tests/c11e/test_g3_cli_plan_readback_v1.py").read_text(encoding="utf-8"))
        actual_count = sum(
            1 for node in tree.body if isinstance(node, ast.ClassDef)
            for member in node.body if isinstance(member, ast.FunctionDef) and member.name.startswith("test_")
        )
        self.assertEqual(EXPECTED_G3_TEST_COUNT, actual_count)
        # The archive manifest is present during installation preflight but intentionally
        # remains package-staging metadata, not one of the 22 active-checkout destinations.
        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if manifest_path.is_file():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest.get("self_test_count"), actual_count)

    def test_cli_pair_invocation_contract_uses_plan_only_entrypoints(self):
        runner = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        self.assertIn('d9_argv = [sys.executable, "-B", str(d9_cli), "--request", str(request_path), "--output", str(d9_path)]', runner)
        self.assertIn('e1_argv = [sys.executable, "-B", str(e1_cli), "--request", str(request_path), "--origin", "CLI", "--output", str(e1_path)]', runner)
        self.assertNotIn("--execute-drill-av", runner)
        self.assertNotIn('"--execute"', runner)

    def test_installer_test_logs_stay_outside_immutable_package_staging(self):
        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if not manifest_path.is_file():
            return  # Manifest/installer are package-staging metadata, not active-checkout postimages.
        installer_path = ROOT / "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1"
        self.assertTrue(installer_path.is_file(), "package manifest requires the staged installer")
        installer = installer_path.read_text(encoding="utf-8")
        self.assertIn("$installerLogRoot = Split-Path -Parent $PackageRoot", installer)
        self.assertIn("'G3_TEST_DIRECT' $installerLogRoot", installer)
        self.assertIn("'G3_TEST_DISCOVER' $installerLogRoot", installer)
        self.assertIn("'G3_ACTIVE_PREFLIGHT' $installerLogRoot", installer)
        self.assertNotIn("'G3_TEST_DIRECT' $PackageRoot", installer)
        self.assertNotIn("'G3_TEST_DISCOVER' $PackageRoot", installer)

    def test_d48_policy_pin_is_64_hex_and_matches_runner_and_authority_docs(self):
        import re

        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if manifest_path.is_file():
            installer_path = ROOT / "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1"
            self.assertTrue(installer_path.is_file(), "package staging manifest requires its installer")
            installer = installer_path.read_text(encoding="utf-8")
            assignments = re.findall(r"(?m)^\$ExpectedD48Policy\s*=\s*'([^']*)'\s*$", installer)
            self.assertEqual(len(assignments), 1, "installer must declare exactly one D4.8 policy pin")
            installer_pin = assignments[0]
            self.assertRegex(installer_pin, r"^[0-9a-f]{64}$")
            self.assertEqual(installer_pin, D48_POLICY_SHA256)

        runner = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        self.assertIn(f'D48_POLICY_SHA256 = "{D48_POLICY_SHA256}"', runner)

        authority_paths = (
            ROOT / "docs/current/e/C11E_CURRENT_AUTHORITY_20261127_V240.md",
            ROOT / "docs/current/e/C11E_E6_PHASE_LEDGER_20261127_V50.md",
            ROOT / "docs/current/e/C11E_MASTER_HANDOVER_20261127_V40.md",
        )
        for path in authority_paths:
            with self.subTest(path=path.name):
                self.assertIn(D48_POLICY_SHA256, path.read_text(encoding="utf-8"))


    def test_installer_manifest_rows_require_lowercase_sha256_and_bounded_positive_bytes(self):
        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if not manifest_path.is_file():
            self.skipTest("Package-only installer metadata is absent from the active-checkout install set.")
        installer = (ROOT / "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1").read_text(encoding="utf-8")
        self.assertIn("$rowSha -cnotmatch '^[0-9a-f]{64}$'", installer)
        self.assertIn("$rowBytes -le 0 -or $rowBytes -gt 5242880", installer)
        self.assertIn("$rowBytes)", installer)

    def test_runner_receipt_encodes_exact_execution_authority_boundaries(self):
        runner = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        for required in (
            '"d4_8": "BLOCKED"',
            '"e1": "PREPARE_ONLY"',
            '"d9_10": "PREPARE_ONLY"',
            '"renderer": "OFF"',
            '"dispatch": False',
            '"media_created": False',
            '"release_authority": "NONE"',
        ):
            with self.subTest(required=required):
                self.assertIn(required, runner)

    def test_installer_manifest_allowlist_is_exactly_twenty_two_destinations(self):
        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if not manifest_path.is_file():
            self.skipTest("Package manifest is not installed in the active-checkout snapshot.")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        installer = (ROOT / "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1").read_text(encoding="utf-8")
        block = installer.split("$expectedInstallPaths = @(", 1)[1].split("\n)", 1)[0]
        allowlist = [line.strip().strip(",").strip("'") for line in block.splitlines() if line.strip()]
        manifest_paths = [row["path"] for row in manifest["files"]]
        install_paths = [path for path in manifest_paths if path not in {"README.md", "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1"}]
        self.assertEqual(len(allowlist), 22)
        self.assertEqual(len(set(allowlist)), 22)
        self.assertEqual(set(allowlist), set(install_paths))


    def test_active_read_only_preflight_precedes_add_only_transaction(self):
        manifest_path = ROOT / "PACKAGE_MANIFEST.json"
        if not manifest_path.is_file():
            self.skipTest("Installer source is package-only and not an active-checkout postimage.")
        installer = (ROOT / "INSTALL_G3_CLI_PLAN_READBACK_V1.ps1").read_text(encoding="utf-8")
        preflight_at = installer.index("$preflight = Invoke-Captured")
        transaction_at = installer.index("# ADD_ONLY write transaction")
        self.assertLess(preflight_at, transaction_at)
        self.assertIn("'--preflight-only'", installer)
        self.assertIn("G3_ACTIVE_PREFLIGHT=SKIPPED/ISOLATED_REHEARSAL_ONLY; CLI_PROCESSES=0", installer)


class G3RequestContractTests(unittest.TestCase):
    def test_request_schema_is_exact_and_unambiguous(self):
        request = make_request("challenge", "TEST_20261127_ABCDEF01")
        self.assertEqual(request.get("schema"), "C11-D-D9.9-UNIVERSAL-PRODUCER-REQUEST-V1")
        self.assertEqual(request.get("schema_version"), "1.0")

    def test_challenge_uses_current_canonical_family_key(self):
        request = make_request("challenge", "TEST_20261127_ABCDEF01")
        self.assertEqual(request["selection"]["family_id"], "key")
        self.assertEqual(request["selection"]["variant_id"], "CHALLENGE_001")
        self.assertFalse(request["personalization_enabled"])
        self.assertEqual(request["editorial_profile"], {})

    def test_loop_uses_canonical_family_identifier(self):
        request = make_request("loop", "TEST_20261127_ABCDEF01")
        self.assertEqual(request["selection"]["family_id"], "c11c_fractal_bloom_v1")
        self.assertEqual(request["selection"]["subtype_id"], "radial_bloom")

    def test_drill_uses_tracking_tier_2(self):
        request = make_request("drill", "TEST_20261127_ABCDEF01")
        self.assertEqual(request["selection"]["family_id"], "tracking")
        self.assertEqual(request["selection"]["variant_id"], "tier-2")

    def test_gameplay_and_music_seeds_are_distinct_for_all_families(self):
        for family, spec in FAMILIES.items():
            with self.subTest(family=family):
                self.assertNotEqual(spec["seed"], spec["music_seed"])


class G3ReadbackValidationTests(unittest.TestCase):
    def validate(self, family: str, d9=None, e1=None, request=None):
        req = request or load_fixture(family, "request")
        d9_data = d9 or load_fixture(family, "d9")
        e1_data = e1 or load_fixture(family, "e1")
        with tempfile.TemporaryDirectory() as temp:
            planned = Path(temp) / "must_not_be_created"
            result = validate_cli_pair(family, req, d9_data, e1_data, planned)
            self.assertFalse(planned.exists())
            return result

    def test_challenge_snapshot_pair_validates(self):
        result = self.validate("challenge")
        self.assertEqual(result["request_origin"], "CLI")
        self.assertEqual(result["family_contract"]["music_profile"], "challenge_8bit_v1")

    def test_loop_snapshot_pair_validates(self):
        result = self.validate("loop")
        self.assertEqual(result["family_contract"]["native_music_profile"], "ORGANIC_BLOOM")
        self.assertEqual(result["family_contract"]["layout"], "720x1280@30; identity/no resampling")

    def test_drill_snapshot_pair_validates(self):
        result = self.validate("drill")
        self.assertEqual(result["family_contract"]["music_profile"], "FLOWING_VECTOR")
        self.assertTrue(result["family_contract"]["native_end_cta_authoritative"])

    def test_rejects_d9_e1_request_hash_divergence(self):
        e1 = load_fixture("loop", "e1")
        e1["intent"]["identity"]["request_hash"] = "0" * 64
        with self.assertRaisesRegex(RuntimeError, "D9_E1_IDENTITY_DIVERGENCE"):
            self.validate("loop", e1=e1)

    def test_rejects_e1_media_side_effect(self):
        e1 = load_fixture("drill", "e1")
        e1["intent"]["execution_boundary"]["media_created"] = True
        with self.assertRaisesRegex(RuntimeError, "E1_EXECUTION_BOUNDARY_MISMATCH"):
            self.validate("drill", e1=e1)

    def test_rejects_mode_divergence_and_batch_id_side_effects(self):
        # All four mode-bearing layers must agree with the family contract.
        d9 = load_fixture("loop", "d9")
        d9["plan"]["mode"] = "REVIEW"
        with self.assertRaisesRegex(RuntimeError, "MODE_BINDING_MISMATCH:loop"):
            self.validate("loop", d9=d9)

        d9 = load_fixture("drill", "d9")
        d9["canonical_request"]["mode"] = "REVIEW"
        with self.assertRaisesRegex(RuntimeError, "MODE_BINDING_MISMATCH:drill"):
            self.validate("drill", d9=d9)

        e1 = load_fixture("challenge", "e1")
        e1["intent"]["request"]["mode"] = "PRODUCTION"
        with self.assertRaisesRegex(RuntimeError, "MODE_BINDING_MISMATCH:challenge"):
            self.validate("challenge", e1=e1)

        for family, stream in (("loop", "d9"), ("drill", "e1")):
            with self.subTest(family=family, stream=stream):
                d9 = load_fixture(family, "d9")
                e1 = load_fixture(family, "e1")
                target = d9 if stream == "d9" else e1
                target["new_batch_id_consumed"] = True
                with self.assertRaisesRegex(RuntimeError, f"SIDE_EFFECT_FLAG_NOT_FALSE:{stream.upper()}:{family}:new_batch_id_consumed"):
                    self.validate(family, d9=d9, e1=e1)

        d9 = load_fixture("challenge", "d9")
        d9["renderer_activation"] = "false"  # A string is not a boolean false and must fail closed.
        with self.assertRaisesRegex(RuntimeError, "SIDE_EFFECT_FLAG_NOT_FALSE:D9:challenge:renderer_activation"):
            self.validate("challenge", d9=d9)

        d9 = load_fixture("challenge", "d9")
        d9["batch_id"] = "UNEXPECTED_G3_BATCH"
        with self.assertRaisesRegex(RuntimeError, "UNEXPECTED_IDENTITY_VALUE:D9:challenge:batch_id"):
            self.validate("challenge", d9=d9)

    def test_rejects_personalization_enabled(self):
        d9 = load_fixture("challenge", "d9")
        d9["canonical_request"]["personalization_enabled"] = True
        with self.assertRaisesRegex(RuntimeError, "REQUEST_GOVERNANCE_MISMATCH"):
            self.validate("challenge", d9=d9)

    def test_rejects_production_root_creation(self):
        d9 = load_fixture("challenge", "d9")
        e1 = load_fixture("challenge", "e1")
        with tempfile.TemporaryDirectory() as temp:
            planned = Path(temp) / "created"
            planned.mkdir()
            with self.assertRaisesRegex(RuntimeError, "PLANNED_PRODUCTION_ROOT_WAS_CREATED"):
                validate_cli_pair("challenge", load_fixture("challenge", "request"), d9, e1, planned)

    def test_runner_contains_no_drill_execution_switch(self):
        source = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        self.assertNotIn("--execute-drill-av", source)


class G3ProcessAndReceiptTests(unittest.TestCase):
    def test_timeout_preserves_both_partial_streams(self):
        with mock.patch("tools.c11e.g3_cli_plan_readback_v1.subprocess.run", side_effect=TimeoutExpired(["fake"], 1, output=b"out-partial", stderr=b"err-partial")):
            result = run_process(["fake"], Path.cwd(), 1)
        self.assertEqual(result["exit_code"], 124)
        self.assertTrue(result["timed_out"])
        self.assertEqual(result["stdout"], "out-partial")
        self.assertEqual(result["stderr"], "err-partial")


    def test_windows_temp_refuses_reparse_localappdata_before_creation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "checkout"
            root.mkdir()
            with mock.patch("tools.c11e.g3_cli_plan_readback_v1.os.name", "nt"), \
                 mock.patch.dict("tools.c11e.g3_cli_plan_readback_v1.os.environ", {"LOCALAPPDATA": str(root)}, clear=False), \
                 mock.patch("tools.c11e.g3_cli_plan_readback_v1.has_reparse_component", return_value=True):
                with self.assertRaisesRegex(RuntimeError, "LOCALAPPDATA_REPARSE_POINT_REJECTED"):
                    ensure_external_temp(root, "TEST_ABCDEF01")
                self.assertFalse((root / "Temp").exists())

    def test_receipt_and_sidecar_are_written_as_matching_pair(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receipt, digest = atomic_write_receipt(root, {"schema": "TEST", "status": "PASS"})
            sidecar = Path(str(receipt) + ".sha256")
            self.assertTrue(receipt.is_file())
            self.assertEqual(sidecar.read_text(encoding="ascii").strip(), f"{digest}  {receipt.name}")
            self.assertFalse(Path(str(receipt) + ".tmp").exists())
            self.assertFalse(Path(str(sidecar) + ".tmp").exists())

    def test_one_shot_lock_rejects_second_run(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            lock = acquire_one_shot_lock(base, "TEST_20261127_ABCDEF01")
            self.assertTrue(lock.is_file())
            with self.assertRaisesRegex(RuntimeError, "G3_ONE_SHOT_LOCK_ALREADY_EXISTS_REVIEW_REQUIRED"):
                acquire_one_shot_lock(base, "TEST_20261127_ABCDEF02")

    def test_preflight_rejects_persistent_one_shot_lock(self):
        from tools.c11e.g3_cli_plan_readback_v1 import verify_g3_not_previously_run
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = root / "artifacts/tests/c11e/g3_cli_plan_readbacks"
            base.mkdir(parents=True)
            (base / "G3_CLI_PLAN_READBACK.ONE_SHOT.lock").write_text("CONSUMED\n", encoding="ascii")
            with self.assertRaisesRegex(RuntimeError, "G3_ONE_SHOT_LOCK_ALREADY_EXISTS_REVIEW_REQUIRED"):
                verify_g3_not_previously_run(root)

    def test_preflight_rejects_orphan_run_directory_without_receipt(self):
        from tools.c11e.g3_cli_plan_readback_v1 import verify_g3_not_previously_run
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = root / "artifacts/tests/c11e/g3_cli_plan_readbacks"
            (base / "G3CLI_ORPHANED_RUN").mkdir(parents=True)
            with self.assertRaisesRegex(RuntimeError, "G3_PRIOR_RUN_DIRECTORY_EXISTS_REVIEW_REQUIRED"):
                verify_g3_not_previously_run(root)

    def test_runner_does_not_offer_any_execution_mode(self):
        source = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        self.assertNotIn("--execute-drill-av", source)
        self.assertNotIn("--execute", source)
        self.assertIn("--preflight-only", source)

    def test_e4c_receipt_path_rejects_absolute_traversal_and_backslash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaisesRegex(RuntimeError, "NONCANONICAL_RELATIVE_EVIDENCE_PATH"):
                resolve_project_relative_file(root, "../outside.json", "E4C")
            with self.assertRaisesRegex(RuntimeError, "NONCANONICAL_RELATIVE_EVIDENCE_PATH"):
                resolve_project_relative_file(root, r"artifacts\outside.json", "E4C")
            with self.assertRaisesRegex(RuntimeError, "NONCANONICAL_RELATIVE_EVIDENCE_PATH"):
                resolve_project_relative_file(root, "/absolute/outside.json", "E4C")

    def test_delivery_provenance_requires_two_lowercase_sha256_pins(self):
        accepted = validate_delivery_provenance("a" * 64, "b" * 64)
        self.assertEqual(accepted["package_zip_sha256"], "a" * 64)
        with self.assertRaisesRegex(RuntimeError, "G3_DELIVERY_PROVENANCE_INVALID:PACKAGE_ZIP"):
            validate_delivery_provenance("not-a-hash", "b" * 64)
        with self.assertRaisesRegex(RuntimeError, "G3_DELIVERY_PROVENANCE_INVALID:LAUNCHER"):
            validate_delivery_provenance("a" * 64, "B" * 64)

    def test_g0_receipt_identity_is_pinned(self):
        source = (ROOT / "tools/c11e/g3_cli_plan_readback_v1.py").read_text(encoding="utf-8")
        self.assertIn("a5fe6f52ae25e0df94ddc745ff3b5e1a76e74f2c48c3d61da62c7f716c39b1f4", source)
        self.assertIn("PASS_CURRENT_ACTIVE_LINEAGE_REHASHED", source)


class G3HydrationNoWaiverTests(unittest.TestCase):
    def hydration_fixture(self):
        from tools.c11e.g3_cli_plan_readback_v1 import SOURCE_PINS
        old = {
            "tools/c11d/d9/universal_editorial_model.py": "5c575be1942ba0613d66579d14db5cf9d7786e7062dfb001bd7be8a2e9c18ae5",
            "c11c-suite/c11c-producer/c11e_production_service.py": "348997e575d985fe153a4f433f089c5f205be5d4d8f3853baf07be917a134951",
        }
        return {
            "schema": "C11E-E6-REUSE-EVIDENCE-HYDRATION-REPORT-V2",
            "status": "BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE",
            "check_count": 1803, "passed_checks": 1801, "failed_checks": 2,
            "failure_categories": {"historical_source_pin_divergence": 2},
            "checks": [
                {"status": "HISTORICAL_SOURCE_PIN_DIVERGENCE", "disposition": "REQUIRES_READ_ONLY_SOURCE_DRIFT_ADJUDICATION_NO_AUTO_WAIVER", "path": path, "expected_sha256": digest, "actual_sha256": SOURCE_PINS[path]}
                for path, digest in old.items()
            ],
        }

    def test_hydration_v2_preserves_exact_two_ch004_no_auto_waivers(self):
        result = validate_hydration_v2_state(self.hydration_fixture())
        self.assertEqual(result["overall_hydration_status"], "BLOCKED_E6_REUSE_EVIDENCE_INCOMPLETE")
        self.assertEqual((result["passed"], result["total"], result["historical_divergences"]), (1801, 1803, 2))
        self.assertTrue(result["no_auto_waiver"])

    def test_hydration_v2_rejects_global_pass_or_waiver(self):
        report = self.hydration_fixture()
        report["status"] = "PASS"
        with self.assertRaisesRegex(RuntimeError, "HYDRATION_V2_STATUS_MISMATCH"):
            validate_hydration_v2_state(report)
        report = self.hydration_fixture()
        report["checks"][0]["disposition"] = "WAIVED"
        with self.assertRaisesRegex(RuntimeError, "HYDRATION_V2_NO_AUTO_WAIVER_GUARD_MISMATCH"):
            validate_hydration_v2_state(report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
