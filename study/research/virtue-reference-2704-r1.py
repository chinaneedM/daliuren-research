"""Source-bound virtue references and ghost predicates; research only.

No production imports, full transmission selection, or Deqing classifier.
The 188-page Tanyuan opening definition is not imposed on every other book.
"""
import argparse
import json
from pathlib import Path

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
LODGE = dict(zip(STEMS, '寅辰巳未巳未申戌亥丑'))
PROFILES = {
    'A': '寅申巳亥巳寅申巳亥巳',
    'B': '寅申戌亥巳寅申戌亥巳',
    'C': '寅申巳亥巳亥申戌亥巳',
}
ELEMENT = dict(zip(STEMS, '木木火火土土金金水水'))
for chars, element in [('寅卯', '木'), ('巳午', '火'), ('辰戌丑未', '土'),
                       ('申酉', '金'), ('亥子', '水')]:
    ELEMENT.update(dict.fromkeys(chars, element))
GENERATES = dict(zip('木火土金水', '火土金水木'))
OVERCOMES = dict(zip('木火土金水', '土金水木火'))
YANG = set('甲丙戊庚壬子寅辰午申戌')
PRINTED_GHOST_STEMS = '庚辛壬癸甲乙丙丁戊己'
PRINTED_GHOST_BRANCHES = '申酉子亥寅卯午巳辰未'


def relation(node, stem):
    a, b = ELEMENT[node], ELEMENT[stem]
    if a == b:
        return 'SAME'
    if GENERATES[a] == b:
        return 'GENERATES_DAY'
    if GENERATES[b] == a:
        return 'DAY_GENERATES'
    if OVERCOMES[a] == b:
        return 'OVERCOMES_DAY'
    assert OVERCOMES[b] == a
    return 'DAY_OVERCOMES'


def day_virtue_rows():
    result = []
    for key, values in PROFILES.items():
        for stem, virtue in zip(STEMS, values):
            rel = relation(virtue, stem)
            over = rel == 'OVERCOMES_DAY'
            same = (stem in YANG) == (virtue in YANG)
            result.append({
                'profile': key, 'stem': stem, 'virtue': virtue,
                'relation_to_stem': rel,
                'overcomes_day': over, 'same_polarity': same,
                'strict_same_polarity_ghost': over and same,
                'opposite_polarity_overcoming': over and not same,
            })
    return result


def printed_ghost_comparison():
    result = []
    for stem, ghost_stem, ghost_branch, virtue in zip(
            STEMS, PRINTED_GHOST_STEMS, PRINTED_GHOST_BRANCHES, PROFILES['A']):
        assert relation(ghost_stem, stem) == relation(ghost_branch, stem) == 'OVERCOMES_DAY'
        assert (stem in YANG) == (ghost_stem in YANG) == (ghost_branch in YANG)
        result.append({
            'day_stem': stem, 'day_virtue_188_print': virtue,
            'listed_ghost_stem': ghost_stem, 'listed_ghost_branch': ghost_branch,
            'listed_branch_equals_day_virtue': ghost_branch == virtue,
        })
    assert [r['day_stem'] for r in result if r['listed_branch_equals_day_virtue']] == ['丁', '辛']
    return result


def wuzi_control():
    days = [''.join(pair) for pair in zip(STEMS * 6, BRANCHES * 5)]
    day = '戊子'
    n = days.index(day)
    first = n - n % 10
    xun = days[first]
    start_branch = BRANCHES.index(xun[1])
    rotated = BRANCHES[start_branch:] + BRANCHES[:start_branch]
    dun = dict.fromkeys(BRANCHES)
    dun.update({branch: stem for stem, branch in zip(STEMS, rotated)})
    delta = 5
    sky = dict(zip(BRANCHES, BRANCHES[delta:] + BRANCHES[:delta]))
    earth = {upper: lower for lower, upper in sky.items()}

    def annotated(branch):
        return (dun[branch] or '空') + branch

    stem_upper, branch_upper = sky[LODGE[day[0]]], sky[day[1]]
    pairs = [(day[0], stem_upper), (stem_upper, sky[stem_upper]),
             (day[1], branch_upper), (branch_upper, sky[branch_upper])]
    lessons = [{'number': i, 'lower': lo, 'upper': up,
                'xun_dun_stem': dun[up], 'xun_dun_annotation': annotated(up)}
               for i, (lo, up) in enumerate(pairs, 1)]
    given = '巳戌卯'
    assert sky[given[0]] == given[1] and sky[given[1]] == given[2]
    transmissions = [{'stage': stage, 'branch': branch,
                      'xun_dun_stem': dun[branch], 'xun_dun_annotation': annotated(branch)}
                     for stage, branch in zip(('INITIAL', 'MIDDLE', 'FINAL'), given)]
    interpretations = []
    carrier = next(branch for branch in BRANCHES if dun[branch] == '丙')
    for kind, selected in [('XUN_DUN_CARRIER', carrier), ('STEM_LODGING', LODGE['丙'])]:
        lesson_numbers = [r['number'] for r in lessons if r['upper'] == selected]
        stages = [r['stage'] for r in transmissions if r['branch'] == selected]
        interpretations.append({
            'interpretation': kind, 'reference_stem': '丙',
            'selected_branch': selected, 'seat': earth[selected],
            'xun_dun_stem_at_selected_branch': dun[selected],
            'xun_dun_annotation': annotated(selected),
            'on_day_stem': selected == stem_upper,
            'on_day_branch': selected == branch_upper,
            'in_four_lessons': bool(lesson_numbers), 'lesson_numbers': lesson_numbers,
            'in_transmissions': bool(stages), 'transmission_stages': stages,
        })
    assert xun == '甲申' and annotated(stem_upper) == '丙戌' and annotated(branch_upper) == '癸巳'
    assert [x['selected_branch'] for x in interpretations] == ['戌', '巳']
    assert all(x['in_four_lessons'] and x['in_transmissions'] for x in interpretations)
    return {
        'day': day, 'day_index': n, 'month_number': 9, 'delta': delta,
        'xun': xun, 'xun_start_day_index': first,
        'xun_dun_by_branch': dun,
        'void_branches': [b for b in BRANCHES if dun[b] is None],
        'four_lessons': lessons, 'transmissions_given': given,
        'transmission_selection_computed': False, 'transmission_rows': transmissions,
        'stem_upper': annotated(stem_upper), 'branch_upper': annotated(branch_upper),
        'tian_de_stem': '丙', 'yue_de_stem': '丙',
        'monthly_virtue_input_status': 'SOURCE_SUPPLIED_NINTH_MONTH_BING_NOT_A_CALENDAR_DERIVATION',
        'reference_interpretations': interpretations,
        'scope_limit': 'Both placements occur in this case. Its Deqing label alone cannot identify a universal placement rule.',
    }


def named_example_conditions():
    result = []
    for day, initial, seat in [('乙酉', '申', '酉'), ('辛未', '巳', '午')]:
        stem = day[0]
        broad = relation(initial, stem) == 'OVERCOMES_DAY'
        strict = broad and ((initial in YANG) == (stem in YANG))
        lower_over = relation(seat, stem) == 'OVERCOMES_DAY'
        virtue_initial = PROFILES['A'][STEMS.index(stem)] == initial
        result.append({
            'source_named_example': 'CUIYAN_GUI_DE', 'day': day,
            'given_initial': initial, 'seat': seat,
            'delta': (BRANCHES.index(initial) - BRANCHES.index(seat)) % 12,
            'transmission_selection_computed': False,
            'initial_equals_profile_A_virtue': virtue_initial,
            'initial_overcomes_day': broad,
            'initial_same_polarity_ghost': strict,
            'seat_overcomes_day': lower_over,
            'virtue_initial_and_two_overcomings': virtue_initial and broad and lower_over,
            'strict_ghost_initial_and_seat_overcoming': strict and lower_over,
        })
    assert [r['strict_ghost_initial_and_seat_overcoming'] for r in result] == [False, True]
    return result


def build_report():
    rows = day_virtue_rows()
    summary = {}
    for key in PROFILES:
        group = [r for r in rows if r['profile'] == key]
        summary[key] = {field: [r['stem'] for r in group if r[field]]
                        for field in ('overcomes_day', 'strict_same_polarity_ghost',
                                      'opposite_polarity_overcoming')}
    return {
        'schema': 'DALIUREN-VIRTUE-REFERENCE-2704-R1',
        'scope': 'SOURCE_BOUND_REFERENCES_NOT_UNIVERSAL_NAMING_OR_DEQING_CLASSIFICATION',
        'table_status': {
            'A': '188_PAGE_TANYUAN_PRINT_VISUALLY_VERIFIED',
            'B': '158_PAGE_TANYUAN_CANDIDATE_SECOND_IMAGE_REVIEW_PENDING',
            'C': 'USER_SUPPLIED_JINZHEN_P67_PRINT_RECHECKED_EDITION_UNCONFIRMED',
        },
        'reference_types': {
            'heaven_virtue_second_month_print': {'symbol': '坤', 'symbol_type': 'TRIGRAM', 'paired_branch': '申'},
            'heaven_virtue_ninth_month_print': {'symbol': '丙', 'symbol_type': 'STEM', 'paired_branch': '巳'},
            'month_virtue_ninth_month_print': {'symbol': '丙', 'symbol_type': 'STEM', 'paired_branch': '巳'},
            'pairing_limit': 'The printed pair is not automatically the xun-dun annotation of that branch.',
        },
        'strict_ghost_definition': 'NODE_OVERCOMES_DAY_AND_SAME_POLARITY; from the 188-page print opening of Lun Gui.',
        'opposite_polarity_label_limit': 'Not automatically named Guan; the inspected passage does not supply that complementary formula.',
        'printed_daily_ghost_table_limit': 'Literal listed pairs, not asserted to exhaust every overcoming branch.',
        'day_virtue_rows': rows, 'summary_by_profile': summary,
        'printed_daily_ghost_comparison': printed_ghost_comparison(),
        'wuzi_control': wuzi_control(),
        'named_example_condition_controls': named_example_conditions(),
    }


def leaf_count(value):
    if isinstance(value, dict):
        return sum(leaf_count(x) for x in value.values())
    if isinstance(value, list):
        return sum(leaf_count(x) for x in value)
    return 1


def verify_js(path, ours):
    other = json.loads(path.read_text(encoding='utf-8'))
    if ours['day_virtue_rows'] != other['day_virtue_rows']:
        raise ValueError('30-row virtue comparison disagrees')
    case_a, case_b = ours['wuzi_control'], other['wuzi_control']
    keys = set(case_a) - {'scope_limit'}
    if any(case_a[k] != case_b[k] for k in keys):
        mismatches = [k for k in keys if case_a[k] != case_b[k]]
        raise ValueError('Wuzi comparison disagrees: ' + ', '.join(sorted(mismatches)))
    return {'result': 'PASS', 'day_virtue_rows': 30, 'day_virtue_fields': 240,
            'wuzi_compared_top_level_fields': len(keys),
            'wuzi_compared_leaf_values': sum(leaf_count(case_a[k]) for k in keys),
            'independent_implementation': 'study/research/virtue-reference-2704-r1.mjs'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-js', type=Path)
    args = parser.parse_args()
    report = build_report()
    if args.verify_js:
        report['independent_verification'] = verify_js(args.verify_js, report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
