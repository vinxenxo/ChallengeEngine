from __future__ import annotations
import hashlib, importlib.util, pathlib

RUNNER = pathlib.Path(__file__).resolve().parents[2] / "tools/c11d/e6/c11e_smoke18_g4_resume_runner_chvis198_v1.py"

def load_runner():
    spec=importlib.util.spec_from_file_location("chvis198_runner_test", RUNNER)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module

class FakeImage:
    def __init__(self, data: bytes, width: int, height: int, stride: int):
        self._data=data; self._w=width; self._h=height; self._stride=stride
    def constBits(self): return memoryview(self._data)
    def sizeInBytes(self): return len(self._data)
    def bytesPerLine(self): return self._stride
    def width(self): return self._w
    def height(self): return self._h
    def isNull(self): return False
    def convertToFormat(self, _): return self

class FakeQImage:
    class Format:
        Format_RGBA8888=1
        Format_RGB888=2


def test_memoryview_buffer_is_read_without_legacy_setsize():
    runner=load_runner()
    # 2x2 RGBA, 12-byte stride: 8 data bytes + 4 padding per row.
    raw=bytes(range(24))
    img=FakeImage(raw,2,2,12)
    assert runner.qimage_const_buffer_bytes(img)==raw
    expected=raw[:8]+raw[12:20]
    assert runner.image_rgba_hash(img,FakeQImage)==hashlib.sha256(expected).hexdigest()
    assert runner.qimage_format_raw(img,FakeQImage.Format.Format_RGBA8888,2,2,4)==expected


def test_qimage_buffer_truncation_rejected():
    runner=load_runner()
    class ShortImage(FakeImage):
        def sizeInBytes(self): return len(self._data)+1
    img=ShortImage(bytes(range(16)),2,2,8)
    try: runner.qimage_const_buffer_bytes(img)
    except RuntimeError as e: assert "QIMAGE_CONST_BUFFER_TOO_SMALL" in str(e)
    else: raise AssertionError("truncated buffer accepted")


def test_runner_has_no_setsize_calls():
    text=RUNNER.read_text(encoding="utf-8-sig")
    assert ".setsize(" not in text

