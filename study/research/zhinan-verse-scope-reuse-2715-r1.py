"""Verify a bounded electronic-text window and reuse pinned older results.

This module has no day-cycle, void, element-relation or chart calculation.
Optional HTML inputs verify locators, scoped searches and the inert Next payload.
Embedded JavaScript is parsed as JSON data where possible; never executed.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

DEFAULT = 'study/data/zhinan-verse-layer-and-input-boundary-2715-r1.json'
VOID_TAGS = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def value_digest(value):
    return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())

def pointer(value, path):
    if not path: return value
    assert path.startswith('/')
    for key in path[1:].split('/'):
        key = key.replace('~1','/').replace('~0','~')
        value = value[int(key)] if isinstance(value,list) else value[key]
    return value

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.paragraphs, self.scripts = [], [], []
        self.active_p = self.active_script = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'p':
            self.active_p = {'paragraph_ordinal':len(self.paragraphs)+1,
              'attrs':attrs,'in_rdoc_text':any('rdoc-text' in a.get('class','').split() for t,a in self.stack),'parts':[]}
            self.paragraphs.append(self.active_p)
        if tag == 'script':
            self.active_script = {'script_ordinal':len(self.scripts)+1,'attrs':attrs,'parts':[]}
            self.scripts.append(self.active_script)
        if tag not in VOID_TAGS: self.stack.append((tag,attrs))
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID_TAGS: self.handle_endtag(tag)
    def handle_data(self, text):
        if self.active_p is not None: self.active_p['parts'].append(text)
        if self.active_script is not None: self.active_script['parts'].append(text)
    def handle_endtag(self, tag):
        if tag == 'p': self.active_p = None
        if tag == 'script': self.active_script = None
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

def parse_html(raw):
    doc = Document(); doc.feed(raw.decode('utf-8'))
    for p in doc.paragraphs:
        p['raw_text'] = ''.join(p.pop('parts'))
        p['text'] = p['raw_text'].strip()
    for s in doc.scripts: s['text'] = ''.join(s.pop('parts'))
    return doc

def inspect_inert_payload(doc):
    payloads, chapters = [], []
    def walk(value, script_ordinal):
        if isinstance(value,dict):
            for key,item in value.items():
                if key == '__html' and isinstance(item,str) and '求财章第十六' in item and '鬼财险出' in item:
                    chapters.append((script_ordinal,item))
                walk(item,script_ordinal)
        elif isinstance(value,list):
            for item in value: walk(item,script_ordinal)
    for script in doc.scripts:
        m = re.fullmatch(r'self\.__next_f\.push\((\[.*\])\);?',script['text'].strip(),re.S)
        if not m: continue
        try: payload = json.loads(m.group(1))
        except json.JSONDecodeError: continue
        if not (isinstance(payload,list) and len(payload)>1 and isinstance(payload[1],str)): continue
        payloads.append(payload[1])
        if payload[1].lstrip().startswith('<p>') and '求财章第十六' in payload[1] and '鬼财险出' in payload[1]:
            chapters.append((script['script_ordinal'],payload[1]))
        for line in payload[1].splitlines():
            if ':' not in line: continue
            candidate = line.split(':',1)[1]
            try: value = json.loads(candidate)
            except json.JSONDecodeError: continue
            walk(value,script['script_ordinal'])
    assert len(chapters) == 1, ('chapter payload count',len(chapters))
    ordinal, chapter = chapters[0]
    chapter_doc = parse_html(chapter.encode())
    visible = [p['text'] for p in doc.paragraphs if p['in_rdoc_text'] and 'reading-credit' not in p['attrs'].get('class','').split()]
    serialized = [p['text'] for p in chapter_doc.paragraphs]
    return {'decoded_text_payloads':len(payloads),'chapter_script_ordinal':ordinal,
      'chapter_paragraph_count':len(serialized),'visible_chapter_paragraph_count':len(visible),
      'chapter_paragraphs_equal':visible == serialized,
      'chapter_html_sha256':digest(chapter.encode()),
      'decoded_chapter_keyword_counts':{term:sum(p.count(term) for p in serialized) for term in ('丙申','传财生鬼','辛未')},
      'scripts_executed':False,'external_script_bundles_fetched':False}

def check_sources(bundle, paths):
    docs = {}
    for key,path in paths.items():
        raw = path.read_bytes(); spec = bundle['source_evidence'][key]['snapshot']
        assert len(raw) == spec['utf8_bytes'] and digest(raw) == spec['sha256'], ('snapshot',key)
        docs[key] = parse_html(raw)
    for key,spec in bundle['source_windows']['blocks'].items():
        p = docs[spec['source_id']].paragraphs[spec['paragraph_ordinal']-1]
        assert p['attrs'].get('class') == spec['class']
        assert digest(p['raw_text'].encode()) == spec['raw_text_sha256']
        assert digest(p['text'].encode()) == spec['trimmed_text_sha256']
        assert len(p['text']) == spec['trimmed_codepoints']
        for anchor in spec.get('anchors',[]):
            a,b = anchor['span']; assert digest(p['text'][a:b].encode()) == anchor['sha256']
    guide = docs['zhinan']
    scope = bundle['input_admission']['scope']
    selected = guide.paragraphs[scope['first_paragraph_ordinal']-1:scope['last_paragraph_ordinal']]
    counts = {term:sum(p['text'].count(term) for p in selected) for term in bundle['input_admission']['target_query_counts']}
    assert counts == bundle['input_admission']['target_query_counts']
    hits = [p['paragraph_ordinal'] for p in guide.paragraphs if '辛未' in p['text']]
    assert hits == bundle['input_admission']['whole_visible_dom_xinwei_hit_ordinals']
    payload = inspect_inert_payload(guide)
    assert payload == bundle['source_evidence']['zhinan']['inert_payload_check']
    assert payload['chapter_paragraphs_equal']
    return {'source_blocks_verified':len(bundle['source_windows']['blocks']),
      'visible_paragraphs':len(guide.paragraphs),'scoped_target_queries_checked':len(counts),
      'whole_dom_xinwei_hits':hits,'inert_chapter_matches_visible_dom':True}

def read_prior(bundle, root):
    spec = bundle['prior_input']; raw = (root/spec['path']).read_bytes()
    assert digest(raw) == spec['sha256'], 'prior data hash mismatch'
    return json.loads(raw)

def verify_references(bundle, prior):
    count = 0
    def walk(value):
        nonlocal count
        if isinstance(value,list):
            for item in value: walk(item)
        elif isinstance(value,dict):
            for ref in value.get('evidence_refs',[]):
                count += 1
                if ref['input'] == 's2714':
                    target = pointer(prior,ref['pointer'])
                    if 'expected' in ref: assert target == ref['expected']
                else:
                    assert ref['input'] == 'snapshot'
                    block = bundle['source_windows']['blocks'][ref['block_id']]
                    if 'span' in ref:
                        a,b = ref['span']; assert 0 <= a < b <= block['trimmed_codepoints']
            for key,item in value.items():
                if key != 'evidence_refs': walk(item)
    walk(bundle)
    return {'references_checked':count,'all_targets_resolved':True}

def reuse_projection(bundle, prior):
    admission = bundle['input_admission']
    assert admission['new_target_numeric_records'] == []
    assert all(count == 0 for count in admission['target_query_counts'].values())
    reused = []
    for spec in bundle['reused_result_refs']:
        old = pointer(prior,spec['pointer'])
        assert value_digest(old) == spec['canonical_value_sha256']
        reused.append({'id':spec['id'],'pointer':spec['pointer'],'canonical_value_sha256':value_digest(old)})
    conflict = pointer(prior,'/verification/comparison_projection/comparisons/older_xinhai_conflict_preserved')
    assert conflict is True
    return {'schema':'DALIUREN-ZHINAN-SCOPE-REUSE-CHECK-2715-R1',
      'prior_sha256_verified':bundle['prior_input']['sha256'], 'reused_results':reused,
      'older_xinhai_conflict_preserved':conflict,'new_target_numeric_records':[],
      'numeric_operations':{'new_day_void':0,'old_day_void':0,'element_edges':0,'conditional_plates':0,'full_charts':0},
      'absence_scope':'Only the recorded six-paragraph verse window; whole-page non-day hits and supplementary cases are retained separately.'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input',nargs='?',default=DEFAULT)
    ap.add_argument('repo_root',nargs='?',default='.')
    ap.add_argument('--zhinan-html',type=Path)
    ap.add_argument('--cuiyan-html',type=Path)
    args = ap.parse_args()
    bundle = json.loads(Path(args.input).read_text()); prior = read_prior(bundle,Path(args.repo_root))
    result = reuse_projection(bundle,prior)
    assert result == bundle['verification']['comparison_projection'], 'saved reuse projection mismatch'
    assert verify_references(bundle,prior) == bundle['verification']['evidence_reference_check']
    if bool(args.zhinan_html) != bool(args.cuiyan_html): raise ValueError('Supply both fixed HTML snapshots together')
    if args.zhinan_html:
        actual = check_sources(bundle,{'zhinan':args.zhinan_html,'cuiyan':args.cuiyan_html})
        assert actual == bundle['verification']['source_replay']
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == '__main__': main()
