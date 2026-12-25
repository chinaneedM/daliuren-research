#!/usr/bin/env python3
"""Bounded preservation checks, with no relation computation or textual judgment."""
import argparse
import copy
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATHS = {
    'F08': 'study/data/ghost-labels-and-topic-scopes-2708-r1.json',
    'C08': 'study/data/ghost-label-scope-controls-2708-r1.json',
    'F09': 'study/data/relation-terms-referents-and-wealth-flow-2709-r1.json',
    'F10': 'study/data/wealth-assistance-object-levels-2710-r1.json',
}
KINDS = {'day_stem': 'DAY_STEM', 'day_branch': 'DAY_BRANCH', 'stem_upper': 'BRANCH_SPIRIT',
         'branch_upper': 'BRANCH_SPIRIT', 'observed': 'BRANCH_SPIRIT',
         'transmission_group': 'TRANSMISSION_GROUP', 'general_group': 'HEAVENLY_GENERAL_GROUP',
         **{f'transmission_{i}': 'TRANSMISSION_MEMBER' for i in range(1, 4)}}


def equal(a, b):
    return json.dumps(a, ensure_ascii=False, sort_keys=True, separators=(',', ':')) == json.dumps(
        b, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def pointer(value, path):
    if path == '':
        return value
    if not isinstance(path, str) or not path.startswith('/'):
        raise ValueError('invalid JSON pointer')
    for part in path.split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        if isinstance(value, list):
            if not part.isdecimal() or str(int(part)) != part:
                raise ValueError('invalid array index')
            value = value[int(part)]
        else:
            value = value[part]
    return value


def validate(bundle, sources, hashes):
    errors = set()
    def need(condition, code):
        if not condition:
            errors.add(code)
    def resolve(r):
        return pointer(sources[r['input']], r['pointer'])
    need(set(bundle.get('input_manifest', {})) == set(PATHS), 'M01')
    need(bundle.get('schema') == 'DALIUREN-RELATION-DATA-CONTRACT-2711-R1' and
         bundle.get('base_commit') == 'a33c4b1889e61d9135c932ee6a30044fce62a286', 'M01')
    for key, path in PATHS.items():
        item = bundle.get('input_manifest', {}).get(key, {})
        need(item.get('path') == path and item.get('sha256') == hashes[key], 'M01')

    def walk(value, path=''):
        if isinstance(value, dict):
            if set(value) == {'input', 'pointer'}:
                try:
                    resolve(value)
                except (KeyError, IndexError, TypeError, ValueError):
                    errors.add('M01')
            if 'source_ref' in value and 'value' in value:
                code = 'M06' if '/native_results/' in path or path.endswith('/native_conclusions') else 'M02'
                try:
                    need(equal(value['value'], resolve(value['source_ref'])), code)
                except (KeyError, IndexError, TypeError, ValueError):
                    errors.add('M01')
            for k, v in value.items():
                walk(v, path+'/'+k)
        elif isinstance(value, list):
            for i, v in enumerate(value):
                walk(v, path+'/'+str(i))
    # Mutation fixtures intentionally contain wrong values; they are not samples.
    walk({k: v for k, v in bundle.items() if k not in ('mutations', 'verification', 'independent_review')})
    records = bundle.get('records', [])
    expected_ids = [c['id'] for key, collection in [('F08', 'cases'), ('F09', 'cases'), ('F10', 'source_records')]
                    for c in sources[key][collection]]
    need(len(records) == 6 and sorted(r.get('id', '') for r in records) == sorted(expected_ids), 'M03')
    for r in records:
        try:
            key = r['source_record_ref']['input']; prefix = r['source_record_ref']['pointer']
            src = resolve(r['source_record_ref']); rid = r['id']
            family = key == 'F10' and src['record_kind'] == 'DAY_STEM_FAMILY'
            need(src['id'] == rid and r['record_kind'] == ('DAY_STEM_FAMILY' if family else 'SPECIFIC_DAY'), 'M03')
            expected_objects = {'day_stem': prefix+'/day_stem'}
            if not family:
                expected_objects['day_branch'] = prefix+'/day_branch'
            expected_positions = []
            if key == 'F08':
                expected_objects.update(stem_upper=prefix+'/stem_upper', branch_upper=prefix+'/branch_upper')
                expected_positions = [{'object': 'stem_upper', 'slot': '干上', 'anchor': 'day_stem'},
                                      {'object': 'branch_upper', 'slot': '支上', 'anchor': 'day_branch'}]
                expected_native = [f'/case_relation_audit/rows/{i}' for i, x in enumerate(sources[key]['case_relation_audit']['rows']) if x['case_id'] == rid]
                native_kind = 'POSITION_REFERENCE_COMPARISON'; distinguishes = False
                expected_fields = {'rescue'}
            elif key == 'F09':
                expected_objects['observed'] = prefix+'/observed_branch'
                expected_positions = [{'object': 'observed', 'slot': src['observed_position'],
                    'anchor': 'day_stem' if src['observed_position'] == '干上' else 'day_branch'}]
                expected_native = [prefix+'/edges/'+name for name in src['edges']]
                native_kind = 'BOUNDED_DIRECTED_EDGE'; distinguishes = src['reference_models_distinguishable']
                expected_fields = {'void_status'}
            elif key == 'F10':
                if not family:
                    expected_objects.update(stem_upper=prefix+'/given_positions/干上', branch_upper=prefix+'/given_positions/支上')
                    expected_positions = [{'object': 'stem_upper', 'slot': '干上', 'anchor': 'day_stem'},
                                          {'object': 'branch_upper', 'slot': '支上', 'anchor': 'day_branch'}]
                else:
                    expected_objects['general_group'] = prefix+'/general_names_as_given'
                expected_native = [f'/computation_verification/comparison_projection/rows/{i}' for i, x in
                    enumerate(sources[key]['computation_verification']['comparison_projection']['rows']) if x[0] == rid]
                native_kind = 'BOUNDED_DIRECTED_EDGE_VECTOR'; distinguishes = None
                expected_fields = {'day_night', 'void_status', 'general_assignment',
                                   'specific_day_branch' if family else 'relative_plate_shift'}
            else:
                errors.add('M03'); continue
            if key == 'F09' or family:
                expected_objects['transmission_group'] = prefix+'/given_transmissions'
                expected_objects.update({f'transmission_{i+1}': prefix+f'/given_transmissions/{i}' for i in range(3)})
            need(set(r['objects']) == set(expected_objects), 'M03')
            for role, source_path in expected_objects.items():
                o = r['objects'].get(role, {})
                need(o.get('kind') == KINDS[role] and o.get('literal', {}).get('source_ref') ==
                     {'input': key, 'pointer': source_path}, 'M03')
            need(equal(r['positions'], expected_positions), 'M03')
            if 'transmission_group' in r['objects']:
                group = r['objects']['transmission_group']; members = group.get('members', [])
                need(len(members) == 3 and len(set(members)) == 3, 'M04')
                try:
                    need([r['objects'][x]['literal']['value'] for x in members] == group['literal']['value'], 'M04')
                    need(all(r['objects'][x]['kind'] == 'TRANSMISSION_MEMBER' for x in members), 'M04')
                except (KeyError, TypeError):
                    errors.add('M04')
            reference = r['reference_scope']
            need(reference == {'model_reference': 'day_stem', 'preferred_candidate': 'day_stem' if distinguishes is True else None,
                               'scope': 'THIS_RECORD_DECLARED_COMPARISON', 'distinguishes': distinguishes}, 'M05')
            actual_native = [x['payload']['source_ref']['pointer'] for x in r['native_results']]
            need(sorted(actual_native) == sorted(expected_native), 'M06')
            need(all(x['native_type'] == native_kind and x['payload']['source_ref']['input'] == key for x in r['native_results']), 'M06')
            need(set(r['fields']) == expected_fields, 'M07')
            for name, f in r['fields'].items():
                rule = bundle['contract']['status_rules'].get(f.get('rule'), {})
                need(rid+':'+name in rule.get('applies_to', []), 'M07')
                for k in ['source_state', 'derivability', 'calculation_state', 'reported_value', 'research_value', 'result_ref']:
                    need(k in f and k in rule and equal(f[k], rule[k]), 'M07')
                need(f.get('evidence_layer') == 'PINNED_PRIOR_RECORD', 'M07')
                if f.get('calculation_state') == 'NOT_COMPUTED':
                    need(f.get('research_value') is None and f.get('result_ref') is None, 'M07')
                elif f.get('calculation_state') == 'REUSED_PRIOR_RESULT':
                    need(f.get('result_ref') is not None, 'M07')
                if name == 'relative_plate_shift':
                    need(f.get('basis') == ['day_branch', 'branch_upper'], 'M07')
            if family:
                need('day_branch' not in r['objects'] and r['fields']['specific_day_branch']['reported_value'] is None
                     and r['fields']['specific_day_branch']['research_value'] is None, 'M08')
            if 'general_assignment' in r['fields']:
                need(r['fields']['general_assignment']['reported_value'] is None and
                     r['fields']['general_assignment']['research_value'] is None, 'M08')
            need(r.get('current_evidence_review') == 'PINNED_PROJECT_RECORDS_ONLY' and
                 r.get('original_page_reviewed_this_package') is False and r.get('actual_outcome_validated') is False, 'M10')
        except (KeyError, IndexError, TypeError, ValueError):
            errors.add('M03')
    conditions = bundle.get('condition_uses', [])
    condition_contexts = {'CY-2708-LABEL-RULE-1': [], 'CY-2708-LABEL-RULE-2': [],
        'CY-2710-fan_zhan_yi_tong': ['CY-2710-01'], 'CY-2710-wealth_topic': ['CY-2710-02'],
        'CY-2710-illness_topic': ['CY-2710-02']}
    need(len(conditions) == 5 and {x.get('id') for x in conditions} == set(condition_contexts), 'M09')
    for c in conditions:
        need(c.get('context_candidate_records') == condition_contexts.get(c.get('id')) and
             c.get('applied_as_instance_fact_to') == [] and c.get('actual_outcome_validated') is False, 'M09')
        expected_scope = 'SOURCE_RULE_NOT_INSTANCE_ASSERTION' if c.get('id', '').startswith('CY-2708-') else 'LOCAL_ANTECEDENT_CANDIDATE_WIDER_SCOPE_UNRESOLVED'
        need(c.get('scope') == expected_scope, 'M09')
    scope = bundle.get('scope', {})
    need(all(scope.get(k) == 0 for k in ['new_sources', 'new_witnesses', 'new_original_pages', 'new_relation_calculations'])
         and scope.get('production_changes') is False and scope.get('efficacy_validated') is False, 'M10')
    need(scope.get('source_records') == 6 and scope.get('specific_day_records') == 5 and scope.get('day_stem_family_records') == 1, 'M10')
    need(scope.get('prior_result_groups') == {'2708_position_comparisons': 4, '2709_directed_edges': 8, '2710_directed_edges': 13}, 'M10')
    need(bundle['contract'].get('structural_pass_settles_textual_meaning') is False, 'M10')
    expected_controls = {f'SESSION-{session}:'+x['id'] for key, collection, session in
        [('C08','controls','2708'), ('F09','semantic_controls','2709'), ('F10','semantic_controls','2710')]
        for x in sources[key][collection]}
    crosswalk = bundle.get('control_crosswalk', []); categories = bundle.get('control_categories', [])
    need(len(crosswalk) == 35 and {x.get('qualified_key') for x in crosswalk} == expected_controls, 'M11')
    category_ids = {x.get('id') for x in categories}; counts = Counter(x.get('primary_category') for x in crosswalk)
    need(len(categories) == 14 and category_ids == {f'K{i:02d}' for i in range(1,15)}, 'M11')
    for item in crosswalk:
        try:
            namespace = {'C08':'SESSION-2708', 'F09':'SESSION-2709', 'F10':'SESSION-2710'}[item['source_ref']['input']]
            need(item['original_id'] == resolve(item['source_ref'])['id'] and item['primary_category'] in category_ids
                 and item['qualified_key'] == namespace+':'+item['original_id']
                 and set(item['related_categories']).issubset(category_ids) and item['meaning_settled_by_structure'] is False, 'M11')
        except (KeyError, TypeError):
            errors.add('M11')
    for c in categories:
        need(counts[c['id']] > 0 and counts[c['id']] == c['primary_member_count'] and c['structural_pass_settles_textual_meaning'] is False, 'M11')
    uses = bundle.get('term_uses', [])
    kinds = {**{f'TY-TERM-{i}':'LOCAL_RELATION_DEFINITION' for i in range(1,5)},
             'CY-PRINT-NAME':'LOCAL_SCENE_NAME', 'CY-CAI-YAO':'LOCAL_GENERAL_INTERPRETATION', 'CY-QIU-CAI':'SOURCE_TOPIC_ANCHOR'}
    need(len(uses) == 7 and {x.get('id') for x in uses} == set(kinds), 'M12')
    for item in uses:
        need(item.get('global_canonical_alias') is None and item.get('usage_kind') == kinds.get(item.get('id')), 'M12')
    return sorted(errors)


def evaluate(bundle):
    sources, hashes = {}, {}
    for key, path in PATHS.items():
        raw = (ROOT/path).read_bytes(); sources[key] = json.loads(raw); hashes[key] = hashlib.sha256(raw).hexdigest()
    baseline = validate(bundle, sources, hashes)
    results = []
    for mutation in bundle['mutations']:
        changed = copy.deepcopy(bundle); path = mutation['pointer']
        if not equal(pointer(changed, path), mutation['before']):
            raise ValueError('stale mutation fixture: '+mutation['id'])
        parent_path, key = path.rsplit('/', 1); parent = pointer(changed, parent_path)
        if mutation['operation'] == 'replace':
            if isinstance(parent, list): parent[int(key)] = copy.deepcopy(mutation['after'])
            else: parent[key] = copy.deepcopy(mutation['after'])
        elif mutation['operation'] == 'remove':
            if isinstance(parent, list): parent.pop(int(key))
            else: del parent[key]
        else:
            raise ValueError('unsupported mutation')
        errors = validate(changed, sources, hashes)
        results.append({'id':mutation['id'], 'rejected':bool(errors),
            'expected_detected':set(mutation['expected_error_codes']).issubset(errors), 'error_codes':errors})
    passed = not baseline and len(results) == 16 and all(x['rejected'] and x['expected_detected'] for x in results)
    return {'schema':'DALIUREN-RELATION-CONTRACT-CHECK-2711-R1', 'baseline_valid':not baseline,
            'baseline_error_codes':baseline, 'mutation_results':results, 'verification_passed':passed,
            'scope':{'source_records':6, 'prior_result_counts':[4,8,13], 'old_controls':35, 'categories':14,
                     'new_relation_calculations':0, 'new_original_reviews':0, 'textual_meaning_adjudicated':False}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--bundle', type=Path, default=ROOT/'study/data/relation-data-contract-2711-r1.json')
    args = parser.parse_args()
    result = evaluate(json.loads(args.bundle.read_text()))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['verification_passed'] else 1)
