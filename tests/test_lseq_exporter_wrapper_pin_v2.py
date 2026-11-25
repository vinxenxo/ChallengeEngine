import hashlib, json, re, unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
PAYLOAD_ROOT = PACKAGE_ROOT / "payload"
WRAPPER = PAYLOAD_ROOT / "tools/c11d/d9/RUN_C11E_E6_LSEQ_EVIDENCE_EXPORT_V1.ps1"
MANIFEST = PACKAGE_ROOT / "PackageManifest.json"
INSTALLER = PACKAGE_ROOT / "INSTALL.ps1"

class ExporterWrapperPinTests(unittest.TestCase):
    def test_wrapper_pin_matches_declared_external_exporter(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        pins = [x for x in manifest.get("external_pins", []) if x.get("path") == "tools/c11d/d9/export_c11e_e6_loop_sequence_evidence_v1.py"]
        self.assertEqual(len(pins), 1)
        text = WRAPPER.read_text(encoding="utf-8-sig")
        matches = re.findall(r"(?m)^\$ExpectedScriptSha\s*=\s*'([0-9a-f]{64})'\s*$", text)
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0], pins[0]["sha256"])

    def test_stale_v2_digest_is_absent(self):
        text = WRAPPER.read_text(encoding="utf-8-sig")
        self.assertNotIn("19cd9b24562e6f0fe4c1fa70db5fd2e7fcf7ad3d6eea78fccec5fec61008b4f9", text)

    def test_v2_wrapper_is_replaced_by_exact_single_pin_change(self):
        self.assertEqual(hashlib.sha256(WRAPPER.read_bytes()).hexdigest(), "878d80838fb1702cf25e3e743e680c07f97c56d6b8fde7ce17811c63acb21737")

    def test_installer_captures_native_unittest_stderr_outside_powershell_error_stream(self):
        text = INSTALLER.read_text(encoding="utf-8-sig")
        self.assertIn("Start-Process -FilePath $PythonExe", text)
        self.assertIn("-RedirectStandardOutput $TestStdoutPath", text)
        self.assertIn("-RedirectStandardError $TestStderrPath", text)
        self.assertNotRegex(text, r"\$TestOutput\s*=\s*&\s*\$PythonExe\s+-m\s+unittest")
        self.assertIn("TARGETED_REGRESSION_TESTS=PASS/4_OF_4", text)

if __name__ == "__main__":
    unittest.main()
