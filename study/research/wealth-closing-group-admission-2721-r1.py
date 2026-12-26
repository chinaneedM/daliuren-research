#!/usr/bin/env python3
"""Replay the admitted Cuiyan wealth closing text and its bounded old-value reuse.

No calendar, plate, five-element, xun-dun or prediction model is executed.
The optional HTML inputs must be the two fixed snapshots identified in the bundle.
"""
import argparse
import hashlib
import importlib.util
import json
from html.parser import HTMLParser
from pathlib import Path

DATA_PATH = 'study/data/cuiyan-wealth-closing-group-admission-2721-r1.json'
HELPER_PATH = 'study/research/absolute-wealth-window-admission-2718-r1.py'
HELPER_SHA256 = 'ddf9f86de256200b916aa5e84b10d97b50248bf88a6189e3c972560e200e23aa'
TARGET_SHA256 = 'd0e424ea0ecf7c7d454e857bcfcbfd2a3c44fbd74c364439e302bea1e67af8ad'
ORIGINAL_PARAGRAPHS = {'cuiyan_001h': [44,45,46,47,48], 'cuiyan_libokang': [883,885,887,889]}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def load_helper(root):
    path = root / HELPER_PATH
    assert digest(path.read_bytes()) == HELPER_SHA256, 'text helper changed'
    spec = importlib.util.spec_from_file_location('text_reference_helper_2718', path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    return helper

class HeadingReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.p_count = 0
        self.h2 = []
        self.current = None
    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            self.p_count += 1
        elif tag == 'h2':
            self.current = {'ordinal': len(self.h2)+1, 'after_p': self.p_count, 'parts': []}
            self.h2.append(self.current)
    def handle_endtag(self, tag):
        if tag == 'h2':
            self.current = None
    def handle_data(self, text):
        if self.current is not None:
            self.current['parts'].append(text)

def verify_group(bundle):
    group = bundle['literal_group']
    text = group['literal']
    assert len(text) == 638 and digest(text.encode()) == TARGET_SHA256
    assert group['sha256'] == TARGET_SHA256
    assert group['source_paragraph_ordinals'] == ORIGINAL_PARAGRAPHS
    windows = {w['id']:w for w in bundle['windows']}
    for source_id, ordinals in ORIGINAL_PARAGRAPHS.items():
        selected = [windows[x] for x in group['original_window_ids'][source_id]]
        assert [w['paragraph_ordinal'] for w in selected] == ordinals
        assert all(w['source_id'] == source_id and w['layer'] == 'ORIGINAL_ELECTRONIC_TEXT' for w in selected)
        assert all(w['class'] == ('o' if source_id == 'cuiyan_libokang' else None) for w in selected)
        assert all(w['span'] == [0,len(w['literal'])] for w in selected)
        assert ''.join(w['literal'] for w in selected) == text
        assert all(digest(w['literal'].encode()) == w['window_sha256'] for w in selected)
    assert group['raw_concatenation_equal'] is False
    assert group['internal_normalization'] is False
    assert group['raw_codepoints'] == {'cuiyan_001h':643,'cuiyan_libokang':638}
    assert group['last_sentence'] == '孟为四季之首，故主新，季则归墓，则旧矣。'
    assert text.endswith(group['last_sentence'])
    cursor = 0
    assert len(bundle['alignment_units']) == 6
    for unit in bundle['alignment_units']:
        a,b = unit['aggregate_span']
        assert a == cursor and a < b <= len(text)
        assert digest(text[a:b].encode()) == unit['sha256']
        for side in ['left','right']:
            result = ''
            for part in unit[side]:
                w = windows[part['window']]
                x,y = part['span']
                assert 0 <= x < y <= len(w['literal'])
                result += w['literal'][x:y]
            assert result == text[a:b]
        cursor = b
    assert cursor == len(text)
    cursor = 0
    for unit in bundle['reading_units']:
        a,b = unit['aggregate_span']
        assert a == cursor and unit['literal'] == text[a:b]
        assert digest(unit['literal'].encode()) == unit['sha256']
        cursor = b
    assert cursor == len(text)
    return text

def verify_admission(bundle, inputs, helper):
    text = verify_group(bundle)
    contracts = bundle['input_contracts']
    closed = contracts['closed_mouth_example']
    assert '如丙寅丁卯日，以酉为财，酉遁干癸是也。' in text
    assert closed['named_days'] == ['丙寅','丁卯']
    assert closed['wealth_branch'] == '酉' and closed['explicit_hidden_stem'] == '癸'
    assert closed['source_named_dun_method'] is None and closed['source_transmissions'] is None
    assert closed['source_full_chart'] is None and closed['observed_outcome'] is None
    assert contracts['quantity_examples']['token'] == '甲子'
    assert contracts['quantity_examples']['occurrences'] == text.count('甲子') == 2
    assert contracts['quantity_examples']['named_day_identity'] is None
    assert contracts['quantity_examples']['executable_amount_formula'] is None
    assert contracts['quantity_examples']['source_unit_mapping_complete'] is False
    assert contracts['speed_gate']['source_predicate'] == '无气无伤'
    assert contracts['speed_gate']['resolved_predicate'] is None
    assert contracts['speed_gate']['modern_predicate_promoted_to_source'] is False
    assert contracts['true_wealth_ke']['actor_phrase'] == '年月日时'
    assert contracts['true_wealth_ke']['affected_phrase'] == '龙上所遁之干'
    assert contracts['true_wealth_ke']['actor_stem_or_branch'] is None
    assert contracts['true_wealth_ke']['actor_quantifier'] is None
    assert contracts['recursive_ke']['stem_branch_referent'] is None
    assert contracts['next_year_old_wealth']['emended_year_word'] is None
    assert contracts['timing_rules_merged_into_one_algorithm'] is False
    assert contracts['parallel_passages_merged_into_one_chart'] is False
    cross = bundle['cross_reference_followup']
    assert cross['definition_window_count'] == len(cross['definition_windows']) == 6
    assert cross['distinct_definition_paragraphs'] == 5
    assert cross['external_examples_admitted_as_current_inputs'] is False
    assert all(x['source_body_includes'] is False and x['example_days_or_charts_imported'] is False for x in cross['definition_windows'])
    assert [x['term'] for x in cross['links']] == ['罗网','昴星','三奇','六仪']
    assert all(x['executable_formula'] is None for x in bundle['timing_paths'])
    assert len(bundle['timing_paths']) == 5
    scope = bundle['operation_scope']
    assert scope['source_named_days_admitted'] == ['丙寅','丁卯']
    assert scope['new_numerical_model_inputs'] == []
    assert not any(scope['new_domain_operations'].values())
    assert scope['new_http_source_requests'] == 0
    assert scope['old_domain_projections_executed'] == 0
    assert scope['next_body_admitted'] is False
    reuse = bundle['pinned_reuse']
    expected = {
      '丙寅': ('study/SESSION-1517-JIYINGQIAN-BINGYIN-D4-XUN-END-AND-DEATH-STATES-R1.md','丙寅属甲子旬','初酉财，旬遁癸'),
      '丁卯': ('study/SESSION-1529-JIYINGQIAN-DINGMAO-D2-D1-WEALTH-STEM-AND-UNRESOLVED-R1.md','甲子旬酉遁癸','酉金为丁财')}
    assert len(reuse['closed_mouth_pairs']) == 2
    reused = []
    for item in reuse['closed_mouth_pairs']:
        day = item['day']
        path, anchor, relation = expected[day]
        refs = [bundle['reference_catalog'][item[k]] for k in ['day_ref','value_ref']]
        assert len({r['file_id'] for r in refs}) == 1
        pin = bundle['prior_inputs'][refs[0]['file_id']]
        assert pin['path'] == path
        assert refs[0]['line_range_inclusive'] == [1,1]
        assert refs[1]['line_range_inclusive'] == [5,5]
        title = helper.resolve_id(bundle,inputs,item['day_ref'])
        value = helper.resolve_id(bundle,inputs,item['value_ref'])
        assert day in title and anchor in value and relation in value
        assert item['branch'] == '酉' and item['xun_dun_stem'] == '癸'
        assert item['imported_chart_fields'] == []
        reused.append({'day':day,'branch':'酉','xun_dun_stem':'癸'})
    assert [x['day'] for x in reused] == ['丙寅','丁卯']
    assert reuse['source_algorithm_identified'] is False
    return {'source_codepoints':len(text),'reading_units':len(bundle['reading_units']),
      'explicit_named_days':['丙寅','丁卯'],'reused_day_branch_pairs':reused,
      'quantity_named_day_admitted':False,'amount_formula_executable':False,
      'modern_gas_polarity_promoted':False,'source_algorithm_identified':False,
      'timing_paths':len(bundle['timing_paths']),'single_merged_chart':False,
      'new_domain_calculations':0,'observed_outcome':None}

def verify_sources(bundle, paths, helper):
    docs = {}
    for sid,path in paths.items():
        raw = path.read_bytes()
        pin = bundle['source_evidence'][sid]
        assert len(raw) == pin['snapshot']['utf8_bytes'] and digest(raw) == pin['snapshot']['sha256']
        docs[sid] = helper.parse_html(raw)
        assert len(docs[sid]) == pin['paragraph_count']
    for w in bundle['windows']:
        p = docs[w['source_id']][w['paragraph_ordinal']-1]
        assert p['attrs'].get('class') == w['class']
        assert p['article_paragraph_ordinal'] == w['article_paragraph_ordinal']
        assert p['class_paragraph_ordinal'] == w['class_paragraph_ordinal']
        assert digest(p['raw_text'].encode()) == w['paragraph_raw_sha256']
        assert digest(p['text'].encode()) == w['paragraph_trimmed_sha256']
        a,b = w['span']
        assert digest(p['text'][a:b].encode()) == w['window_sha256']
        if w['layer'] in ('ORIGINAL_ELECTRONIC_TEXT','ORIGINAL_CROSS_REFERENCE_ONLY'):
            assert p['text'][a:b] == w['literal']
        else:
            assert 'literal' not in w, 'continuous modern or next-body text stored as admitted original'
    assert docs['cuiyan_001h'][48]['text'] == ''
    assert docs['cuiyan_001h'][49]['text'] == '出行第七'
    assert docs['cuiyan_libokang'][889]['attrs'].get('class') == 't'
    heading = HeadingReader()
    heading.feed(paths['cuiyan_libokang'].read_bytes().decode('utf-8'))
    item = heading.h2[147]
    assert ''.join(item['parts']).strip() == '出行第七' and item['after_p'] == 890
    for definition in bundle['cross_reference_followup']['definition_windows']:
        for name in ['heading','volume']:
            recorded = definition[name]
            actual = heading.h2[recorded['h2_ordinal']-1]
            actual_text = ''.join(actual['parts']).strip()
            assert actual_text == recorded['literal'] and digest(actual_text.encode()) == recorded['text_sha256']
            assert actual['after_p'] < definition['paragraph_ordinal']
    return docs, {'fixed_snapshots':2,'original_windows':9,'modern_comparison_windows':4,
      'definition_dependency_windows':sum(w['layer']=='ORIGINAL_CROSS_REFERENCE_ONLY' for w in bundle['windows']),
      'target_codepoints':638,'admitted_text_equal':True,'raw_text_equal':False,
      'only_outer_whitespace_excluded':True,'internal_normalization':False,
      'exclusive_next_heading_verified':True,'new_http_requests':0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--bundle',type=Path)
    parser.add_argument('--cuiyan-001h-html',type=Path)
    parser.add_argument('--cuiyan-libokang-html',type=Path)
    args = parser.parse_args()
    helper = load_helper(args.repo)
    bundle = json.loads((args.bundle or args.repo/DATA_PATH).read_text())
    inputs = helper.read_prior(bundle,args.repo)
    projection = verify_admission(bundle,inputs,helper)
    assert projection == bundle['verification']['admission_projection']
    assert bool(args.cuiyan_001h_html) == bool(args.cuiyan_libokang_html), 'supply both fixed HTML snapshots'
    docs = None
    result = {'admission_projection':projection}
    if args.cuiyan_001h_html:
        docs, replay = verify_sources(bundle,{'cuiyan_001h':args.cuiyan_001h_html,'cuiyan_libokang':args.cuiyan_libokang_html},helper)
        assert replay == bundle['verification']['source_replay']
        result['source_replay'] = replay
    references = helper.verify_references(bundle,inputs,docs)
    expected = dict(bundle['verification']['reference_check'])
    if docs is None:
        expected['html_reference_text_digests_checked'] = 0
    assert references == expected
    result['reference_check'] = references
    result['fixed_html_replayed_this_run'] = docs is not None
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
