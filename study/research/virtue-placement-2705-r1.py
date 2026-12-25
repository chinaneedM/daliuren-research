"""Source-bound placement controls; supplied transmissions are never selected here."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def compute(data):
    if data['schema'] != 'DALIUREN-VIRTUE-PLACEMENT-2705-INPUT-R1':
        raise ValueError('unsupported input schema')
    branches = data['branch_order']
    stems = data['stem_order']
    if branches != '子丑寅卯辰巳午未申酉戌亥' or stems != '甲乙丙丁戊己庚辛壬癸':
        raise ValueError('unexpected comparison order')
    lodging = data['lodging_table']
    if set(lodging) != set(stems) or any(x not in branches for x in lodging.values()):
        raise ValueError('invalid lodging table')
    rules = {}
    monthly = []
    for row in data['monthly_rules']:
        key = (row['kind'], row['month'])
        if key in rules or key[0] not in ('TIAN_DE', 'YUE_DE') or key[1] not in range(1, 13):
            raise ValueError('duplicate or invalid month rule')
        rules[key] = row
        if row['formula_symbol_type'] == 'TRIGRAM':
            expanded = data['trigram_table'][row['formula_symbol']]
        elif row['formula_symbol_type'] == 'STEM':
            expanded = row['formula_symbol']
        else:
            raise ValueError('unsupported formula symbol')
        if row['rule_symbol_type'] == 'STEM':
            branch = lodging[row['rule_symbol']]
            derivation = 'STEM_LODGING'
        elif row['rule_symbol_type'] == 'BRANCH':
            branch = row['rule_symbol']
            if branch not in branches:
                raise ValueError('invalid direct branch')
            derivation = 'DIRECT_BRANCH'
        else:
            raise ValueError('unsupported expanded symbol')
        monthly.append({
            'kind': row['kind'], 'month': row['month'],
            'formula_symbol': row['formula_symbol'],
            'formula_symbol_type': row['formula_symbol_type'],
            'rule_symbol': row['rule_symbol'],
            'rule_symbol_type': row['rule_symbol_type'],
            'printed_branch': row['printed_branch'],
            'expanded_from_formula': expanded,
            'formula_expansion_matches': expanded == row['rule_symbol'],
            'derived_branch': branch, 'derivation': derivation,
            'matches_printed': branch == row['printed_branch'],
        })
    if len(rules) != 24:
        raise ValueError('incomplete monthly rules')
    cases = []
    for case in data['cases']:
        day = case['day']
        indices = [i for i in range(60) if stems[i % 10] + branches[i % 12] == day]
        if len(indices) != 1:
            raise ValueError('invalid day')
        index = indices[0]
        start = index - index % 10
        delta = case['delta']
        if type(delta) is not int or not 0 <= delta < 12:
            raise ValueError('invalid delta')
        if case['general'] is not None or case['hour'] is not None:
            measured = (branches.index(case['general']) - branches.index(case['hour'])) % 12
            if measured != delta:
                raise ValueError('general/hour disagree with delta')
        xun = dict.fromkeys(branches)
        for j, stem in enumerate(stems):
            xun[branches[(start + j) % 12]] = stem
        void = [b for b in branches if xun[b] is None]
        upper = lambda b: branches[(branches.index(b) + delta) % 12]
        first = upper(lodging[day[0]])
        third = upper(day[1])
        if first != case['expected_upper_day_stem'] or third != case['expected_upper_day_branch']:
            raise ValueError('lesson anchor mismatch')
        pairs = [(day[0], first), (first, upper(first)), (day[1], third), (third, upper(third))]
        lessons = [{'number': n, 'lower': lo, 'upper': hi, 'xun_stem': xun[hi]}
                   for n, (lo, hi) in enumerate(pairs, 1)]
        given = case['transmissions_given']
        if len(given) != 3 or any(b not in branches for b in given):
            raise ValueError('invalid supplied transmission list')
        transmissions = [{'stage': n, 'branch': b, 'xun_stem': xun[b]}
                         for n, b in enumerate(given, 1)]
        references = []
        for kind in ('TIAN_DE', 'YUE_DE'):
            rule = rules[(kind, case['month'])]
            symbol = rule['rule_symbol']
            for method in ('LODGE', 'XUN_DUN'):
                applicable = method == 'LODGE' or rule['rule_symbol_type'] == 'STEM'
                if not applicable:
                    branch = seat = on_stem = on_branch = branch_void = seat_void = None
                    hits_lesson = []
                    hits_transmission = []
                else:
                    if method == 'LODGE':
                        branch = lodging[symbol] if rule['rule_symbol_type'] == 'STEM' else symbol
                    else:
                        candidates = [b for b in branches if xun[b] == symbol]
                        if len(candidates) != 1:
                            raise ValueError('nonunique xun carrier')
                        branch = candidates[0]
                    seat = branches[(branches.index(branch) - delta) % 12]
                    on_stem = seat == lodging[day[0]]
                    on_branch = seat == day[1]
                    hits_lesson = [x['number'] for x in lessons if x['upper'] == branch]
                    hits_transmission = [x['stage'] for x in transmissions if x['branch'] == branch]
                    branch_void = branch in void
                    seat_void = seat in void
                references.append({
                    'kind': kind, 'method': method, 'symbol': symbol,
                    'status': 'OK' if applicable else 'NOT_APPLICABLE',
                    'branch': branch, 'seat': seat, 'on_day_stem': on_stem,
                    'on_day_branch': on_branch, 'lesson_numbers': hits_lesson,
                    'transmission_stages': hits_transmission,
                    'branch_void': branch_void, 'seat_void': seat_void,
                })
        cases.append({
            'id': case['id'], 'day_index': index,
            'xun_head': stems[start % 10] + branches[start % 12],
            'void_branches': void,
            'xun_by_branch': [{'branch': b, 'stem': xun[b]} for b in branches],
            'lessons': lessons, 'transmissions': transmissions,
            'references': references, 'eligibility': case['eligibility'],
        })
    return {'schema': 'DALIUREN-VIRTUE-PLACEMENT-2705-R1',
            'monthly_comparison': monthly, 'cases': cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    result = compute(json.loads(args.input.read_text(encoding='utf-8')))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
