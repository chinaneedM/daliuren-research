"""Keep Cuiyan's titles and triples separate from the influence of comparison texts."""
from collections import Counter
from pathlib import Path
import runpy
import json

I = runpy.run_path(str(Path(__file__).with_name('cuiyan-figure-2850-r1.py')))
H = runpy.run_path(str(Path(__file__).with_name('tanyuan-special-2848-r1.py')))
Q = I['Q']
read = Q['read']


def combine(rest):
    first = read('cuiyan-figure-2850-r1.json')['cells']
    f = I['index'](first + rest)
    assert len(rest) == 541 and len(f) == 720
    assert set(f) == {r['key'] for r in Q['all_choices']()}
    return f


def compare(f, short):
    totals, partial, variants = Counter(), [], {}
    for k, s in f.items():
        ref = short[k][0]
        if '□' in s:
            totals['partial'] += 1
            partial.append(k)
        elif s == ref:
            totals['same'] += 1
        else:
            variants[k] = [s, ref]
            totals['different'] += 1
    return dict(counts=dict(totals), partial=partial, different=variants)


def evaluate(rest):
    f = combine(rest)
    short, fifth = H['L']['combine'](read('tanyuan-full-table-2847-r1.json')['rows'])
    edits = read('tanyuan-transmissions-2845-r1.json')['edits']
    listed = {x['key']: x for x in edits}
    assert len(listed) == 26
    cross = {}
    for k, x in listed.items():
        assert short[k][0] == fifth[k][0] == x['seq']
        nature = 'partial' if '□' in f[k] else 'old' if f[k] == x['before'] else (
            'new' if f[k] == x['seq'] else 'neither')
        cross[k] = [f[k], x['before'], x['seq'], nature]
    routes, special = Counter(), {}
    for r in Q['all_choices']():
        k = r['key']
        cat, s = H['transmission'](r)
        if cat != '八專':
            continue
        early = H['transmission'](r, bypass=True)[1]
        routes['forward' if Q['STEMS'].index(k[0]) % 2 == 0 else 'backward'] += 1
        special[k] = [f[k], s, early]
    by_group = {}
    for k, seq in f.items():
        top = Q['analyze'](k)['lessons'][0][0]
        by_group.setdefault(k[0]+top, []).append(k)
    assert len(by_group) == 120 and all(len(v) == 6 for v in by_group.values())
    marked = [k for k, s, p, note in read('cuiyan-figure-2850-r1.json')['cells']+rest
              if '〔' in note]
    return dict(full=compare(f, short), additional=compare(I['index'](rest), short),
                edited=cross, outside=[k for k in compare(f, short)['different'] if k not in listed],
                direction=dict(routes), eight=special, position_inference=marked)


def audit():
    data = read('cuiyan-full-2851-r1.json')
    result = evaluate(data['cells'])
    assert result == data['result']
    return result


if __name__ == '__main__':
    r = audit()
    print(json.dumps([r['full']['counts'], r['additional'], r['outside']],
                     ensure_ascii=False, indent=2))
