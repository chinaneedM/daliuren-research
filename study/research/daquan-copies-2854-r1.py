"""Keep the scan order and the chart readings separate. Offline recheck is optional."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import json
import runpy
import sys

G = runpy.run_path(str(Path(__file__).with_name('daquan-charts-2852-r1.py')))
read = G['read']
STEMS, B = G['STEMS'], G['B']
keys = ('c1', 'h1', 'hb1', 't1', 'h11', 't13')


def fingerprint(path):
    import fitz
    result = []
    with fitz.open(str(path)) as doc:
        for page in doc:
            image, = page.get_images()
            stream = doc.xref_stream_raw(image[0])
            result.append([len(stream), sha256(stream).hexdigest()])
    return dict(bytes=path.stat().st_size, sha256=sha256(path.read_bytes()).hexdigest(),
                pages=len(result), images=result)


def collisions(scans):
    matches = {}
    for a, b in combinations(keys, 2):
        group = [[i, j, h] for i, h in enumerate(scans[a]['images'], 1)
                 for j, w in enumerate(scans[b]['images'], 1) if w == h]
        if group:
            matches[a+'-'+b] = group
    return matches


def expand(groups, start):
    assert set(groups) == {s+b for s in STEMS for b in B}
    raw = {}
    for g, (loc, items) in groups.items():
        assert loc == [start + STEMS.index(g[0]), '', G['LOC'][g[1]]]
        assert items
        result = G['expand_cell'](g, items)
        assert not result.keys() & raw.keys()
        raw.update(result)
    assert len(raw) == 720
    return raw


def readings(raw):
    return {k: v[0] for k, v in raw.items()}


def compare(plates, start, book='T'):
    old = read('daquan-charts-2852-r1.json')['plates'][book]
    source = G['expand'](book, old)
    new = expand(plates, start)
    delta = {g: [old[g][1], cell[1]] for g, cell in plates.items() if old[g][1] != cell[1]}
    diff = {k: [source[k], new[k]] for k in new if source[k] != new[k]}
    return dict(groups=delta, expanded=diff, totals=dict(Counter(G['kind'](v[0]) for v in new.values())),
                compare=G['common'](readings(source), readings(new)))


def audit(folder=None):
    d = read('daquan-copies-2854-r1.json')
    scans = d['scans']
    assert set(scans) == set(keys)
    for k, scan in scans.items():
        assert len(scan['images']) == scan['pages']
        if folder is not None:
            file = Path(folder) / (k+'.pdf')
            assert fingerprint(file) == {n: v for n, v in scan.items() if n != 'source'}
    assert collisions(scans) == d['matches']
    result = compare(d['H'], 23)
    assert result == d['result']
    return d


if __name__ == '__main__':
    d = audit(*sys.argv[1:])
    print(d['matches'], d['result']['compare'])
