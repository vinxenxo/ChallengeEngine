from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
import unittest

CANDIDATE_ROOT = Path(__file__).resolve().parents[3]
REPL = CANDIDATE_ROOT / "replacements" / "c11c-suite" / "c11c-producer"
PAYLOAD = CANDIDATE_ROOT / "payload"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CoordinatedE1ViewportIntegrationV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.service = REPL / "c11e_production_service.py"
        cls.gui = REPL / "main.py"
        cls.cli = REPL / "c11e_production_cli.py"
        cls.helper = PAYLOAD / "tools/c11d/e6/c11de_challenge_viewport_e1_process_owner_v2.py"
        cls.materializer = PAYLOAD / "tools/c11d/e6/c11de_challenge_viewport_r43_materializer_v1.py"
        cls.cache = PAYLOAD / "tools/c11d/e6/c11de_godot_project_cache_redirect_v2.py"
        cls.service_text = read(cls.service)
        cls.gui_text = read(cls.gui)
        cls.cli_text = read(cls.cli)
        cls.helper_text = read(cls.helper)
        cls.materializer_text = read(cls.materializer)
        cls.cache_text = read(cls.cache)

    def test_all_replacement_and_helper_sources_parse_without_execution(self):
        for path in (self.service, self.gui, self.cli, self.helper, self.materializer, self.cache):
            ast.parse(read(path), filename=str(path))

    def test_e1_service_is_the_only_public_execution_entry(self):
        self.assertIn("def execute_challenge_viewport_batch(", self.service_text)
        block = self.service_text.split("def execute_challenge_viewport_batch(", 1)[1]
        self.assertIn("process_owner.execute_batch(root, descriptor_path", block)
        self.assertIn("CHALLENGE_VIEWPORT_PROCESS_OWNER_SHA256", self.service_text)
        self.assertIn("E1_SERVICE_ONLY", self.service_text)
        self.assertNotIn("subprocess.Popen", self.service_text)

    def test_r43_historical_intents_are_privately_validated_without_resigning(self):
        block = self.service_text.split("def execute_challenge_viewport_batch(", 1)[1]
        self.assertIn('_validate_c11e_production_intent_with_expected_version(', block)
        self.assertIn('expected_service_version="0.4.0-E4C"', block)
        self.assertIn('legacy_service_version": "0.4.0-E4C"', self.service_text)
        self.assertNotIn('intent["intent_sha256"] =', block)
        self.assertNotIn('write_text(', block)
        self.assertIn("R4.3 descriptor receipt/sidecar provenance mismatch", block)

    def test_challenge_envelope_uses_c11e_contract_not_generic_d9_adapter(self):
        block = self.service_text.split("def prepare_challenge_viewport_binding_from_r43_v1(", 1)[1].split("def prepare_challenge_viewport_batch_from_r43(", 1)[0]
        self.assertIn("materializer._validate_challenge_envelope", block)
        self.assertIn("C11E_CHALLENGE_ENVELOPE_CONTRACT_NOT_D9_10_GENERIC_ADAPTER", block)
        self.assertIn('"required_visible_fields": ["title", "subtitle", "call_to_action"]', block)
        self.assertIn('"required_blocked_fields": ["player_name", "challenge_label"]', block)
        self.assertNotIn("prepare_d9_d_only_adapter_envelope", block)

    def test_e1_prepare_only_reuses_six_r43_rows_and_creates_no_authorization(self):
        block = self.service_text.split("def prepare_challenge_viewport_batch_from_r43(", 1)[1].split("def execute_challenge_viewport_batch(", 1)[0]
        self.assertIn("verify_r43_source_set", block)
        self.assertIn("prepare_challenge_viewport_binding_from_r43_v1", block)
        self.assertIn("write_prepared_batch_descriptor", block)
        self.assertIn('"runtime_authorization_created": False', block)
        self.assertIn('"d4_8_resolution_created": False', block)
        self.assertIn('"runtime_invoked": False', block)
        self.assertIn('"project_cache_redirect_created": False', block)
        self.assertIn('"media_created": False', block)

    def test_gui_worker_delegates_to_e1_and_does_not_create_process(self):
        block = self.gui_text.split("class ChallengeViewportBatchWorker", 1)[1].split("def _load_universal_producer_module", 1)[0]
        self.assertIn("QThread", self.gui_text[:self.gui_text.index("class ChallengeViewportBatchWorker")])
        self.assertIn("E1_SERVICE.execute_challenge_viewport_batch", block)
        self.assertNotIn("QProcess", block)
        self.assertNotIn("subprocess", block)
        self.assertIn("_select_and_run_challenge_viewport_batch", self.gui_text)

    def test_gui_close_is_blocked_while_e1_viewport_worker_is_running(self):
        self.assertIn("def closeEvent(self, event)", self.gui_text)
        block = self.gui_text.split("def closeEvent(self, event)", 1)[1].split("def _run_challenge_job(self)", 1)[0]
        self.assertIn("worker.isRunning()", block)
        self.assertIn("event.ignore()", block)
        self.assertIn("super().closeEvent(event)", block)

    def test_gui_blocks_legacy_moviemaker_for_all_six_smoke18_selectors(self):
        block = self.gui_text.split("def _run_challenge_job(self)", 1)[1].split("def _run_content_job(self)", 1)[0]
        for selector in ("CHALLENGE_001", "CHALLENGE_002", "CHALLENGE_004", "CHALLENGE_005", "CHALLENGE_006", "CHALLENGE_007"):
            self.assertIn(selector, block)
        guard = block.index("Los seis selectores Smoke18 están bloqueados")
        movie = block.index("run_c11c_challenge_production.ps1")
        self.assertLess(block.index("if recipe.challenge_id"), guard)
        self.assertLess(guard, movie)

    def test_cli_prepare_only_path_calls_e1_and_never_spawns(self):
        self.assertIn('parser.add_argument("--prepare-challenge-viewport-batch-from-r43"', self.cli_text)
        self.assertIn("E1_SERVICE.prepare_challenge_viewport_batch_from_r43", self.cli_text)
        block = self.cli_text.split("if args.prepare_challenge_viewport_batch_from_r43:", 1)[1].split("if args.execute_challenge_viewport_batch:", 1)[0]
        self.assertIn("--batch-output-directory", block)
        self.assertIn("--binding-output-directory", block)
        self.assertIn("--cache-transaction-root", block)
        self.assertNotIn("subprocess", block)
        self.assertNotIn("Popen", block)
        self.assertNotIn("runtime_authorized = True", block)

    def test_cli_runtime_path_calls_e1_only(self):
        block = self.cli_text.split("if args.execute_challenge_viewport_batch:", 1)[1].split("if not args.request:", 1)[0]
        self.assertIn("E1_SERVICE.execute_challenge_viewport_batch", block)
        self.assertNotIn("Popen", block)
        self.assertNotIn("subprocess.Popen", self.cli_text)

    def test_only_internal_e1_helper_calls_popen(self):
        self.assertEqual(self.helper_text.count("subprocess.Popen"), 1)
        self.assertIn("_load_challenge_viewport_process_owner", self.service_text)
        self.assertNotIn("subprocess.Popen", self.service_text)
        self.assertNotIn("subprocess.Popen", self.gui_text)
        self.assertNotIn("subprocess.Popen", self.cli_text)

    def test_process_owner_uses_interprocess_lock_sequential_loop_and_poisoning(self):
        self.assertIn("msvcrt.locking", self.helper_text)
        self.assertIn("fcntl.flock", self.helper_text)
        self.assertIn("with _lock_factory(lock_path) as process_lock", self.helper_text)
        self.assertIn("canonical_project_lock_path(root)", self.helper_text)
        self.assertIn("for index, (job, child) in enumerate(zip(jobs, child_evidence, strict=True))", self.helper_text)
        self.assertIn('"max_concurrent_godot_processes": 1', self.helper_text)
        self.assertIn("POISONED:", self.helper_text)
        self.assertIn("BATCH_ONE_SHOT_ALREADY_CONSUMED_OR_RECEIPTED", self.helper_text)

    def test_cache_redirection_is_journaled_and_restore_is_byte_identical(self):
        self.assertIn("class CacheRedirectTransaction", self.cache_text)
        self.assertIn("_write_json_exclusive", self.cache_text)
        self.assertIn("self._write_state(", self.cache_text)
        self.assertIn("ORIGINAL_CACHE_BACKUP_CHANGED_BEFORE_RESTORE", self.cache_text)
        self.assertIn("PROJECT_IMPORT_SIDECARS_CHANGED_DURING_GODOT_RUNTIME", self.cache_text)
        self.assertIn("POISONED.json", self.cache_text)
        self.assertIn("_pid_is_alive", self.cache_text)

    def test_r43_materializer_binds_receipt_sidecars_and_exact_row_inventory(self):
        self.assertIn("R4_3_SMOKE18_CHALLENGE_PREPARE_ONLY_RECEIPT_V1.json", self.materializer_text)
        self.assertIn("R43_SIDECAR_SHA256", self.materializer_text)
        self.assertIn("R43_ROW_PAYLOAD_INVENTORY_MISMATCH", self.materializer_text)
        self.assertIn("_validate_challenge_intent", self.materializer_text)
        self.assertIn("_validate_challenge_envelope", self.materializer_text)

    def test_runtime_source_pin_catalog_and_descriptor_template_match(self):
        module = ast.parse(self.helper_text)
        pins = None
        for node in module.body:
            if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "CAPTURE_RUNTIME_SOURCE_PINS" for target in node.targets):
                pins = ast.literal_eval(node.value)
                break
        self.assertIsInstance(pins, dict)
        template_path = PAYLOAD / "definitions/c11d/test_only/C11DE_E1_CHALLENGE_VIEWPORT_BATCH_DESCRIPTOR_TEMPLATE_V2.json"
        descriptor_template = json.loads(template_path.read_text(encoding="utf-8"))
        self.assertEqual(descriptor_template.get("capture_source_pins"), pins)
        self.assertEqual(len(pins), 37)
        self.assertEqual(descriptor_template.get("status"), "PREPARED_E1_NOT_DISPATCHED")
        self.assertEqual(descriptor_template.get("schema"), "C11DE-E1-CHALLENGE-VIEWPORT-BATCH-DESCRIPTOR-V2")
        self.assertFalse(descriptor_template.get("governance", {}).get("runtime_authorized"))
        self.assertFalse(descriptor_template.get("governance", {}).get("dispatch_authorized"))

    def test_runtime_and_d48_templates_are_not_authorizations(self):
        runtime_template = json.loads((PAYLOAD / "definitions/c11d/test_only/C11DE_CHALLENGE_VIEWPORT_BATCH_RUNTIME_AUTHORIZATION_TEMPLATE_V1.json").read_text(encoding="utf-8"))
        d48_template = json.loads((PAYLOAD / "definitions/c11d/test_only/C11DE_CHALLENGE_VIEWPORT_D4_8_TEST_ONLY_RESOLUTION_TEMPLATE_V1.json").read_text(encoding="utf-8"))
        self.assertEqual(runtime_template.get("status"), "TEMPLATE_NOT_AUTHORIZED")
        self.assertIs(runtime_template.get("runtime_authorized"), False)
        self.assertIs(runtime_template.get("dispatch_authorized"), False)
        self.assertEqual(d48_template.get("status"), "DRAFT_NOT_APPROVED")
        self.assertIs(d48_template.get("cache_redirect_authorized"), False)
        self.assertIs(d48_template.get("project_reparse_point_authorized"), False)
        self.assertEqual(d48_template.get("release_authority"), "NONE")

    def test_no_forbidden_media_or_moviewriter_arguments(self):
        self.assertIn('"--write-movie"', self.helper_text)
        self.assertIn('"--audio-output"', self.helper_text)
        self.assertIn('"--headless"', self.helper_text)
        self.assertIn('"ffmpeg"', self.helper_text)
        self.assertIn('"ffprobe"', self.helper_text)
        self.assertNotIn('--write-movie", str(godot)', self.helper_text)


if __name__ == "__main__":
    unittest.main()
