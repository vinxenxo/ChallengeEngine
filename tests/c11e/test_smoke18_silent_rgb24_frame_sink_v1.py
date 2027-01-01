from __future__ import annotations

import io
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "c11d" / "d9"))

from c11e_smoke18_silent_rgb24_frame_sink_v1 import SilentRGB24FrameSink, SilentRGB24FrameSinkError


class PartialWriter:
    def __init__(self, maximum: int) -> None:
        self.buffer = bytearray()
        self.maximum = maximum
        self.flush_count = 0
        self.close_count = 0

    def write(self, data: memoryview) -> int:
        chunk = bytes(data[: self.maximum])
        self.buffer.extend(chunk)
        return len(chunk)

    def flush(self) -> None:
        self.flush_count += 1

    def close(self) -> None:
        self.close_count += 1


class ZeroWriter(PartialWriter):
    def write(self, data: memoryview) -> int:
        return 0


class SinkTests(unittest.TestCase):
    def make_sink(self, stream, frame_count=2):
        return SilentRGB24FrameSink(
            stream, scenario_id="E6-DR-01", width=2, height=2, fps=30,
            expected_frames=frame_count, process_owner="E1_ONLY"
        )

    def test_contiguous_frames_and_receipt(self):
        stream = io.BytesIO()
        sink = self.make_sink(stream)
        a = bytes(range(12))
        b = bytes(range(12, 24))
        sink.write_frame(0, a)
        sink.write_frame(1, b)
        receipt = sink.finalize()
        self.assertEqual(stream.getvalue(), a + b)
        self.assertEqual(receipt["frames_written"], 2)
        self.assertEqual(receipt["bytes_written"], 24)
        self.assertEqual(receipt["concatenated_rgb24_sha256"], hashlib.sha256(a + b).hexdigest())
        self.assertFalse(receipt["audio"])
        self.assertFalse(receipt["pcm"])
        self.assertFalse(receipt["mux"])
        self.assertFalse(receipt["process_started_by_sink"])
        self.assertFalse(receipt["stream_closed_by_sink"])
        self.assertEqual(sink.finalize(), receipt)

    def test_partial_writes_are_completed_without_owning_stream(self):
        stream = PartialWriter(5)
        sink = self.make_sink(stream, frame_count=1)
        payload = bytes(range(12))
        sink.write_frame(0, payload)
        receipt = sink.finalize()
        self.assertEqual(bytes(stream.buffer), payload)
        self.assertEqual(stream.flush_count, 1)
        self.assertEqual(stream.close_count, 0)
        self.assertEqual(receipt["frames_written"], 1)

    def test_rejects_noncontiguous_frame_before_write(self):
        stream = io.BytesIO()
        sink = self.make_sink(stream)
        with self.assertRaises(SilentRGB24FrameSinkError):
            sink.write_frame(1, bytes(12))
        self.assertEqual(stream.getvalue(), b"")

    def test_rejects_wrong_frame_size_before_write(self):
        stream = io.BytesIO()
        sink = self.make_sink(stream)
        with self.assertRaises(SilentRGB24FrameSinkError):
            sink.write_frame(0, bytes(11))
        self.assertEqual(stream.getvalue(), b"")

    def test_incomplete_cardinality_cannot_finalize(self):
        sink = self.make_sink(io.BytesIO())
        sink.write_frame(0, bytes(12))
        with self.assertRaises(SilentRGB24FrameSinkError):
            sink.finalize()

    def test_zero_write_poisons_sink_and_forbids_retry(self):
        sink = self.make_sink(ZeroWriter(1), frame_count=1)
        with self.assertRaises(SilentRGB24FrameSinkError):
            sink.write_frame(0, bytes(12))
        self.assertTrue(sink.failed)
        with self.assertRaises(SilentRGB24FrameSinkError):
            sink.write_frame(0, bytes(12))

    def test_only_e1_may_supply_stream_owner(self):
        with self.assertRaises(SilentRGB24FrameSinkError):
            SilentRGB24FrameSink(io.BytesIO(), scenario_id="E6-DR-01", width=2, height=2,
                                 fps=30, expected_frames=1, process_owner="D9")


if __name__ == "__main__":
    unittest.main()
