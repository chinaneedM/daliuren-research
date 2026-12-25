"""Check an observed directory link, literal alignment and pinned input reuse.

No day-cycle, void, element-relation, transmission-selection or chart operations.
The historical text parser is hash-pinned before import; site scripts are not run.
"""
from __future__ import annotations
import argparse
import difflib
import hashlib
import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

DEFAULT='study/data/cuiyan-volume10-alignment-and-reuse-2716-r1.json'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
STEMS='甲乙丙丁戊己庚辛壬癸'

def digest(raw): return hashlib.sha256(raw).hexdigest()
def value_digest(value): return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
def pointer(value,path):
    if not path:return value
    assert path.startswith('/')
    for key in path[1:].split('/'):
        key=key.replace('~1','/').replace('~0','~')
        value=value[int(key)] if isinstance(value,list) else value[key]
    return value

def read_baselines(bundle,root):
    out={}
    for key,spec in bundle['prior_inputs'].items():
        raw=(root/spec['path']).read_bytes();assert digest(raw)==spec['sha256'],('baseline',key)
        out[key]=json.loads(raw)
    return out

def load_parser(spec,root):
    path=root/spec['path'];assert digest(path.read_bytes())==spec['sha256'],'parser dependency hash mismatch'
    module_spec=importlib.util.spec_from_file_location('pinned_scope_parser_2715',path)
    module=importlib.util.module_from_spec(module_spec);module_spec.loader.exec_module(module)
    return module

def extract(raw,helper):
    class LinkedDocument(helper.Document):
        def __init__(self):
            super().__init__();self.anchors=[];self.active_anchor=None
        def handle_starttag(self,tag,attrs):
            super().handle_starttag(tag,attrs)
            if tag=='a':
                self.active_anchor={'anchor_ordinal':len(self.anchors)+1,'attrs':dict(attrs),'parts':[]}
                self.anchors.append(self.active_anchor)
        def handle_data(self,text):
            super().handle_data(text)
            if self.active_anchor is not None:self.active_anchor['parts'].append(text)
        def handle_endtag(self,tag):
            super().handle_endtag(tag)
            if tag=='a':self.active_anchor=None
    doc=LinkedDocument();doc.feed(raw.decode('utf-8'))
    for item in doc.paragraphs+doc.anchors:
        item['raw_text']=''.join(item.pop('parts'));item['text']=item['raw_text'].strip()
    return doc

def normalized_url(url):
    p=urlsplit(url)
    return (p.scheme.lower(),p.netloc.lower(),unquote(p.path),p.query,p.fragment)

def identity_from_clause(text):
    def unique(pattern,required=False):
        hits=re.findall(pattern,text)
        assert len(hits)<=1,('ambiguous literal field',pattern)
        if required:assert len(hits)==1,('missing literal field',pattern)
        return hits[0] if hits else None
    return {'day':unique('(['+STEMS+']['+BRANCHES+'])日',True),
      'source_order':list(unique('三传(['+BRANCHES+']{3})',True)),
      'given_upper':unique('干上(['+BRANCHES+'])'),
      'literal_middle_branch':unique('中传(['+BRANCHES+'])')}

def verify_sources(bundle,paths,root):
    helper=load_parser(bundle['parser_dependency'],root);docs={}
    for key,path in paths.items():
        raw=path.read_bytes();spec=bundle['source_evidence'][key]['snapshot']
        assert len(raw)==spec['utf8_bytes'] and digest(raw)==spec['sha256'],('snapshot',key)
        docs[key]=extract(raw,helper)
    texts={}
    for key,spec in bundle['source_windows']['blocks'].items():
        doc=docs[spec['source_id']]
        if spec['element_tag']=='a':item=doc.anchors[spec['anchor_ordinal']-1]
        else:item=doc.paragraphs[spec['paragraph_ordinal']-1]
        assert digest(item['raw_text'].encode())==spec['raw_text_sha256']
        assert digest(item['text'].encode())==spec['trimmed_text_sha256']
        assert len(item['raw_text'])==spec['raw_codepoints']
        assert len(item['text'])==spec['trimmed_codepoints']
        assert len(item['raw_text'])-len(item['raw_text'].rstrip(' '))==spec['trailing_u0020_count']
        if spec['element_tag']=='a':assert item['attrs'].get('href')==spec['href']
        else:
            assert item['attrs'].get('class')==spec['class']
            py=item['attrs'].get('data-py')
            assert (py is not None)==spec['has_data_py']
            if py is not None:assert digest(py.encode())==spec['data_py_sha256']
        for anchor in spec.get('anchors',[]):
            a,b=anchor['span'];assert 0<=a<b<=len(item['text'])
            assert item['text'][a:b]==anchor['literal']
            assert digest(item['text'][a:b].encode())==anchor['sha256']
        texts[key]=item['text']
    nav=bundle['navigation_chain'];anchor=bundle['source_windows']['blocks'][nav['catalog_anchor_block']]
    resolved=urljoin(bundle['source_evidence']['catalog']['url'],anchor['href'])
    assert normalized_url(resolved)==normalized_url(bundle['source_evidence']['target']['url'])
    joined=''.join(texts[key] for key in bundle['alignment']['joined_blocks'])
    old=texts[bundle['alignment']['old_block']]
    assert [len(texts[key]) for key in bundle['alignment']['joined_blocks']]==bundle['alignment']['new_paragraph_codepoints']
    assert len(joined)==bundle['alignment']['joined_codepoints'] and len(old)==bundle['alignment']['old_codepoints']
    assert digest(joined.encode())==bundle['alignment']['joined_sha256']
    opcodes=[list(x) for x in difflib.SequenceMatcher(a=old,b=joined,autojunk=False).get_opcodes()]
    assert opcodes==bundle['alignment']['old_to_new_opcodes']
    delete=bundle['alignment']['explicit_single_deletion'];a,b=delete['span']
    assert joined[a:b]==' ' and b-a==1
    assert joined[:a]+joined[b:]==old
    assert joined!=old
    for case in bundle['carrier_input_mappings']:
        a,b=case['clause_span'];clause=texts[case['source_block']][a:b]
        assert identity_from_clause(clause)==case['identity']
    return {'source_locator_count':len(texts),'catalog_link_verified':True,
      'target_visible_paragraphs':len(docs['target'].paragraphs),
      'target_data_py_paragraphs':sum('data-py' in p['attrs'] for p in docs['target'].paragraphs),
      'strict_trim_join_equal':False,'equal_after_declared_single_space_deletion':True,
      'source_field_identity_checks':len(bundle['carrier_input_mappings'])*4}

def reuse_projection(bundle,baselines):
    assert bundle['new_numerical_inputs']==[]
    rows=[]
    for case in bundle['carrier_input_mappings']:
        base=baselines[case['baseline_id']]
        old_input=pointer(base,case['input_pointer']);old_result=pointer(base,case['result_pointer'])
        identity={k:old_input[k] for k in ('day','source_order','given_upper','literal_middle_branch')}
        assert case['identity']==identity
        assert value_digest(old_result)==case['result_canonical_sha256']
        rows.append({'id':case['id'],'identity':identity,'identity_matches_prior':True,
          'old_result_canonical_sha256':value_digest(old_result),
          'retained_literal_middle_check':old_result['literal_middle_check']})
    return {'schema':'DALIUREN-VOLUME10-ALIGNMENT-REUSE-CHECK-2716-R1','carrier_input_mappings':rows,
      'new_numerical_inputs':[],'numeric_operations':{'day_void':0,'element_edges':0,'conditional_plates':0,'full_charts':0},
      'old_to_new_opcodes':bundle['alignment']['old_to_new_opcodes'],
      'strict_trim_join_equal':False,'equal_after_explicit_one_space_deletion':True,
      'source_text_rewritten':False,'source_identities_merged':False}

def verify_references(bundle,baselines):
    count=0
    def walk(value):
        nonlocal count
        if isinstance(value,list):
            for item in value:walk(item)
        elif isinstance(value,dict):
            for ref in value.get('evidence_refs',[]):
                count+=1
                if ref['input'] in baselines:
                    result=pointer(baselines[ref['input']],ref['pointer'])
                    if 'expected' in ref:assert result==ref['expected']
                else:
                    assert ref['input']=='snapshot'
                    block=bundle['source_windows']['blocks'][ref['block_id']]
                    if 'span' in ref:
                        a,b=ref['span'];assert 0<=a<b<=block['trimmed_codepoints']
            for key,item in value.items():
                if key!='evidence_refs':walk(item)
    walk(bundle)
    return {'references_checked':count,'all_targets_resolved':True}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',nargs='?',default=DEFAULT);ap.add_argument('repo_root',nargs='?',default='.')
    ap.add_argument('--catalog-html',type=Path);ap.add_argument('--target-html',type=Path);ap.add_argument('--cuiyan-html',type=Path)
    args=ap.parse_args();bundle=json.loads(Path(args.input).read_text());root=Path(args.repo_root)
    old=read_baselines(bundle,root);result=reuse_projection(bundle,old)
    assert result==bundle['verification']['comparison_projection'],'saved projection mismatch'
    assert verify_references(bundle,old)==bundle['verification']['evidence_reference_check']
    supplied=[args.catalog_html,args.target_html,args.cuiyan_html]
    if any(supplied):
        if not all(supplied):raise ValueError('Supply all three fixed HTML files')
        actual=verify_sources(bundle,dict(zip(('catalog','target','cuiyan'),supplied)),root)
        assert actual==bundle['verification']['source_replay']
    print(json.dumps({'comparison_projection':result,
      'fixed_html_replayed_this_run':all(supplied),
      'evidence_reference_check':bundle['verification']['evidence_reference_check']},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
