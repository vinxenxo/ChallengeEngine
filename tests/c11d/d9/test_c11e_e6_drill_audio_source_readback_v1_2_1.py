from __future__ import annotations

import hashlib
import tempfile
import unittest
import wave
import sys
from unittest import mock
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
TOOLS_DIR = PROJECT_ROOT / "tools" / "c11d" / "d9"
if TOOLS_DIR.is_dir() and str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))
import c11e_e6_drill_audio_source_readback_v1_2_1 as subject


def make_wav(path: Path, *, rate: int = 44100, channels: int = 2, sample_width: int = 2, frames: int = 44100, value: int = 6000) -> None:
    import struct

    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(channels)
        audio.setsampwidth(sample_width)
        audio.setframerate(rate)
        if sample_width == 2:
            frame = struct.pack("<hh", value, value) if channels == 2 else struct.pack("<h", value)
        else:
            frame = b"\x00" * channels * sample_width
        audio.writeframes(frame * frames)


class WavReadbackTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def inspect(self, path: Path, duration: int = 1) -> dict:
        return subject.inspect_pcm_wav(path, duration, path.stat().st_size, subject.sha256_file(path))

    def test_valid_stereo_pcm16_44100_passes_and_metrics_are_bounded(self) -> None:
        path = self.root / "valid.wav"
        make_wav(path)
        result = self.inspect(path)
        self.assertEqual(result["pcm_format"], "PCM_S16LE_STEREO_44100HZ")
        self.assertEqual(result["frames_per_channel"], 44100)
        self.assertGreater(result["peak"], 0.01)
        self.assertGreater(result["rms"], 0.002)
        self.assertLess(result["peak"], 0.999)

    def test_silence_fails_existing_e4c_level_threshold(self) -> None:
        path = self.root / "silent.wav"
        make_wav(path, value=0)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_LEVEL_OUTSIDE_E4C"):
            self.inspect(path)

    def test_wrong_sample_rate_fails_pcm_contract(self) -> None:
        path = self.root / "rate.wav"
        make_wav(path, rate=48000)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_PCM_CONTRACT_MISMATCH"):
            self.inspect(path)

    def test_wrong_channel_count_fails_pcm_contract(self) -> None:
        path = self.root / "mono.wav"
        make_wav(path, channels=1)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_PCM_CONTRACT_MISMATCH"):
            self.inspect(path)

    def test_wrong_sample_width_fails_pcm_contract(self) -> None:
        path = self.root / "u8.wav"
        make_wav(path, sample_width=1)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_PCM_CONTRACT_MISMATCH"):
            self.inspect(path)

    def test_declared_hash_mismatch_fails_before_wave_read(self) -> None:
        path = self.root / "sha.wav"
        make_wav(path)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_SHA256_MISMATCH"):
            subject.inspect_pcm_wav(path, 1, path.stat().st_size, "0" * 64)

    def test_declared_size_mismatch_fails(self) -> None:
        path = self.root / "size.wav"
        make_wav(path)
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_SIZE_MISMATCH"):
            subject.inspect_pcm_wav(path, 1, path.stat().st_size + 1, subject.sha256_file(path))

    def test_ab_repeat_and_c_changed_seed_invariants_pass(self) -> None:
        a = {"seed": 840001, "sha256": "a" * 64, "path": "a.wav"}
        b = {"seed": 840001, "sha256": "a" * 64, "path": "b.wav"}
        c = {"seed": 840002, "sha256": "c" * 64, "path": "c.wav"}
        subject.validate_abc_invariants("E6-DR-01", {"A": a, "B": b, "C": c})

    def test_ab_mismatch_fails(self) -> None:
        a = {"seed": 840001, "sha256": "a" * 64, "path": "a.wav"}
        b = {"seed": 840001, "sha256": "b" * 64, "path": "b.wav"}
        c = {"seed": 840002, "sha256": "c" * 64, "path": "c.wav"}
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_A_B_REPEAT_IDENTITY_MISMATCH"):
            subject.validate_abc_invariants("E6-DR-01", {"A": a, "B": b, "C": c})

    def test_c_same_seed_fails(self) -> None:
        a = {"seed": 840001, "sha256": "a" * 64, "path": "a.wav"}
        b = {"seed": 840001, "sha256": "a" * 64, "path": "b.wav"}
        c = {"seed": 840001, "sha256": "c" * 64, "path": "c.wav"}
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_C_CHANGED_SEED_OR_CONTENT_NOT_DISTINCT"):
            subject.validate_abc_invariants("E6-DR-01", {"A": a, "B": b, "C": c})

    def test_duplicate_variant_paths_fail(self) -> None:
        a = {"seed": 840001, "sha256": "a" * 64, "path": "same.wav"}
        b = {"seed": 840001, "sha256": "a" * 64, "path": "same.wav"}
        c = {"seed": 840002, "sha256": "c" * 64, "path": "c.wav"}
        with self.assertRaisesRegex(subject.ReadbackError, "WAV_VARIANT_PATHS_NOT_DISTINCT"):
            subject.validate_abc_invariants("E6-DR-01", {"A": a, "B": b, "C": c})


    def test_relative_binding_and_absolute_report_path_resolve_to_same_component(self) -> None:
        canonical = Path(r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\artifacts\music\row01_A.wav")
        def resolve(_root, raw):
            if raw == "artifacts/music/row01_A.wav":
                return canonical
            if raw == r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\artifacts\music\row01_A.wav":
                return canonical
            raise AssertionError(f"unexpected path: {raw}")
        bound = {"path": "artifacts/music/row01_A.wav", "bytes": 1234, "sha256": "a" * 64}
        component = {"path": r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\artifacts\music\row01_A.wav", "bytes": 1234, "sha256": "a" * 64}
        with mock.patch.object(subject, "resolve_project_file", side_effect=resolve):
            result = subject.resolve_wav_plan_component_binding(self.root, "E6-DR-01", "A", bound, component)
        self.assertEqual(subject.canonical_project_path_key(result), subject.canonical_project_path_key(canonical))

    def test_different_resolved_component_path_still_fails_closed(self) -> None:
        bound = {"path": "artifacts/music/row01_A.wav", "bytes": 1234, "sha256": "a" * 64}
        component = {"path": r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\artifacts\music\other.wav", "bytes": 1234, "sha256": "a" * 64}
        def resolve(_root, raw):
            return Path("C:/active/row01_A.wav" if raw == bound["path"] else "C:/active/other.wav")
        with mock.patch.object(subject, "resolve_project_file", side_effect=resolve):
            with self.assertRaisesRegex(subject.ReadbackError, "WAV_PLAN_BINDING_COMPONENT_MISMATCH:E6-DR-01:A:path"):
                subject.resolve_wav_plan_component_binding(self.root, "E6-DR-01", "A", bound, component)

    def test_exact_bytes_and_sha_are_still_required_after_path_normalization(self) -> None:
        canonical = Path("C:/active/row01_A.wav")
        bound = {"path": "artifacts/music/row01_A.wav", "bytes": 1234, "sha256": "a" * 64}
        component = {"path": r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS\artifacts\music\row01_A.wav", "bytes": 1235, "sha256": "a" * 64}
        with mock.patch.object(subject, "resolve_project_file", return_value=canonical):
            with self.assertRaisesRegex(subject.ReadbackError, "WAV_PLAN_BINDING_COMPONENT_MISMATCH:E6-DR-01:A:bytes"):
                subject.resolve_wav_plan_component_binding(self.root, "E6-DR-01", "A", bound, component)

if __name__ == "__main__":
    unittest.main(verbosity=2)
