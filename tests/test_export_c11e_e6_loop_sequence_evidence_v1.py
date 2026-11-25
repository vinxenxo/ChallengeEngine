import importlib.util, json, tempfile, unittest, hashlib
from pathlib import Path
P=Path(__file__).parents[1]/'tools/c11d/d9/export_c11e_e6_loop_sequence_evidence_v1.py'
spec=importlib.util.spec_from_file_location('lseq_export',P); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class ExporterTests(unittest.TestCase):
 def test_expected_selector_cardinality(self): self.assertEqual(sum(m.EXPECTED_COUNTS.values()),3990)
 def test_safe_member_rejects_parent(self):
  with tempfile.TemporaryDirectory() as d:
   with self.assertRaises(m.AuditError): m.safe_member(Path(d),'../outside')
 def test_safe_member_accepts_nested(self):
  with tempfile.TemporaryDirectory() as d:
   p=m.safe_member(Path(d),'source/E6-L-01/a.json'); self.assertTrue(str(p).startswith(str(Path(d).resolve())))
 def test_rgb24_contract(self): self.assertEqual(720*1280*3,m.EXPECTED_RGB24_BYTES)
 def test_pts_contract(self): self.assertEqual((3990-1)*512,2042368)
 def test_source_jsonl_contract(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); folder=root/'source'/'E6-L-01'; (folder/'source_frames').mkdir(parents=True)
   (folder/'source_frames'/'frame_00000000.png').write_bytes(b'png')
   row={'frame_index':0,'pts':0,'duration_ticks':512,'time_base':'1/15360','source_png_path':'source_frames/frame_00000000.png','source_rgb24_sha256':'a'*64,'source_rgb24_bytes':2764800,'source_width':720,'source_height':1280,'source_pixel_format':'RGB24'}
   p=folder/'source_frames.jsonl'; p.write_text(json.dumps(row)+'\n')
   out=m.verify_jsonl(p,root,'E6-L-01',1,'SOURCE'); self.assertEqual(out['rows'],1); self.assertEqual(out['first_rgb24_sha256'],'a'*64)
 def test_composite_jsonl_contract(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); folder=root/'composited'/'E6-L-01'; (folder/'composited_frames').mkdir(parents=True)
   (folder/'composited_frames'/'frame_00000000.png').write_bytes(b'png')
   (root/'source'/'E6-L-01'/'source_frames').mkdir(parents=True)
   (root/'source'/'E6-L-01'/'source_frames'/'frame_00000000.png').write_bytes(b'png')
   row={'frame_index':0,'pts':0,'duration_ticks':512,'time_base':'1/15360','source':{'png_path':'source/E6-L-01/source_frames/frame_00000000.png','rgb24_sha256':'a'*64,'rgb24_bytes':2764800},'composite':{'png_path':'composited/E6-L-01/composited_frames/frame_00000000.png','png_sha256':'b'*64,'rgb24_sha256':'c'*64,'rgb24_bytes':2764800},'geometry':{'black_bands_and_gutters_verified':True},'resampler':'QImage_SmoothTransformation','color_transform_applied':False,'colorimetry':'UNDECLARED'}
   p=folder/'composited_frames.jsonl'; p.write_text(json.dumps(row)+'\n')
   out=m.verify_jsonl(p,root,'E6-L-01',1,'COMPOSITE'); self.assertEqual(out['rows'],1); self.assertEqual(out['last_rgb24_sha256'],'c'*64)
if __name__=='__main__': unittest.main()
