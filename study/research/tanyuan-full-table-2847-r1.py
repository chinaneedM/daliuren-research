"""Two separate transcriptions joined by day and rotation. No production imports."""
from collections import Counter
from pathlib import Path
import json
import runpy

A = runpy.run_path(str(Path(__file__).with_name('tanyuan-editions-2846-r1.py')))
R = A['R']
Q = R['Q']


def index(items, fields):
    out = {v['key']: [v[x] for x in fields] for v in items}
    assert len(out) == len(items)
    return out


def combine(rest):
    short = index(Q['read']('tanyuan-editions-2846-r1.json')['cells'], ['seq', 'label'])
    fifth = index(Q['read']('tanyuan-transmissions-2845-r1.json')['cells'], ['seq', 'label'])
    assert len(rest) == 541
    for key, head, end, cell, s, t in rest:
        assert key not in short and key not in fifth
        r = Q['analyze'](key)
        assert A['spread'](key) == (head, end)
        assert R['locator'](key, r['lessons'][0][0]) == cell
        short[key], fifth[key] = s, t
    assert set(short) == set(fifth) == {r['key'] for r in Q['all_choices']()}
    return short, fifth


def single(r):
    """Reconstruct a narrow label with occurrence count retained separately."""
    assert r['delta'] and len(r['ground']) == 1
    prefix = '無依' if r['delta'] == 6 else ''
    if r['layer'] == '克':
        return prefix + '元首'
    mixed = any(Q['over'](*v) for v in r['lessons'])
    return prefix + ('始入' if len(r['raw']) == 1 and not mixed else '重審')


def audit_cases(short, fifth):
    first, triples, labels = [], {}, {}
    discrepancies = {'short': [], 'fifth': []}
    by_step, observed, calculated = Counter(), Counter(), Counter()
    changed, duplicates = [], Counter()
    for r in Q['all_choices']():
        k = r['key']
        s, t = short[k], fifth[k]
        for sequence, name in (s, t):
            assert len(sequence) == 3 and set(sequence) <= set(Q['BRANCHES']) and name
        if s[0][0] != t[0][0]:
            first.append(k)
        if s[0] != t[0]:
            triples[k] = [s[0], t[0]]
        if s[1] != t[1]:
            labels[k] = [s[1], t[1]]
        if not r['ground'] or not r['delta']:
            continue
        if len(r['ground']) == 1:
            expected = single(r)
            by_step['one'] += 1
            observed[s[1]] += 1
            calculated[expected] += 1
            if len(r['raw']) > 1:
                duplicates[s[1]] += 1
            if expected != s[1]:
                changed.append(k)
        else:
            by_step['many'] += 1
        initial = R['C']['choose'](r)[0]
        prediction = R['step'](r, initial)
        for tag, seen in (('short', s), ('fifth', t)):
            if prediction != seen[0]:
                discrepancies[tag].append([k, prediction, seen[0]])
    return dict(initial=first, triple=triples, label=labels, covered=dict(by_step),
                sequence_exceptions=discrepancies, single_printed=dict(observed),
                single_replay=dict(calculated), single_exceptions=changed,
                repeated_upper=dict(duplicates))


def audit():
    data = Q['read']('tanyuan-full-table-2847-r1.json')
    result = audit_cases(*combine(data['rows']))
    assert result == data['comparison']
    return result


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
