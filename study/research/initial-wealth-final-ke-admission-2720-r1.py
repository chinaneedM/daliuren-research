"""Replay a fixed text window and project previously recorded values.

The pinned 2718 module supplies text/reference helpers only. No old domain
projection or main is called; no calendar, plate or relation model is rerun.
"""
from __future__ import annotations
import argparse,hashlib,importlib.util,json,re
from pathlib import Path

DEFAULT='study/data/cuiyan-initial-wealth-final-ke-admission-2720-r1.json'
HELPER_PATH='study/research/absolute-wealth-window-admission-2718-r1.py'
HELPER_SHA='ddf9f86de256200b916aa5e84b10d97b50248bf88a6189e3c972560e200e23aa'
STEMS='甲乙丙丁戊己庚辛壬癸';BRANCHES='子丑寅卯辰巳午未申酉戌亥'

def digest(raw):return hashlib.sha256(raw).hexdigest()
def load_helper(root):
    path=root/HELPER_PATH;assert digest(path.read_bytes())==HELPER_SHA
    spec=importlib.util.spec_from_file_location('pinned_text_helpers_2718',path)
    h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h);return h

def literal_projection(text):
    pattern=r'初财末克，如(['+STEMS+']['+BRANCHES+'])日三传(['+BRANCHES+']{3})，(['+BRANCHES+'])为日财丁神，奈为末(['+BRANCHES+'])遁(['+STEMS+'])所克，即不能得之也。'
    m=re.fullmatch(pattern,text);assert m,'unexpected literal window'
    day,order,wealth,last,dun=m.groups();assert (day,order,wealth,last,dun)==('癸亥','巳寅亥','巳','亥','癸')
    surface=wealth+'为日财丁神'
    result={'topic_label':'初财末克','example_intro':'如','named_day':day,'day_stem':day[0],'day_branch':day[1],
      'transmission_list_literal':order,'ordered_branch_tokens':list(order),'initial_by_list_position':order[0],
      'middle_by_list_position':order[1],'final_by_list_position':order[2],'separately_named_final_branch':last,
      'wealth_and_ding_surface':surface,'source_wealth_branch':wealth,'source_ding_label':'丁神','source_ding_labeled_branch':wealth,
      'overcoming_agent_surface':'末'+last+'遁'+dun,'source_final_dun_stem':dun,
      'source_named_dun_method':None,'source_middle_dun_stem':None,'source_initial_explicit_dun_predicate':None,
      'overcoming_patient_context':'前句'+surface+'之巳财／丁神','source_result_phrase':'即不能得之也'}
    for name in ['source_element_assignments','source_month_general','source_occupation_hour','source_delta','source_four_lessons',
      'source_heavenly_generals','source_xun_void_or_fallen_void','source_calendar_date','source_year_fate_season_actual_event_feedback']:
        result[name]=None
    return result

def verify_literal(bundle):
    windows={x['id']:x for x in bundle['windows']};text=bundle['literal_target'];fields=bundle['literal_fields']
    assert len(text)==38 and digest(text.encode())==windows['W01']['window_sha256']==windows['W02']['window_sha256']
    assert len(fields)==31 and len({x['field'] for x in fields})==31
    result=literal_projection(text);assert result=={x['field']:x['value'] for x in fields};return result

def expected_roles(literal,pairs):
    return [
      {'id':'day_stem','token':literal['day_stem'],'kind':'SOURCE_DAY_STEM'},
      {'id':'day_branch','token':literal['day_branch'],'kind':'SOURCE_DAY_BRANCH'},
      {'id':'initial_branch','token':literal['initial_by_list_position'],'kind':'REPORTED_LIST_POSITION'},
      {'id':'middle_branch','token':literal['middle_by_list_position'],'kind':'REPORTED_LIST_POSITION'},
      {'id':'final_branch','token':literal['separately_named_final_branch'],'kind':'SOURCE_SEPARATELY_NAMED_FINAL'},
      {'id':'initial_ding_label','token':literal['source_ding_label'],'kind':'SOURCE_ATTACHED_TITLE'},
      {'id':'initial_xun_stem','token':pairs[literal['initial_by_list_position']],'kind':'DECLARED_XUNDUN_OLD_VALUE'},
      {'id':'final_reported_stem','token':literal['source_final_dun_stem'],'kind':'SOURCE_REPORTED_DUN_STEM'}]

def reuse_projection(bundle,inputs,h):
    lit=verify_literal(bundle);r=bundle['pinned_reuse'];conditional=bundle['conditional_interpretation']
    def resolve(eid):return h.resolve_id(bundle,inputs,eid)
    for key,lines in [('day_identity_ref',[3,3]),('old_table_header_ref',[4,4]),('old_table_row_ref',[9,9])]:
        ref=bundle['reference_catalog'][r[key]];pin=bundle['prior_inputs'][ref['file_id']]
        assert pin['path']=='study/SESSION-1941-GUIHAI-TWELVE-POSITION-STRUCTURAL-REPLAY-R1.md'
        assert pin['sha256']=='dcf5bd20320a428e13ce9c505d4a6d03fc6adb2aca86979ca1a5640722864a8b'
        assert ref['line_range_inclusive']==lines
    day_text=resolve(r['day_identity_ref']);assert day_text.startswith(lit['named_day']+'第60日，') and '甲寅旬' in day_text
    head=[x.strip() for x in resolve(r['old_table_header_ref']).strip().strip('|').split('|')]
    row=[x.strip() for x in resolve(r['old_table_row_ref']).strip().strip('|').split('|')]
    assert len(head)==len(row) and len(set(head))==len(head)
    saved=dict(zip(head,row));assert saved['三传候选']==lit['transmission_list_literal'] and len(saved['旬遁'])==3
    stored_pairs=dict(zip(saved['三传候选'],saved['旬遁']))
    pairs={b:stored_pairs[b] for b in [lit['initial_by_list_position'],lit['separately_named_final_branch']]}
    assert pairs==r['selected_xun_pairs']=={'巳':'丁','亥':'癸'} and pairs[lit['separately_named_final_branch']]==lit['source_final_dun_stem']
    xun=resolve(r['xun_rule_ref']);assert xun['id']=='DLR-C1-R031'
    ding=resolve(r['same_day_ding_ref']);assert ding['id']=='DLR-C2-R033'
    assert '癸亥属甲寅旬' in ding['example_or_counterexample'] and '旬丁巳' in ding['example_or_counterexample']
    assert '元遁甲癸丁不能替代' in ding['exceptions_and_limits']
    attr=resolve(r['element_attributes_ref']);assert all(x in attr for x in ['壬癸水','亥子水','丙丁火','巳午火'])
    kin=resolve(r['wealth_rule_ref']);assert kin['id']=='DLR-C1-R033' and '我克妻财' in kin['rule_or_condition']
    edge_ref=bundle['reference_catalog'][r['element_edge_ref']]
    assert bundle['prior_inputs'][edge_ref['file_id']]['path']=='study/data/relation-terms-referents-and-wealth-flow-2709-r1.json'
    assert edge_ref['json_pointer']=='/cases/1/edges/day_stem_to_observed'
    old=resolve(r['element_edge_ref']);assert old['from']=='日干' and old['to']=='所见神'
    value={k:old[k] for k in ('from_element','to_element','relation')}
    assert value==r['saved_element_edge']=={'from_element':'水','to_element':'火','relation':'OVERCOMES'}
    dual_text=resolve(r['single_query_dual_method_ref'])
    m=re.search('癸亥D3：四课(['+BRANCHES+']{4})，旬(['+STEMS+']{4})、元(['+STEMS+']{4})',dual_text);assert m
    pos=m[1].index(lit['initial_by_list_position']);assert m[2][pos]==m[3][pos]==pairs[lit['initial_by_list_position']]
    assert r['single_query_dual_method_comparison']=={'day':'癸亥','query_branch':'巳','xun_stem':'丁','wuzi_stem':'丁','other_pair_compared':False}
    assert bundle['typed_roles']==expected_roles(lit,pairs)
    assert len({x['id'] for x in bundle['typed_roles']})==8
    endpoints=[('DAY_WEALTH','day_stem','initial_branch',None),
      ('FINAL_DUN_TO_BRANCH','final_reported_stem','initial_branch','CUIYAN-2720-KE-01'),
      ('FINAL_DUN_TO_DING','final_reported_stem','initial_xun_stem','CUIYAN-2720-KE-01'),
      ('BRANCH_VALUE_CONTROL','final_branch','initial_branch',None)]
    views=bundle['relation_views'];assert len(views)==4
    for view,expected in zip(views,endpoints):
        assert tuple(view[k] for k in ('id','from_role','to_role','source_ke_claim_id'))==expected
        assert view['value']==value and view['old_value_ref']==r['element_edge_ref']
    assert conditional['source_ke_claim_count']==1 and conditional['typed_views_are_separate_source_events'] is False
    assert conditional['source_patient_is_day_stem'] is False and conditional['source_dun_method_named'] is None
    assert conditional['initial_hidden_stem_source_literal'] is None and conditional['middle_hidden_stem_source_literal'] is None
    assert conditional['other_dun_methods_excluded'] is False and conditional['hai_pair_dual_method_compared'] is False
    assert conditional['wuzi_ding_can_replace_xun_ding'] is False
    assert conditional['observed_financial_outcome'] is None and conditional['final_gui_role_merged_with_day_gui'] is False
    assert conditional['final_hai_coordinate_merged_with_day_hai'] is False
    assert r['old_chart_fields_imported']==[] and r['old_case_identities_merged'] is False
    assert all(v==0 for v in bundle['operation_scope']['new_domain_operations'].values())
    assert bundle['operation_scope']['old_domain_projections_executed']==0
    return {'day_identity_reused':'癸亥','declared_xun_context':'甲寅','selected_xun_pairs':pairs,
      'element_edge_values_reused':1,'element_edge':value,'old_edge_sha256':h.value_digest(old),
      'single_query_dual_method_comparison':r['single_query_dual_method_comparison'],'typed_roles':8,'relation_views':4,
      'source_ke_claim_count':1,'source_algorithm_identified':False,'old_chart_fields_imported':[],
      'new_calendar_calculations':0,'new_element_edge_calculations':0,'new_plate_or_chart_calculations':0}

def verify_sources(bundle,paths,h):
    assert set(paths)==set(bundle['source_evidence'])=={'cuiyan_001h','cuiyan_libokang'}
    docs={};slices={}
    for key,path in paths.items():
        raw=path.read_bytes();spec=bundle['source_evidence'][key]
        assert len(raw)==spec['snapshot']['utf8_bytes'] and digest(raw)==spec['snapshot']['sha256']
        docs[key]=h.parse_html(raw);assert len(docs[key])==spec['paragraph_count']
    for w in bundle['windows']:
        p=docs[w['source_id']][w['paragraph_ordinal']-1];text=p['text'];a,b=w['span']
        assert digest(p['raw_text'].encode())==w['paragraph_raw_sha256']
        assert digest(text.encode())==w['paragraph_trimmed_sha256'] and len(text)==w['paragraph_trimmed_codepoints']
        assert p['attrs'].get('class')==w['class'] and p['article_paragraph_ordinal']==w['article_paragraph_ordinal']
        assert p['class_paragraph_ordinal']==w['class_paragraph_ordinal']
        assert 0<=a<b<=len(text) and b-a==w['codepoints']
        slices[w['id']]=text[a:b];assert digest(text[a:b].encode())==w['window_sha256']
        for anchor in w['anchors']:
            x,y=anchor['span'];assert a<=x<y<=b and text[x:y]==anchor['literal']
        if w['id'] in ('W01','W02'):
            assert b==len(text) and text.index('初财末克，如癸亥日三传巳寅亥')==a
            assert [m.start() for m in re.finditer('初财末克',text)]==w['topic_phrase_hits']
            assert text[b-7:b]=='即不能得之也。'
        if w['id']=='W03':assert a==301 and b==len(text)==361 and text[a:a+8]=='所谓「初财末克」'
    assert slices['W01']==slices['W02']==bundle['literal_target']
    assert slices['W04']==slices['W05']=='初财末克复何求？'
    assert len(slices['W06'])==16
    for key,ordinal in [('cuiyan_001h',44),('cuiyan_libokang',883)]:
        assert docs[key][ordinal-1]['text'].startswith('罗网杜传空费力，')
    assert docs['cuiyan_libokang'][881]['attrs']['class']=='t'
    verify_literal(bundle)
    return docs,{'fixed_snapshots':2,'core_windows':6,'context_windows':len(bundle['windows'])-6,'window_locators':len(bundle['windows']),
      'target_codepoints':38,'target_literal_equal':True,'target_ends_at_original_paragraph_end':True,
      'repeated_title_disambiguated':True,'modern_paragraph_not_original_successor':True,'internal_text_normalization':False}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',nargs='?',default=DEFAULT);ap.add_argument('repo_root',nargs='?',default='.')
    ap.add_argument('--cuiyan-001h-html',type=Path);ap.add_argument('--cuiyan-libokang-html',type=Path);args=ap.parse_args()
    root=Path(args.repo_root);bundle=json.loads(Path(args.input).read_text());h=load_helper(root)
    pin=bundle['prior_inputs']['H2718'];assert pin['path']==HELPER_PATH and pin['sha256']==HELPER_SHA
    inputs=h.read_prior(bundle,root);projection=reuse_projection(bundle,inputs,h);assert projection==bundle['verification']['reuse_projection']
    provided=[args.cuiyan_001h_html,args.cuiyan_libokang_html];docs=None
    if any(provided):
        if not all(provided):raise ValueError('Supply both fixed HTML snapshots')
        docs,proof=verify_sources(bundle,dict(zip(('cuiyan_001h','cuiyan_libokang'),provided)),h)
        assert proof==bundle['verification']['source_replay']
    refs=h.verify_references(bundle,inputs,docs);expected=dict(bundle['verification']['reference_check'])
    expected['html_reference_text_digests_checked']=expected['html_reference_spans_checked'] if docs is not None else 0
    assert refs==expected
    print(json.dumps({'reuse_projection':projection,'reference_check':refs,'fixed_html_replayed_this_run':docs is not None},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
