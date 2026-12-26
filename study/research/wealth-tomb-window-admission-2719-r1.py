"""Check a fixed Cuiyan window, literal admission and previously saved values.

The pinned 2718 module is loaded, and only its text/reference helpers are called.
Its old domain projection and main are not called. No new elemental, lifecycle,
plate or chart calculation runs.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import re
from pathlib import Path

DEFAULT='study/data/cuiyan-wealth-tomb-window-and-admission-2719-r1.json'
HELPER_PATH='study/research/absolute-wealth-window-admission-2718-r1.py'
HELPER_SHA='ddf9f86de256200b916aa5e84b10d97b50248bf88a6189e3c972560e200e23aa'
STEMS='甲乙丙丁戊己庚辛壬癸';BRANCHES='子丑寅卯辰巳午未申酉戌亥'

def digest(raw):return hashlib.sha256(raw).hexdigest()

def load_helper(root):
    path=root/HELPER_PATH
    assert digest(path.read_bytes())==HELPER_SHA,'fixed text helper changed'
    spec=importlib.util.spec_from_file_location('pinned_text_helpers_2718',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def literal_projection(text):
    match=re.fullmatch(r'财爻入墓，谓财爻坐于墓地，如(['+STEMS+']+)日(['+BRANCHES+']+)加于(['+BRANCHES+'])上是也。',text)
    assert match,'unexpected literal window'
    stems,family,seat=match.groups()
    assert list(stems)==['戊','己'] and list(family)==['亥','子'] and seat=='辰'
    assert not re.findall('['+STEMS+']['+BRANCHES+']日',text)
    return {'topic_label':'财爻入墓','definition_subject':'财爻','definition_position_predicate':'坐于墓地',
      'day_label':stems+'日','day_stem_tokens':list(stems),'named_sexagenary_day':None,'day_branch':None,
      'example_branch_family':family,'example_branch_tokens':list(family),'position_surface':family+'加于'+seat+'上',
      'branch_token_in_position_surface':seat,'source_declared_element_assignments':None,
      'source_declared_lifecycle_algorithm':None,'canonical_single_chart_upper_lower_pairs':None,'explicit_result_or_verdict':None}

def verify_literal(bundle):
    text=bundle['literal_target'];windows={x['id']:x for x in bundle['windows']}
    assert len(text)==26
    assert digest(text.encode())==windows['W01']['window_sha256']==windows['W02']['window_sha256']
    literal=literal_projection(text)
    assert len(bundle['literal_fields'])==15 and len({x['field'] for x in bundle['literal_fields']})==15
    assert literal=={x['field']:x['value'] for x in bundle['literal_fields']}
    return literal

def reuse_projection(bundle,inputs,h):
    literal=verify_literal(bundle);reuse=bundle['pinned_reuse'];conditional=bundle['conditional_interpretation']
    def resolve(eid):return h.resolve_id(bundle,inputs,eid)
    edge_ref=bundle['reference_catalog'][reuse['element_edge_ref']]
    assert bundle['prior_inputs'][edge_ref['file_id']]['path']=='study/data/relation-terms-referents-and-wealth-flow-2709-r1.json'
    assert edge_ref['json_pointer']=='/cases/0/edges/day_stem_to_observed'
    old=resolve(reuse['element_edge_ref'])
    assert old['from']=='日干' and old['to']=='所见神'
    copied={key:old[key] for key in ('from_element','to_element','relation')}
    assert copied==reuse['saved_element_edge']=={'from_element':'土','to_element':'水','relation':'OVERCOMES'}
    attributes=resolve(reuse['element_attributes_ref'])
    assert '戊己土' in attributes and '亥子水' in attributes and '辰戌丑未土' in attributes
    six_kin=resolve(reuse['six_kin_rule_ref'])
    assert six_kin['id']=='DLR-C1-R033' and '我克妻财' in six_kin['rule_or_condition']
    assert '不以课下位作我' in six_kin['exceptions_and_limits']
    table_text=resolve(reuse['lifecycle_table_ref'])
    match=re.search('(木/火/土/金/水)长生(['+BRANCHES+'/]+)，墓(['+BRANCHES+'/]+)，绝(['+BRANCHES+'/]+)',table_text)
    assert match,'fixed lifecycle table absent'
    elements=match[1].split('/');positions=match[3].split('/');assert len(elements)==len(positions)==5
    tombs=dict(zip(elements,positions));seat=literal['branch_token_in_position_surface']
    assert tombs['水']==tombs['土']==seat
    basis=resolve(reuse['lifecycle_rule_ref'])
    assert basis['id']=='DLR-C1-R048' and '顺行' in basis['rule_or_condition'] and '不套十干逆行' in basis['exceptions_and_limits']
    plate=resolve(reuse['plate_rule_ref']);assert plate['id']=='DLR-C1-R012' and plate['output']=='十二宫双射'
    candidates=[{'example_branch':branch,'underlying_position':seat} for branch in literal['example_branch_tokens']]
    labels=[{'day_stem':stem,'example_branch':branch,'underlying_position':seat} for stem in literal['day_stem_tokens'] for branch in literal['example_branch_tokens']]
    assert conditional['source_position_surface']==literal['position_surface']
    assert conditional['position_candidates']==candidates
    assert conditional['label_combinations']==labels
    assert conditional['label_scope']=='CONDITIONAL_FAMILY_EXPANSION_NOT_SOURCE_CASE_ENUMERATION'
    assert conditional['position_candidates_are_alternatives'] is True
    assert conditional['both_branches_on_one_single_chart_seat'] is False
    assert conditional['source_case_count'] is None and conditional['source_declares_this_scheme'] is False
    assert conditional['original_lifecycle_algorithm'] is None
    assert conditional['wealth_reference']=='日干戊或己本体之土'
    assert conditional['tomb_reference']=='候选财支亥或子本体之水'
    assert conditional['same_results_identify_reference'] is False
    assert conditional['modern_water_tomb_note_is_source_literal'] is False
    assert reuse['old_case_fields_imported']==[] and reuse['old_case_identities_merged'] is False
    assert all(x==0 for x in bundle['operation_scope']['new_domain_operations'].values())
    assert bundle['operation_scope']['new_complete_day_inputs']==[]
    layers=bundle['layer_controls']
    assert layers['definition_window_verdict'] is None and layers['source_verse_anchor']=='入墓苦'
    assert layers['modern_note_anchor']=='水墓于辰' and layers['ancient_algorithm_inferred_from_modern_note'] is False
    return {'element_edge_values_reused':1,'element_edge':copied,'old_value_sha256':h.value_digest(old),
      'old_table_tomb_pairs':[{'reference_element':element,'lookup_branch':tombs[element],'stage':'墓'} for element in ('水','土')],
      'conditional_label_combinations':labels,'label_count_is_source_case_count':False,
      'two_reference_errors_can_share_expected_results':True,'same_results_identify_reference':False,
      'new_element_edge_calculations':0,'new_stage_calculations':0,'new_complete_day_inputs':[],
      'old_case_fields_imported':[],'original_scheme_field':None,'conditional_scheme':'DLR-C1-R048'}

def verify_sources(bundle,paths,h):
    assert set(paths)==set(bundle['source_evidence'])=={'cuiyan_001h','cuiyan_libokang'}
    docs={}
    for key,path in paths.items():
        raw=path.read_bytes();s=bundle['source_evidence'][key]
        assert len(raw)==s['snapshot']['utf8_bytes'] and digest(raw)==s['snapshot']['sha256']
        docs[key]=h.parse_html(raw);assert len(docs[key])==s['paragraph_count']
    slices={}
    for w in bundle['windows']:
        p=docs[w['source_id']][w['paragraph_ordinal']-1];text=p['text'];a,b=w['span']
        assert digest(p['raw_text'].encode())==w['paragraph_raw_sha256']
        assert digest(text.encode())==w['paragraph_trimmed_sha256'] and len(text)==w['paragraph_trimmed_codepoints']
        assert p['attrs'].get('class')==w['class']
        assert p['article_paragraph_ordinal']==w['article_paragraph_ordinal'] and p['class_paragraph_ordinal']==w['class_paragraph_ordinal']
        assert 0<=a<b<=len(text) and b-a==w['codepoints']
        slices[w['id']]=text[a:b];assert digest(text[a:b].encode())==w['window_sha256']
        for anchor in w['anchors']:
            x,y=anchor['span'];assert a<=x<y<=b and text[x:y]==anchor['literal']
        if w['id'] in ('W01','W02'):
            assert text.count('财爻入墓，谓财爻坐于墓地，')==1
            assert text.index('财爻入墓，谓财爻坐于墓地，')==a
            assert text.index('初财末克',a)==b
            assert [m.start() for m in re.finditer('初财末克',text)]==w['next_topic_phrase_hits']
            for boundary in ('left_boundary','right_boundary'):
                x,y=w[boundary]['span'];assert text[x:y]==w[boundary]['literal']
            assert w['left_boundary']['span']==[a-10,a] and w['right_boundary']['span']==[b,b+5]
    assert slices['W01']==slices['W02']==bundle['literal_target']
    assert slices['W04']==slices['W05']=='入墓苦'
    modern=next(x for x in bundle['windows'] if x['id']=='W03')
    p=docs[modern['source_id']][modern['paragraph_ordinal']-1]['text'];a,b=modern['span']
    assert p[a:a+8]=='所谓「财爻入墓」' and p[b-2:b]=='）。' and p[b:b+8]=='所谓「初财末克」'
    assert '水墓于辰' in slices['W03'] and '水墓于辰' not in slices['W01']
    verify_literal(bundle)
    return docs,{'fixed_snapshots':2,'window_locators':5,'target_codepoints':26,'target_literal_equal':True,
      'internal_text_normalization':False,'next_title_first_hit_disambiguated':True,
      'verse_definition_modern_layers_separate':True,'modern_full_unit_boundaries_checked':True}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',nargs='?',default=DEFAULT);ap.add_argument('repo_root',nargs='?',default='.')
    ap.add_argument('--cuiyan-001h-html',type=Path);ap.add_argument('--cuiyan-libokang-html',type=Path);args=ap.parse_args()
    root=Path(args.repo_root);bundle=json.loads(Path(args.input).read_text());h=load_helper(root)
    helper_pin=bundle['prior_inputs']['H2718'];assert helper_pin['path']==HELPER_PATH and helper_pin['sha256']==HELPER_SHA
    inputs=h.read_prior(bundle,root);projection=reuse_projection(bundle,inputs,h)
    assert projection==bundle['verification']['reuse_projection']
    provided=[args.cuiyan_001h_html,args.cuiyan_libokang_html];docs=None
    if any(provided):
        if not all(provided):raise ValueError('Supply both fixed HTML snapshots')
        docs,proof=verify_sources(bundle,dict(zip(('cuiyan_001h','cuiyan_libokang'),provided)),h)
        assert proof==bundle['verification']['source_replay']
    references=h.verify_references(bundle,inputs,docs);expected=dict(bundle['verification']['reference_check'])
    expected['html_reference_text_digests_checked']=expected['html_reference_spans_checked'] if docs is not None else 0
    assert references==expected
    print(json.dumps({'reuse_projection':projection,'reference_check':references,'fixed_html_replayed_this_run':docs is not None},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
