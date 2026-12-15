from __future__ import annotations
import copy, json, os, sys, unittest
from pathlib import Path

HERE=Path(__file__).resolve()
ROOT=Path(os.environ.get("SMOKE18_TEST_PROJECT_ROOT", HERE.parents[2])).resolve()
sys.path.insert(0,str(ROOT/"tools/c11d/d9"))
import c11e_e6_smoke18_v6_v2_contract_validator_v1 as validator

POLICY=ROOT/validator.POLICY_REL
CONTRACT=ROOT/validator.CONTRACT_REL
BINDING=ROOT/validator.BINDING_REL

def load():
    return (json.loads(POLICY.read_text(encoding="utf-8-sig")),
            json.loads(CONTRACT.read_text(encoding="utf-8-sig")),
            json.loads(BINDING.read_text(encoding="utf-8-sig")))

class Smoke18V6V2ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.policy,cls.contract,cls.binding=load()
    def check_base(self): return validator.validate_objects(copy.deepcopy(self.policy),copy.deepcopy(self.contract),copy.deepcopy(self.binding))
    def test_01_policy_exact_hash(self): self.assertEqual(validator.sha256_file(POLICY),validator.EXPECTED_POLICY_SHA256)
    def test_02_contract_exact_hash(self): self.assertEqual(validator.sha256_file(CONTRACT),validator.EXPECTED_CONTRACT_SHA256)
    def test_03_binding_exact_hash(self): self.assertEqual(validator.sha256_file(BINDING),validator.EXPECTED_BINDING_SHA256)
    def test_04_baseline_contracts_valid(self): self.assertEqual(self.check_base(),[])
    def test_05_p10_approval_exact(self): self.assertEqual(next(x for x in self.binding['approvals'] if x['id']=='P10')['sha256'],validator.EXPECTED_CONTRACT_SHA256)
    def test_06_p11_approval_exact(self): self.assertEqual(next(x for x in self.binding['approvals'] if x['id']=='P11')['sha256'],validator.EXPECTED_POLICY_SHA256)
    def test_07_policy_successor_id(self): self.assertEqual(self.policy['policy_id'],'C11E_E6_SMOKE18_VISUAL_SUCCESSOR_POLICY_DRAFT_V6_20261212')
    def test_08_matrix_v5_sha(self): self.assertEqual(self.policy['matrix_identity']['file_sha256'],'aa3d95a7e3c43fe36c8066a611e061a4382a84936531caf2813e576523f0148f')
    def test_09_matrix_root(self): self.assertEqual(self.policy['matrix_identity']['canonical_row_root_identity_sha256'],'7ba818f084577d2cbaf10a61d623ec8a041507d00dc1f716dc6045bb5335ecd9')
    def test_10_challenge_count(self): self.assertEqual(self.policy['exception_boundary']['rows'],18)
    def test_11_challenge_runtime_auths_stay_zero(self): self.assertEqual(self.policy['permitted_after_all_authorizations']['challenge']['runtime_authorizations_currently_granted'],0)
    def test_12_drill_uses_ffmpeg_pipe(self): self.assertEqual(self.policy['permitted_after_all_authorizations']['visual_drill']['frame_acquisition_route'],'ESTABLISHED_FFMPEG_CLI_DECODE_ONLY_RGB24_RAWVIDEO_STDOUT_PIPE_TO_IN_MEMORY_QIMAGE')
    def test_13_drill_only_six_ffmpeg_calls(self): self.assertEqual(self.policy['permitted_after_all_authorizations']['visual_drill']['ffmpeg_g4_allowance']['invocations'],6)
    def test_14_drill_no_filesystem_media(self): self.assertFalse(self.policy['permitted_after_all_authorizations']['visual_drill']['ffmpeg_g4_allowance']['filesystem_media_outputs'])
    def test_15_loop_source_lseq_only(self): self.assertEqual(self.policy['permitted_after_all_authorizations']['visual_loop']['source_branch'],'LSEQ_DIRECT_CAPTURE_ONLY')
    def test_16_loop_text_color_stays_undeclared(self): self.assertEqual(self.policy['permitted_after_all_authorizations']['visual_loop']['text_color'],'UNDECLARED_NO_INFERENCE')
    def test_17_loop_composition_stays_blocked(self): self.assertTrue(self.policy['permitted_after_all_authorizations']['visual_loop']['composition_blocked_until_text_color_source_approved'])
    def test_18_g4_not_authorized(self): self.assertFalse(self.policy['governance']['G4_authorized'])
    def test_19_g5_not_authorized(self): self.assertFalse(self.policy['governance']['G5_authorized'])
    def test_20_no_release_authority(self): self.assertEqual(self.policy['governance']['release_authority'],'NONE')
    def test_21_contract_rgba8888(self): self.assertEqual(self.contract['canonical_frame_representation']['normalized_pixel_format'],'QImage::Format_RGBA8888')
    def test_22_contract_review_total(self): self.assertEqual(234+self.contract['loop']['review_sample_rule']['png_total']+self.contract['drill']['review_sample_rule']['png_total'],306)
    def test_23_no_same_run_retry(self): self.assertEqual(self.contract['failure_and_retry']['same_run_retry'],'PROHIBITED')
    def test_24_no_foundation_route(self): self.assertIn('Media Foundation or other new Foundation decoder route',self.contract['drill']['decoder_route']['forbidden_alternatives'])

if __name__=='__main__': unittest.main(verbosity=2)
