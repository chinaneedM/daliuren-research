"""Research-only reconstruction of Yuan's table, with explicit competing readings."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy
import json

L = runpy.run_path(str(Path(__file__).with_name('tanyuan-full-table-2847-r1.py')))
R, Q = L['R'], L['Q']
advance = Q['advance']
PENALTY = dict(zip('寅巳申丑戌未子卯辰午酉亥', '巳申寅戌未丑卯子辰午酉亥'))


def remote(r):
    g = r['key'][0]
    pool = ''.join(dict.fromkeys(x[0] for x in r['lessons'][1:]))
    return (''.join(x for x in pool if Q['over'](x, g)),
            ''.join(x for x in pool if Q['over'](g, x)))


def transmission(r, mao='note', bypass=False, yin_partner=False):
    g, day = r['key'][:2]
    h, _, b, last = (x[0] for x in r['lessons'])
    yang = Q['STEMS'].index(g) % 2 == 0
    delta = r['delta']
    if not delta:
        start = r['eligible'] or (h if yang else b)
        self_hit = PENALTY[start] == start
        second = (b if start == h else h) if self_hit else PENALTY[start]
        third = PENALTY[second]
        if third == second:
            third = advance(second, 6)
        special = not r['ground'] and not yang and start == '卯'
        if special:
            if mao == 'note':
                third = advance(second, 6)
            elif mao == 'summary':
                second, third = '午', '子'
            elif mao != 'chain':
                raise ValueError(mao)
        return '伏吟', start + second + third
    if r['ground']:
        return '直接', R['step'](r, R['C']['choose'](r)[0])
    same = Q['HOMES'][g] == day
    if delta == 6:
        horse = '寅亥申巳'[Q['BRANCHES'].index(day) % 4]
        return ('無親八專' if same else '井欄射'), horse + b + h
    attackers, targets = remote(r)
    if same and (not bypass or not (attackers or targets)):
        return '八專', advance(h if yang else last, 2 if yang else -2) + h + h
    if attackers or targets:
        pool = attackers or targets
        if len(pool) > 1:
            pool = ''.join(x for x in pool if (Q['BRANCHES'].index(x) % 2 == 0) == yang)
        assert len(pool) == 1
        return ('嚆矢' if attackers else '彈射'), R['step'](r, pool)
    if len({v[0] for v in r['lessons']}) == 3:
        if yang:
            partner = Q['STEMS'][(Q['STEMS'].index(g) + 5) % 10]
            first = advance(partner, delta)
        else:
            first = advance(day, 4 + (delta if yin_partner else 0))
        return '別責', first + h + h
    assert len({v[0] for v in r['lessons']}) == 4
    if yang:
        return '虎視', advance('酉', delta) + b + h
    return '冬蛇掩目', advance('酉', -delta) + h + b



def special_label(r, kind, seq):
    if kind == '伏吟':
        if r['ground']:
            return {'乙': '杜傳始入', '癸': '不虞元首'}[r['key'][0]]
        if PENALTY[seq[0]] == seq[0] or seq[0] == '卯':
            return '杜傳'
        return '自信' if Q['STEMS'].index(r['key'][0]) % 2 else '自任'
    if kind == '井欄射':
        return '無親井欄射'
    if kind == '八專' and len(set(seq)) == 1:
        return '八專獨足'
    return kind


def evaluate(short, fifth):
    counts, labels, reverse = Counter(), Counter(), Counter()
    special, two_ways, ties, no_kin = [], [], [], []
    changes = {'bypass': {}, 'yin_partner': {}, 'chain': {}, 'summary': {}}
    diff = {'short': [], 'fifth': []}
    for r in Q['all_choices']():
        k = r['key']
        kind, seq = transmission(r)
        counts[kind] += 1
        for tag, table in (('short', short), ('fifth', fifth)):
            if table[k][0] != seq:
                diff[tag].append([k, seq, table[k][0]])
        if kind == '直接':
            if r['delta'] == 6:
                assert seq[0] == seq[2] and seq[1] == advance(seq[0], 6)
                reverse[short[k][1]] += 1
            continue
        if r['delta'] == 6:
            no_kin.append(k)
        if kind in ('嚆矢', '彈射'):
            a, t = remote(r)
            if a and t:
                two_ways.append(k)
            if len(a or t) > 1:
                ties.append([k, a, t, seq[0]])
        name = special_label(r, kind, seq)
        labels[name] += 1
        assert short[k][1] == fifth[k][1] == name, k
        special.append([k, kind, seq, name])
        for alt in changes:
            args = {alt: True} if alt in ('bypass', 'yin_partner') else {'mao': alt}
            other = transmission(r, **args)[1]
            if seq != other:
                changes[alt][k] = [seq, other]
    return dict(counts=dict(counts), special=special, labels=dict(labels),
                no_kin=no_kin, reverse_printed=dict(reverse),
                both_directions=two_ways, multiple=ties, alternatives=changes, errors=diff)


def audit():
    tables = L['combine'](Q['read']('tanyuan-full-table-2847-r1.json')['rows'])
    result = evaluate(*tables)
    assert result == Q['read']('tanyuan-special-2848-r1.json')['result']
    return result


if __name__ == '__main__':
    report = audit()
    print(json.dumps({k: report[k] for k in ('counts', 'labels', 'errors')},
                     ensure_ascii=False, indent=2))
