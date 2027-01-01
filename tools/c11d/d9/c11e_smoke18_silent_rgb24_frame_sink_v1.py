"""E1-owned silent RGB24 pipe adapter; does not spawn processes or create media files.

The caller supplies an already-owned binary stream. E1 retains all process lifecycle,
argv, timeout, termination, and output-path responsibilities. This helper only validates
ordered tightly-packed RGB24 frames and writes their bytes to the supplied stream.
"""
from __future__ import annotations

import hashlib
from typing import Any


class SilentRGB24FrameSinkError(ValueError):
    """Raised when RGB24 stream identity, order, or write semantics are invalid."""


class SilentRGB24FrameSink:
    """Validated sequential RGB24 pipe writer; the supplied stream remains caller-owned."""

    def __init__(
        self,
        stream: Any,
        *,
        scenario_id: str,
        width: int,
        height: int,
        fps: int,
        expected_frames: int,
        process_owner: str,
    ) -> None:
        for name, value in (("width", width), ("height", height), ("fps", fps), ("expected_frames", expected_frames)):
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise SilentRGB24FrameSinkError(f"{name} must be a positive integer")
        if not isinstance(scenario_id, str) or not scenario_id.strip():
            raise SilentRGB24FrameSinkError("scenario_id is required")
        if process_owner != "E1_ONLY":
            raise SilentRGB24FrameSinkError("only the existing E1 service may own the supplied process stream")
        if not callable(getattr(stream, "write", None)):
            raise SilentRGB24FrameSinkError("a caller-owned binary write stream is required")
        if not callable(getattr(stream, "flush", None)):
            raise SilentRGB24FrameSinkError("the caller-owned stream must expose flush()")
        self._stream = stream
        self.scenario_id = scenario_id
        self.width = width
        self.height = height
        self.fps = fps
        self.expected_frames = expected_frames
        self.process_owner = process_owner
        self._expected_bytes_per_frame = width * height * 3
        self._next_index = 0
        self._total_bytes = 0
        self._digest = hashlib.sha256()
        self._closed = False
        self._failed = False
        self._frame_digests: list[str] = []
        self._final_receipt: dict[str, Any] | None = None

    @property
    def frames_written(self) -> int:
        return self._next_index

    @property
    def failed(self) -> bool:
        return self._failed

    def write_frame(self, frame_index: int, rgb24: bytes | bytearray | memoryview) -> dict[str, Any]:
        if self._closed or self._failed:
            raise SilentRGB24FrameSinkError("sink is finalized or poisoned; no retry is permitted")
        if isinstance(frame_index, bool) or not isinstance(frame_index, int) or frame_index != self._next_index:
            raise SilentRGB24FrameSinkError("frame index must be contiguous, zero-based, and strictly increasing")
        if frame_index >= self.expected_frames:
            raise SilentRGB24FrameSinkError("frame index exceeds the declared frame count")
        try:
            view = memoryview(rgb24).cast("B")
        except (TypeError, ValueError) as exc:
            raise SilentRGB24FrameSinkError("frame payload must be a contiguous bytes-like buffer") from exc
        if view.nbytes != self._expected_bytes_per_frame:
            raise SilentRGB24FrameSinkError(
                f"RGB24 frame byte count mismatch: expected {self._expected_bytes_per_frame}, got {view.nbytes}"
            )
        frame_hash = hashlib.sha256(view).hexdigest()
        offset = 0
        try:
            while offset < view.nbytes:
                written = self._stream.write(view[offset:])
                if isinstance(written, bool) or not isinstance(written, int) or written <= 0 or written > (view.nbytes - offset):
                    raise SilentRGB24FrameSinkError("binary stream returned an invalid/zero partial-write count")
                offset += written
        except Exception as exc:
            self._failed = True
            if isinstance(exc, SilentRGB24FrameSinkError):
                raise
            raise SilentRGB24FrameSinkError(f"RGB24 stream write failed; sink is poisoned: {exc}") from exc
        self._digest.update(view)
        self._total_bytes += view.nbytes
        self._frame_digests.append(frame_hash)
        self._next_index += 1
        return {"frame_index": frame_index, "bytes": view.nbytes, "sha256": frame_hash}

    def finalize(self) -> dict[str, Any]:
        if self._final_receipt is not None:
            return dict(self._final_receipt)
        if self._failed:
            raise SilentRGB24FrameSinkError("cannot finalize a poisoned sink")
        if self._next_index != self.expected_frames:
            raise SilentRGB24FrameSinkError(
                f"frame cardinality mismatch: expected {self.expected_frames}, got {self._next_index}"
            )
        try:
            self._stream.flush()
        except Exception as exc:
            self._failed = True
            raise SilentRGB24FrameSinkError(f"caller-owned stream flush failed: {exc}") from exc
        self._closed = True
        self._final_receipt = {
            "schema": "C11E-SMOKE18-SILENT-RGB24-PIPE-SINK-RECEIPT-V1",
            "status": "PASS_IN_MEMORY_STREAM_NOT_MP4_ACCEPTANCE",
            "scenario_id": self.scenario_id,
            "process_owner": self.process_owner,
            "width": self.width,
            "height": self.height,
            "fps": self.fps,
            "pixel_format": "rgb24",
            "frames_written": self._next_index,
            "expected_frames": self.expected_frames,
            "bytes_written": self._total_bytes,
            "concatenated_rgb24_sha256": self._digest.hexdigest(),
            "per_frame_sha256": list(self._frame_digests),
            "audio": False,
            "pcm": False,
            "mux": False,
            "process_started_by_sink": False,
            "process_terminated_by_sink": False,
            "media_file_created_by_sink": False,
            "stream_closed_by_sink": False,
        }
        return dict(self._final_receipt)
