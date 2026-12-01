from __future__ import annotations

import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("c11e_e6_drill_full_frame_visual_readback_v1_3_0.py")
SPEC = importlib.util.spec_from_file_location("drill_full_frame_v130_under_test", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class PhaseMappingTests(unittest.TestCase):
    def test_row_01_phase_edges(self):
        timing = MODULE.EXPECTED_TIMEBASE["E6-DR-01"]
        self.assertEqual(MODULE.phase_for_frame(0, timing), ("PRE_ROLL", 0))
        self.assertEqual(MODULE.phase_for_frame(89, timing), ("PRE_ROLL", 89))
        self.assertEqual(MODULE.phase_for_frame(90, timing), ("GAME", 0))
        self.assertEqual(MODULE.phase_for_frame(719, timing), ("GAME", 629))
        self.assertEqual(MODULE.phase_for_frame(720, timing), ("END_CTA", 720))
        self.assertEqual(MODULE.phase_for_frame(809, timing), ("END_CTA", 809))

    def test_short_row_phase_edges(self):
        timing = MODULE.EXPECTED_TIMEBASE["E6-DR-02"]
        self.assertEqual(MODULE.phase_for_frame(599, timing), ("GAME", 509))
        self.assertEqual(MODULE.phase_for_frame(600, timing), ("END_CTA", 600))
        self.assertEqual(MODULE.phase_for_frame(689, timing), ("END_CTA", 689))

    def test_all_rows_sum_to_4380(self):
        self.assertEqual(sum(row["total"] for row in MODULE.EXPECTED_TIMEBASE.values()), 4380)
        self.assertEqual(sum(row["pre"] for row in MODULE.EXPECTED_TIMEBASE.values()), 540)
        self.assertEqual(sum(row["game"] for row in MODULE.EXPECTED_TIMEBASE.values()), 3300)
        self.assertEqual(sum(row["end"] for row in MODULE.EXPECTED_TIMEBASE.values()), 540)


    def test_medium_row_phase_counts(self):
        timing = MODULE.EXPECTED_TIMEBASE["E6-DR-03"]
        self.assertEqual(MODULE.phase_for_frame(90, timing), ("GAME", 0))
        self.assertEqual(MODULE.phase_for_frame(599, timing), ("GAME", 509))
        self.assertEqual(MODULE.phase_for_frame(600, timing), ("END_CTA", 600))

    def test_each_row_has_expected_phase_sum(self):
        for row_id, timing in MODULE.EXPECTED_TIMEBASE.items():
            self.assertEqual(timing["pre"] + timing["game"] + timing["end"], timing["total"], row_id)

    def test_row_id_order_is_stable(self):
        self.assertEqual(MODULE.EXPECTED_ROWS, tuple(f"E6-DR-{i:02d}" for i in range(1, 7)))

    def test_frame_index_out_of_range_fails_closed(self):
        with self.assertRaises(MODULE.ReadbackError):
            MODULE.phase_for_frame(810, MODULE.EXPECTED_TIMEBASE["E6-DR-01"])


class DecodeCommandTests(unittest.TestCase):
    def test_rawvideo_stdout_decode_only_command(self):
        command = MODULE.build_decode_command(Path("ffmpeg.exe"), Path("native.mp4"))
        self.assertEqual(command[0], "ffmpeg.exe")
        self.assertIn("-map", command)
        self.assertIn("0:v:0", command)
        self.assertIn("-an", command)
        self.assertIn("-sn", command)
        self.assertIn("-dn", command)
        self.assertIn("-fps_mode", command)
        self.assertIn("passthrough", command)
        self.assertEqual(command[-3:], ["-f", "rawvideo", "pipe:1"])
        for forbidden in ("-vf", "-filter:v", "-filter_complex", "-s", "-r", "-c:v", "-y", "-ss", "-to"):
            self.assertNotIn(forbidden, command)

    def test_read_exact_reads_whole_frame_or_partial_eof(self):
        self.assertEqual(MODULE.read_exact(io.BytesIO(b"abcdefgh"), 4), b"abcd")
        self.assertEqual(MODULE.read_exact(io.BytesIO(b"ab"), 4), b"ab")

    def test_rgb24_frame_size(self):
        self.assertEqual(MODULE.FRAME_BYTES, 720 * 1280 * 3)


class PathSafetyTests(unittest.TestCase):
    def test_relative_path_resolves_under_root(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            target = root / "artifacts" / "sample.mp4"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"video")
            self.assertEqual(MODULE.resolve_project_file(root, "artifacts/sample.mp4"), target)

    def test_parent_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.resolve_project_file(root, "../outside.mp4")

    def test_backslash_relative_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.resolve_project_file(root, r"artifacts\sample.mp4")

    def test_symlink_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            outside = root.parent / (root.name + "_outside")
            outside.write_bytes(b"x")
            link = root / "link.bin"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                outside.unlink(missing_ok=True)
                self.skipTest("symlink creation unavailable")
            try:
                with self.assertRaises(MODULE.ReadbackError):
                    MODULE.resolve_project_file(root, "link.bin")
            finally:
                link.unlink(missing_ok=True)
                outside.unlink(missing_ok=True)


    def test_redundant_separator_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.resolve_project_file(root, "artifacts//sample.mp4")

    def test_dot_segment_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.resolve_project_file(root, "artifacts/./sample.mp4")

    def test_canonical_path_identity(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "x.bin"
            path.write_bytes(b"x")
            self.assertEqual(MODULE.canonical_path_key(path), MODULE.canonical_path_key(path.resolve()))


class EvidenceContractTests(unittest.TestCase):

    def test_sidecar_exact_identity(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "REPORT_V1.json"
            path.write_bytes(b"{}")
            digest = MODULE.sha256_file(path)
            Path(str(path) + ".sha256").write_text(f"{digest}  {path.name}\n", encoding="ascii")
            MODULE.verify_sidecar(path, digest)

    def test_sidecar_wrong_filename_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "REPORT_V1.json"
            path.write_bytes(b"{}")
            digest = MODULE.sha256_file(path)
            Path(str(path) + ".sha256").write_text(f"{digest}  WRONG.json\n", encoding="ascii")
            with self.assertRaises(MODULE.ReadbackError):
                MODULE.verify_sidecar(path, digest)

    def test_evidence_directory_is_anchored(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            base = root / "artifacts" / "tests" / "c11e"
            (base / "RUN_1").mkdir(parents=True)
            resolved = MODULE.evidence_dir(root, "artifacts/tests/c11e", "RUN_1")
            self.assertEqual(resolved, (base / "RUN_1").resolve())

    def test_upstream_run_ids_are_pinned(self):
        self.assertEqual(MODULE.PLAN_RUN_ID, "DRILLE6PLAN_20261201T194427Z_6E0D0E1D")
        self.assertEqual(MODULE.VISUAL_RUN_ID, "DRILLE6VISUALTEST_20261201T195905Z_AB887645")
        self.assertEqual(MODULE.AUDIO_RUN_ID, "DRILLE6AUDIOREADBACK_20261201T205003Z_7E27E463")

    def test_expected_copy_exact(self):
        self.assertEqual(MODULE.EXPECTED_COPY, {
            "title": "E6 · DRILL EN PRUEBA",
            "subtitle": "CONTROL DE SERIES EN PRUEBA",
            "call_to_action": "INICIAR SERIE",
        })

    def test_component_roles_total_30(self):
        self.assertEqual(sum(MODULE.EXPECTED_COMPONENT_ROLES.values()), 30)

    def test_result_status_is_test_only(self):
        self.assertEqual(MODULE.EXPECTED_TOTAL_FRAMES, 4380)
        self.assertEqual(MODULE.OUTPUT_REL.as_posix(), "artifacts/tests/c11e/e6_drill_full_frame_visual_readback_v1")

    def test_component_identity_is_exact(self):
        item = {"row_id": "E6-DR-01", "role": "NATIVE_GAMEPLAY_MP4", "path": "a.mp4", "bytes": 10, "sha256": "a" * 64}
        self.assertEqual(MODULE.identity_component(item), ("E6-DR-01", "NATIVE_GAMEPLAY_MP4", "a.mp4", 10, "a" * 64))

    def test_output_boundary_has_no_media_generation_or_mux(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('"ffprobe_invocations": 0', source)
        self.assertIn('"ffmpeg_encode_invocations": 0', source)
        self.assertIn('"audio_generated": False', source)
        self.assertIn('"audio_played": False', source)
        self.assertIn('"mux_invoked": False', source)
        self.assertIn('"media_files_created": False', source)
        self.assertNotIn("QImage.save(", source)
        self.assertNotIn("ffprobe.exe", source.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
