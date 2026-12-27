"""Conditional assignment of grouped transmissions, with no reference table as input."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
PILOT = STUDY / "SESSION-2524-ZONGQIAN-TRANSCRIPTION-PILOT-R1.json"
OUTPUT = STUDY / "data/zongqian-blind-2772-r1.json"
G, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
LODGE = dict(zip(G,"寅辰巳未巳未申戌亥丑"))
ELEMENT = {x:i for i,group in enumerate(("甲乙寅卯","丙丁巳午","戊己丑辰未戌","庚辛申酉","壬癸亥子")) for x in group}
DAYS = [G[i%10]+B[i%12] for i in range(60)]
# Counts from grouped headings or lengths, fixed before assigning days.
CAPACITY = {"甲戌":[4,2], "辛卯":[1,4,1], "甲未":[5,1], "甲子":[2,4]}

def shift(branch, d):
    return B[(B.index(branch)+d)%12]

def choices(day, d):
    """Only direct conflicts, first lower over upper, then same polarity if possible."""
    stem, branch = day
    a, b = shift(LODGE[stem],d), shift(branch,d)
    lessons = [(stem,a),(a,shift(a,d)),(branch,b),(b,shift(b,d))]
    def attacks(x,y):
        return (ELEMENT[y]-ELEMENT[x])%5 == 2
    primary = [(i,u) for i,(l,u) in enumerate(lessons,1) if attacks(l,u)]
    other = [(i,u) for i,(l,u) in enumerate(lessons,1) if attacks(u,l)]
    rows = primary or other
    upper = list(dict.fromkeys(u for _,u in rows))
    same = [u for u in upper if B.index(u)%2==G.index(stem)%2]
    return ("下贼" if primary else "上克" if other else "无直接克贼"), rows, same or upper

def chain(x,d):
    return x + shift(x,d) + shift(x,2*d)

def blind(key, trans, cap):
    # No labels, assignments, witnesses or comparison table are supplied here.
    d = (B.index(key[1])-B.index(LODGE[key[0]]))%12
    days = [day for day in DAYS if day[0]==key[0]]
    assert d not in (0,6) and len(trans)==len(set(trans))==len(cap) and sum(cap)==6
    allowed = {day:[chain(x,d) for x in choices(day,d)[2]] for day in days}
    counts = Counter()
    answers = []
    for candidate in product(range(len(cap)),repeat=6):
        sizes = [candidate.count(i) for i in range(len(cap))]
        size_ok = sizes==cap
        fits = all(trans[i] in allowed[day] for i,day in zip(candidate,days))
        counts['size_only'] += size_ok
        counts['conflicts_only'] += fits
        counts['nonempty_and_conflicts'] += fits and min(sizes)>0
        if fits and size_ok:
            answers.append({day:trans[i] for i,day in zip(candidate,days)})
    counts['both']=len(answers)
    # Drop the closed list and exact capacities. Require each visible group at least once.
    open_rows=[row for row in product(*allowed.values()) if set(trans)<=set(row)]
    open_support={day:sorted({row[i] for row in open_rows}) for i,day in enumerate(days)}
    return dict(capacity=cap,trans=trans,D=d,allowed=allowed,counts=dict(counts),answers=answers,
                open_count=len(open_rows),open_support=open_support)

def build():
    raw = PILOT.read_bytes()
    cells = json.loads(raw)['raw_and_interpretation']
    assert len({c['key'] for c in cells})==len(cells)==17
    table = {c['key']:c for c in cells}
    test = {k:blind(k,[x['trans'] for x in table[k]['groups']],v) for k,v in CAPACITY.items()}
    # Reveal the original assignments only after enumeration.
    explicit = inferred = 0
    for k, result in test.items():
        by_id={g['id']:g['trans'] for g in table[k]['groups']}
        expected={}
        for group in table[k]['assignments']:
            for branch in group['branches']:
                day=k[0]+branch
                assert day not in expected
                expected[day]=by_id[group['group']]
                if group['basis']=='EXPLICIT_LABEL_INITIAL_READ':
                    explicit+=1
                else:
                    assert group['basis']=='INFERRED_COMPLEMENT'
                    inferred+=1
        assert result['answers']==[expected]
    assert (explicit,inferred)==(7,17)
    totals={k:prod(row['counts'][k] for row in test.values()) for k in next(iter(test.values()))['counts']}
    assert totals==dict(size_only=40500,conflicts_only=128,nonempty_and_conflicts=9,both=1)
    assert test["甲子"]["open_count"]==12
    for day in ("甲午","甲辰"):
        assert set(test["甲子"]["open_support"][day])=={"寅子戌","戌申午"}
    remaining=[]
    for cell in cells:
        k=cell['key']
        if k in test:continue
        assert len(cell['groups'])==1
        seen=cell['groups'][0]['trans']
        d=(B.index(k[1])-B.index(LODGE[k[0]]))%12
        assigned=[x for group in cell['assignments'] for x in group['branches']]
        assert assigned==(['卯'] if k=='丁巳' else [])
        for day in DAYS:
            if day[0]!=k[0] or day[1] in assigned:continue
            possibles=None
            if d==0: status='伏吟另列'
            elif d==6: status='返吟另列'
            else:
                possibles=[chain(x,d) for x in choices(day,d)[2]]
                if not possibles:status='无直接克贼'
                elif seen not in possibles:status='与可见传不合'
                elif len(possibles)>1:status='多候选相容'
                else:status='唯一候选相容'
            remaining.append(dict(cell=k,day=day,D=d,visible=seen,possible=possibles,status=status))
    assert len(remaining)==len({(x['cell'],x['day']) for x in remaining})==77
    assert Counter(x['status'] for x in remaining if x['cell']!='丁巳')=={
        '伏吟另列':12,'返吟另列':6,'唯一候选相容':50,'多候选相容':4}
    assert {x['day']:x['possible'] for x in remaining if x['cell']=='丁巳'}=={
        '丁丑':['亥酉未'],'丁巳':['丑亥酉'],'丁未':[],'丁酉':[],'丁亥':[]}
    return dict(schema="DLR_ZONGQIAN_BLIND_2772_R1",source=PILOT.name,sha256=sha256(raw).hexdigest(),
                scope="给定组次、容量和传组完备性，遮去支名验证。未分配处只查相容性，不回填。",
                columns=test,products=totals,explicit=explicit,inferred=inferred,unassigned=remaining)

if __name__=="__main__":
    result=build()
    assert result==json.loads(OUTPUT.read_text(encoding='utf-8'))
    print('PASS: four columns',result['products'],'24 conditional assignments; 77 left unassigned')
