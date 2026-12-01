from __future__ import annotations

import ast
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

def _find_project_root(start: Path) -> Path:
    for parent in start.resolve().parents:
        candidate = parent / "tools" / "c11d" / "d9" / "c11e_e6_smoke18_drill_editorial_consumer_v1.py"
        if candidate.is_file():
            return parent
    raise RuntimeError("cannot locate project root containing the E6 Drill adapter")


REPO = _find_project_root(Path(__file__))
MODULE = REPO / "tools" / "c11d" / "d9" / "c11e_e6_smoke18_drill_editorial_consumer_v1.py"
sys.path.insert(0, str(MODULE.parent))
import c11e_e6_smoke18_drill_editorial_consumer_v1 as adapter  # noqa: E402

INPUTS = REPO / "docs" / "current" / "e" / "smoke18" / "20261130"


class FakeConsumer:
    @staticmethod
    def _json_sha(value):
        return adapter.canonical_sha256(value)

    @staticmethod
    def validate_plan(plan):
        unsigned = dict(plan)
        supplied = unsigned.pop("plan_sha256")
        if supplied != adapter.canonical_sha256(unsigned):
            raise ValueError("fake self-hash check failed")
        if plan["text"]["phase_visibility"] != {
            "PRE_ROLL": True, "GAME": True, "END_CTA": False, "DONE": False
        }:
            raise ValueError("phase visibility differs")


class AdapterUnitTests(unittest.TestCase):
    def test_canonical_sha_is_order_independent_for_mapping_keys(self):
        self.assertEqual(
            adapter.canonical_sha256({"b": 2, "a": 1}),
            adapter.canonical_sha256({"a": 1, "b": 2}),
        )

    def test_requalifier_pin_uses_exact_existing_checkout_path(self):
        expected = "tools/c11d/d9/REQUALIFY_C11E_E4C_DRILL_AV_FROM_EXISTING_EVIDENCE_V2.py"
        self.assertEqual(adapter.E4C_REQUALIFIER_REL, expected)
        self.assertIn(expected, adapter.PINNED_FILES)
        source = REPO / Path(*expected.split("/"))
        self.assertTrue(source.is_file(), f"missing pinned requalifier: {source}")
        self.assertEqual(source.stat().st_size, 39252)
        self.assertEqual(
            adapter.sha256_file(source),
            "91399fc9341d01e10e1bbe7cdcf093e19ad4074afbf9fca2ec47c20492babebb",
        )
        all_pins = adapter.verify_all_pins(REPO)
        self.assertEqual(len(all_pins), 11)
        self.assertTrue(all(item["status"] == "PASS" for item in all_pins))

    def test_rejects_parent_traversal(self):
        with self.assertRaises(adapter.AdapterError):
            adapter._safe_repo_path(Path(__file__).resolve().parents[2], "../escape.txt")

    def test_matrix_root_and_all_18_row_identities(self):
        matrix_path = REPO / "definitions" / "c11e" / "test_only" / "C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json"
        matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
        root, rows = adapter.verify_matrix_identity(matrix)
        self.assertEqual(root, adapter.EXPECTED_ROOT_IDENTITY)
        self.assertEqual(len(rows), 18)
        self.assertEqual(set(k for k in rows if k.startswith("E6-DR-")), set(adapter.EXPECTED_ROW_IDS))

    def test_fixture_is_exact_test_only_drill_copy(self):
        fixture = json.loads((REPO / "definitions" / "c11e" / "test_only" / "C11E_E6_SMOKE18_FAMILY_EDITORIAL_FIXTURE_V1.json").read_text(encoding="utf-8"))
        fields = adapter._verify_fixture(fixture)
        self.assertEqual(fields["fixture_id"], adapter.FIXTURE_ID)
        self.assertEqual({k: fields[k] for k in adapter.EXPECTED_COPY}, adapter.EXPECTED_COPY)

    def test_v3_bindings_matrix_drill_rows_crosslink(self):
        ledger = json.loads((INPUTS / "SMOKE18_ROW_RECONCILIATION_AUDIT_ONLY_20261130_V3.json").read_text(encoding="utf-8"))
        bindings = json.loads((INPUTS / "C11E_E6_SMOKE18_DRILL_SOURCE_BINDINGS_20261130_V1.json").read_text(encoding="utf-8"))
        matrix = json.loads((REPO / "definitions" / "c11e" / "test_only" / "C11E_E6_SMOKE18_ROW_IDENTITY_RECONCILIATION_V4_CANDIDATE_20261128.json").read_text(encoding="utf-8"))
        root_identity, row_hashes = adapter.verify_matrix_identity(matrix)
        self.assertEqual(root_identity, adapter.EXPECTED_ROOT_IDENTITY)
        fake_root = Path("C:/Users/vinxe/Projects/ChallengeEngineV01_STATELESS")

        def normalize(raw, _root):
            win = adapter.PureWindowsPath(raw)
            anchor = adapter.PureWindowsPath(r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS")
            if win.is_absolute():
                return win.relative_to(anchor).as_posix()
            return adapter.PurePosixPath(raw.replace("\\", "/")).as_posix()

        with patch.object(adapter, "_relative_from_ledger_path", side_effect=normalize):
            rows = adapter._validate_row_crosslinks(fake_root, ledger, bindings, matrix, row_hashes)
        self.assertEqual([r["row_id"] for r in rows], list(adapter.EXPECTED_ROW_IDS))
        self.assertEqual(sum(1 for _ in rows for _c in ("receipt", "mp4", "A", "B", "C")), 30)

    def test_plan_overlay_deep_copies_preserves_original_provenance_and_self_hash(self):
        base = {
            "schema": "C11E-E4C-DRILL-VISUAL-COMPOSITION-PLAN-V2",
            "plan_sha256": "",
            "text": {
                "raw_editorial_preserved": True,
                "visible_fields": {"title": "HISTORICAL TITLE", "subtitle": "OLD SUBTITLE", "call_to_action": "OLD CTA"},
                "phase_visibility": {"PRE_ROLL": True, "GAME": True, "END_CTA": False, "DONE": False},
                "field_phase_visibility": {"title": ["PRE_ROLL", "GAME"], "subtitle": ["GAME"], "call_to_action": ["GAME"]},
            },
            "governance": {"release_authority": "NONE"},
        }
        base["plan_sha256"] = FakeConsumer._json_sha({k: v for k, v in base.items() if k != "plan_sha256"})
        original = copy.deepcopy(base)
        result = adapter.build_e6_derived_plan(
            base_plan=base,
            fixture={"fixture_id": adapter.FIXTURE_ID, **adapter.EXPECTED_COPY},
            row_id="E6-DR-01",
            matrix_root_identity_sha256=adapter.EXPECTED_ROOT_IDENTITY,
            matrix_row_identity_sha256="a" * 64,
            v3_ledger_sha256="b" * 64,
            source_bindings_sha256="c" * 64,
            e1_intent_sha256="d" * 64,
            e4c_receipt_sha256="e" * 64,
            native_mp4_sha256="f" * 64,
            consumer_module=FakeConsumer,
        )
        self.assertEqual(base, original)
        self.assertFalse(result["text"]["raw_editorial_preserved"])
        self.assertEqual(result["text"]["visible_fields"], adapter.EXPECTED_COPY)
        self.assertEqual(result["e6_overlay_binding"]["historical_e4c_visible_fields_provenance"], original["text"]["visible_fields"])
        self.assertEqual(result["e6_overlay_binding"]["fixture_copy_status"], "BOUND_IN_DERIVED_PLAN_ONLY_VISUAL_CONSUMPTION_NOT_PROVEN")
        self.assertEqual(result["text"]["field_phase_visibility"], {
            "title": ["PRE_ROLL", "GAME"],
            "subtitle": ["GAME"],
            "call_to_action": ["GAME"],
        })

    def test_exact_30_source_components_are_rehashed_and_unique(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            rows = []
            for index in range(6):
                components = {}
                receipt_data = f"receipt-{index}".encode()
                receipt_path = f"evidence/r{index}/receipt.json"
                (root / receipt_path).parent.mkdir(parents=True, exist_ok=True)
                (root / receipt_path).write_bytes(receipt_data)
                mp4_data = f"mp4-{index}".encode()
                mp4_path = f"media/r{index}/game.mp4"
                (root / mp4_path).parent.mkdir(parents=True, exist_ok=True)
                (root / mp4_path).write_bytes(mp4_data)
                wavs = {}
                for variant in ("A", "B", "C"):
                    wav_data = f"wav-{index}-{variant}".encode()
                    wav_path = f"audio/r{index}/{variant}.wav"
                    (root / wav_path).parent.mkdir(parents=True, exist_ok=True)
                    (root / wav_path).write_bytes(wav_data)
                    wavs[variant] = {"path": wav_path, "bytes": len(wav_data), "sha256": adapter.sha256_bytes(wav_data)}
                rows.append({
                    "row_id": f"E6-DR-{index + 1:02d}",
                    "ledger_row": {},
                    "binding_row": {
                        "E4C_receipt": {"path": receipt_path, "bytes": len(receipt_data), "sha256": adapter.sha256_bytes(receipt_data)},
                        "native_gameplay_mp4": {"path": mp4_path, "bytes": len(mp4_data), "sha256": adapter.sha256_bytes(mp4_data)},
                        "family_music_wav": wavs,
                    },
                })
            checks = adapter.verify_30_components(root, rows)
            self.assertEqual(len(checks), 30)
            self.assertEqual(len({row["path"] for row in checks}), 30)
            rows[1]["binding_row"]["E4C_receipt"] = rows[0]["binding_row"]["E4C_receipt"]
            with self.assertRaises(adapter.AdapterError):
                adapter.verify_30_components(root, rows)

    def test_evidence_json_create_is_exclusive_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "receipt.json"
            bytes_written, digest = adapter._atomic_create_json(path, {"status": "PLAN_ONLY"})
            self.assertEqual(bytes_written, path.stat().st_size)
            self.assertEqual(digest, adapter.sha256_file(path))
            before = path.read_bytes()
            with self.assertRaises(adapter.AdapterError):
                adapter._atomic_create_json(path, {"status": "CHANGED"})
            self.assertEqual(path.read_bytes(), before)

    def test_cli_is_plan_only_and_no_render_switch_is_declared(self):
        parser = adapter.build_parser()
        self.assertEqual(parser._option_string_actions["--mode"].choices, ("plan-only",))
        self.assertNotIn("--render", parser._option_string_actions)
        self.assertNotIn("--execute", parser._option_string_actions)

    def test_adapter_ast_has_no_external_process_or_media_dispatch_calls(self):
        tree = ast.parse(MODULE.read_text(encoding="utf-8"))
        imported = set()
        called = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    called.add(node.func.id)
                elif isinstance(node.func, ast.Attribute):
                    called.add(node.func.attr)
        self.assertNotIn("subprocess", imported)
        self.assertFalse({"Popen", "system", "execute_drill_av_request", "compose_all_frames"} & called)


if __name__ == "__main__":
    unittest.main(verbosity=2)
