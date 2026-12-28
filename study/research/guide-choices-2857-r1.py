"""Use the historical Guide index as a sampling frame, never to edit original readings."""
from collections import Counter
from hashlib import sha1
from pathlib import Path
import json
import runpy

study = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(study / 'research' / 'daquan-tongwentang-2855-r1.py'))
G, Q, read = P['G'], P['Q'], P['read']


def decode_index(raw):
    # Git may check out this LF blob with CRLF endings on Windows.
    raw = raw.replace(b'\r\n', b'\n')
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == '96bcc29bd6372b118c5a7c87410b44e4c06f64b6'
    return json.loads(raw)['case_rows']


def index():
    return decode_index((study / 'GUIDE-1925-VOL4-COMPLETE-CASE-INDEX-R1.json').read_bytes())


def key(entry):
    return entry['day'] + str(1 + (-entry['offset']) % 12)


def first_only(lessons):
    # A deliberately competing interpretation. Compare the direction as well as the branches.
    seen, kept = set(), []
    for top, bottom in lessons:
        if top not in seen:
            seen.add(top)
            kept.append((top, bottom))
    thief = ''.join(a for a, b in kept if Q['over'](b, a))
    return thief or ''.join(a for a, b in kept if Q['over'](a, b))


def discarded():
    out = {}
    for r in Q['all_choices']():
        before = ''.join(dict.fromkeys(r['raw']))
        after = first_only(r['lessons'])
        if before != after:
            out[r['key']] = [r['lessons'], before, after, r['eligible']]
    return out


def sample(images):
    frames = index()
    rows = {}
    contrasts = read('daquan-contrasts-2853-r1.json')['result']['rows']
    books = P['charts'](read('daquan-tongwentang-2855-r1.json')['HB'])
    for e in frames:
        k = key(e)
        r = Q['analyze'](k)
        assert ''.join(p[0] for p in r['lessons']) == e['four_upper']
        if len(r['eligible']) < 2:
            continue
        page, tag, seq = images[k]
        assert k not in rows and e['three_transmissions'] == seq
        v = contrasts[k]
        assert seq[0] in r['eligible'] and seq == ''.join(Q['advance'](seq[0], i*r['delta']) for i in range(3))
        rows[k] = dict(id=e['id'], page=page, labels=tag, triple=seq, lessons=r['lessons'],
                       direction=r['layer'], positions=r['positions'], eligible=r['eligible'],
                       rank=v['rank'], depth=v['deep'], counts=v['counts'],
                       charts={b: t[k] for b, t in books.items()},
                       parallel={b: v[b] for b in ('F', 'xiyi', 'jingwei', 'manual', 'yuan')})
    assert set(images) == set(rows)
    return rows


def evaluate(images):
    rows = sample(images)
    comparisons = {}
    for field in ('charts', 'parallel'):
        for b in next(iter(rows.values()))[field]:
            ok = [k for k, r in rows.items() if r[field][b][0] in Q['BRANCHES']]
            diff = [k for k in ok if rows[k]['triple'][0] != rows[k][field][b][0]]
            comparisons[b] = [len(ok), diff]
    rival = discarded()
    return dict(rows=rows, contrasts=comparisons, early=rival,
                losses=[k for k, v in rival.items() if not v[2]],
                affected_narratives=[e['id'] for e in index() if key(e) in rival],
                distinct=[k for k, v in rows.items() if len(v['rank']) == len(v['depth']) == 1
                          and v['rank'] != v['depth']],
                multiple_by_position=dict(Counter(r['layer'] for r in map(Q['analyze'], map(key, index()))
                                                  if len(r['raw']) > 1)))


def audit():
    d = read('guide-choices-2857-r1.json')
    assert d['result'] == evaluate(d['images'])
    return d['result']


if __name__ == '__main__':
    r = audit()
    print(json.dumps({k: v for k, v in r.items() if k not in ('rows', 'early')}, ensure_ascii=False))
