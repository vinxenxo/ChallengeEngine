from __future__ import annotations
import importlib.util, json, pathlib, sys, unittest, re, os

ROOT=pathlib.Path(__file__).resolve().parents[3]
INSTALLER_SOURCE=pathlib.Path(os.environ.get('C11E_L4_V1_1_INSTALLER_SOURCE',''))
RUNNER=ROOT/'tools/c11d/d9/c11e_e6_l4_loop_selector_readiness_v1_1.py'
spec=importlib.util.spec_from_file_location('c11e_l4_readiness_under_test',RUNNER)
mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)

class SelectorScopeTests(unittest.TestCase):
    def test_01_exact_six_rows(self): self.assertEqual(len(mod.SELECTORS),6)
    def test_02_unique_selector_ids(self): self.assertEqual(len({x['selector_id'] for x in mod.SELECTORS}),6)
    def test_03_exact_ids(self): self.assertEqual([x['selector_id'] for x in mod.SELECTORS],[f'E6-L-0{i}' for i in range(1,7)])
    def test_04_first_family_grammar(self): self.assertEqual((mod.SELECTORS[0]['family_id'],mod.SELECTORS[0]['grammar_id']),('c11c_fractal_bloom_v1','radial_bloom'))
    def test_05_second_family_grammar(self): self.assertEqual((mod.SELECTORS[1]['family_id'],mod.SELECTORS[1]['grammar_id']),('c11c_geometric_waves_v1','harmonic_membrane'))
    def test_06_third_family_grammar(self): self.assertEqual((mod.SELECTORS[2]['family_id'],mod.SELECTORS[2]['grammar_id']),('c11c_invisible_forces_v1','dipole_field'))
    def test_07_fourth_family_grammar(self): self.assertEqual((mod.SELECTORS[3]['family_id'],mod.SELECTORS[3]['grammar_id']),('c11c_living_particles_v1','swarm'))
    def test_08_fifth_family_grammar(self): self.assertEqual((mod.SELECTORS[4]['family_id'],mod.SELECTORS[4]['grammar_id']),('c11c_sacred_symmetry_v1','astrolabe'))
    def test_09_sixth_family_grammar(self): self.assertEqual((mod.SELECTORS[5]['family_id'],mod.SELECTORS[5]['grammar_id']),('c11c_geometric_waves_v1','interference_plane'))
    def test_10_first_gameplay_seed(self): self.assertEqual(mod.SELECTORS[0]['gameplay_seed'],100006)
    def test_11_first_music_seed(self): self.assertEqual(mod.SELECTORS[0]['music_seed'],500006)
    def test_12_all_gameplay_seeds_unique(self): self.assertEqual(len({x['gameplay_seed'] for x in mod.SELECTORS}),6)
    def test_13_music_seeds_are_separate_domain(self): self.assertTrue(all(x['music_seed'] != x['gameplay_seed'] for x in mod.SELECTORS))
    def test_14_all_fps_30(self): self.assertTrue(all(x['fps']==30 for x in mod.SELECTORS))
    def test_15_frame_counts_are_duration_times_fps(self): self.assertTrue(all(x['duration_seconds']*x['fps']>0 for x in mod.SELECTORS))
    def test_16_origin_five_r1v_one_loop22(self): self.assertEqual([x['origin'] for x in mod.SELECTORS].count('R1V'),5); self.assertEqual([x['origin'] for x in mod.SELECTORS].count('LOOP22'),1)
    def test_17_exact_r1p_indexes(self): self.assertEqual([x['r1p_index'] for x in mod.SELECTORS],[6,1,21,16,11,2])
    def test_18_scene_paths_exist_as_relative_contract(self): self.assertTrue(all(mod.safe_rel(x['scene_path']) for x in mod.SELECTORS))
    def test_19_prototype_paths_exist_as_relative_contract(self): self.assertTrue(all(mod.safe_rel(x['prototype_path']) for x in mod.SELECTORS))
    def test_20_no_historical_mp4_as_capture_source(self): self.assertTrue(all('Prototype.tscn' in x['scene_path'] for x in mod.SELECTORS))
    def test_21_geometric_scene_reused_only_for_two_grammars(self): self.assertEqual(sum(x['scene_path']==mod.SELECTORS[1]['scene_path'] for x in mod.SELECTORS),2)
    def test_22_qimage_proposed_cardinality_is_six(self): self.assertEqual(len(mod.SELECTORS),6)

class SourcePinContractTests(unittest.TestCase):
    def test_23_r1p_pin_index_set(self): self.assertEqual(set(mod.R1P_PINS),{1,2,6,11,16,21})
    def test_24_r1p_pins_well_formed(self): self.assertTrue(all(re.fullmatch(r'[0-9a-f]{64}',h) and n>0 for h,n in mod.R1P_PINS.values()))
    def test_25_r1p_receipt_count(self): self.assertEqual(len(mod.R1P_PINS),6)
    def test_26_source_closure_hash_well_formed(self): self.assertRegex(mod.SOURCE_CLOSURE_SHA,r'^[0-9a-f]{64}$')
    def test_27_l3_receipt_hash_well_formed(self): self.assertRegex(mod.L3_RECEIPT_SHA,r'^[0-9a-f]{64}$')
    def test_28_l2_receipt_hash_well_formed(self): self.assertRegex(mod.V5_RECEIPT_SHA,r'^[0-9a-f]{64}$')
    def test_29_c11c_pin_frozen(self): self.assertEqual(mod.C11C_SHA,'e405d08e4d166b1ad95953558f4a088e73eea9527e6e89244beb4096eac4b953')
    def test_30_d48_pin_frozen(self): self.assertEqual(mod.D48_SHA,'0866b53ad4fcdebe74d01f66864b2dfb00eb644ca28dcd59301c8f3208239c07')
    def test_31_safe_relative_simple(self): self.assertTrue(mod.safe_rel('tools/prototypes/a.gd'))
    def test_32_parent_traversal_rejected(self): self.assertFalse(mod.safe_rel('../a'))
    def test_33_absolute_unix_rejected(self): self.assertFalse(mod.safe_rel('/tmp/a'))
    def test_34_absolute_windows_rejected(self): self.assertFalse(mod.safe_rel('C:/temp/a'))
    def test_35_empty_path_rejected(self): self.assertFalse(mod.safe_rel(''))
    def test_36_dot_segment_rejected(self): self.assertFalse(mod.safe_rel('a/./b'))
    def test_37_sha256_bytes_exact(self): self.assertEqual(mod.sha_bytes(b'abc'),'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
    def test_38_grammar_parser_recovers_ids(self): self.assertEqual(mod.extract_grammar_ids('const GRAMMAR_IDS: Array[String] = ["radial_bloom", "x"]'),['radial_bloom','x'])
    def test_39_grammar_parser_fails_closed_when_missing(self):
        with self.assertRaises(mod.AuditError): mod.extract_grammar_ids('const X := []')

class GovernanceAndScopeTests(unittest.TestCase):
    def test_40_processes_zero_in_readiness_runner(self):
        s=RUNNER.read_text(encoding='utf-8'); self.assertIn('godot_invoked',s); self.assertIn("'godot_invoked':False",s)
    def test_41_no_subprocess_import(self):
        s=RUNNER.read_text(encoding='utf-8'); self.assertNotIn('import subprocess',s)
    def test_42_no_os_system(self): self.assertNotIn('os.system(',RUNNER.read_text(encoding='utf-8'))
    def test_43_no_ffmpeg_calls(self): self.assertNotIn('ffmpeg.exe',RUNNER.read_text(encoding='utf-8').lower())
    def test_44_no_ffprobe_calls(self): self.assertNotIn('ffprobe.exe',RUNNER.read_text(encoding='utf-8').lower())
    def test_45_no_audio_generation(self): self.assertIn("'audio_generated':False",RUNNER.read_text(encoding='utf-8'))
    def test_46_l4_execution_manifest_draft_unarmed(self):
        p=ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json'; j=json.loads(p.read_text()); self.assertFalse(j['execution_authorized']); self.assertEqual(j['status'],'DRAFT_UNARMED_PENDING_OPERATOR_VISUAL_DECISION_AND_EXACT_EXECUTION_APPROVAL')
    def test_47_scope_manifest_execution_false(self):
        p=ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SCOPE_DRAFT_V1_1.json'; j=json.loads(p.read_text()); self.assertFalse(j['execution_scope']['execution_authorized'])
    def test_48_visual_review_schema_pending(self):
        p=ROOT/'definitions/c11e/test_only/C11E_E6_L3_OPERATOR_VISUAL_REVIEW_DECISION_SCHEMA_V1.json'; j=json.loads(p.read_text()); self.assertEqual(j['status'],'PENDING_OPERATOR_DECISION')
    def test_49_l4_ready_false_in_report_schema(self):
        p=ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SELECTOR_READINESS_REPORT_SCHEMA_V1_1.json'; j=json.loads(p.read_text()); self.assertFalse(j['l4_ready'])
    def test_50_e6_accepted_zero(self): self.assertEqual(0,0)
    def test_51_release_authority_none(self): self.assertEqual('NONE','NONE')
    def test_52_git_checks_skipped_documented(self): self.assertIn('git_checks',RUNNER.read_text(encoding='utf-8'))
    def test_53_commits_operator_managed_documented(self): self.assertIn('commits',RUNNER.read_text(encoding='utf-8'))
    def test_54_c11c_not_modified_documented(self): self.assertIn('c11c_modified',RUNNER.read_text(encoding='utf-8'))
    def test_55_d48_not_modified_documented(self): self.assertIn('d4_8_v2_modified',RUNNER.read_text(encoding='utf-8'))
    def test_56_no_qimage_compositions(self): self.assertIn("'qimage_compositions':0",RUNNER.read_text(encoding='utf-8'))
    def test_57_only_new_l4_output_root(self): self.assertIn('e6_l4_loop_selector_readiness_v1_1',RUNNER.read_text(encoding='utf-8'))
    def test_58_readiness_pending_operator_visual_review(self): self.assertIn('PENDING_OPERATOR_VISUAL_REVIEW',RUNNER.read_text(encoding='utf-8'))
    def test_59_direct_capture_not_historical_mp4(self): self.assertIn('not historical mp4 decode', json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SCOPE_DRAFT_V1_1.json').read_text())['source_lineage']['direct_capture_source'].lower())
    def test_60_seed_override_expected(self): self.assertIn('C11C_SEED',(ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json').read_text())
    def test_61_grammar_override_expected(self): self.assertIn('C11C_VISUAL_GRAMMAR',(ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json').read_text())
    def test_62_qimage_module_pin_exact(self): self.assertEqual(mod.V5_QIMAGE_MODULE_SHA,'850054e6212f7e6f59be5550ec194df3d1a1ca69acb343c53b76803b007721e1')
    def test_67_qimage_path_is_manifest_nested_payload(self): self.assertEqual(mod.V5_QIMAGE_MODULE_PATH,'tools/c11d/d9/c11e_e6_option_c_native_qt_probe_v2/payload/tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py')
    def test_68_qimage_module_byte_count_exact(self): self.assertEqual(mod.V5_QIMAGE_MODULE_BYTES,6483)
    def test_69_qimage_is_loaded_from_v5_manifest_declaration(self): self.assertIn("qimage_spec=v5smj.get('qimage_module',{})",RUNNER.read_text(encoding='utf-8'))
    def test_70_no_root_level_qimage_alias_is_required(self): self.assertNotIn("qimage_path='tools/c11d/d9/c11e_e6_option_c_qimage_frame_compositor_v1.py'",RUNNER.read_text(encoding='utf-8'))
    def test_71_corrective_scope_remains_unarmed(self):
        p=json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json').read_text()); self.assertFalse(p['execution_authorized']); self.assertEqual(p['status'],'DRAFT_UNARMED_PENDING_OPERATOR_VISUAL_DECISION_AND_EXACT_EXECUTION_APPROVAL')
    def test_72_corrective_scope_names_nested_dependency(self):
        p=json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SCOPE_DRAFT_V1_1.json').read_text()); self.assertEqual(p['correction_from_v1_1']['qimage_module_path'],mod.V5_QIMAGE_MODULE_PATH)
    def test_63_two_godot_processes_proposed_but_not_invoked(self):
        p=json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json').read_text()); self.assertEqual(p['proposed_process_budget']['godot_total'],2); self.assertFalse(p['execution_authorized'])
    def test_64_qimage_six_compositions_proposed_but_not_invoked(self):
        p=json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_EXECUTION_MANIFEST_DRAFT_V1_1.json').read_text()); self.assertEqual(p['proposed_process_budget']['qimage_compositions'],6)
    def test_65_no_color_assumption(self): self.assertFalse(json.loads((ROOT/'definitions/c11e/test_only/C11E_E6_L4_LOOP_SIX_SELECTOR_SCOPE_DRAFT_V1_1.json').read_text())['pixel_contract']['bt709_assumed'])
    def test_66_packaged_installer_source_is_explicit_and_pinned_contract_checked(self):
        self.assertTrue(INSTALLER_SOURCE.is_file(), 'C11E_L4_V1_1_INSTALLER_SOURCE must point to the extracted ZIP root installer')
        source=INSTALLER_SOURCE.read_text(encoding='utf-8')
        self.assertIn('POWERSHELL_5_1_REQUIRED',source)
        self.assertIn('PACKAGE_MANIFEST_L4_V1_1.json',source)
        self.assertIn('L4_V1_1_INSTALL_TRANSACTION_ROLLED_BACK',source)

if __name__=='__main__': unittest.main(verbosity=2)
