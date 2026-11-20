from __future__ import annotations
import hashlib, importlib.util, json, os, pathlib, sys, unittest
ROOT=pathlib.Path(__file__).resolve().parents[3]
AUDIT=ROOT/'tools/c11d/d9/c11e_e6_l4_manifest_preparation_v1.py'
INSTALLER_SOURCE=os.environ.get('C11E_L4_MANIFEST_PREPARATION_INSTALLER_SOURCE')
if not INSTALLER_SOURCE:
 raise RuntimeError('C11E_L4_MANIFEST_PREPARATION_INSTALLER_SOURCE must point to the exact extracted package installer')
INSTALLER=pathlib.Path(INSTALLER_SOURCE).resolve()
if not INSTALLER.is_file():
 raise RuntimeError('PACKAGED_INSTALLER_SOURCE_MISSING:'+str(INSTALLER))
PACKAGE_ROOT=INSTALLER.parent
PACKAGE_MANIFEST=PACKAGE_ROOT/'PACKAGE_MANIFEST_V1.json'
PATCH_MANIFEST=PACKAGE_ROOT/'PATCH_MANIFEST_V1.json'
if not PACKAGE_MANIFEST.is_file():
 raise RuntimeError('PACKAGED_MANIFEST_MISSING_BESIDE_INSTALLER:'+str(PACKAGE_MANIFEST))
if not PATCH_MANIFEST.is_file():
 raise RuntimeError('PATCH_MANIFEST_MISSING_BESIDE_INSTALLER:'+str(PATCH_MANIFEST))
spec=importlib.util.spec_from_file_location('c11e_l4_manifest_prep_under_test',AUDIT)
mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
DEC=ROOT/mod.DECISION_PATH; MAN=ROOT/mod.MANIFEST_PATH; POL=ROOT/mod.POLICY_PATH
class VisualDecisionTests(unittest.TestCase):
 def test_01_operator_decision_is_exact_accept(self):self.assertEqual(json.loads(DEC.read_text())['decision'],'ACCEPT_SMOOTH_TRANSFORMATION')
 def test_02_decision_scope_is_resampler_only(self):self.assertEqual(json.loads(DEC.read_text())['status'],'ACCEPTED_VISUAL_RESAMPLER_ONLY')
 def test_03_decision_is_bound_to_l2_receipt(self):self.assertEqual(json.loads(DEC.read_text())['review_scope']['qimage_composition_receipt_sha256'],mod.L2_RECEIPT_SHA)
 def test_04_decision_binds_source_and_composited_pngs(self):self.assertEqual([x['sha256'] for x in json.loads(DEC.read_text())['review_scope']['reviewed_images']],["39ae0a4df012faf1b2fd087443ccadf963bb59610affc2756c1732fa42669908","6e2039590b086d0c93f66f848be833175618606368ecba14f7b1e200cb5e333c"])
 def test_05_decision_does_not_authorize_execution(self):self.assertFalse(json.loads(DEC.read_text())['effects']['l4_execution_authorized'])
class ManifestTests(unittest.TestCase):
 def test_06_exact_six_selector_ids(self):self.assertEqual([x['selector_id'] for x in json.loads(MAN.read_text())['selectors']],mod.SELECTOR_IDS)
 def test_07_selectors_match_readiness_contract(self):self.assertEqual(json.loads(MAN.read_text())['selectors'],mod.EXPECTED_SELECTORS)
 def test_08_gameplay_seeds_unique(self):self.assertEqual(len({x['gameplay_seed'] for x in mod.EXPECTED_SELECTORS}),6)
 def test_09_music_seeds_unique(self):self.assertEqual(len({x['music_seed'] for x in mod.EXPECTED_SELECTORS}),6)
 def test_10_domains_are_distinct(self):self.assertTrue(all(x['gameplay_seed']!=x['music_seed'] for x in mod.EXPECTED_SELECTORS))
 def test_11_fps_and_frame_zero_contract(self):
  x=json.loads(MAN.read_text());self.assertEqual({r['fps'] for r in x['selectors']},{30});self.assertEqual(x['capture']['frame_index'],0)
 def test_12_no_colorimetry_assumption(self):
  x=json.loads(MAN.read_text());self.assertFalse(x['capture']['color_transform']);self.assertIn('NO_BT709',x['capture']['colorimetry'])
 def test_13_nested_qimage_path_and_pin(self):
  x=json.loads(MAN.read_text());self.assertEqual(x['consumer']['module'],mod.QIMAGE_PATH);self.assertEqual(x['consumer']['module_sha256'],mod.QIMAGE_SHA)
 def test_14_two_godot_six_qimage_budget(self):
  x=json.loads(MAN.read_text());self.assertEqual(x['process_budget']['godot_total_max'],2);self.assertEqual(x['process_budget']['qimage_compositions_max'],6)
 def test_15_godot_path_stays_unresolved(self):self.assertIsNone(json.loads(MAN.read_text())['tool_identity']['godot']['executable_path'])
 def test_16_executor_is_explicitly_not_implemented(self):self.assertEqual(json.loads(MAN.read_text())['executor']['status'],'NOT_IMPLEMENTED_NOT_PINNED')
 def test_17_manifest_remains_unarmed(self):
  x=json.loads(MAN.read_text());self.assertFalse(x['execution_authorized']);self.assertEqual(x['status'],'DRAFT_UNARMED_VISUAL_RESAMPLER_ACCEPTED_EXECUTOR_AND_TOOLCHAIN_PINS_PENDING')
 def test_18_successor_policy_not_approved(self):self.assertEqual(json.loads(MAN.read_text())['approval']['successor_policy'],'DRAFT_NOT_APPROVED')
 def test_19_execution_authorization_not_granted(self):self.assertEqual(json.loads(MAN.read_text())['approval']['operator_execution_authorization'],'NOT_GRANTED')
 def test_20_output_root_is_test_only(self):self.assertTrue(json.loads(MAN.read_text())['output']['root_template'].startswith('artifacts/tests/c11e/'))
 def test_21_no_media_or_dispatch_budget(self):
  x=json.loads(MAN.read_text())['process_budget'];self.assertEqual([x[k] for k in ('ffmpeg','ffprobe','audio','mux','dispatch','batch_id')],[0,0,0,0,0,0])
class GovernanceTests(unittest.TestCase):
 def test_22_c11c_pin_exact(self):self.assertEqual(json.loads(MAN.read_text())['governance']['c11c_frozen_manifest_sha256'],mod.C11C_SHA)
 def test_23_d48_pin_exact_and_blocked(self):
  x=json.loads(MAN.read_text());self.assertEqual(x['governance']['d4_8_v2_sha256'],mod.D48_SHA);self.assertEqual(x['governance']['d4_8_v2'],'BLOCKED_UNCHANGED')
 def test_24_policy_is_unarmed(self):
  x=json.loads(POL.read_text());self.assertFalse(x['execution_authorized']);self.assertEqual(x['status'],'DRAFT_UNARMED_NOT_APPROVED')
 def test_25_policy_does_not_change_d48(self):self.assertEqual(json.loads(POL.read_text())['relationship_to_d4_8_v2'],'Separate narrowly scoped TEST_ONLY proposal; does not edit, replace, override or unblock D4.8 V2')
 def test_26_auditor_has_no_subprocess_import(self):self.assertNotIn('import subprocess',AUDIT.read_text(encoding='utf-8').lower())
 def test_27_auditor_has_no_os_system(self):self.assertNotIn('os.system(',AUDIT.read_text(encoding='utf-8'))
 def test_28_auditor_writes_only_own_output_root(self):self.assertIn('e6_l4_manifest_preparation_v1/',AUDIT.read_text(encoding='utf-8'))
 def test_29_git_checks_skipped_and_operator_commits(self):
  x=json.loads(MAN.read_text())['governance'];self.assertEqual(x['git_checks'],'SKIPPED');self.assertEqual(x['commits'],'OPERATOR_MANAGED')
 def test_30_pins_are_well_formed(self):
  x=json.loads(MAN.read_text());self.assertRegex(x['predecessor_evidence']['l4_readiness_v1_1_receipt_sha256'],r'^[0-9a-f]{64}$')
class InstallerSafetyTests(unittest.TestCase):
 def test_31_self_ast_parse_is_required(self):self.assertIn('Parser]::ParseFile',INSTALLER.read_text(encoding='utf-8'))
 def test_32_sidecar_is_verified_inside_installer(self):self.assertIn('PACKAGE_SIDECAR_MISMATCH',INSTALLER.read_text(encoding='utf-8'))
 def test_33_extracted_manifest_is_bound_to_zip_entry(self):self.assertIn('EXTRACTED_PACKAGE_MANIFEST_DIFFERS_FROM_PINNED_ZIP',INSTALLER.read_text(encoding='utf-8'))
 def test_34_predecessors_preflight_before_first_payload_move(self):
  s=INSTALLER.read_text(encoding='utf-8');self.assertLess(s.index('PREDECESSOR_RECEIPTS_AND_SOURCES=PASS'),s.index('[System.IO.File]::Move($tmp,$p.Destination)'))
 def test_35_receipt_directory_precedes_payload_writes(self):
  s=INSTALLER.read_text(encoding='utf-8');self.assertLess(s.index('RECEIPT_DIRECTORY=PASS/CREATED_BEFORE_PAYLOAD_WRITES'),s.index('[System.IO.File]::Move($tmp,$p.Destination)'))
 def test_36_rollback_removes_only_hash_matching_owned_postimages(self):
  s=INSTALLER.read_text(encoding='utf-8');self.assertIn('if ($current -ne $c.PostSha) { continue }',s);self.assertIn('$tempFiles',s);self.assertIn('$backupNow -eq $c.PreSha',s);self.assertIn('$restored -ne $c.PreSha',s);self.assertLess(s.index("$changed.Add([pscustomobject]@{Kind='REPLACE'"),s.index('$backupSha=(Get-FileHash -LiteralPath $backupPath'))
 def test_37_running_installer_must_match_zip_entry(self):self.assertIn('RUNNING_INSTALLER_DIFFERS_FROM_PINNED_ZIP_ENTRY',INSTALLER.read_text(encoding='utf-8'))
 def test_38_package_root_must_be_disjoint_from_active_checkout(self):
  s=INSTALLER.read_text(encoding='utf-8');self.assertIn('PROJECT_ROOT_MISSING',s);self.assertIn('PACKAGE_ROOT_MUST_BE_DISJOINT_FROM_ACTIVE_CHECKOUT',s)
 def test_39_exact_package_inventory_is_declared(self):
  x=json.loads(PACKAGE_MANIFEST.read_text(encoding='utf-8'));p=json.loads(PATCH_MANIFEST.read_text(encoding='utf-8'));self.assertEqual(len(x['zip_members']),11);self.assertEqual(len(x['package_payloads']),10);self.assertEqual(len(p['replacements']),1);self.assertEqual(len(p['additions']),4)
 def test_40_package_manifest_is_resolved_from_extracted_installer_root(self):
  self.assertEqual(PACKAGE_MANIFEST.parent,INSTALLER.parent);self.assertNotEqual(PACKAGE_MANIFEST.parent,ROOT);self.assertTrue(PACKAGE_MANIFEST.is_file())
 def test_41_patch_manifest_declares_exact_test_replacement(self):
  x=json.loads(PATCH_MANIFEST.read_text(encoding='utf-8'));self.assertEqual(x['replacements'][0]['path'],'tests/c11e/e6_l4_manifest_preparation_v1/test_l4_manifest_preparation_v1.py');self.assertEqual(x['replacements'][0]['expected_preimage_sha256'],'7c58240334464c9d2bf97e6bf43dbfdacacc7444504b4a885bdf9d9fd7cc5a89')
 def test_42_package_member_inventory_is_unique_and_relative(self):
  x=json.loads(PACKAGE_MANIFEST.read_text(encoding='utf-8'));members=x['zip_members'];self.assertEqual(len(members),len(set(members)));self.assertTrue(all(not pathlib.PurePosixPath(p).is_absolute() and '..' not in pathlib.PurePosixPath(p).parts for p in members))
 def test_43_package_payload_inventory_covers_all_nonmanifest_members(self):
  x=json.loads(PACKAGE_MANIFEST.read_text(encoding='utf-8'));payload_paths={p['path'] for p in x['package_payloads']};self.assertEqual(payload_paths,set(x['zip_members'])-{'PACKAGE_MANIFEST_V1.json'})
if __name__=='__main__':unittest.main(verbosity=2)
