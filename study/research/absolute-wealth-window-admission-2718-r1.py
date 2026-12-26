"""Replay a bounded text window and check literal fields and pinned value reuse.

No day-cycle, lifecycle-stage, plate, four-lesson or transmission calculation is
performed. The lifecycle comparison is read from an already recorded table.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

DEFAULT='study/data/cuiyan-absolute-wealth-window-and-admission-2718-r1.json'
STEMS='甲乙丙丁戊己庚辛壬癸';BRANCHES='子丑寅卯辰巳午未申酉戌亥'

def digest(raw):return hashlib.sha256(raw).hexdigest()
def value_digest(value):return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8'))

def pointer(value,path):
    if not path:return value
    assert path.startswith('/')
    for key in path[1:].split('/'):
        key=key.replace('~1','/').replace('~0','~')
        value=value[int(key)] if isinstance(value,list) else value[key]
    return value

class ParagraphReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paragraphs=[];self.current=None;self.ignored=0
        self.source_article=False;self.source_article_count=0;self.class_counts={}
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag in ('script','style'):self.ignored+=1
        if tag=='article' and 'yw-text' in attrs.get('class','').split():
            assert not self.source_article;self.source_article=True
        if tag=='p':
            if self.source_article:self.source_article_count+=1
            cls=attrs.get('class');class_ordinal=None
            if cls in ('o','t'):
                self.class_counts[cls]=self.class_counts.get(cls,0)+1;class_ordinal=self.class_counts[cls]
            self.current={'paragraph_ordinal':len(self.paragraphs)+1,'attrs':attrs,'parts':[],
              'article_paragraph_ordinal':self.source_article_count if self.source_article else None,
              'class_paragraph_ordinal':class_ordinal}
            self.paragraphs.append(self.current)
    def handle_endtag(self,tag):
        if tag=='p':self.current=None
        if tag in ('script','style'):self.ignored-=1
        if tag=='article':self.source_article=False
    def handle_data(self,text):
        if self.current is not None and not self.ignored:self.current['parts'].append(text)

def parse_html(raw):
    reader=ParagraphReader();reader.feed(raw.decode('utf-8'))
    for item in reader.paragraphs:
        item['raw_text']=''.join(item.pop('parts'));item['text']=item['raw_text'].strip()
    return reader.paragraphs

def read_prior(bundle,root):
    inputs={}
    for key,spec in bundle['prior_inputs'].items():
        raw=(root/spec['path']).read_bytes();assert digest(raw)==spec['sha256'],('pinned file changed',key)
        inputs[key]=json.loads(raw) if spec['kind']=='json' else raw.decode('utf-8')
    return inputs

def resolve_file_ref(ref,inputs):
    value=inputs[ref['file_id']]
    if 'json_pointer' in ref:return pointer(value,ref['json_pointer'])
    a,b=ref['line_range_inclusive'];lines=value.splitlines(keepends=True)
    assert 1<=a<=b<=len(lines)
    return ''.join(lines[a-1:b])

def resolve_id(bundle,inputs,eid):
    ref=bundle['reference_catalog'][eid]
    assert 'file_id' in ref,('not a file reference',eid)
    value=resolve_file_ref(ref,inputs);assert value_digest(value)==ref['value_sha256']
    return value

def literal_projection(text):
    day=re.findall('如(['+STEMS+']+)日',text);wealth=re.findall('以(['+BRANCHES+'])为财',text)
    position=re.findall('加[^，。]+上',text)
    assert len(day)==len(wealth)==len(position)==1
    assert not re.findall('['+STEMS+']['+BRANCHES+']日',text)
    place_branches=[letter for letter in position[0] if letter in BRANCHES];assert len(place_branches)==1
    assert '谓财坐绝乡是也。' in text and '主上宜' in text
    return {'day_label':day[0]+'日','day_stem_tokens':list(day[0]),'named_sexagenary_day':None,'day_branch':None,
      'wealth_branch':wealth[0],'wealth_branch_element':None,'position_surface':position[0],
      'branch_token_in_position_surface':place_branches[0],'canonical_upper_lower_pair':None,
      'absolute_reference_surface':'财坐绝乡','lifecycle_algorithm':None,
      'verdict_surface':text[text.index('主上宜'):]}

def reuse_projection(bundle,inputs):
    spec=bundle['pinned_reuse'];result=[];literal=literal_projection(bundle['literal_target'])
    windows={item['id']:item for item in bundle['windows']}
    assert len(bundle['literal_target'])==40
    assert digest(bundle['literal_target'].encode())==windows['W01']['window_sha256']==windows['W02']['window_sha256']
    for row in spec['wealth_relations']:
        old=resolve_id(bundle,inputs,row['result_ref'])
        stem=resolve_id(bundle,inputs,row['stem_ref'])
        if row.get('stem_is_first_character_of_old_day'):stem=stem[0]
        target=resolve_id(bundle,inputs,row['target_ref'])
        if row['projection_kind']=='named_fields':
            copied={key:old[key] for key in ('from_element','to_element','relation')}
        else:
            assert row['projection_kind']=='old_row_columns_2_3_4'
            copied=dict(zip(('from_element','to_element','relation'),old[2:5]))
        assert stem==row['day_stem'] and target==row['wealth_branch']==literal['wealth_branch']
        assert copied==row['saved_relation']
        result.append({'day_stem':stem,'wealth_branch':target,'relation':copied,'old_value_sha256':value_digest(old)})
    assert [row['day_stem'] for row in result]==literal['day_stem_tokens']
    table_text=resolve_id(bundle,inputs,spec['lifecycle_table_ref'])
    match=re.search('(木/火/土/金/水)长生(['+BRANCHES+'/]+)，墓(['+BRANCHES+'/]+)，绝(['+BRANCHES+'/]+)',table_text)
    assert match,'old table anchor absent'
    elements=match[1].split('/');births=match[2].split('/');ends=match[4].split('/')
    assert len(elements)==len(births)==len(ends)==5
    old_table={'长生':dict(zip(elements,births)),'绝':dict(zip(elements,ends))}
    assert old_table['绝']['金']==old_table['长生']['火']==literal['branch_token_in_position_surface']
    old_direction=resolve_id(bundle,inputs,spec['directional_pair_ref'])
    after=old_direction.split('反过来，以每个天盘支本身五行看其地盘位置亦皆绝',1)
    assert len(after)==2 and '金申绝寅' in after[1]
    basis=resolve_id(bundle,inputs,spec['lifecycle_rule_ref'])
    assert basis['id']=='DLR-C1-R048' and '顺行' in basis['rule_or_condition'] and '不套十干逆行' in basis['exceptions_and_limits']
    for row in spec['wealth_relations']:
        assert row['identities_merged'] is False and row['old_case_fields_imported']==[]
    conditional=bundle['conditional_interpretation']
    assert conditional['source_declares_this_scheme'] is False
    assert conditional['placement_status']=='CONDITIONAL_READING_NOT_UNQUALIFIED_SOURCE_FIELD'
    assert conditional['source_position_surface']==literal['position_surface']
    assert conditional['candidate_upper_branch']==literal['wealth_branch']
    assert conditional['candidate_underlying_position']==literal['branch_token_in_position_surface']
    assert conditional['original_lifecycle_algorithm'] is None
    assert all(value==0 for value in bundle['operation_scope']['new_domain_operations'].values())
    assert bundle['operation_scope']['new_complete_day_inputs']==[]
    return {'wealth_relations_reused':result,'stage_pairs_read_from_old_table':[
      {'reference_element':'金','lookup_branch':old_table['绝']['金'],'stage':'绝'},
      {'reference_element':'火','lookup_branch':old_table['长生']['火'],'stage':'长生'}],
      'directional_anchor':'金申绝寅','new_stage_calculations':0,'new_complete_day_inputs':[],
      'original_scheme_field':None,'conditional_scheme':'DLR-C1-R048','old_case_fields_imported':[]}

def verify_references(bundle,inputs,docs=None):
    windows={item['id']:item for item in bundle['windows']};catalog=bundle['reference_catalog'];file_count=0;html_count=0
    for key,ref in catalog.items():
        if 'file_id' in ref:
            assert value_digest(resolve_file_ref(ref,inputs))==ref['value_sha256'],('reference value changed',key);file_count+=1
        else:
            spec=windows[ref['window']];a,b=ref['span'];assert spec['span'][0]<=a<b<=spec['span'][1];html_count+=1
            if docs is not None:
                text=docs[spec['source_id']][spec['paragraph_ordinal']-1]['text'][a:b]
                assert digest(text.encode())==ref['text_sha256'],('HTML reference changed',key)
    uses=0;used=set()
    def walk(value):
        nonlocal uses
        if isinstance(value,str) and re.fullmatch(r'E\d+',value):
            assert value in catalog,('unknown evidence id',value);uses+=1;used.add(value)
        elif isinstance(value,list):
            for item in value:walk(item)
        elif isinstance(value,dict):
            for item in value.values():walk(item)
    walk({key:value for key,value in bundle.items() if key not in ('reference_catalog','verification')})
    assert used==set(catalog),('unused evidence targets',sorted(set(catalog)-used))
    return {'unique_reference_targets':len(catalog),'reference_uses':uses,'file_value_digests_checked':file_count,
      'html_reference_spans_checked':html_count,'all_reference_ids_and_locators_resolved':True,
      'html_reference_text_digests_checked':html_count if docs is not None else 0}

def verify_sources(bundle,paths):
    docs={}
    for key,path in paths.items():
        raw=path.read_bytes();spec=bundle['source_evidence'][key]
        assert len(raw)==spec['snapshot']['utf8_bytes'] and digest(raw)==spec['snapshot']['sha256']
        docs[key]=parse_html(raw);assert len(docs[key])==spec['paragraph_count']
    slices={}
    for spec in bundle['windows']:
        item=docs[spec['source_id']][spec['paragraph_ordinal']-1];text=item['text']
        assert digest(item['raw_text'].encode())==spec['paragraph_raw_sha256']
        assert digest(text.encode())==spec['paragraph_trimmed_sha256'] and len(text)==spec['paragraph_trimmed_codepoints']
        assert item['attrs'].get('class')==spec['class']
        assert item['article_paragraph_ordinal']==spec['article_paragraph_ordinal']
        assert item['class_paragraph_ordinal']==spec['class_paragraph_ordinal']
        a,b=spec['span'];assert 0<=a<b<=len(text)
        slices[spec['id']]=text[a:b];assert digest(text[a:b].encode())==spec['window_sha256']
        for anchor in spec.get('anchors',[]):
            x,y=anchor['span'];assert text[x:y]==anchor['literal']
        if spec['id'] in ('W01','W02'):
            starts=[m.start() for m in re.finditer('绝财也结',text)]
            assert starts==spec['topic_phrase_hits']
            assert text.count('绝财也结，谓财坐绝乡是也。')==1
            assert text.index('绝财也结，谓财坐绝乡是也。')==a
            assert text.index('财爻入墓',a)==b
            assert text[a-10:a]=='三传卯亥未生之是也。'
            assert text[b:b+5]=='财爻入墓，'
    assert slices['W01']==slices['W02']==bundle['literal_target'] and len(slices['W01'])==40
    assert slices['W04']=='绝财了结' and slices['W05']==slices['W06']=='绝财也结'
    assert literal_projection(slices['W01'])=={item['field']:item['value'] for item in bundle['literal_fields']}
    return docs,{'fixed_snapshots':len(docs),'window_locators':len(slices),'target_codepoints':40,
      'target_literal_equal':True,'internal_text_normalization':False,'duplicate_phrase_disambiguated':True,
      'modern_layer_excluded':True,'cross_book_ye_liao_kept_separate':True}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',nargs='?',default=DEFAULT);ap.add_argument('repo_root',nargs='?',default='.')
    ap.add_argument('--cuiyan-001h-html',type=Path);ap.add_argument('--cuiyan-libokang-html',type=Path);ap.add_argument('--guide-html',type=Path)
    args=ap.parse_args();bundle=json.loads(Path(args.input).read_text(encoding='utf-8'));root=Path(args.repo_root)
    inputs=read_prior(bundle,root)
    assert literal_projection(bundle['literal_target'])=={item['field']:item['value'] for item in bundle['literal_fields']}
    reused=reuse_projection(bundle,inputs);assert reused==bundle['verification']['reuse_projection']
    provided=[args.cuiyan_001h_html,args.cuiyan_libokang_html,args.guide_html];docs=None
    if any(provided):
        if not all(provided):raise ValueError('Supply all three fixed HTML snapshots')
        docs,proof=verify_sources(bundle,dict(zip(('cuiyan_001h','cuiyan_libokang','zhinan'),provided)))
        assert proof==bundle['verification']['source_replay']
    references=verify_references(bundle,inputs,docs)
    expected=dict(bundle['verification']['reference_check'])
    expected['html_reference_text_digests_checked']=expected['html_reference_spans_checked'] if docs is not None else 0
    assert references==expected
    print(json.dumps({'reuse_projection':reused,'reference_check':references,'fixed_html_replayed_this_run':docs is not None},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
