from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path

PROJECT_ROOT = Path(os.environ.get("C11E_PROJECT_ROOT", Path(__file__).resolve().parents[2])).resolve()
ADAPTER_PATH = Path(os.environ.get(
    "C11E_SOURCE_PIN_REPAIR_ADAPTER",
    PROJECT_ROOT / "tools/c11d/d9/c11e_e6_l4_source_pin_repair_attempt2_v1.py",
)).resolve()
_spec = importlib.util.spec_from_file_location("c11e_l4_source_pin_repair_test_target", ADAPTER_PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError("SOURCE_PIN_REPAIR_ADAPTER_IMPORT_SPEC_FAILED")
adapter = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = adapter
_spec.loader.exec_module(adapter)


def sha_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def twenty_pin_fixture(rows):
    rows = list(rows)
    while len(rows) < 20:
        index = len(rows)
        rows.append((f"fixture/{index}.gd", hashlib.sha256(str(index).encode()).hexdigest(), index + 1))
    return rows


class L4SourcePinRepairTests(unittest.TestCase):
    def test_01_project_root_is_exact_active_fixture(self):
        self.assertTrue((PROJECT_ROOT / adapter.EXEC_REL).is_file())
        self.assertTrue((PROJECT_ROOT / adapter.PREP_REL).is_file())

    def test_02_expected_preimage_pin_is_exact_known_transcription(self):
        self.assertEqual(adapter.RENDERER_BAD_EXPECTED_SHA,
                         "78102f64829dba24ae56d50b5ad16a69b8674569b22133509e335649f08861f7")

    def test_03_corrected_postimage_pin_is_exact_observed_sha(self):
        renderer = PROJECT_ROOT / adapter.RENDERER_REL
        self.assertEqual(renderer.stat().st_size, adapter.RENDERER_BYTES)
        self.assertEqual(sha_file(renderer), adapter.RENDERER_ACTUAL_SHA)

    def test_04_one_pin_only_is_changed_in_memory(self):
        prep = types.SimpleNamespace(L2_V4_SOURCE_PINS=twenty_pin_fixture([
            ("core/a.gd", "a" * 64, 1),
            (adapter.RENDERER_REL, adapter.RENDERER_BAD_EXPECTED_SHA, adapter.RENDERER_BYTES),
            ("core/b.gd", "b" * 64, 2),
        ]))
        result = adapter.repair_exact_renderer_pin(PROJECT_ROOT, prep)
        self.assertEqual(result["changed_entries"], 1)
        self.assertEqual(result["scope"], "IN_MEMORY_ONLY_NO_SOURCE_FILE_MUTATION")
        self.assertEqual(prep.L2_V4_SOURCE_PINS[1],
                         (adapter.RENDERER_REL, adapter.RENDERER_ACTUAL_SHA, adapter.RENDERER_BYTES))
        self.assertEqual(len(prep.L2_V4_SOURCE_PINS), 20)

    def test_05_no_repair_when_old_preimage_does_not_match(self):
        prep = types.SimpleNamespace(L2_V4_SOURCE_PINS=twenty_pin_fixture([
            (adapter.RENDERER_REL, "0" * 64, adapter.RENDERER_BYTES),
        ]))
        with self.assertRaisesRegex(adapter.RepairAdapterError, "RENDERER_PIN_PREIMAGE_MISMATCH"):
            adapter.repair_exact_renderer_pin(PROJECT_ROOT, prep)

    def test_06_no_repair_when_renderer_pin_missing(self):
        prep = types.SimpleNamespace(L2_V4_SOURCE_PINS=twenty_pin_fixture([("elsewhere.gd", "a" * 64, 1)]))
        with self.assertRaisesRegex(adapter.RepairAdapterError, "RENDERER_PIN_MATCH_CARDINALITY_MISMATCH:0"):
            adapter.repair_exact_renderer_pin(PROJECT_ROOT, prep)

    def test_07_no_repair_when_renderer_pin_duplicated(self):
        row = (adapter.RENDERER_REL, adapter.RENDERER_BAD_EXPECTED_SHA, adapter.RENDERER_BYTES)
        prep = types.SimpleNamespace(L2_V4_SOURCE_PINS=twenty_pin_fixture([row, row]))
        with self.assertRaisesRegex(adapter.RepairAdapterError, "RENDERER_PIN_MATCH_CARDINALITY_MISMATCH:2"):
            adapter.repair_exact_renderer_pin(PROJECT_ROOT, prep)

    def test_08_l2_v4_pin_cardinality_remains_twenty(self):
        prep = adapter.load_exact_source_module(PROJECT_ROOT, adapter.PREP_REL,
                                                adapter.PREP_SHA, adapter.PREP_BYTES,
                                                "l4_test_prep_cardinality")
        self.assertEqual(len(prep.L2_V4_SOURCE_PINS), 20)

    def test_09_corrected_pin_is_the_only_pin_difference(self):
        prep = adapter.load_exact_source_module(PROJECT_ROOT, adapter.PREP_REL,
                                                adapter.PREP_SHA, adapter.PREP_BYTES,
                                                "l4_test_prep_delta")
        before = list(prep.L2_V4_SOURCE_PINS)
        adapter.repair_exact_renderer_pin(PROJECT_ROOT, prep)
        after = list(prep.L2_V4_SOURCE_PINS)
        diffs = [(a, b) for a, b in zip(before, after) if a != b]
        self.assertEqual(len(diffs), 1)
        self.assertEqual(diffs[0][0], (adapter.RENDERER_REL, adapter.RENDERER_BAD_EXPECTED_SHA, adapter.RENDERER_BYTES))
        self.assertEqual(diffs[0][1], (adapter.RENDERER_REL, adapter.RENDERER_ACTUAL_SHA, adapter.RENDERER_BYTES))

    def test_10_executor_source_pin_is_exact(self):
        path = PROJECT_ROOT / adapter.EXEC_REL
        self.assertEqual(path.stat().st_size, adapter.EXEC_BYTES)
        self.assertEqual(sha_file(path), adapter.EXEC_SHA)

    def test_11_preparation_source_pin_is_exact_and_unchanged(self):
        path = PROJECT_ROOT / adapter.PREP_REL
        self.assertEqual(path.stat().st_size, adapter.PREP_BYTES)
        self.assertEqual(sha_file(path), adapter.PREP_SHA)

    def test_12_l3_receipt_pin_is_exact(self):
        path = PROJECT_ROOT / adapter.L3_REL
        self.assertEqual(sha_file(path), adapter.L3_SHA)

    def test_13_l3_rows_derive_nine_legacy_counters(self):
        path = PROJECT_ROOT / adapter.L3_REL
        receipt = json.loads(path.read_text(encoding="utf-8-sig"))
        adapted = adapter.validate_l3_and_add_legacy_counts(receipt)
        self.assertEqual(adapted["negative_control_count"], 9)
        self.assertEqual(adapted["negative_controls_passed"], 9)
        self.assertEqual(len(adapted["negative_controls"]), 9)

    def test_14_l3_original_object_is_not_mutated(self):
        path = PROJECT_ROOT / adapter.L3_REL
        receipt = json.loads(path.read_text(encoding="utf-8-sig"))
        before = json.dumps(receipt, sort_keys=True)
        adapted = adapter.validate_l3_and_add_legacy_counts(receipt)
        self.assertEqual(json.dumps(receipt, sort_keys=True), before)
        self.assertNotIn("negative_control_count", receipt)
        self.assertIn("negative_control_count", adapted)

    def test_15_l3_rejects_unknown_control_id(self):
        path = PROJECT_ROOT / adapter.L3_REL
        receipt = json.loads(path.read_text(encoding="utf-8-sig"))
        altered = dict(receipt)
        altered["negative_controls"] = [dict(row) for row in receipt["negative_controls"]]
        altered["negative_controls"][0]["id"] = "unknown_control"
        with self.assertRaisesRegex(adapter.RepairAdapterError, "L3_NEGATIVE_CONTROL_ID_SET_MISMATCH"):
            adapter.validate_l3_and_add_legacy_counts(altered)

    def test_16_l3_rejects_wrong_status(self):
        path = PROJECT_ROOT / adapter.L3_REL
        receipt = json.loads(path.read_text(encoding="utf-8-sig"))
        altered = dict(receipt)
        altered["negative_controls"] = [dict(row) for row in receipt["negative_controls"]]
        altered["negative_controls"][0]["status"] = "PASS"
        with self.assertRaisesRegex(adapter.RepairAdapterError, "L3_NEGATIVE_CONTROL_STATUS_MISMATCH"):
            adapter.validate_l3_and_add_legacy_counts(altered)

    def test_17_load_executor_installs_only_in_memory_adapters(self):
        executor = adapter.load_executor(PROJECT_ROOT)
        self.assertEqual(executor.AUTH_REL, adapter.NEW_AUTH_REL)
        self.assertTrue(callable(executor.load_prep_module))
        self.assertTrue(callable(executor.verify_authorization))

    def test_18_loader_repairs_pin_and_l3_shape_without_disk_mutation(self):
        renderer = PROJECT_ROOT / adapter.RENDERER_REL
        l3 = PROJECT_ROOT / adapter.L3_REL
        prep_source = PROJECT_ROOT / adapter.PREP_REL
        before = {p: sha_file(p) for p in (renderer, l3, prep_source)}
        executor = adapter.load_executor(PROJECT_ROOT)
        prep = executor.load_prep_module(PROJECT_ROOT)
        row = next(row for row in prep.L2_V4_SOURCE_PINS if row[0] == adapter.RENDERER_REL)
        self.assertEqual(row, (adapter.RENDERER_REL, adapter.RENDERER_ACTUAL_SHA, adapter.RENDERER_BYTES))
        l3_adapted = prep.read_json(l3)
        self.assertEqual(l3_adapted["negative_control_count"], 9)
        self.assertEqual(l3_adapted["negative_controls_passed"], 9)
        after = {p: sha_file(p) for p in (renderer, l3, prep_source)}
        self.assertEqual(before, after)

    def test_19_source_loader_compiles_source_without_importlib_cache(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "sample_module.py"
            source.write_text("VALUE = 'SOURCE_BYTES'\n", encoding="utf-8")
            loaded = adapter.load_exact_source_module(root, "sample_module.py", sha_file(source),
                                                      source.stat().st_size, "l4_test_source_only_loader")
            self.assertEqual(loaded.VALUE, "SOURCE_BYTES")
            self.assertFalse((root / "__pycache__").exists())

    def test_20_all_twenty_l2_v4_source_pins_have_exactly_one_known_transposition(self):
        prep = adapter.load_exact_source_module(PROJECT_ROOT, adapter.PREP_REL,
                                                adapter.PREP_SHA, adapter.PREP_BYTES,
                                                "l4_test_full_l2_v4_pin_inventory")
        mismatches = []
        for rel, expected_sha, expected_bytes in prep.L2_V4_SOURCE_PINS:
            path = PROJECT_ROOT / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(path.stat().st_size, expected_bytes, rel)
            actual_sha = sha_file(path)
            if actual_sha != expected_sha:
                mismatches.append((rel, expected_sha, actual_sha))
        self.assertEqual(mismatches, [(
            adapter.RENDERER_REL,
            adapter.RENDERER_BAD_EXPECTED_SHA,
            adapter.RENDERER_ACTUAL_SHA,
        )])

    def test_21_qimage_loader_compiles_exact_pinned_source_bytes(self):
        from unittest.mock import patch
        root_module = types.ModuleType("PySide6")
        root_module.__path__ = []
        core_module = types.ModuleType("PySide6.QtCore")
        gui_module = types.ModuleType("PySide6.QtGui")
        core_module.QRect = type("QRect", (), {})
        core_module.Qt = types.SimpleNamespace()
        gui_module.QColor = type("QColor", (), {})
        gui_module.QImage = type("QImage", (), {})
        gui_module.QPainter = type("QPainter", (), {})
        with patch.dict(sys.modules, {
            "PySide6": root_module,
            "PySide6.QtCore": core_module,
            "PySide6.QtGui": gui_module,
        }):
            executor = adapter.load_executor(PROJECT_ROOT)
            prep = executor.load_prep_module(PROJECT_ROOT)
            qimage_path = PROJECT_ROOT / prep.QIMAGE_REL
            module = prep.load_qimage_module(qimage_path)
        self.assertEqual(module.__file__, str(qimage_path))
        self.assertEqual(module.BACKEND, "PYSIDE6_QIMAGE_CPP_SMOOTH_TRANSFORMATION_V1")
        self.assertTrue(callable(module.compose_rgb24_image))
        self.assertFalse((qimage_path.parent / "__pycache__" / (qimage_path.stem + ".pyc")).exists())


    def test_22_fresh_execution_root_excludes_historical_directories(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary) / "capture"
            (base / "E6L4EXECV1_OLD").mkdir(parents=True)
            (base / "E6L4EXECV1_NEW").mkdir()
            result = adapter.find_single_new_execution_root(base, {"E6L4EXECV1_OLD"})
            self.assertEqual(result.name, "E6L4EXECV1_NEW")

    def test_23_multiple_fresh_execution_roots_fail_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary) / "capture"
            (base / "E6L4EXECV1_NEW_A").mkdir(parents=True)
            (base / "E6L4EXECV1_NEW_B").mkdir()
            with self.assertRaisesRegex(adapter.RepairAdapterError, "FRESH_OUTPUT_ROOT_CARDINALITY_MISMATCH:2"):
                adapter.find_single_new_execution_root(base, set())

    def test_24_global_and_selector_receipt_hashes_are_verified(self):
        selector_ids = [f"E6-L-{index:02d}" for index in range(1, 7)]
        status = "PASS_L4_SIX_LOOP_SELECTOR_FRAME_ZERO_QIMAGE_TEST_ONLY_PENDING_OPERATOR_VISUAL_REVIEW"
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            rows = []
            for selector_id in selector_ids:
                selector_dir = output / "captures" / selector_id
                selector_dir.mkdir(parents=True)
                source_raw = (selector_id + ":source").encode()
                source_png = (selector_id + ":source-png").encode()
                composite_raw = (selector_id + ":composite").encode()
                composite_png = (selector_id + ":composite-png").encode()
                (selector_dir / "source_frame.rgb24").write_bytes(source_raw)
                (selector_dir / "source_frame.png").write_bytes(source_png)
                (selector_dir / "composited_frame.rgb24").write_bytes(composite_raw)
                (selector_dir / "composited_frame.png").write_bytes(composite_png)
                selector_receipt = {
                    "schema": "C11E-E6-L4-SELECTOR-QIMAGE-RECEIPT-V1",
                    "status": "PASS_FRAME_ZERO_CAPTURE_AND_QIMAGE_COMPOSITION_PENDING_OPERATOR_VISUAL_REVIEW",
                    "selector": {"selector_id": selector_id},
                    "source": {"bytes": len(source_raw), "sha256": hashlib.sha256(source_raw).hexdigest(), "png_sha256": hashlib.sha256(source_png).hexdigest()},
                    "composite": {"bytes": len(composite_raw), "sha256": hashlib.sha256(composite_raw).hexdigest(), "png_sha256": hashlib.sha256(composite_png).hexdigest()},
                    "geometry": {"canvas": [720, 1280], "content_rect": [108, 192, 504, 896], "top_bottom_bands_black": True, "side_gutters_black": True},
                    "resampler": "QImage_SmoothTransformation", "color_transform": False, "source_immutable": True,
                }
                selector_receipt_path = selector_dir / "selector_receipt.json"
                selector_receipt_path.write_text(json.dumps(selector_receipt), encoding="utf-8")
                rows.append({"selector_id": selector_id, "path": f"captures/{selector_id}/selector_receipt.json", "sha256": hashlib.sha256(selector_receipt_path.read_bytes()).hexdigest()})
            report = {"status": status, "completed_selectors": selector_ids, "godot_processes": 2,
                      "qimage_composition_attempts": 6, "qimage_compositions": 6, "selector_receipts": rows}
            report_path = output / "report.json"
            report_path.write_text(json.dumps(report), encoding="utf-8")
            report_sha = hashlib.sha256(report_path.read_bytes()).hexdigest()
            receipt = {"status": status, "completed_selector_ids": selector_ids, "selector_count": 6,
                       "selectors_composited": 6, "godot_processes": 2, "qimage_compositions": 6,
                       "qimage_composition_attempts": 6, "report_sha256": report_sha, "selector_receipts": rows,
                       "source_frame_zero_only": True, "full_duration_video_render": False,
                       "historical_mp4_decode": False, "ffmpeg": 0, "ffprobe": 0, "audio": 0,
                       "mux": 0, "dispatch": 0, "batch_id": 0, "smoke18": False,
                       "e6_accepted": 0, "release_authority": "NONE",
                       "temporary_project_cleanup": "PASS_REMOVED_INVOCATION_OWNED_TEMP_PROJECT"}
            receipt_path = output / "receipt.json"
            receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
            (output / "receipt.json.sha256").write_text(hashlib.sha256(receipt_path.read_bytes()).hexdigest() + "  receipt.json\n", encoding="ascii")
            verified = adapter.verify_l4_execution_evidence(output)
            self.assertEqual(verified["verified_selectors"], selector_ids)
            (output / "captures" / "E6-L-03" / "composited_frame.png").write_bytes(b"tampered")
            with self.assertRaisesRegex(adapter.RepairAdapterError, "PIXEL_OUTPUT_HASH_MISMATCH"):
                adapter.verify_l4_execution_evidence(output)



if __name__ == "__main__":
    unittest.main(verbosity=2)
