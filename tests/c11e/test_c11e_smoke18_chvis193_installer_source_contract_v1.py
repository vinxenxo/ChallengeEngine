from pathlib import Path
import unittest, sys
class TestCHVIS193InstallerSourceContract(unittest.TestCase):
    def test_01_installer_path_argument_required(self): self.assertGreaterEqual(len(sys.argv),2)
    def test_02_native_ps51_ast_parse(self): self.assertIn("[System.Management.Automation.Language.Parser]::ParseFile",Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    def test_03_active_checkout_direct_two_pass(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig"); self.assertIn(r"C:\Users\vinxe\Projects\ChallengeEngineV01_STATELESS",s); self.assertIn("ACTIVE_CHECKOUT_DIRECT_TWO_PASS",s)
    def test_04_add_only_create_new_atomic_move(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig"); self.assertIn("FileMode]::CreateNew",s); self.assertIn("[IO.File]::Move",s); self.assertIn("ADD_ONLY",s)
    def test_05_durable_journal_and_exact_postimage_rollback(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig"); self.assertIn("Flush($true)",s); self.assertIn("Undo-ExactOwnedPostimages",s)
    def test_06_path_budget_and_short_temp_map(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig"); self.assertIn("220",s); self.assertIn("CONTROL_TEMP_PATHS=6/6",s)
    def test_07_no_checkout_clone_or_stage_copy(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig").lower(); self.assertNotIn("git clone",s); self.assertNotIn("copy-item",s); self.assertNotIn("staging_checkout",s)
    def test_08_validate_only_is_no_write(self):
        s=Path(sys.argv[1]).read_text(encoding="utf-8-sig"); self.assertIn("VALIDATE_ONLY_PREFLIGHT_PASS_NO_CHECKOUT_WRITES",s); self.assertIn("-ValidateOnly",s)
if __name__=="__main__": unittest.main(verbosity=2)
