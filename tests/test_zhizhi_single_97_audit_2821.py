import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'study' / 'research' / 'zhizhi-single-97-audit-2821-r1.py'

def chain(previous, delta_sha):
    payload = f'DLR-REGISTRY-R2\n{previous}\n{delta_sha}\n'.encode('ascii')
    return hashlib.sha256(payload).hexdigest()

class ZhizhiSingle97AuditTest(unittest.TestCase):
    def test_replay_and_summary(self):
        result = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)
        self.assertEqual(summary['cases'], 97)
        self.assertEqual(summary['parity_first_matches_JG'], 96)
        self.assertEqual(summary['rank_then_parity_matches_JG'], 57)
        self.assertEqual(summary['order_differences'], 41)
        self.assertEqual(summary['priority_after_乙酉六'], 40)
        self.assertEqual(summary['controls'], 56)
        self.assertEqual(summary['latest_batch_page_overlaps'], 16)
        self.assertEqual(summary['latest_batch_same_slot'], 1)
        self.assertEqual(summary['latest_batch_anchor'], 1)
        self.assertEqual(summary['latest_batch_other_half'], 14)

    def test_source_registry_recent_delta_chain(self):
        manifest = json.loads((ROOT / 'docs' / 'SOURCE-REGISTRY-R1.json').read_text(encoding='utf-8'))
        refs = manifest['deltas']
        last_ref, previous_ref = refs[-1], refs[-2]
        last_raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (last_ref['sha256'] + '.part')).read_bytes()
        previous_raw = (ROOT / 'docs' / 'source-registry' / 'objects' / (previous_ref['sha256'] + '.part')).read_bytes()
        self.assertEqual(len(last_raw), last_ref['bytes'])
        self.assertEqual(hashlib.sha256(last_raw).hexdigest(), last_ref['sha256'])
        self.assertEqual(len(previous_raw), previous_ref['bytes'])
        self.assertEqual(hashlib.sha256(previous_raw).hexdigest(), previous_ref['sha256'])
        last, previous = json.loads(last_raw.decode('utf-8')), json.loads(previous_raw.decode('utf-8'))
        for delta in (previous, last):
            # Registry v2 permits an append, a correction, or both.
            # A correction-only delta need not introduce a new witness.
            for field in ('entries', 'external_witnesses', 'corrections'):
                self.assertIsInstance(delta[field], list)
            self.assertTrue(any(delta[field] for field in ('entries', 'external_witnesses', 'corrections')))
            for field in ('entries', 'external_witnesses'):
                ids = [row['id'] for row in delta[field]]
                self.assertEqual(len(ids), len(set(ids)))
            # Full before/after and source integrity checks remain in
            # registry_compat / registry_transition and the pinned replay.
        previous_tip = chain(previous['previous_chain'], previous_ref['sha256'])
        self.assertEqual(last['previous_chain'], previous_tip)
        self.assertEqual(manifest['chain_tip'], chain(last['previous_chain'], last_ref['sha256']))

    def test_session_2822_triage_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-online-parity-triage-2822-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['explicit_online_sequence_matches'], 4)
        self.assertEqual(data['summary']['textual_clue_not_counted_as_sequence'], 1)
        self.assertEqual(data['summary']['original_417_new_same_slot_images_this_session'], 0)

    def test_session_2823_scan_access_scope(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-417-source-access-audit-2823-r1.json').read_text(encoding='utf-8'))
        self.assertTrue(data['verification']['file_page_metadata_verified'])
        self.assertFalse(data['verification']['pdf_bytes_downloaded'])
        self.assertFalse(data['verification']['ocr_performed'])
        self.assertEqual(data['verification']['target_folios_pending'], [65, 214, 221, 223])
        self.assertEqual(data['verification']['registered_witness'], 'DLR-WIT-6381')

    def test_session_2824_online_case_matrix(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-40-high-discrimination-online-text-audit-2824-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['summary']['cases'], 40)
        self.assertEqual(data['summary']['explicit_full_sequences'], 10)
        self.assertEqual(data['summary']['reconstructed_sequences'], 6)
        self.assertEqual(data['summary']['partial_positions_or_branch_sets'], 19)
        self.assertEqual(data['summary']['insufficient_text'], 5)
        self.assertEqual(data['summary']['duplicate_conflict'], 0)
        self.assertEqual(len(data['cases']), 40)

    def test_session_2826_wuyin_wuchen_reconciliation(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-wuyin-wuchen-mislabel-reconciliation-2826-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['alignment']['match_count'], 12)
        self.assertEqual(data['alignment']['copied_row_count'], 0)
        self.assertEqual(data['alignment']['A_rows_matching_wuyin_B_instead'], [])
        self.assertFalse(data['alignment']['A4_A5_full_text_duplicate_of_B4_B5'])
        self.assertFalse(data['wuyin_second_case']['A_block_entry']['valid_as_wuyin_evidence'])
        self.assertTrue(data['wuyin_second_case']['B_block_entry']['valid_as_wuyin_evidence'])
        self.assertEqual(data['wuyin_second_case']['B_block_entry']['course_type'], '知一，退茹，斩关，重阴，三奇')
        self.assertEqual(data['uw_alternative_scan']['pages'], 854)

    def test_session_2827_recheck_record(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-wuyin-wuchen-mislabel-reconciliation-2826-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['alignment']['match_count'], 12)
        self.assertEqual(data['alignment']['copied_row_count'], 0)
        self.assertEqual(data['blocks']['A']['rows'][3]['course_type'], '元首，奇化，元胎，地结')
        self.assertEqual(data['blocks']['A']['rows'][4]['course_type'], '重审，润下，旬化')

    def test_session_2828_two_copy_source_identity(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-two-copy-source-identity-2828-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['objects']['NCL_06570']['stitched_booklets'], 24)
        self.assertEqual(data['objects']['NCL_06570']['volumes'], 6)
        self.assertEqual(data['objects']['NCL_06570']['pdf_pages'], 901)
        self.assertEqual(data['objects']['UW_000BF1868C5Y821662']['volumes'], 7)
        self.assertEqual(data['objects']['UW_000BF1868C5Y821662']['pdf_pages'], 854)
        self.assertEqual(data['relationship_to_417']['status'], 'PLAUSIBLE_BUT_UNVERIFIED')
        self.assertIn('尚无原页证据将A/B分别归入UW《直指》或NCL《析义》', data['daizhige_blocks']['unresolved'])

    def test_session_2829_ncl_opening_and_li_shaoyan_lead(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-ncl-opening-and-li-shaoyan-audit-2829-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['ncl_06570']['inspected_preview_pages'], list(range(1, 31)))
        self.assertEqual(data['ncl_06570']['opening_page_observations']['4']['title_leaf'], '玉課')
        self.assertIn('同治歲次壬申', data['ncl_06570']['opening_page_observations']['4']['date_reading_candidate'])
        self.assertEqual(data['li_shaoyan_1911_catalogue']['pdf_page'], 84)
        self.assertIn('折義', data['li_shaoyan_1911_catalogue']['title_variant'])
        self.assertEqual(data['uw_digitization_identity']['physical_holder'], 'University of Washington Libraries')

    def test_session_2830_ncl_first_booklet_boundary_candidate(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-ncl-06570-pages31-60-booklet-boundary-2830-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['scan']['inspected_range'], [31, 60])
        self.assertEqual(data['boundary_candidate']['first_clear_boundary_candidate_at_pdf_page'], 49)
        self.assertEqual(data['boundary_candidate']['assessment'], 'STRONG_BINDING_UNIT_TRANSITION_CANDIDATE')
        self.assertFalse(data['updated_scope']['volume_booklet_map_complete'])
        self.assertEqual(data['updated_scope']['target_cases_found'], [])

    def test_session_2831_ncl_page61_100_sample_audit(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-ncl-06570-pages61-100-sample-audit-2831-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['scan']['file_pages'], 901)
        self.assertIn(100, data['scan']['visually_inspected_pages'])
        self.assertEqual(data['cumulative_boundary_status']['first_candidate'], 'NCL06570-BND-001 at PDF page 49: 46页文字末端，47–48空白，49–50蓝色封面/封底，51–52空白，53页开始下一段手写内容。')
        self.assertFalse(data['cumulative_boundary_status']['second_candidate_found_at_sample_points'])

    def test_session_2833_ze_cun_catalogue_crosswalk(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-ncl-ze-cun-catalogue-identity-2833-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['catalogue_match']['assessment'], 'HIGH_STRENGTH_BIBLIOGRAPHIC_MATCH_NOT_ITEM_IDENTITY_PROOF')
        self.assertEqual(data['catalogue_match']['volumes'], 6)
        self.assertEqual(data['catalogue_match']['booklets'], 24)
        self.assertEqual(data['provenance_hypothesis']['status'], 'PLAUSIBLE_BUT_UNVERIFIED')
        self.assertEqual(data['source_registry_delta']['new_source_ids'], ['DLR-SRC-0681', 'DLR-SRC-0682', 'DLR-SRC-0683', 'DLR-SRC-0684', 'DLR-SRC-0685'])
        self.assertEqual(data['source_registry_delta']['new_witness_ids'], ['DLR-WIT-6410', 'DLR-WIT-6411', 'DLR-WIT-6412', 'DLR-WIT-6413'])
        self.assertEqual(data['source_registry_delta']['rebound_witnesses'], {'DLR-WIT-6408': 'DLR-SRC-0681', 'DLR-WIT-6409': 'DLR-SRC-0682'})
        self.assertFalse(data['ncl_page_access']['pages_101_150_visually_inspected'])
        self.assertFalse(data['ncl_page_access']['page49_cover_title_read'])

    def test_session_2835_dual_ze_cun_catalogues_and_transfer_chronology(self):
        data = json.loads((ROOT / 'study' / 'data' / 'zhizhi-dual-zecun-catalogues-transfer-chronology-2835-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(data['catalogue_comparison']['shared_record']['volumes'], 6)
        self.assertEqual(data['catalogue_comparison']['shared_record']['booklets'], 24)
        self.assertEqual(data['catalogue_comparison']['assessment'], 'TWO_CATALOGUE_OBJECTS_SHARED_BIBLIOGRAPHIC_ENTRY_ITEM_IDENTITY_UNPROVEN')
        self.assertEqual(data['timeline']['initial_sealing_date'], '1945-09-17')
        self.assertEqual(data['timeline']['formal_handover_date'], '1946-05-18')
        self.assertEqual(data['timeline']['transfer_completion_date'], '1946-10-23')
        self.assertEqual(data['timeline']['conflicting_2010_report_date'], '1946-01')
        self.assertFalse(data['jinan_catalogue_identity']['relationship_to_chen_qun_nanjing_library_proven'])
        self.assertEqual(data['source_registry_delta']['new_source_ids'], ['DLR-SRC-0686', 'DLR-SRC-0687', 'DLR-SRC-0688', 'DLR-SRC-0689', 'DLR-SRC-0690'])
        self.assertEqual(data['source_registry_delta']['new_witness_ids'], ['DLR-WIT-6417', 'DLR-WIT-6418', 'DLR-WIT-6419', 'DLR-WIT-6420', 'DLR-WIT-6421', 'DLR-WIT-6422'])
        self.assertEqual(data['source_registry_delta']['rebound_witnesses']['DLR-WIT-6413'], 'DLR-SRC-0686')

if __name__ == '__main__':
    unittest.main()
