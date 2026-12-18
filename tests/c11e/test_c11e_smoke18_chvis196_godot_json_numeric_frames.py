from __future__ import annotations
import math
import unittest

def validate_godot_json_frames(frames, assertions):
    if not isinstance(frames, list) or not frames or not isinstance(assertions, list) or len(frames) != len(assertions):
        return False
    seen=set()
    normalized=[]
    for raw, assertion in zip(frames, assertions):
        if isinstance(raw, bool) or not isinstance(raw, (int, float)):
            return False
        number=float(raw)
        if not math.isfinite(number) or number < 0 or number > 2147483647 or not number.is_integer():
            return False
        frame=int(number)
        if frame in seen or not isinstance(assertion, dict):
            return False
        seen.add(frame)
        source=assertion.get('source_frame', -1)
        if isinstance(source, bool) or not isinstance(source, (int, float)):
            return False
        sn=float(source)
        if not math.isfinite(sn) or sn < 0 or sn > 2147483647 or not sn.is_integer() or int(sn) != frame:
            return False
        normalized.append(frame)
    return normalized

class TestGodotJsonNumericSampleGuard(unittest.TestCase):
    def test_integer_json_numbers_as_godot_floats_pass(self):
        frames=[0.0,209.0,419.0,420.0,479.0,539.0]
        assertions=[{'source_frame':float(x)} for x in frames]
        self.assertEqual(validate_godot_json_frames(frames,assertions),[0,209,419,420,479,539])
    def test_fractional_rejected(self):
        self.assertFalse(validate_godot_json_frames([1.5],[{'source_frame':1.5}]))
    def test_negative_rejected(self):
        self.assertFalse(validate_godot_json_frames([-1.0],[{'source_frame':-1.0}]))
    def test_duplicate_after_integer_conversion_rejected(self):
        self.assertFalse(validate_godot_json_frames([1.0,1.0],[{'source_frame':1.0},{'source_frame':1.0}]))
    def test_boolean_rejected(self):
        self.assertFalse(validate_godot_json_frames([True],[{'source_frame':1}]))
    def test_nonfinite_rejected(self):
        self.assertFalse(validate_godot_json_frames([float('nan')],[{'source_frame':float('nan')}]))
    def test_assertion_link_mismatch_rejected(self):
        self.assertFalse(validate_godot_json_frames([2.0],[{'source_frame':3.0}]))

if __name__ == '__main__':
    unittest.main()
