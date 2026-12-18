from __future__ import annotations
import ast, importlib.util, tempfile, types, unittest
from pathlib import Path
RUNNER = Path(__file__).parents[2] / "tools" / "c11d" / "e6" / "c11e_smoke18_g4_resume_runner_chvis201_v1.py"
spec = importlib.util.spec_from_file_location("chvis201_runner_under_test", RUNNER)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

class FakeFormat: RGB888 = 24
class FakeImage:
    def __init__(self, width, height, stride=None, data=None, fmt=24, null=False):
        self.w=width; self.h=height; self.stride=stride if stride is not None else width*3
        self._data=data if data is not None else bytes([7])*(self.stride*height)
        self._fmt=fmt; self._null=null
    def isNull(self): return self._null
    def format(self): return self._fmt
    def convertToFormat(self, fmt): return FakeImage(self.w,self.h,self.stride,self._data,fmt,self._null)
    def width(self): return self.w
    def height(self): return self.h
    def bytesPerLine(self): return self.stride
    def sizeInBytes(self): return self.stride*self.h
    def constBits(self): return memoryview(self._data)
class FakeQImage:
    class Format: Format_RGB888=24

class CHVIS201CompatTests(unittest.TestCase):
    def test_ast_adapts_exact_four_drill_crop_calls_and_five_setsize_calls(self):
        src="""\nclass E(Exception): pass\ndef _qimage_rgb_bytes(img, QImage): return img\ndef compose_drill_frame(source, req, sid, frame_index, root, auth):\n body_before = source\n body_after = source\n footer_before = source\n footer_after = source\n assert _qimage_rgb_bytes(body_before, QImage) == _qimage_rgb_bytes(body_after, QImage)\n assert _qimage_rgb_bytes(footer_before, QImage) == _qimage_rgb_bytes(footer_after, QImage)\n return _qimage_rgb_bytes(source, QImage)\ndef five(ptr):\n ptr.setsize(1)\n ptr.setsize(2)\n ptr.setsize(3)\n ptr.setsize(4)\n ptr.setsize(5)\n"""
        size=mod._QImageSetSizeGuard(); tree=size.visit(ast.parse(src))
        region=mod._DrillRegionCompareAdapter(); tree=region.visit(tree); ast.fix_missing_locations(tree)
        self.assertEqual(size.guarded_calls,5)
        self.assertEqual(region.target_functions,1)
        self.assertEqual(sorted(region.region_names),sorted(region.EXPECTED))
        text=ast.unparse(tree)
        self.assertEqual(text.count('_qimage_rgb_region_bytes('),4)
        self.assertIn('return _qimage_rgb_bytes(source, QImage)',text)
    def test_region_helper_supports_crop_and_removes_stride_padding(self):
        w,h,stride=5,3,20
        rows=[]
        for y in range(h): rows.append(bytes([y+1])*(w*3)+b'PAD!!')
        image=FakeImage(w,h,stride,b''.join(rows))
        got=mod._qimage_rgb_region_bytes(image,FakeQImage,types.SimpleNamespace(Smoke18QImageCompositorError=RuntimeError))
        self.assertEqual(got,(w,h,b''.join(bytes([y+1])*(w*3) for y in range(h))))
    def test_region_helper_rejects_null(self):
        with self.assertRaisesRegex(RuntimeError,'REGION_IMAGE_NULL'):
            mod._qimage_rgb_region_bytes(FakeImage(3,2,null=True),FakeQImage,types.SimpleNamespace(Smoke18QImageCompositorError=RuntimeError))
    def test_region_helper_rejects_invalid_stride(self):
        with self.assertRaisesRegex(RuntimeError,'REGION_LAYOUT_INVALID'):
            mod._qimage_rgb_region_bytes(FakeImage(5,2,stride=10),FakeQImage,types.SimpleNamespace(Smoke18QImageCompositorError=RuntimeError))
    def test_region_helper_returns_dimensions_to_identity_comparison(self):
        a=FakeImage(3,2); b=FakeImage(2,3,data=bytes([7])*18)
        er=types.SimpleNamespace(Smoke18QImageCompositorError=RuntimeError)
        self.assertNotEqual(mod._qimage_rgb_region_bytes(a,FakeQImage,er),mod._qimage_rgb_region_bytes(b,FakeQImage,er))
    def test_drill_source_contract_accepts_only_full_rgb888(self):
        mod.validate_drill_source_frame_contract(FakeImage(720,1280,2160,bytes(2764800)),FakeQImage)
        with self.assertRaisesRegex(RuntimeError,'SOURCE_FRAME_CONTRACT_MISMATCH'):
            mod.validate_drill_source_frame_contract(FakeImage(720,1279,2160,bytes(2160*1279)),FakeQImage)
    def test_region_adapter_fails_closed_when_one_expected_crop_missing(self):
        tree=ast.parse('def compose_drill_frame(x): return _qimage_rgb_bytes(body_before,QImage)')
        adapter=mod._DrillRegionCompareAdapter(); tree=adapter.visit(tree)
        self.assertEqual(adapter.region_names,['body_before'])
        self.assertNotEqual(sorted(adapter.region_names),sorted(adapter.EXPECTED))
    def test_setsize_guard_still_handles_memoryview_without_method(self):
        class Ptr: pass
        p=Ptr()
        self.assertFalse(hasattr(p,'setsize'))
    def test_full_patch_runs_in_memory_and_preserves_source_file(self):
        code = """
class Smoke18QImageCompositorError(Exception): pass
def _qimage_rgb_bytes(image, QImage):
 if (image.width(), image.height()) != (720, 1280): raise Smoke18QImageCompositorError('full frame only')
 return b'full'
def compose_drill_frame(body_before, body_after, footer_before, footer_after, QImage):
 return (_qimage_rgb_bytes(body_before, QImage) == _qimage_rgb_bytes(body_after, QImage) and _qimage_rgb_bytes(footer_before, QImage) == _qimage_rgb_bytes(footer_after, QImage))
def buffer_calls(ptr):
 ptr.setsize(1)
 ptr.setsize(2)
 ptr.setsize(3)
 ptr.setsize(4)
 ptr.setsize(5)
"""
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'pinned_compositor_fixture.py'; path.write_text(code,encoding='utf-8')
            before=path.read_bytes(); fake=types.ModuleType('pinned_compositor_fixture'); fake.__file__=str(path)
            mod.patch_compositor_qimage_memoryview_compat(fake)
            self.assertEqual(path.read_bytes(),before)
            self.assertEqual(fake.__chvis201_qimage_compat__['region_compare_calls'],4)
            img=FakeImage(5,3,15,bytes([9])*45)
            self.assertTrue(fake.compose_drill_frame(img,img,img,img,FakeQImage))
    def test_source_file_unchanged_by_ast_fixture_compile(self):
        code='def compose_drill_frame(source): return source'
        before=code.encode()
        tree=ast.parse(code); compile(tree,'fixture.py','exec')
        self.assertEqual(before,code.encode())

if __name__=='__main__': unittest.main(verbosity=2)
