"""Exploratory set comparison for the two examples and the list at the end of rule 93.
This cannot infer the intended transmission of any item in the list.
"""
from collections import Counter
from pathlib import Path
import json
import runpy

Q = runpy.run_path(str(Path(__file__).with_name('facsimile-choices-2838-r1.py')))
read = Q['read']
GENERATION = dict(zip('木火土金水', '火土金水木'))


def locate(day, top):
    """Use the printed top of the stem, or an explicitly inverted board."""
    stem_home = Q['HOMES'][day[0]]
    delta = 6 if top == '返吟' else (Q['BRANCHES'].index(top) - Q['BRANCHES'].index(stem_home)) % 12
    return day + str((12 - delta) % 12 + 1)


def annotate(r):
    e = Q['ELEMENTS']
    day = e[r['key'][0]]
    same = ''.join(x for x in r['eligible'] if e[x] == day)
    support = ''.join(x for x in r['eligible'] if GENERATION[e[x]] == day)
    rank = r['parity_first']
    category = ('none' if not support else 'tied' if len(rank) > 1 else 'support'
                if rank in support else 'same' if rank in same else 'other')
    return dict(key=r['key'], eligible=r['eligible'], support=support, same=same, rank=rank,
                depth=r['depth_after_parity'], category=category)


def alternatives(a):
    s, e, p, d = a['support'], a['same'], a['rank'], a['depth']
    return {
        'rank': bool(s) and (len(p) > 1 or p not in s + e),
        'rank_exclude_same_pool': bool(s) and not e and (len(p) > 1 or p not in s),
        'rank_without_same_adjustment': bool(s) and (len(p) > 1 or p not in s),
        'rank_no_ties': bool(s) and len(p) == 1 and p not in s + e,
        'rank_expand_to_same': bool(s + e) and (len(p) > 1 or p not in s + e),
        'depth': bool(s) and (len(d) > 1 or d not in s + e),
        'depth_without_same_adjustment': bool(s) and (len(d) > 1 or d not in s),
    }


def predict():
    # No list, manual, Xiyi or Jingwei observations are used in this stage.
    rows = [annotate(r) for r in Q['all_choices']() if len(r['eligible']) > 1]
    groups = {method: [a['key'] for a in rows if alternatives(a)[method]]
              for method in alternatives(rows[0])}
    return rows, groups


def evaluate(terms):
    rows, groups = predict()
    target = [locate(x['day'], x['top']) for x in terms]
    assert len(set(target)) == len(target) == 16
    index = {a['key']: a for a in rows}
    report = {method: dict(n=len(keys), shared=len(set(keys) & set(target)),
                           extra=[k for k in keys if k not in target],
                           missed=[k for k in target if k not in keys]) for method, keys in groups.items()}
    obs = {r['key']: r for r in read('shehai-three-scans-82-2838-r1.json')['rows']}
    assert index.keys() == obs.keys()
    focus = []
    for k in target:
        item = index[k]
        assert len(item['support']) == 1
        focus.append({**item, **{s: obs[k][s] for s in ('G', 'NCL', 'M')}})
    return dict(partition=dict(Counter(r['category'] for r in rows)), comparisons=report,
                focus=focus, controls=[a for a in rows if a['support'] and a['key'] not in target],
                support_in_16={s: [r['key'] for r in focus if r[s][0] == r['support']]
                               for s in ('G', 'NCL', 'M')})


def audit():
    doc = read('bifa-93-2842-r1.json')
    result = evaluate(doc['terms'])
    assert result == doc['result']
    return result


if __name__ == '__main__':
    print(json.dumps(audit()['comparisons'], ensure_ascii=False, indent=2))
