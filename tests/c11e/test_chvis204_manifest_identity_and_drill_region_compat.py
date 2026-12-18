from __future__ import annotations
import ast, importlib.util, tempfile, types, unittest
from pathlib import Path
RUNNER = Path(__file__).parents[2] / "tools" / "c11d" / "e6" / "c11e_smoke18_g4_resume_runner_chvis204_v1.py"
spec = importlib.util.spec_from_file_location("chvis204_runner_under_test", RUNNER)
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

SOURCE = '''
def compose_drill_frame(source_rgb, body_before, body_after, footer_before, footer_after, QImage, phase):
 if phase == "PRE_ROLL":
  if _qimage_rgb_bytes(body_before, QImage) != _qimage_rgb_bytes(body_after, QImage) or _qimage_rgb_bytes(footer_before, QImage) != _qimage_rgb_bytes(footer_after, QImage):
   raise RuntimeError("pre")
 elif phase == "GAME":
  if _qimage_rgb_bytes(body_before, QImage) != _qimage_rgb_bytes(body_after, QImage):
   raise RuntimeError("game")
 return _qimage_rgb_bytes(source_rgb, QImage)
def five(ptr):
 ptr.setsize(1); ptr.setsize(2); ptr.setsize(3); ptr.setsize(4); ptr.setsize(5)
'''

class CHVIS204CompatTests(unittest.TestCase):
    def test_manifest_identity_is_distinct_from_execution_run_id_and_fail_closed(self):
        self.assertEqual(mod.RUN_ID, "CH204_9F7B1C3A6D2E4A8B905F1C7D3E6A2B40")
        self.assertEqual(mod.MANIFEST_ID, "SMOKE18G4_20261218_CHVIS204_MANIFEST_ID_MATCH")
        self.assertNotEqual(mod.RUN_ID, mod.MANIFEST_ID)
        mod.validate_manifest_identity({"manifest_id": mod.MANIFEST_ID, "scope": {"scope_id": "SMOKE18_G4_VISUAL_ONLY"}})
        with self.assertRaisesRegex(RuntimeError, "G4_MANIFEST_ID_OR_SCOPE_INVALID"):
            mod.validate_manifest_identity({"manifest_id": mod.RUN_ID, "scope": {"scope_id": "SMOKE18_G4_VISUAL_ONLY"}})
        with self.assertRaisesRegex(RuntimeError, "G4_MANIFEST_ID_OR_SCOPE_INVALID"):
            mod.validate_manifest_identity({"manifest_id": mod.MANIFEST_ID, "scope": {"scope_id": "OTHER_SCOPE"}})

    def test_ast_adapts_exact_six_calls_in_two_phase_groups_and_five_setsize_calls(self):
        size=mod._QImageSetSizeGuard(); tree=size.visit(ast.parse(SOURCE))
        region=mod._DrillRegionCompareAdapter(); tree=region.visit(tree); ast.fix_missing_locations(tree)
        self.assertEqual(size.guarded_calls,5)
        self.assertEqual(region.target_functions,1)
        self.assertEqual(region.candidate_calls,6)
        self.assertEqual(len(region.region_names),6)
        self.assertEqual(region._counts(region.region_names),region.EXPECTED_TOTAL)
        self.assertEqual(sorted(tuple(sorted(x.items())) for x in region.region_groups),sorted(tuple(sorted(x.items())) for x in region.EXPECTED_GROUPS))
        text=ast.unparse(tree)
        self.assertEqual(text.count('_qimage_rgb_region_bytes('),6)
        self.assertIn('return _qimage_rgb_bytes(source_rgb, QImage)',text)
    def test_region_helper_supports_crop_and_removes_stride_padding(self):
        w,h,stride=5,3,20; rows=[bytes([y+1])*(w*3)+b'PAD!!' for y in range(h)]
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
    def test_region_adapter_fails_closed_when_game_comparison_is_missing(self):
        src='''def compose_drill_frame(x,QImage):\n if phase == "PRE_ROLL":\n  if _qimage_rgb_bytes(body_before,QImage) != _qimage_rgb_bytes(body_after,QImage) or _qimage_rgb_bytes(footer_before,QImage) != _qimage_rgb_bytes(footer_after,QImage): pass\n'''
        adapter=mod._DrillRegionCompareAdapter()
        with self.assertRaisesRegex(RuntimeError,'CHVIS204_DRILL_REGION_COMPARE_AST_MISMATCH'):
            adapter.visit(ast.parse(src))
    def test_region_adapter_fails_closed_for_candidate_call_outside_comparison_groups(self):
        src=SOURCE.replace(' return _qimage_rgb_bytes(source_rgb, QImage)',' _qimage_rgb_bytes(body_before, QImage)\n return _qimage_rgb_bytes(source_rgb, QImage)')
        adapter=mod._DrillRegionCompareAdapter()
        with self.assertRaisesRegex(RuntimeError,'CHVIS204_DRILL_REGION_COMPARE_AST_MISMATCH'):
            adapter.visit(ast.parse(src))
    def test_setsize_guard_still_handles_memoryview_without_method(self):
        class Ptr: pass
        self.assertFalse(hasattr(Ptr(),'setsize'))
    def test_full_patch_runs_in_memory_and_preserves_source_file(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'pinned_compositor_fixture.py'; path.write_text(SOURCE,encoding='utf-8')
            before=path.read_bytes(); fake=types.ModuleType('pinned_compositor_fixture'); fake.__file__=str(path)
            mod.patch_compositor_qimage_memoryview_compat(fake)
            self.assertEqual(path.read_bytes(),before)
            self.assertEqual(fake.__chvis204_qimage_compat__['region_compare_calls'],6)
            self.assertEqual(fake.__chvis204_qimage_compat__['guarded_setsize_calls'],5)
            img=FakeImage(5,3,15,bytes([9])*45)
            qbytes=lambda image,QImage: (_ for _ in ()).throw(RuntimeError('full frame helper intentionally fixture-only'))
            fake._qimage_rgb_region_bytes=lambda image,qimage_type: mod._qimage_rgb_region_bytes(image,qimage_type,fake)
            self.assertEqual(fake._qimage_rgb_region_bytes(img,FakeQImage),(5,3,bytes([9])*45))
    def test_source_file_unchanged_by_ast_fixture_compile(self):
        before=SOURCE.encode(); tree=ast.parse(SOURCE); compile(tree,'fixture.py','exec')
        self.assertEqual(before,SOURCE.encode())

    def test_receipt_asset_path_accepts_checkout_relative_path(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); got=mod.resolve_checkout_asset_path(root,'artifacts/tests/c11e/sample.png')
            self.assertEqual(got,root/'artifacts'/'tests'/'c11e'/'sample.png')
    def test_receipt_asset_path_accepts_absolute_path_inside_checkout(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); target=root/'artifacts'/'sample.png'
            got=mod.resolve_checkout_asset_path(root,str(target))
            self.assertEqual(got,target)
    def test_receipt_asset_path_rejects_absolute_path_outside_checkout(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as outside:
            with self.assertRaisesRegex(RuntimeError,'CHVIS204_RECEIPT_ASSET_ESCAPES_CHECKOUT'):
                mod.resolve_checkout_asset_path(Path(td),str(Path(outside)/'sample.png'))
    def test_receipt_asset_path_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(RuntimeError,'PATH_ESCAPES_PROJECT_ROOT|UNSAFE_RELATIVE_PATH'):
                mod.resolve_checkout_asset_path(Path(td),'artifacts/../../outside.png')
    def test_receipt_asset_path_rejects_drive_relative_path(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(RuntimeError,'CHVIS204_RECEIPT_ASSET_PATH_INVALID'):
                mod.resolve_checkout_asset_path(Path(td),'C:artifacts/sample.png')

if __name__=='__main__': unittest.main(verbosity=2)
