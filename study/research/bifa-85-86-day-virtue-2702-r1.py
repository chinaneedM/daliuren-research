"""SESSION-2702 targeted research replay; no production imports or default file writes.

Rechecks SESSION-2658/2659/2660 and 2701.  All arithmetic here is a
version-bound formal comparison, not a universal historical adjudication.
"""
import json
import argparse
from pathlib import Path

B = '子丑寅卯辰巳午未申酉戌亥'
S = '甲乙丙丁戊己庚辛壬癸'
LODGING = (2,4,5,7,5,7,8,10,11,1)
BE = (4,2,0,0,2,1,1,2,3,3,2,4)
SE = (0,0,1,1,2,2,3,3,4,4)
GENERAL_NAMES = ('贵人','螣蛇','朱雀','六合','勾陈','青龙','天空','白虎','太常','玄武','太阴','天后')
GE = (2,1,1,0,2,0,2,3,2,4,3,4)
GUI_DAY = (1,0,11,11,1,0,1,6,5,5)
GUI_NIGHT = (7,8,9,9,7,8,7,2,3,3)


def ke(a, b):
    return (a + 2) % 5 == b


def replay(stem, branch, delta, night):
    if (stem, delta, night) not in (('乙', 5, False), ('癸', 7, True)) or branch not in '丑卯巳未酉亥':
        raise ValueError('This replay is limited to the twelve declared control configurations')
    s, z = S.index(stem), B.index(branch)
    h = lambda x: (x + delta) % 12
    inv = lambda x: (x - delta) % 12
    u = h(LODGING[s])
    lessons = [(stem,u,LODGING[s],SE[s]), (B[u],h(u),u,BE[u]),
               (branch,h(z),z,BE[z]), (B[h(z)],h(h(z)),h(z),BE[h(z)])]
    low = [i for i,(_,v,_,e) in enumerate(lessons) if ke(e,BE[v])]
    up = [i for i,(_,v,_,e) in enumerate(lessons) if ke(BE[v],e)]
    pool = low or up
    priority = list(dict.fromkeys(lessons[i][1] for i in pool))
    parity = [v for v in priority if v % 2 == s % 2] if len(priority)>1 else None
    if len(priority)==1:
        initial, gate = priority[0], 'DIRECT_UNIQUE'
    elif parity is not None and len(parity)==1:
        initial, gate = parity[0], 'BIYONG'
    else:
        ranked = [(inv(v)+1)%3 for v in parity]
        best = [v for v, r in zip(parity, ranked) if r==min(ranked)]
        assert len(best)==1, 'Targeted replay does not resolve ties'
        initial, gate = best[0], 'SHEHAI_SEAT_RANK'
    q = (GUI_NIGHT if night else GUI_DAY)[s]
    qseat = inv(q)
    direction = 1 if qseat in (11,0,1,2,3,4) else -1
    general = lambda v: ((inv(v)-qseat)*direction) % 12

    def node(v):
        j = general(v)
        return {'branch':B[v], 'earth':B[inv(v)], 'general':GENERAL_NAMES[j],
                'earth_overcomes_branch':ke(BE[inv(v)],BE[v]),
                'branch_overcomes_general':ke(BE[v],GE[j]),
                'general_overcomes_branch':ke(GE[j],BE[v]),
                'clamped':ke(BE[inv(v)],BE[v]) and ke(GE[j],BE[v]),
                'inner_chain':ke(BE[inv(v)],BE[v]) and ke(BE[v],GE[j])}

    def harm(v):
        path = [(inv(v)+i)%12 for i in range(delta)]
        def tokens(p):
            return [(B[p], BE[p])] + [(S[j],SE[j]) for j,l in enumerate(LODGING) if l==p]
        def hits(p):
            return [t for t,e in tokens(p) if (ke(e,BE[v]) if low else ke(BE[v],e))]
        return {'candidate':B[v], 'seat':B[inv(v)], 'seat_rank':(inv(v)+1)%3,
                'path':[{'seat':B[p],'hits':hits(p)} for p in path],
                'I_include_start':sum(len(hits(p)) for p in path),
                'E_exclude_start':sum(len(hits(p)) for p in path[1:]),
                'endpoint_hits':hits(v)}

    return {'day':stem+branch,'delta':delta,'night':night,
            'lessons':[{'number':i+1,'lower':l,'upper':B[v],'earth':B[p],
                        'relation':'LOWER_OVERCOMES' if i in low else 'UPPER_OVERCOMES' if i in up else 'NEITHER'}
                       for i,(l,v,p,e) in enumerate(lessons)],
            'source_count':len(set(l[2] for l in lessons)),
            'lower_lessons':[i+1 for i in low],'upper_lessons':[i+1 for i in up],
            'priority':[B[v] for v in priority],
            'parity':None if parity is None else [B[v] for v in parity],
            'gate':gate,'chain':[node(v) for v in (initial,h(initial),h(h(initial)))],
            'harm':[harm(v) for v in parity] if parity and len(parity)>1 else []}


def run():
    rows = [replay('乙',z,5,False) for z in '丑卯巳未酉亥']
    rows += [replay('癸',z,7,True) for z in '丑卯巳未酉亥']
    assert {r['day'] for r in rows[:6] if all(n['clamped'] for n in r['chain'])} == {'乙丑','乙卯','乙巳','乙亥'}
    assert all(r['chain'][0]['branch']=='卯' and r['chain'][0]['general']=='贵人' and r['chain'][0]['inner_chain'] for r in rows[6:])
    guiyou = next(r for r in rows if r['day']=='癸酉')
    assert [(x['candidate'],x['I_include_start'],x['E_exclude_start']) for x in guiyou['harm']] == [('卯',4,2),('亥',5,4)]
    assert all(not x['endpoint_hits'] for x in guiyou['harm'])
    return rows


# A is reconstructed from the lu table and five stem pairings. B is a
# transcription of the 158-page print; neither is silently normalized.
BRANCH_ELEMENT = {**dict.fromkeys('寅卯', '木'), **dict.fromkeys('巳午', '火'),
                  **dict.fromkeys('辰戌丑未', '土'), **dict.fromkeys('申酉', '金'),
                  **dict.fromkeys('亥子', '水')}
STEM_ELEMENT = dict(zip(S, '木木火火土土金金水水'))
OVERCOMES = dict(zip('木火土金水', '土金水木火'))
GENERAL_ELEMENT = dict(zip(GENERAL_NAMES, '土火火木土木土金土水金水'))
LU = dict(zip(S, '寅卯巳午巳午申酉亥子'))
PARTNER = dict(zip(S, '己庚辛壬癸甲乙丙丁戊'))
PROFILE_A = ''.join(LU[s if i % 2 == 0 else PARTNER[s]] for i, s in enumerate(S))
PROFILE_B = '寅申戌亥巳寅申戌亥巳'
FLAGS = ('ghost', 'branch_void', 'seat_void', 'on_day_stem',
         'inner', 'outer', 'clamped')
SEXAGENARY = [S[n % 10] + B[n % 12] for n in range(60)]


def over(a, b):
    return OVERCOMES[a] == b


def xun_void(n):
    # The xun-start branch is n - (n % 10), modulo twelve.
    start = (n - n % 10) % 12
    return B[(start + 10) % 12] + B[(start + 11) % 12]


def virtue_nodes(profile):
    result = []
    for n, day in enumerate(SEXAGENARY):
        stem, day_branch = day
        k = S.index(stem)
        v = B.index(profile[k])
        void = xun_void(n)
        for delta in range(12):
            seat = (v - delta) % 12
            for night in (False, True):
                q = (GUI_NIGHT if night else GUI_DAY)[k]
                qseat = (q - delta) % 12
                direction = 1 if B[qseat] in '亥子丑寅卯辰' else -1
                general = GENERAL_NAMES[((seat - qseat) * direction) % 12]
                ve, fe, ge = (BRANCH_ELEMENT[B[v]], BRANCH_ELEMENT[B[seat]],
                              GENERAL_ELEMENT[general])
                row = {'day': day, 'delta': delta, 'night': night,
                       'virtue': B[v], 'seat': B[seat], 'general': general,
                       'void_branches': void,
                       'ghost': over(ve, STEM_ELEMENT[stem]),
                       'branch_void': B[v] in void, 'seat_void': B[seat] in void,
                       'on_day_stem': (LODGING[k] + delta) % 12 == v,
                       'inner': over(ve, ge), 'outer': over(ge, ve),
                       'clamped': over(fe, ve) and over(ge, ve)}
                assert not row['clamped'] or row['outer']
                assert not (row['inner'] and row['outer'])
                result.append(row)
    return result


def summarize_virtue(rows):
    subsets = {'all': rows, 'ghost': [r for r in rows if r['ghost']],
               'on_day_stem': [r for r in rows if r['on_day_stem']]}
    return {scope: {'configurations': len(values),
                    **{flag: sum(r[flag] for r in values) for flag in FLAGS},
                    'clamped_and_branch_void': sum(r['clamped'] and r['branch_void'] for r in values),
                    'clamped_and_seat_void': sum(r['clamped'] and r['seat_void'] for r in values),
                    'branch_and_seat_void': sum(r['branch_void'] and r['seat_void'] for r in values)}
            for scope, values in subsets.items()}


def build_report():
    assert PROFILE_A == '寅申巳亥巳寅申巳亥巳'
    assert [xun_void(n) for n in range(0, 60, 10)] == ['戌亥', '申酉', '午未', '辰巳', '寅卯', '子丑']
    controls = run()
    for row in controls:
        void = xun_void(SEXAGENARY.index(row['day']))
        row['void_branches'] = void
        for node in row['chain']:
            node['branch_void'] = node['branch'] in void
            node['seat_void'] = node['earth'] in void
    a, b = virtue_nodes(PROFILE_A), virtue_nodes(PROFILE_B)
    assert len(a) == len(b) == 1440
    changed_positions = sum(x['virtue'] != y['virtue'] for x, y in zip(a, b))
    assert changed_positions == 288
    changed = {flag: sum(x[flag] != y[flag] for x, y in zip(a, b)) for flag in FLAGS}
    sample_conditions = {
        'ghost_and_on_day_stem': lambda r: r['ghost'] and r['on_day_stem'],
        'clamped_and_void': lambda r: r['clamped'] and r['branch_void'],
        'outer_without_clamped': lambda r: r['outer'] and not r['clamped'],
        'seat_void_without_branch_void': lambda r: r['seat_void'] and not r['branch_void'],
    }
    samples = {key: next((r for r in a if condition(r)), None)
               for key, condition in sample_conditions.items()}
    return {
        'schema': 'DALIUREN-BIFA-DAY-VIRTUE-2702-R1',
        'scope': 'VERSIONED_FORMAL_CONTROLS_NOT_PREDICTION_OR_FULL_NINE_METHOD_REPLAY',
        'control_configurations': controls,
        'virtue': {
            'profiles': {'A_lu_formula_188_print': PROFILE_A, 'B_158_print': PROFILE_B},
            'formula_differences': [S[i] for i in range(10) if PROFILE_A[i] != PROFILE_B[i]],
            'A': summarize_virtue(a), 'B': summarize_virtue(b),
            'changed_positions': changed_positions, 'changed_flags': changed,
            'samples_A': samples,
            'profile_change_samples': [next({'A': x, 'B': y} for x, y in zip(a, b)
                                            if x['day'][0] == stem and x['on_day_stem'])
                                       for stem in '丙辛'],
        },
    }


def verify_independent_js(path):
    other = json.loads(path.read_text())
    aliases = {'ghost': 'is_ghost', 'void_branches': 'voids'}
    comparisons = 0
    for key, profile in (('A', PROFILE_A), ('B', PROFILE_B)):
        python_rows, js_rows = virtue_nodes(profile), other['rows'][key]
        if len(python_rows) != 1440 or len(js_rows) != 1440:
            raise AssertionError('Independent implementation returned a different domain')
        for left, right in zip(python_rows, js_rows):
            for field, value in left.items():
                if value != right[aliases.get(field, field)]:
                    raise AssertionError((key, left['day'], left['delta'], left['night'], field))
                comparisons += 1
    return {'result': 'PASS', 'rows': 2880, 'field_comparisons': comparisons,
            'scope': 'TWO_INDEPENDENT_POSITION_IMPLEMENTATIONS_SHARED_DECLARED_ASSUMPTIONS'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-js', type=Path, help='Compare every field with independent JS --rows output')
    args = parser.parse_args()
    result = verify_independent_js(args.verify_js) if args.verify_js else build_report()
    print(json.dumps(result, ensure_ascii=False, indent=2))


