#!/usr/bin/env python3
from __future__ import annotations
import hashlib, importlib.util, json, pathlib, unittest

ROOT=pathlib.Path(__file__).resolve().parents[3]
ADAPTER=ROOT/'tools/c11d/e6/c11e_smoke18_d9_execution_adapter_chvis212_v1.py'
spec=importlib.util.spec_from_file_location('chvis212_adapter',ADAPTER)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)


def fixture_plan():
    rows=[]
    selectors=[('CHALLENGE_001',540,270,193847,9,'E6-CH-01'),('CHALLENGE_002',600,300,987654,10,'E6-CH-02'),('CHALLENGE_004',900,450,314159,15,'E6-CH-04'),('CHALLENGE_005',420,210,998877,7,'E6-CH-05'),('CHALLENGE_006',540,270,884422,9,'E6-CH-06'),('CHALLENGE_007',600,300,7770001,10,'E6-CH-07')]
    for selector,frames,out,seed,dur,rowid in selectors:
        rows.append({'row_id':rowid,'family':'challenge','selector':selector,'source_mode':'CHALLENGE_FULL_FRAME_CAPTURE_REQUIRED','source_identity':{'canonical_definition_path':f'challenges/{selector}.json','canonical_definition_sha256':'a'*64,'gameplay_seed':seed},'source_timebase':{'fps':60,'frames':frames,'duration_seconds':dur},'source_frame_count':frames,'expected_output_frame_count':out,'expected_output_duration_seconds':dur,'planned_output_path':f'artifacts/tests/out/{selector}.mp4','output_video':{'codec':'h264','profile':'High','width':720,'height':1280,'fps':'30/1','frames':out,'duration_seconds':dur,'pixel_format':'yuv420p','color_range':'tv','audio_streams':0,'video_streams':1}})
    for i,frames in enumerate([660,690,660,600,690,690]):
        rows.append({'row_id':f'E6-L-{i+1:02d}','family':'visual_loop','selector':f'loop-{i+1}','source_mode':'LSEQ_DIRECT_CAPTURE_SOURCE_PNGS','source_identity':{'branch':'LSEQ_DIRECT_CAPTURE','canonical_input':'source_frames'},'source_reference_path':f'artifacts/loop/{i+1}.jsonl','source_frame_count':frames,'expected_output_frame_count':frames,'expected_output_duration_seconds':frames/30,'planned_output_path':f'artifacts/tests/out/L{i+1}.mp4'})
    for i,frames in enumerate([810,690,690,690,810,690]):
        rows.append({'row_id':f'E6-DR-{i+1:02d}','family':'visual_drill','selector':f'drill-{i+1}','source_mode':'E4C_NATIVE_SOURCE_MP4_VIDEO_ONLY','source_identity':{'decoder_policy':'VIDEO_ONLY; NO AUDIO STREAM MAPPED','video_file_written':False},'source_reference_path':f'artifacts/drill/{i+1}.mp4','source_frame_count':frames,'expected_output_frame_count':frames,'expected_output_duration_seconds':frames/30,'planned_output_path':f'artifacts/tests/out/D{i+1}.mp4'})
    return rows


def fixture_descriptor():
    entries=[]; ordinal=1
    for selector,frames,seed,rowid in [('CHALLENGE_001',540,193847,'E6-CH-01'),('CHALLENGE_002',600,987654,'E6-CH-02'),('CHALLENGE_004',900,314159,'E6-CH-04'),('CHALLENGE_005',420,998877,'E6-CH-05'),('CHALLENGE_006',540,884422,'E6-CH-06'),('CHALLENGE_007',600,7770001,'E6-CH-07')]:
        config=f'challenges/{selector}.json'
        for variant,music in [('A',840001),('B_REPEAT',840001),('C_CHANGED_MUSIC_SEED',840002)]:
            filename=f'{selector}_{variant}.json'
            epath=f'artifacts/envelopes/{filename}'; side=f'{epath}.sha256'; digest=(hex(ordinal)[2:]*64)[:64]
            entries.append({'ordinal':ordinal,'scenario_id':rowid,'selector':selector,'variant':variant,'gameplay_seed':seed,'music_seed':music,'fps':60,'frames':frames,'duration_seconds':frames/60,'canonical_definition':{'path':config,'sha256':'a'*64},'editorial_envelope':{'path':epath,'sha256':digest,'sidecar_path':side,'sidecar_sha256_expected':'b'*64},'runtime_authorized':False})
            ordinal+=1
    return {'schema':'C11E-CHALLENGE-RUNTIME-DESCRIPTOR-RECONCILIATION-V4','entries':entries}


class TestCHVIS212(unittest.TestCase):
    def test_exact_18_rows_and_6_per_family(self):
        rows=fixture_plan(); self.assertEqual(len(rows),18)
        self.assertEqual({f:sum(r['family']==f for r in rows) for f in ('challenge','visual_loop','visual_drill')},{'challenge':6,'visual_loop':6,'visual_drill':6})

    def test_exact_challenge_selector_order(self):
        groups=mod.build_challenge_groups(fixture_plan(),fixture_descriptor())
        self.assertEqual([x['selector'] for x in groups],mod.EXPECTED_SELECTORS)

    def test_all_challenge_groups_have_three_nested_probes(self):
        groups=mod.build_challenge_groups(fixture_plan(),fixture_descriptor())
        self.assertTrue(all(g['linked_probe_count']==3 for g in groups))

    def test_a_b_repeat_music_seed_and_c_changed_only(self):
        groups=mod.build_challenge_groups(fixture_plan(),fixture_descriptor())
        for g in groups:
            a,b,c=[x['music_seed_metadata'] for x in g['linked_probe_envelopes']]
            self.assertEqual(a,b); self.assertNotEqual(a,c); self.assertEqual(g['gameplay_seed'],fixture_descriptor()['entries'][(mod.EXPECTED_SELECTORS.index(g['selector']))*3]['gameplay_seed'])

    def test_challenge_native_timebase_exact(self):
        groups=mod.build_challenge_groups(fixture_plan(),fixture_descriptor())
        self.assertTrue(all(g['source_timebase']['fps']==60 for g in groups))

    def test_candidate_mapping_is_even_index_only_arithmetic(self):
        self.assertEqual([mod.source_frame_for_output_index(i) for i in range(5)],[0,2,4,6,8])

    def test_negative_output_index_rejected(self):
        with self.assertRaises(ValueError): mod.source_frame_for_output_index(-1)

    def test_non_integer_output_index_rejected(self):
        with self.assertRaises(ValueError): mod.source_frame_for_output_index(2.0)

    def test_six_phase_projection_tables_sum(self):
        frames={'CHALLENGE_001':540,'CHALLENGE_002':600,'CHALLENGE_004':900,'CHALLENGE_005':420,'CHALLENGE_006':540,'CHALLENGE_007':600}
        for selector,total in frames.items():
            p=mod.candidate_phase_projection(selector,total)
            self.assertEqual(sum(p['source_phase_frames'].values()),total)
            self.assertEqual(sum(p['candidate_output_phase_frames'].values()),total//2)
            self.assertEqual(p['status'],'ARITHMETIC_ONLY_PROPOSAL_NOT_ADOPTED')

    def test_zero_duration_phases_remain_zero(self):
        self.assertEqual(mod.candidate_phase_projection('CHALLENGE_005',420)['candidate_output_phase_frames'],{'HOOK':0,'GAME':210,'REVEAL':0,'CTA':0})

    def test_phase_table_rejects_bad_frame_total(self):
        with self.assertRaises(ValueError): mod.candidate_phase_projection('CHALLENGE_001',538)

    def test_phase_table_rejects_unsupported_selector(self):
        with self.assertRaises(ValueError): mod.candidate_phase_projection('CHALLENGE_003',540)

    def test_loop_uses_lseq_direct_source_frames(self):
        rows=mod.build_family_rows(fixture_plan(),'visual_loop')
        self.assertEqual(len(rows),6)
        self.assertTrue(all(r['source_identity']['branch']=='LSEQ_DIRECT_CAPTURE' for r in rows))

    def test_drill_is_video_only_and_no_media_foundation(self):
        rows=mod.build_family_rows(fixture_plan(),'visual_drill')
        self.assertEqual(len(rows),6)
        self.assertTrue(all('NO AUDIO STREAM' in r['decode_policy'] for r in rows))
        self.assertTrue(all('MEDIA FOUNDATION PROHIBITED' in r['decode_policy'] for r in rows))

    def test_exact_10170_frame_total(self):
        rows=fixture_plan()
        self.assertEqual(sum(r['expected_output_frame_count'] for r in rows),10170)

    def test_outputs_are_unique(self):
        rows=fixture_plan(); self.assertEqual(len({r['planned_output_path'] for r in rows}),18)

    def test_challenge_movie_maker_route_is_blocked_by_pcm(self):
        for g in mod.build_challenge_groups(fixture_plan(),fixture_descriptor()):
            self.assertEqual(g['challenge_capture_disposition'],'BLOCKED_PCM_LEAK_NO_PCM_FREE_CAPTURE_ROUTE')
            self.assertIsNone(g['historical_movie_maker_command'])

    def test_no_exact_argv_or_process_counts_are_emitted(self):
        rows=mod.build_family_rows(fixture_plan(),'visual_loop')+mod.build_family_rows(fixture_plan(),'visual_drill')
        self.assertTrue(all(r['exact_encode_argv'] is None for r in rows))
        self.assertTrue(all(r['exact_process_count'] is None for r in rows))

    def test_path_traversal_rejected(self):
        with self.assertRaises(ValueError): mod.safe_relative('../outside')

    def test_sidecar_exact_content(self):
        self.assertTrue(mod.verify_sidecar_text(b'abc  X.json\n','abc','X.json'))
        self.assertFalse(mod.verify_sidecar_text(b'abc X.json\n','abc','X.json'))

    def test_manifest_flags_remain_blocked(self):
        m=mod.build_manifest({'rows':fixture_plan(),'common_silent_video_contract':{'codec':'h264','audio_streams':0},'output_root':'artifacts/tests/out'},fixture_descriptor(),[])
        self.assertFalse(m['governance']['execution_authorized'])
        self.assertFalse(m['governance']['policy_approved'])
        self.assertFalse(m['governance']['d9_one_shot_created'])
        self.assertEqual(m['runtime_invocations']['GODOT'],0)

    def test_challenge_probe_descriptors_are_not_reclassified_as_authorizations(self):
        groups=mod.build_challenge_groups(fixture_plan(),fixture_descriptor())
        self.assertTrue(all(g['runtime_authorized'] is False for g in groups))

    def test_adapter_source_has_no_process_launch_api(self):
        source=ADAPTER.read_text(encoding='utf-8').lower()
        for token in ('subprocess','popen','os.system','createprocess','processstartinfo','shell=true'):
            self.assertNotIn(token,source)

    def test_adapter_has_only_validate_and_prepare_modes(self):
        source=ADAPTER.read_text(encoding='utf-8')
        self.assertIn('choices=["ValidateOnly","PrepareOnly"]',source)
        self.assertNotIn('Execute',source)

    def test_canonical_record_hash_is_stable(self):
        record={'a':1,'b':2,'record_sha256':'PENDING'}
        h1=mod.canonical_record_sha(record,'record_sha256')
        record['record_sha256']=h1
        self.assertEqual(mod.canonical_record_sha(record,'record_sha256'),h1)

    def test_chvis209_real_artifact_separates_file_sha_and_record_sha(self):
        fixture = ROOT/'tests/c11d/e6/fixtures/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.fixture.json'
        raw = fixture.read_bytes()
        plan = json.loads(raw.decode('utf-8'))
        self.assertEqual(hashlib.sha256(raw).hexdigest(), mod.PLAN_SHA)
        self.assertEqual(plan['record_sha256'], mod.PLAN_RECORD_SHA)
        self.assertNotEqual(mod.PLAN_SHA, mod.PLAN_RECORD_SHA)
        self.assertTrue(mod.verify_chvis209_plan_record_identity(plan))

    def test_chvis209_plan_identity_rejects_tampered_and_foreign_records(self):
        fixture = ROOT/'tests/c11d/e6/fixtures/C11E_D9_SILENT_VIDEO_MATERIALIZATION_EXECUTION_PLAN_CHVIS209_V1.fixture.json'
        plan = json.loads(fixture.read_text(encoding='utf-8'))
        tampered = dict(plan); tampered['status'] = 'TAMPERED'
        with self.assertRaisesRegex(ValueError, 'CHVIS209_PLAN_SELF_HASH_INVALID'):
            mod.verify_chvis209_plan_record_identity(tampered)
        foreign = dict(plan); foreign['status'] = 'FOREIGN_PLAN'
        foreign['record_sha256'] = mod.canonical_record_sha(foreign, 'record_sha256')
        with self.assertRaisesRegex(ValueError, 'CHVIS209_PLAN_IDENTITY_MISMATCH'):
            mod.verify_chvis209_plan_record_identity(foreign)

    def test_contract_and_gap_file_pins_match_successor_payloads(self):
        contract_bytes = (ROOT/mod.CONTRACT_REL).read_bytes()
        gaps_bytes = (ROOT/mod.GAPS212_REL).read_bytes()
        contract = json.loads(contract_bytes.decode('utf-8'))
        gaps = json.loads(gaps_bytes.decode('utf-8'))
        self.assertEqual(hashlib.sha256(contract_bytes).hexdigest(), mod.CONTRACT_SHA)
        self.assertEqual(hashlib.sha256(gaps_bytes).hexdigest(), mod.GAPS212_SHA)
        self.assertEqual(contract['record_sha256'], mod.canonical_record_sha(contract, 'record_sha256'))
        self.assertEqual(gaps['record_sha256'], mod.canonical_record_sha(gaps, 'record_sha256'))

    def test_metadata_bundle_is_exactly_four_files(self):
        m=mod.build_manifest({'rows':fixture_plan(),'common_silent_video_contract':{'codec':'h264','audio_streams':0},'output_root':'artifacts/tests/out'},fixture_descriptor(),[])
        b=mod.bundle_bytes(m)
        self.assertEqual(set(b),{'CHVIS212_EXECUTION_MANIFEST_V1.json','CHVIS212_EXECUTION_MANIFEST_V1.json.sha256','CHVIS212_EXECUTION_RECEIPT_V1.json','CHVIS212_EXECUTION_RECEIPT_V1.json.sha256'})

if __name__=='__main__': unittest.main(verbosity=2)
