"""Research only. Run with Python 3.10+ without -O. All clocks synthetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("assertions required")
DATA = Path(__file__).resolve().parents[1] / 'data'


def read(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def minimal(bad):
    return sorted(m for m in bad if all(m ^ (1 << i) not in bad
                  for i in range(m.bit_length()) if m >> i & 1))


def clocks():
    # Minutes since start of May 1. Event at the boundary belongs to the new phase.
    prior = read('frontier-math-20270101-r1.json')
    report = {}
    for variant in [False, True]:
        name = 'variant' if variant else 'original'
        rows = [(12,11), (14,17), (15,9 if variant else 7), (15,7), (19,11), (32,17)]
        left = [60*(24*d+h) for d,h in rows]
        new = [False, False, not variant, False, False, False]
        for robust in [False, True]:
            # exists event: old T>L, new T<R. all events: old T>=R, new T<=L.
            cut = [x+120*(b != robust) for x,b in zip(left,new)]
            probes = sorted({a+e for a in cut for e in (-1,0,1)})
            bad, good = set(), {}
            for m in range(64):
                ids = [i for i in range(6) if m >> i & 1]
                lo = max([cut[i] for i in ids if not new[i]] or [-1])
                hi = min([cut[i] for i in ids if new[i]] or [99999])
                ok = lo <= hi if robust else lo < hi
                # Independent sweep in half minutes: earliest and last attainable
                # sampled times suffice on this integral grid with 60-min gaps.
                def accepts(t, i):
                    tests = [(e >= 2*t) == new[i] for e in (2*left[i],2*left[i]+239)]
                    return (all if robust else any)(tests)
                witness = next((t for t in probes if all(accepts(t,i) for i in ids)),None)
                assert ok == (witness is not None)
                if not robust:
                    assert prior[name]['all'][m]['feasible'] == ok
                if ok:
                    good[m] = witness
                else:
                    bad.add(m)
            cores = minimal(bad)
            assert all((m in bad) == any(m & c == c for c in cores) for m in range(64))
            report[name+('_all' if robust else '_exists')] = dict(
                count=len(good), cores=cores, repairs=minimal({m^63 for m in good}),
                witness_min_by_mask=good)
    # Accept exactly old*new* on nonempty traces. Weak-next at final position.
    counts = []
    for n in range(1,8):
        words = list(product((0,1),repeat=n))
        weak = [w for w in words if all(not b or i==n-1 or w[i+1] for i,b in enumerate(w))]
        strong = [w for w in words if all(not b or (i<n-1 and w[i+1]) for i,b in enumerate(w))]
        assert set(weak)=={(0,)*k+(1,)*(n-k) for k in range(n+1)}
        assert strong==[(0,)*n]
        counts.append([n,len(weak),len(strong)])
    report['trace_n_weak_strong'] = counts
    report['independent_shift_infimum_min'] = [(24*d+h-24*15-9)*30 for d,h in rows[4:]]
    assert report['independent_shift_infimum_min']==[2940,12480]
    return report


def histories():
    d = read('tanyuan-transmissions-2845-r1.json')
    cells = {c['key']:c['seq'] for c in d['cells']}
    assert len(cells)==len(d['cells'])==179
    out = {}
    for row in d['edits']:
        key = row['key']
        assert cells[key]==row['seq']
        # Candidates are all possible initials, conditional on tying the three voices.
        constraints = [row['before'][0],row['seq'][0],row['small_initial']]
        assert all(len(x)==1 for x in constraints)
        bad = {m for m in range(8) if not any(all(x==c for i,x in enumerate(constraints)
               if m>>i & 1) for c in '子丑寅卯辰巳午未申酉戌亥')}
        cores = minimal(bad)
        assert cores==[2**i+2**j for i,j in combinations(range(3),2) if constraints[i]!=constraints[j]]
        out[key]=[''.join(constraints),cores]
    assert len(out)==26
    return out, cells


def paths(cells):
    # Vertices = one-hot states A,B,C. Keep A explicitly. Optional time at (0,p,p+q).
    phase = dict(zip('子丑寅卯辰巳午未申酉戌亥','水土木木土火火土金金土水'))
    def enc(w, p=0, q=0):
        a,b,c = w
        # Only the skew part is needed in addition to displacement (shuffle identity).
        def vec(x,y,h):
            return [int(y==i)-int(x==i) for i in '木火土金水']+[h]
        u,v = vec(a,b,p),vec(b,c,q)
        return a,c,tuple(u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(6),2))
    def summary(words):
        sizes = []
        for func in [lambda w:w[0]+w[2], enc, lambda w:enc(w,1,1), lambda w:w]:
            ct = Counter(map(func,words))
            sizes.append([len(ct),max(ct.values()),sum(n*(n-1)//2 for n in ct.values())])
        return sizes
    dom = list(map(''.join,product('木火土金水',repeat=3)))
    words = [''.join(map(phase.get,w)) for w in cells.values()]
    assert len(set(enc(w,1,1) for w in dom))==125
    # Fixed total time; keep all candidate middles in each fiber.
    ambiguous = {}
    for total in range(2,11):
        groups=defaultdict(set)
        for w,p in product(dom,range(1,total)):
            groups[enc(w,p,total-p)].add(w)
        ambiguous[total]=sum(len(g)>1 for g in groups.values())
    # The time of the middle vertex can be lost even with a clock.
    assert enc('木木火',1,2) != enc('木火火',2,1)
    assert enc('木火木',1,2) == enc('木火木',2,1)
    return dict(phase_125=summary(dom),table_179=summary(words),
                branch_sequences=len(set(cells.values())),ambiguous_by_total=ambiguous)


def flips():
    # Unit time, linear interpolation during each flip, initial bits zero.
    # Integrate t^m dX exactly (m=0,1,2), scaled by m+1.
    def key(w):
        bits = [0]*6
        moments = [[0]*6 for _ in range(3)]
        area = [0]*36
        for j,i in enumerate(w):
            sign = 1-2*bits[i]
            for m in range(3):
                moments[m][i]+=sign*((j+1)**(m+1)-j**(m+1))
            for k,x in enumerate(bits):
                area[6*k+i]+=2*x*sign
            area[7*i]+=1
            bits[i]^=1
        return tuple(bits),tuple(area),tuple(moments[1]),tuple(moments[2])
    counts = {}
    examples = []
    for n in range(1,7):
        first = {}
        sets = [set() for _ in range(4)]
        for w in product(range(6),repeat=n):
            k=key(w)
            for i,g in enumerate(sets):
                g.add(k[:i+1])
            if k[:3] in first and not examples:
                v=first[k[:3]]
                assert key(v)[3]!=k[3]
                examples=[v,w]
            first[k[:3]]=w
        counts[n]=[len(g) for g in sets]
    assert key((0,0,1,1,1,1,0,0))==key((1,1,0,0,0,0,1,1))
    return dict(counts=counts,first_time2_collision=examples)

def meihua():
    # Raw-count generated observations. Keep raw n and the two residues.
    H = range(1,13)
    def match(n,h):
        u=(n-1)%8+1
        found = [k for k in H if (k-h)%8==0 and (k+u-h-n)%6==0]
        shift = [k for k in H if (k-h-(n-u))%24==0]
        assert found==shift
        return found
    rows = {(n,h):match(n,h) for n in range(1,25) for h in H}
    hits = [sum(bool(rows[n,h]) for n in range(8*i+1,8*i+9) for h in H) for i in range(3)]
    paired = [[sum(bool(set(rows[n,h]) & set(rows[m,h]))
               for n,m,h in product(range(8*i+1,8*i+9),range(8*j+1,8*j+9),H))
               for j in range(3)] for i in range(3)]
    assert paired==[[768,0,0],[0,256,0],[0,0,256]]
    return dict(single=hits,paired_same_hour=paired)


def factors(n):
    # Ordered pairs, both contain zero. No quotient by automorphisms.
    def subsets(a):
        for rest in combinations(range(1,n),a-1):
            yield (0,)+rest
    def periodic(a):
        return any(all((x+t)%n in a for x in a) for t in a if t)
    count=Counter()
    for size in range(1,n+1):
        if n%size:
            continue
        for a,b in product(subsets(size),subsets(n//size)):
            if len({(x+y)%n for x in a for y in b})==n:
                assert periodic(a) or periodic(b)
                assert gcd(n,*a)>1 or gcd(n,*b)>1
                count[size]+=1
    return dict(sorted(count.items()))


def finite():
    # x_i XOR x_j = c_ij on a path or a triangle.
    graph = {}
    for n in [2,3]:
        hist=Counter()
        for rhs in product(range(2),repeat=n):
            sols=sum(all(x[i]^x[(i+1)%3]==rhs[i] for i in range(n))
                     for x in product(range(2),repeat=3))
            assert sols==(2 if n==2 or sum(rhs)%2==0 else 0)
            hist[sols]+=1
        graph[n]=dict(hist)
    # Trace of all powers 0..11 of cyclic permutations.
    groups=defaultdict(list)
    for step in range(12):
        trace=tuple(sum((x+k*step)%12==x for x in range(12)) for k in range(12))
        groups[trace].append(step)
    return dict(graph=graph,trace_groups=list(groups.values()),
                normalized_factors={n:factors(n) for n in (4,6,12)})


def sqrt_exact(x):
    a=F(isqrt(x.numerator),isqrt(x.denominator))
    assert a*a==x
    return a


def tides():
    # Planar positive x-axis, axial velocities. Recover two masses and velocities
    # from M2..5 and derivatives M2'..3'. M4', M5' held out.
    def measure(sites,m):
        return (sum(F(mass,r**(m+1)) for r,mass,v in sites),
                sum(F(-(m+1)*mass*v,r**(m+2)) for r,mass,v in sites))
    def solve(a,b,c,d,y,z):
        return (y*d-z*b)/(a*d-b*c),(a*z-c*y)/(a*d-b*c)
    def recover(sites):
        data=[measure(sites,m) for m in range(2,6)]
        (a,da),(b,db),(c,_),(d,_)=data
        det=a*c-b*b
        assert det==F(sites[0][1],sites[0][0]**3)*F(sites[1][1],sites[1][0]**3)*(
          F(1,sites[0][0])-F(1,sites[1][0]))**2
        if not det:
            return None
        k,l=solve(a,b,b,c,-c,-d)
        disc=sqrt_exact(l*l-4*k)
        x,y=(-l+disc)/2,(-l-disc)/2
        h,j=solve(F(1),F(1),x,y,a,b)
        u,v=solve(h*x,j*y,h*x*x,j*y*y,-da/3,-db/4)
        got=[(1/x,h/x**3,u),(1/y,j/y**3,v)]
        assert got==sorted(sites)
        assert [measure(got,m) for m in (4,5)]==data[2:]
        return dict(det=str(det),observed=[[str(x),str(y)] for x,y in data])
    tests=0
    for (r,s),m,n,u,v in product(combinations(range(1,6),2),range(1,4),range(1,4),
                                 (-1,0,1),(-1,0,1)):
        assert recover([(r,m,u),(s,n,v)])
        tests+=1
    assert recover([(1,1,1),(1,2,-1)]) is None
    assert measure([(1,1,0)],2)==measure([(2,8,0)],2)
    assert measure([(1,1,0)],3)!=measure([(2,8,0)],3)
    # Controlled node collision, equal h=j=1. Perturb only M4.
    noise=[]
    for gap in (F(1,10),F(1,100),F(1,1000)):
        a,b,c=2,2+gap,1+(1+gap)**2
        assert a*c-b*b==gap**2
        noise.append([str(gap),str(gap**2),str(a*(c-F(1,10**6))-b*b)])
    return dict(tests=tests,example=recover([(1,1,1),(2,8,-1)]),noise=noise)


def main():
    voices,cells=histories()
    return dict(clocks=clocks(),voices=voices,paths=paths(cells),flips=flips(),
                meihua=meihua(),finite=finite(),tides=tides())


if __name__=='__main__':
    print(json.dumps(main(),ensure_ascii=False,indent=2))
