"""Version-bound day/branch virtue geometry; research only, no production imports.

The two-position condition comes from SESSION-0119's explicit hypothesis. It
is NOT asserted to be the necessary or sufficient definition of Deqing.
Profile B remains a candidate reading pending a second image inspection.
"""
import argparse
import json
from pathlib import Path

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
LODGE = dict(zip(STEMS, '寅辰巳未巳未申戌亥丑'))
BRANCH_VIRTUE = dict(zip(BRANCHES, BRANCHES[5:] + BRANCHES[:5]))
PROFILES = {
    'A': '寅申巳亥巳寅申巳亥巳',
    'B': '寅申戌亥巳寅申戌亥巳',
    'C': '寅申巳亥巳亥申戌亥巳',
}
LABELS = {
    'A': '合阳干禄／188页探原已核读数',
    'B': '158页探原候选读数；主审第二次原影仍待',
    'C': 'SESSION-0078／0119保存的金针对照表；本轮未重核其原页',
}
DAYS = [''.join(pair) for pair in zip((STEMS * 6), (BRANCHES * 5))]
ELEMENT = dict(zip(STEMS, '木木火火土土金金水水'))
ELEMENT.update(dict(zip(BRANCHES, '水土木木土火火土金金土水')))
OVERCOMES = dict(zip('木火土金水', '土金水木火'))


def sky(delta):
    return dict(zip(BRANCHES, BRANCHES[delta:] + BRANCHES[:delta]))


def rows_for(profile):
    day_virtues = dict(zip(STEMS, profile))
    rows = []
    for n, day in enumerate(DAYS):
        s, z = day
        dv, zv = day_virtues[s], BRANCH_VIRTUE[z]
        for delta in range(12):
            plate = sky(delta)
            su, zu = plate[LODGE[s]], plate[z]
            on_stem, on_branch = su == dv, zu == zv
            rows.append({
                'day_index': n, 'day': day, 'delta': delta,
                'day_virtue': dv, 'branch_virtue': zv,
                'stem_upper': su, 'branch_upper': zu,
                'coincident_virtues': dv == zv,
                'day_virtue_on_stem': on_stem,
                'branch_virtue_on_branch': on_branch,
                'both_positions': on_stem and on_branch,
            })
    return rows


def summarize(key, rows):
    same = list(dict.fromkeys(r['day'] for r in rows if r['coincident_virtues']))
    both = [r for r in rows if r['both_positions']]
    offsets = [(BRANCHES.index(v) - BRANCHES.index(LODGE[s])) % 12
               for s, v in zip(STEMS, PROFILES[key])]
    eligible = [s for s, d in zip(STEMS, offsets) if d == 5]
    # Compare enumeration to the separate congruence proof, including members.
    predicted = {(day, 5) for day in DAYS if day[0] in eligible}
    actual = {(r['day'], r['delta']) for r in both}
    assert predicted == actual
    assert len(rows) == 720
    assert all(r['delta'] == 5 for r in rows if r['branch_virtue_on_branch'])
    return {
        'label': LABELS[key], 'table': PROFILES[key],
        'domain_size': len(rows),
        'coincident_days': same,
        'coincident_positions': sum(r['coincident_virtues'] for r in rows),
        'day_virtue_on_stem': sum(r['day_virtue_on_stem'] for r in rows),
        'branch_virtue_on_branch': sum(r['branch_virtue_on_branch'] for r in rows),
        'both_positions': len(both), 'both_position_members': both,
        'required_offsets_by_stem': dict(zip(STEMS, offsets)),
        'stems_matching_branch_offset_5': eligible,
    }


def wuzi_source_control():
    """Only the unique lower-overcomes control on the printed target page.

    This is not a general transmission implementation. No day/night, general,
    season, natal/year position, or complete Deqing classification is inferred.
    """
    day, general, hour = '戊子', '卯', '戌'
    delta = (BRANCHES.index(general) - BRANCHES.index(hour)) % 12
    plate = sky(delta)
    stem, branch = day
    first, third = plate[LODGE[stem]], plate[branch]
    pairs = [(stem, first), (first, plate[first]),
             (branch, third), (third, plate[third])]
    lessons = []
    for i, (lower, upper) in enumerate(pairs, 1):
        lessons.append({
            'number': i, 'lower': lower, 'upper': upper,
            'lower_overcomes': OVERCOMES[ELEMENT[lower]] == ELEMENT[upper],
            'upper_overcomes': OVERCOMES[ELEMENT[upper]] == ELEMENT[lower],
        })
    candidates = list(dict.fromkeys(x['upper'] for x in lessons if x['lower_overcomes']))
    assert day == '戊子' and delta == 5 and candidates == ['巳']
    initial = candidates[0]
    transmissions = initial + plate[initial] + plate[plate[initial]]
    assert transmissions == '巳戌卯'
    role = next(r for r in rows_for(PROFILES['A'])
                if r['day'] == day and r['delta'] == delta)
    assert role['coincident_virtues'] and role['branch_virtue_on_branch']
    assert not role['day_virtue_on_stem'] and not role['both_positions']
    return {
        'source_page': 'https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/97',
        'source_level': 'TARGETED_PAGE_IMAGE_NOT_SIKU_ORIGINAL',
        'reading_note': '原影读戊子日戌时卯将；网页录文时支作戊，分开保存。',
        'day': day, 'month_general': general, 'hour_branch': hour,
        'delta': delta, 'four_lessons': lessons,
        'unique_lower_candidate': candidates,
        'transmissions': transmissions, 'virtue_geometry': role,
        'scope_limit': 'Only this source control; no complete Deqing predicate or empirical claim.',
    }


def source_condition_controls():
    """Seven single-node checks; the quoted initial is not reselected here."""
    names = ('贵人', '螣蛇', '朱雀', '六合', '勾陈', '青龙',
             '天空', '白虎', '太常', '玄武', '太阴', '天后')
    general_elements = dict(zip(names, '土火火木土木土金土水金水'))
    day_gui = dict(zip(STEMS, '丑子亥亥丑子丑午巳巳'))
    night_gui = dict(zip(STEMS, '未申酉酉未申未寅卯卯'))
    configurations = [('甲子', 6, True, 'A', '寅')]
    configurations += [(day, 11, night, 'A', initial)
                       for day, initial in [('乙酉', '申'), ('辛未', '巳')]
                       for night in (False, True)]
    configurations += [('辛未', 11, night, 'B', '巳') for night in (False, True)]
    result = []
    for day, delta, night, key, source_initial in configurations:
        n = DAYS.index(day)
        stem = day[0]
        virtue = PROFILES[key][STEMS.index(stem)]
        plate = sky(delta)
        earth = {v: k for k, v in plate.items()}
        seat = earth[virtue]
        gui_seat = earth[(night_gui if night else day_gui)[stem]]
        direction = 1 if gui_seat in '亥子丑寅卯辰' else -1
        general = names[((BRANCHES.index(seat) - BRANCHES.index(gui_seat)) * direction) % 12]
        node_e, earth_e = ELEMENT[virtue], ELEMENT[seat]
        general_e, day_e = general_elements[general], ELEMENT[stem]
        void_start = (n - n % 10 + 10) % 12
        voids = BRANCHES[void_start] + BRANCHES[(void_start + 1) % 12]
        row = {
            'day': day, 'delta': delta, 'night': night, 'profile': key,
            'source_stated_initial': source_initial,
            'selected_initial_computed': False,
            'virtue': virtue, 'seat': seat, 'general': general,
            'virtue_equals_source_initial': virtue == source_initial,
            'node_overcomes_day': OVERCOMES[node_e] == day_e,
            'earth_overcomes_day': OVERCOMES[earth_e] == day_e,
            'earth_overcomes_node': OVERCOMES[earth_e] == node_e,
            'general_overcomes_node': OVERCOMES[general_e] == node_e,
            'branch_void': virtue in voids, 'seat_void': seat in voids,
        }
        row['clamped'] = row['earth_overcomes_node'] and row['general_overcomes_node']
        row['virtue_and_seat_overcome_day'] = row['node_overcomes_day'] and row['earth_overcomes_day']
        result.append(row)
    assert result[0]['clamped'] and not result[0]['node_overcomes_day']
    assert all(r['virtue_and_seat_overcome_day'] and not r['clamped'] for r in result[1:5])
    assert all(not r['virtue_equals_source_initial'] and not r['node_overcomes_day'] for r in result[5:])
    return result


def build_report(include_rows=False):
    rows = {key: rows_for(profile) for key, profile in PROFILES.items()}
    summaries = {key: summarize(key, value) for key, value in rows.items()}
    assert {k: s['both_positions'] for k, s in summaries.items()} == {'A': 0, 'B': 6, 'C': 0}
    assert all(s['coincident_positions'] == 60 for s in summaries.values())
    assert all(s['day_virtue_on_stem'] == s['branch_virtue_on_branch'] == 60
               for s in summaries.values())
    report = {
        'schema': 'DALIUREN-DUAL-VIRTUE-2703-R1',
        'scope': 'VERSIONED_GEOMETRY_NOT_COMPLETE_DEQING_NOT_PREDICTION',
        'stem_order': STEMS, 'branch_order': BRANCHES, 'lodging': LODGE,
        'branch_virtue': BRANCH_VIRTUE,
        'domain': '60 legal days × 12 rotations per profile; day/night is not a dimension.',
        'proof': [
            'H_D(x)=x+D (mod 12); branch virtue is z+5.',
            'Branch virtue on the day branch requires z+D=z+5, hence D=5.',
            'Day virtue v on stem lodging l then requires v-l=5 (mod 12).',
            'This is the SESSION-0119 position hypothesis, not a necessary Deqing definition.',
        ],
        'summaries': summaries,
        'source_control': wuzi_source_control(),
        'source_condition_controls': source_condition_controls(),
    }
    if include_rows:
        report['rows'] = rows
    return report


def verify_js(path):
    external = json.loads(path.read_text(encoding='utf-8'))
    expected_fields = set(rows_for(PROFILES['A'])[0])
    checked_rows = checked_fields = 0
    for key, profile in PROFILES.items():
        ours, theirs = rows_for(profile), external['rows'][key]
        if len(ours) != len(theirs):
            raise ValueError(f'row count differs: {key}')
        for a, b in zip(ours, theirs):
            if (set(b) != expected_fields | {'profile'} or b['profile'] != key
                    or a != {field: b[field] for field in expected_fields}):
                raise ValueError(f'JS disagreement: {key}, {a["day"]}, D{a["delta"]}')
            checked_rows += 1
            checked_fields += len(b)
    return {'result': 'PASS', 'rows': checked_rows, 'fields': checked_fields,
            'independent_implementation': 'study/research/dual-virtue-2703-r1.mjs'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rows', action='store_true')
    parser.add_argument('--verify-js', type=Path)
    args = parser.parse_args()
    result = build_report(args.rows)
    if args.verify_js:
        result['independent_verification'] = verify_js(args.verify_js)
    print(json.dumps(result, ensure_ascii=False, indent=2))
