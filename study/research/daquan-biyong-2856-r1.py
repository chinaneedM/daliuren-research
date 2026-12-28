"""Compare complete triples, named days, and independent marginal diagrams."""
from pathlib import Path
import json
import runpy

root = Path(__file__).resolve().parent
P = runpy.run_path(str(root / 'daquan-tongwentang-2855-r1.py'))
A = runpy.run_path(str(root / 'bifa-93-2842-r1.py'))
Q, read = P['Q'], P['read']
B = Q['BRANCHES']


def invert(day, seq):
    if day not in Q['CYCLE'] or len(seq) != 3 or not set(seq) <= set(B):
        raise ValueError((day, seq))
    d, e = [(B.index(y) - B.index(x)) % 12 for x, y in zip(seq, seq[1:])]
    if d != e or d == 0:
        raise ValueError('Not a moving, equal-step sequence')
    key = day + str((-d) % 12 + 1)
    r = Q['analyze'](key)
    if seq[0] not in r['eligible']:
        raise ValueError('Not an eligible direct selection')
    return key


def identify(lessons):
    k = [r['key'] for r in Q['all_choices']() if r['lessons'] == lessons]
    if len(k) != 1:
        raise ValueError(lessons)
    return k[0]


def compare(text, diagrams):
    corpus = P['charts'](read('daquan-tongwentang-2855-r1.json')['HB'])
    f = A['audit']()
    focus = [r['key'] for r in f['focus']]
    detail, matches = {}, []
    for day, seq in text:
        key = invert(day, seq)
        assert key not in detail
        detail[key] = [seq, focus.index(key)-1]
    for loc, lessons, seq in diagrams:
        key = identify(lessons)
        assert invert(key[:2], seq) == key
        matches.append([loc, key, seq, focus.index(key)-1])
    rows, used, failures = {}, [], []
    for ann in f['focus'] + f['controls']:
        key = ann['key']
        r = Q['analyze'](key)
        books = {b: a[key] for b, a in corpus.items()}
        init = books['D'][0]
        assert init in r['eligible']
        if key in focus and init == ann['support']:
            used.append(key)
        if key not in focus and ann['category'] == 'support' and init != ann['support']:
            failures.append(key)
        rows[key] = dict(lessons=r['lessons'], delta=r['delta'], raw=r['raw'],
                         left=r['eligible'], counts=r['depths'], support=ann['support'],
                         rank=ann['rank'], category=ann['category'], charts=books)
    conditional = {}
    for k in ('甲戌11', '戊辰6', '丙子6', '乙卯9'):
        v = rows[k]
        conditional[k] = ''.join(Q['advance'](v['support'], v['delta']*i) for i in range(3))
    return dict(four=detail, diagrams=matches, focus=focus, rows=rows, chart_support=used,
                outside_exception=failures, conditional_only=conditional)


def audit():
    d = read('daquan-biyong-2856-r1.json')
    assert d['result'] == compare(d['text'], d['diagrams'])
    return d


if __name__ == '__main__':
    r = audit()['result']
    print(json.dumps([r['four'], r['diagrams'], r['chart_support']], ensure_ascii=False))
