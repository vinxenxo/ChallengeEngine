from __future__ import annotations
import argparse, hashlib, pathlib, sys

p=argparse.ArgumentParser(description="Check the exact CHVIS192 APPLY V2 PowerShell source contract")
p.add_argument("--installer-path", required=True)
a=p.parse_args()
path=pathlib.Path(a.installer_path)
if not path.is_file():
    print("INSTALLER_SOURCE_TEST=FAIL; INSTALLER_NOT_FOUND")
    raise SystemExit(2)
s=path.read_text(encoding="utf-8-sig")
checks={
    "uses_v2_zip_name": "$ZipName = 'SMOKE18_CHVIS192_G4_AUTHORIZED_EXECUTION_APPLY_20261216_V2.zip'" in s,
    "approval_key_uses_forward_slashes": "$approvalFileRel = $ExpectedRunRel + '/P13_BINDING_APPROVAL_' + $n + '.json'" in s,
    "register_leaf_checked": "P13_APPROVAL_REGISTER_PATH_INVALID" in s,
    "missing_payload_has_distinct_error": "P13_APPROVAL_PAYLOAD_MISSING" in s,
    "hash_mismatch_is_distinct": "P13_APPROVAL_PAYLOAD_HASH_MISMATCH" in s,
    "g4_approval_path_and_hash_crosschecked": "P13_G4_APPROVAL_PIN_INVALID" in s,
    "approval_sidecar_is_checked": "P13_APPROVAL_SIDECAR_INVALID" in s,
    "v2_bundle_test_is_required": "test_c11e_smoke18_chvis192_g4_authorized_bundle_v2.py" in s,
    "old_backslash_key_is_absent": "$ExpectedRunRel + '\\P13_BINDING_APPROVAL_'" not in s,
}
for k,v in checks.items(): print(("PASS " if v else "FAIL ")+k)
if not all(checks.values()):
    print("INSTALLER_SOURCE_TEST=FAIL")
    raise SystemExit(1)
print(f"INSTALLER_SOURCE_TEST=PASS; CHECKS={len(checks)}/{len(checks)}; SHA256={hashlib.sha256(path.read_bytes()).hexdigest()}")
