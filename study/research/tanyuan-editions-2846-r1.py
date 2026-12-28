"""Join two settings of the table by day and upper branch, never by PDF offset."""
import json
import runpy
from collections import Counter
from pathlib import Path

R = runpy.run_path(str(Path(__file__).with_name('tanyuan-transmissions-2845-r1.py')))
Q = R['Q']


def spread(key):
    i = Q['CYCLE'].index(key[:2])
    h = Q['BRANCHES'].index(Q['analyze'](key)['lessons'][0][0])
    col, row = divmod(h, 5)

    def address(c):
        page, index = divmod(c, 12) if c < 36 else divmod(c - 36, 11)
        return [(48 if c < 36 else 51) + page, index + 1]

    start = i * 3 + col
    return address(start) + [row + 1], address(start + (row == 4))


def compare(short, fifth):
    paired = {r['key']: r for r in fifth}
    assert len(paired) == len(fifth) == len(short)
    assert set(paired) == {r['key'] for r in short}
    within, across, names, sequences = [], [], {}, {}
    ranks = Counter()
    for v in short:
        k = v['key']
        head, end = spread(k)
        assert v['head'] == head and v['end'] == end
        if head[:2] != end:
            (across if head[0] != end[0] else within).append(k)
        other = paired[k]
        if v['seq'] != other['seq']:
            sequences[k] = [v['seq'], other['seq']]
        if v['label'] != other['label']:
            names[k] = [v['label'], other['label']]
        ranks[v['label']] += 1
    return dict(within=within, across=across, sequences=sequences, names=names, labels=dict(ranks))


def audit():
    data = Q['read']('tanyuan-editions-2846-r1.json')
    fifth = Q['read']('tanyuan-transmissions-2845-r1.json')
    result = compare(data['cells'], fifth['cells'])
    assert result == data['comparison']
    for v in data['errata_columns']:
        rows = [e for e in fifth['edits'] if e['col'] == v['column']]
        assert rows and all((e['seq'], e['counts'], e['small_initial'], e['before']) ==
                            (v['seq'], v['counts'], v['small_initial'], v['before']) for e in rows)
    return result


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
