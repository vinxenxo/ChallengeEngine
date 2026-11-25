import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "tools" / "c11d" / "d9" / "APPROVE_C11E_E6_CHALLENGE_RUNTIME_READBACK_V1.ps1"
class ChallengeArgvGateComparatorV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.code = GATE.read_text(encoding="utf-8")
    def test_exact_eight_token_cardinality_and_fixed_switch_order(self):
        self.assertIn("$ActualArgv.Count -ne 8", self.code)
        self.assertIn("$ActualArgv[0] -cne '--headless'", self.code)
        self.assertIn("$ActualArgv[5] -cne '--'", self.code)
    def test_windows_paths_are_canonicalized_before_comparison(self):
        self.assertIn("[IO.Path]::GetFullPath($ActualProjectRoot).TrimEnd('\\')", self.code)
        self.assertIn("[IO.Path]::GetFullPath($ActualConfigRaw)", self.code)
        self.assertIn("[IO.Path]::GetFullPath($ActualEnvelopeRaw)", self.code)
        self.assertIn("[string]::Compare($ActualConfigCanonical, $ConfigPath, $true)", self.code)
    def test_relative_paths_and_dot_segments_fail_closed(self):
        self.assertIn("INVOCATION_RELATIVE_PATH_NOT_CANONICAL", self.code)
        self.assertIn("INVOCATION_ARGV_INPUT_PATH_HAS_DOT_SEGMENT", self.code)
        self.assertIn("INVOCATION_ARGV_INPUT_PATH_ESCAPE", self.code)
    def test_exact_canonical_inputs_and_original_file_pins_remain_mandatory(self):
        self.assertIn("CANONICAL_CONFIG_FILE_PIN_MISMATCH", self.code)
        self.assertIn("ENVELOPE_FILE_PIN_MISMATCH", self.code)
        self.assertIn("Assert-Sidecar -Path $EnvelopePath", self.code)
        self.assertIn("SOURCE_DEPENDENCY_PIN_MISMATCH", self.code)
    def test_forbidden_media_tokens_and_exact_scope_remain(self):
        for token in ("--write-movie", "--audio-output", "--movie", "--path-to-movie", "--render"):
            self.assertIn(token, self.code)
        self.assertIn("INVOCATION_COUNT_OR_FRAME_TOTAL_NOT_EXACT", self.code)
        self.assertIn("AUTHORIZATION_RECORD=CREATED_ONE_SHOT_TEST_ONLY; NO_PROCESS_EXECUTED", self.code)
    def test_one_shot_authorization_is_not_created_by_gate_before_user_approvals(self):
        self.assertIn("FINAL_CONSENT_MISMATCH", self.code)
        self.assertIn("GOVERNANCE_APPROVAL_MISMATCH", self.code)
        self.assertIn("NO_PROCESS_EXECUTED", self.code)
if __name__ == "__main__": unittest.main(verbosity=2)
