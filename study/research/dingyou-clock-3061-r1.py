"""D8. Historical time units only. Conditional search targets, NOT transcriptions."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import runpy

A=runpy.run_path(str(Path(__file__).with_name('datong-degree-windows-2966-r1.py')))
D=A['A']
# Half of a double hour, expressed in 3600 equal parts. Zero means 初.
EDGES=((0,864,1728,2592,3456,3600),
       (0,144,1008,1872,2736,3600),
       (0,900,1800,2700,3600))


def classify(t):
    x=t*86400%3600
    labels=tuple(next(j for j,(a,b) in enumerate(zip(e,e[1:])) if a<=x<b) for e in EDGES)
    alt=(int(x//864),0 if x<144 else 1+int((x-144)//864),int(x//900))
    if labels!=alt:
        raise AssertionError((x,labels,alt))
    return labels,min(abs(x-b) for e in EDGES for b in e)


def readings():
    for year,group in A['OBS'].items():
        for p,(md,sex,k) in group.items():
            if len(k)==3:
                yield year,p,sex,k
    yield 1597,'亥','辛丑','辰正二'
    yield 1597,'未','丁未','卯正一'


def windows(only_year=None):
    # Common timing offset at fixed written half-shichen names (初 or 正).
    # Intersect half-open intervals; never wrap an adjacent hour into the same label.
    years={y:D['annual'](y) for y in (1524,1597,1599)}
    for edges in EDGES:
        spans={}
        for y,p,gz,k in readings():
            if only_year is not None and y!=only_year:
                continue
            t=years[y][p]
            _,sex,label=D['label'](t)
            if (gz,k[:2])!=(sex,label[:2]):
                raise ValueError((y,p,gz,k))
            j='初一二三四'.index(k[-1])
            x=t*86400%3600
            spans[str(y)+p]=(edges[j]-x,edges[j+1]-x)
        lower=max(spans,key=lambda i:spans[i][0])
        upper=min(spans,key=lambda i:spans[i][1])
        left,right=spans[lower][0],spans[upper][1]
        hit=lambda t: sum(l<=t<r for l,r in spans.values())
        best=max(hit(l) for l,_ in spans.values())
        yield hit(0),best,lower,left,upper,right,[k for k,(l,r) in spans.items() if not l<=0<r]


def minimal_pairs():
    series=D['annual'](1597)
    tags={p:classify(t)[0] for p,t in series.items()}
    def separates(ps):
        return len({tuple(tags[p][i] for p in ps) for i in range(3)})==3
    if any(separates([p]) for p in tags):
        raise AssertionError('single target suffices')
    return [''.join(ps) for ps in combinations(tags,2) if separates(ps)]


def possible(t,model,lo,hi):
    """Return (half-shichen shift in 初/正 units, ke) for a calibrated offset."""
    if not -3600<=lo<hi<=3600:
        raise ValueError('offset out of scope')
    x=t*86400%3600
    e=EDGES[model]
    return {(h,k) for h in (-1,0,1) for k,(a,b) in enumerate(zip(e,e[1:]))
            if max(x+lo,3600*h+a)<min(x+hi,3600*h+b)}


def calibrated(only_year=None):
    bounds=list(windows(only_year))
    for p,t in D['annual'](1597).items():
        yield p,[possible(t,i,bounds[i][3],bounds[i][5]) for i in (0,2)]


def vectors(model):
    """Every attainable joint label vector for one shared offset, 1597 anchors only."""
    _,_,_,lo,_,hi,_=list(windows(1597))[model]
    ts=list(D['annual'](1597).values())
    cuts={lo}
    for t in ts:
        for h in (-1,0,1):
            for edge in EDGES[model]:
                delta=edge+3600*h-t*86400%3600
                if lo<=delta<hi:
                    cuts.add(delta)
    def label(t,delta):
        x=t+delta/86400
        return int(x*24)-int(t*24),classify(x)[0][model]
    return {tuple(label(t,z) for t in ts):z for z in sorted(cuts)}


if __name__=='__main__':
    for p,t in D['annual'](1597).items():
        labels,margin=classify(t)
        print(p,*D['label'](t),round(float(t*86400%3600),3),labels,round(float(margin),3))
    print(minimal_pairs())
    for n,m,a,l,b,r,failed in windows():
        print(n,m,a,round(float(l),3),b,round(float(r),3),failed)
    for p,(a,c) in calibrated():
        print(p,sorted(a),sorted(c),'separated',not (a&c))
    print('1597 only')
    for n,m,a,l,b,r,failed in windows(1597):
        print(n,m,a,round(float(l),3),b,round(float(r),3),failed)
    for p,(a,c) in calibrated(1597):
        if p in '午戌' or not (a&c):
            print(p,sorted(a),sorted(c),'separated',not (a&c))
    groups=list(map(vectors,range(3)))
    print('vectors',list(map(len,groups)))
    for i,j in combinations(range(3),2):
        overlap=groups[i].keys() & groups[j].keys()
        print(i,j,len(overlap))
        if overlap:
            joint=min(overlap)
            print(joint,float(groups[i][joint]),float(groups[j][joint]))
