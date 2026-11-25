from __future__ import annotations
import ast, inspect, unittest
from pathlib import Path
from c11e_e6_l4_attempt5_qimage_recovery_v6 import (validate_qimage_function_signature, compose_qimage_contract,
    validate_qimage_source_ast, validate_rgb_content, SELECTORS, V5_RUN_REL, V5_AUTH_SHA, QIMAGE_SHA, QIMAGE_REL, CONSENT_TOKEN,
    ACK_TOKEN, OUTPUT_NAMESPACE, AUTH_REL)

class QImage: pass
class FakeImage(QImage): pass
class FakeModule:
    def __init__(self): self.calls=[]
    def compose_rgb24_image(self, source_rgb24: bytes, source_width: int, source_height: int) -> QImage:
        self.calls.append((source_rgb24,source_width,source_height)); return FakeImage()

def converter(module,result):
    if not isinstance(result,FakeImage): raise AssertionError('wrong result')
    return b'validated-rgb24'

class QImageSignatureTests(unittest.TestCase):
    def test_actual_pinned_function_signature_is_exact(self):
        path=Path(__file__).resolve().parents[4] / QIMAGE_REL
        contract=validate_qimage_source_ast(path)
        self.assertEqual(contract['parameters'],['source_rgb24','source_width','source_height'])
        self.assertEqual(contract['annotations'],['bytes','int','int'])
        self.assertEqual(contract['return'],'QImage')
    def test_real_parameter_names_are_accepted(self):
        info=validate_qimage_function_signature(FakeModule().compose_rgb24_image)
        self.assertEqual(info['parameter_names'],['source_rgb24','source_width','source_height'])
    def test_legacy_executor_names_are_rejected(self):
        def wrong(source_bytes:bytes,width:int,height:int)->FakeImage: return FakeImage()
        with self.assertRaisesRegex(RuntimeError,'QIMAGE_API_PARAMETER_NAMES_MISMATCH'):
            validate_qimage_function_signature(wrong)
    def test_compose_uses_exact_pinned_positional_order(self):
        mod=FakeModule(); raw=bytes(2764800)
        out=compose_qimage_contract(mod,raw,converter)
        self.assertEqual(out,b'validated-rgb24')
        self.assertEqual(mod.calls,[(raw,720,1280)])
    def test_invalid_source_buffer_fails_before_call(self):
        mod=FakeModule()
        with self.assertRaisesRegex(RuntimeError,'SOURCE_RGB24_INPUT_CONTRACT_INVALID'):
            compose_qimage_contract(mod,b'x',converter)
        self.assertEqual(mod.calls,[])
    def test_default_arguments_are_rejected(self):
        def wrong(source_rgb24:bytes,source_width:int,source_height:int=1280)->FakeImage: return FakeImage()
        with self.assertRaisesRegex(RuntimeError,'QIMAGE_API_DEFAULTS_NOT_ALLOWED'):
            validate_qimage_function_signature(wrong)
    def test_keyword_only_parameters_are_rejected(self):
        def wrong(*,source_rgb24:bytes,source_width:int,source_height:int)->FakeImage: return FakeImage()
        with self.assertRaisesRegex(RuntimeError,'QIMAGE_API_PARAMETER_KIND_MISMATCH'):
            validate_qimage_function_signature(wrong)

class EvidenceContractTests(unittest.TestCase):
    def test_six_selector_cardinality(self): self.assertEqual(len(SELECTORS),6)
    def test_selector_order_is_exact(self): self.assertEqual([x['selector_id'] for x in SELECTORS],[f'E6-L-0{i}' for i in range(1,7)])
    def test_source_run_is_the_actual_v5_runtime_root(self): self.assertEqual(V5_RUN_REL,'artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1/E6L4EXECV1_20261124T160455Z_2A2F7CE3')
    def test_v5_authorization_is_pinned(self): self.assertEqual(V5_AUTH_SHA,'bd635c636de505771c64b069866766e1eebebc63f339bdba0a1cee749ccdb7f2')
    def test_all_six_rows_pin_origin_receipt_scene_and_prototype(self): self.assertTrue(all(set(('origin','r1p_receipt_sha256','scene_path','prototype_path')) <= set(x) for x in SELECTORS))
    def test_qimage_module_pin_is_exact(self): self.assertEqual(QIMAGE_SHA,'850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1')
    def test_new_run_namespace_matches_exact_policy_v4_approved_root(self): self.assertEqual(OUTPUT_NAMESPACE,'artifacts/tests/c11e/e6_l4_attempt5_capture_namespace_alignment_v1')
    def test_qimage_run_is_separate_from_and_does_not_nest_in_v5_source_run(self): self.assertTrue(V5_RUN_REL.startswith(OUTPUT_NAMESPACE+'/')); self.assertNotEqual(OUTPUT_NAMESPACE,V5_RUN_REL)
    def test_qimage_output_namespace_is_recorded_in_new_authorization_scope(self): self.assertIn("'qimage_output_namespace':OUTPUT_NAMESPACE",Path(__file__).with_name('c11e_e6_l4_attempt5_qimage_recovery_v6.py').read_text())
    def test_new_authorization_record_is_not_v5_record(self): self.assertEqual(AUTH_REL,'definitions/c11e/test_only/C11E_E6_L4_EXECUTION_AUTHORIZATION_RECORD_ATTEMPT5_QIMAGE_RECOVERY_V6.json')
    def test_ack_and_consent_are_v6_specific(self): self.assertIn('ATTEMPT_5',ACK_TOKEN); self.assertIn('QIMAGE_RECOVERY_V6',CONSENT_TOKEN)
    def test_no_godot_launch_in_recovery_contract(self):
        source=Path(__file__).with_name('c11e_e6_l4_attempt5_qimage_recovery_v6.py').read_text()
        self.assertIn("'godot_processes':0",source)
        self.assertIn("'godot_processes_to_launch':0",source)
        self.assertNotIn('subprocess.Popen',source)
    def test_recovery_uses_existing_capture_summary(self):
        source=Path(__file__).with_name('c11e_e6_l4_attempt5_qimage_recovery_v6.py').read_text()
        self.assertIn("'godot_capture_summary.json'",source)
        self.assertIn("PASS_CAPTURED_SIX_DIRECT_RGB24_FRAMES",source)
    def test_audit_precedes_authorization(self):
        source=Path(__file__).with_name('c11e_e6_l4_attempt5_qimage_recovery_v6.py').read_text()
        self.assertLess(source.index('source_audit=pre'),source.index('auth_sha=create_authorization'))
    def test_all_media_prohibitions_are_explicit(self):
        source=Path(__file__).with_name('c11e_e6_l4_attempt5_qimage_recovery_v6.py').read_text()
        for key in ("'ffmpeg':False","'ffprobe':False","'audio':False","'mux':False","'dispatch':False","'batch_id':False","'smoke18':False"):
            self.assertIn(key,source)
    def test_flat_grey_and_blank_source_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError,'SOURCE_FRAME_FLAT_GREY_OR_BLANK'):
            validate_rgb_content(bytes(2764800))
    def test_chromatic_source_samples_pass(self):
        raw=bytearray(2764800)
        for pix in range(720*1280):
            off=pix*3
            raw[off]=((pix*17)+13)&255
            raw[off+1]=((pix*37)+71)&255
            raw[off+2]=((pix*73)+191)&255
        result=validate_rgb_content(bytes(raw))
        self.assertGreaterEqual(result['chromatic_samples'],50)

if __name__=='__main__': unittest.main(verbosity=2)
