"""Verify a teaching synthesis against five pinned research packages.

This is a reference and saved-result checker. It neither imports previous
calculators nor computes day cycles, relations, plate shifts or transmissions.
It checks traceability; semantic interpretation remains a separate review.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT='study/data/wealth-ghost-learning-evidence-matrix-2717-r1.json'

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def value_digest(value):
    return digest(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8'))

def pointer(value,path):
    if not path:
        return value
    assert path.startswith('/'),('invalid JSON pointer',path)
    for token in path[1:].split('/'):
        token=token.replace('~1','/').replace('~0','~')
        value=value[int(token)] if isinstance(value,list) else value[token]
    return value

def read_inputs(bundle,root):
    inputs={}
    for key,spec in bundle['prior_inputs'].items():
        raw=(root/spec['path']).read_bytes()
        assert digest(raw)==spec['sha256'],('pinned file changed',key)
        inputs[key]=json.loads(raw) if spec['kind']=='json' else raw.decode('utf-8')
    assert len(inputs)==10
    return inputs

def markdown_section(text,heading):
    lines=text.splitlines(keepends=True)
    matches=[i for i,line in enumerate(lines) if line.rstrip('\r\n')==heading]
    assert len(matches)==1,('ambiguous or absent heading',heading)
    start=matches[0];level=len(heading)-len(heading.lstrip('#'));end=len(lines)
    for i in range(start+1,len(lines)):
        line=lines[i]
        if line.startswith('#') and len(line)-len(line.lstrip('#'))<=level:
            end=i;break
    return ''.join(lines[start:end])

def resolve(ref,inputs,catalog):
    if isinstance(ref,str):
        ref=catalog[ref]
    value=pointer(inputs[ref['input']],ref['pointer']) if 'pointer' in ref else markdown_section(inputs[ref['input']],ref['section'])
    assert value_digest(value)==ref['value_sha256'],('referenced value changed',ref['input'],ref.get('pointer',ref.get('section')))
    if 'expected' in ref:
        assert value==ref['expected'],('expected value mismatch',ref['input'],ref.get('pointer',ref.get('section')))
    return value

def check_all_references(value,inputs,catalog):
    count=0;used=set()
    def walk(item):
        nonlocal count
        if isinstance(item,str) and item.startswith('E') and item[1:].isdigit():
            assert item in catalog,('unresolved reference id',item)
            resolve(item,inputs,catalog);count+=1;used.add(item)
        elif isinstance(item,list):
            for child in item:
                walk(child)
        elif isinstance(item,dict):
            assert not (('file' in item or 'path' in item) and ('pointer' in item or 'section' in item)), 'uncatalogued source locator'
            for child in item.values():
                walk(child)
    walk(value)
    assert used==set(catalog),('unused catalog references',sorted(set(catalog)-used))
    return count

def model_projection(bundle,inputs):
    catalog=bundle['reference_catalog']
    rows=[];identities=set();days=set();old_ids=set()
    for item in bundle['reused_models']:
        prior=resolve(item['prior_result_ref'],inputs,catalog)
        assert prior['id'] not in old_ids,('duplicate old result',prior['id'])
        old_ids.add(prior['id'])
        view={key:resolve(ref,inputs,catalog) for key,ref in item['view_fields'].items()}
        assert view==item['saved_view'],('saved teaching view changed',item['id'])
        assert view['day']==prior['day'] and view['source_order']==prior['source_order']
        signature=(view['day'],tuple(view['source_order']),view['given_upper_branch'])
        assert signature not in identities,('duplicate input variant',signature)
        identities.add(signature);days.add(view['day'])
        rows.append({'id':item['id'],'old_result_id':prior['id'],'old_result_sha256':value_digest(prior),'view':view})
    assert len(rows)==6 and len(days)==4
    assert bundle['scope_controls']['new_numerical_inputs']==[]
    assert all(value==0 for value in bundle['scope_controls']['numeric_operations'].values())
    assert bundle['scope_controls']['new_source_entries']==0
    assert bundle['scope_controls']['new_registry_witnesses']==0
    assert bundle['scope_controls']['complete_charts_created']==0
    assert bundle['scope_controls']['historical_events_verified']==0
    return rows

def verify(bundle,root):
    inputs=read_inputs(bundle,root)
    for item in bundle['next_scope_deduplication']['evidence_files']:
        assert digest((root/item['path']).read_bytes())==item['sha256'],('next-scope evidence changed',item['path'])
    catalog=bundle['reference_catalog']
    for ref in catalog.values():
        resolve(ref,inputs,catalog)
    refs=check_all_references({k:v for k,v in bundle.items() if k not in ('verification','reference_catalog')},inputs,catalog)
    models=model_projection(bundle,inputs)
    valid_levels={'electronic_fact','conditional_model','unresolved'}
    claims=[]
    for group in ('evidence_matrix','teaching_controls','unresolved_items'):
        for item in bundle[group]:
            assert item['level'] in valid_levels and item['evidence_refs']
            claims.append(item['id'])
    assert len(claims)==len(set(claims)), 'duplicate claim id'
    report=(root/bundle['report_path']).read_text(encoding='utf-8')
    for key in claims+[item['id'] for item in bundle['reused_models']]:
        assert key in report,('claim missing from readable report',key)
    edges=[resolve(ref,inputs,catalog) for ref in bundle['reused_relation_refs']['edge_sets']]
    assert sum(len(group) for group in edges)==18
    reused_bindings=resolve(bundle['reused_relation_refs']['stage_rebindings'],inputs,catalog)
    assert len(reused_bindings)==6
    for check in bundle['retained_checks']:
        assert resolve(check['ref'],inputs,catalog)==check['expected'],('retained boundary changed',check['id'])
    return {'schema':'DALIUREN-WEALTH-GHOST-SYNTHESIS-REFERENCE-CHECK-2717-R1',
      'pinned_input_files':len(inputs),'next_scope_evidence_files':len(bundle['next_scope_deduplication']['evidence_files']),
      'unique_reference_targets':len(catalog),'reference_uses_checked':refs,'all_reference_targets_resolved':True,
      'source_fact_rows':len(bundle['evidence_matrix']),'teaching_controls':len(bundle['teaching_controls']),
      'unresolved_items':len(bundle['unresolved_items']),'input_variants_reused':len(models),
      'day_names':len({row['view']['day'] for row in models}),'old_relation_edges_indexed':18,
      'old_stage_rebindings_indexed':len(reused_bindings),'model_projection':models,
      'new_numeric_operations':0,'new_registry_witnesses':0,'report_claim_ids_present':True,
      'textual_readings_or_predictive_efficacy_proved':False}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('input',nargs='?',default=DEFAULT)
    parser.add_argument('repo_root',nargs='?',default='.')
    args=parser.parse_args()
    bundle=json.loads(Path(args.input).read_text(encoding='utf-8'))
    result=verify(bundle,Path(args.repo_root))
    assert result==bundle['verification']['reference_projection'],'saved verification projection mismatch'
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
