"""Recheck the readings as entered. This does not read images or change chart software."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8"))

data=read("data/licheng-images-2773-r1.json")
for name,digest in data["pins"].items():
    assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
model=runpy.run_path(str(ROOT/"research/zongqian-blind-2772-r1.py"))
B,G,LODGE,E,days=(model[x] for x in ("B","G","LODGE","ELEMENT","DAYS"))
shift,choices,chain=(model[x] for x in ("shift","choices","chain"))
book=read("SESSION-2524-TANYUAN-SHEHAI-24-CASES-CROSSWALK-R1.json")["records"]
audit=read("SESSION-2524-TANYUAN-1946-SHEHAI-24-IMAGE-AUDIT-R1.json")["rows"]
fixed={(x["day"],x["d"]):x["trans"] for x in book}
assert len(fixed)==len(book)==len(audit)==24
assert fixed=={(x["day"],x["d"]):x["trans"] for x in audit}
d2={x['day']:x['possible'] for x in read("data/zongqian-blind-2772-r1.json")['unassigned']
    if x['status']=="多候选相容" and x['cell']=="甲辰"}

def depth(upper,d,direction):
    """Path includes the seat, excludes home. E omits the entire first palace."""
    seat=shift(upper,-d)
    def counts(p):
        residents=[p]+[g for g in G if LODGE[g]==p]
        target=2 if direction=='下贼' else 3
        return sum((E[upper]-E[x])%5==target for x in residents)
    hits=[counts(shift(seat,k)) for k in range(d)]
    rank=3 if seat in '寅申巳亥' else 2 if seat in '子午卯酉' else 1
    return (sum(hits[1:]),sum(hits),rank)

def best(scores,order):
    values={u:tuple(score[i] for i in order) for u,score in scores.items()}
    return {u for u in scores if values[u]==max(values.values())}

def check():
    found=set()
    selected=set()
    checked_d2=set()
    families=Counter()
    results=Counter()
    conflicts=[]
    partial=[]
    shifted=[]
    by_pattern=Counter()
    for row in data['rows']:
        day,j=row['day'],row['ju']
        d=(1-j)%12
        key=day,d
        assert day in days and 1<=j<=12 and key not in found and d not in (0,6)
        found.add(key)
        assert row["url"].endswith(f"Volume_{row['scan']}_(1700-1725).djvu/{row['page']}")
        direction,positions,upper=choices(day,d)
        first=row["text_upper"]
        assert shift(row['text_seat'],d)==first and first in upper,key
        text_chain=chain(first,d)
        observed=row['chart']
        assert len(observed)==3 and observed[0] in upper
        if '?' in observed:
            partial.append(key)
            assert observed=='戌??' and first==observed[0]
        else:
            assert observed==chain(observed[0],d),key
            if observed!=text_chain:conflicts.append(key)
        if row['role']=='D2':
            assert day in d2 and d==2 and set(d2[day])=={chain(u,d) for u in upper}
            assert observed==text_chain=='辰午申'
            checked_d2.add(day)
            continue
        if row['role']=='citation':
            assert key==('庚子',10) and observed==text_chain=='午辰寅'
            continue
        assert row['role']=='selected' and key in fixed
        selected.add(key)
        assert len(upper)==2
        scores={u:depth(u,d,direction) for u in upper}
        old=next(x for x in book if (x['day'],x['d'])==key)
        assert Counter(u for _,u in positions if u in upper)==Counter(r['u'] for r in old['rows']),key
        assert all(scores[x['u']]==(x['E'],x['I'],x['rank']) for x in old['rows'])
        if day=='己卯' and d==4:
            assert [i for i,u in positions if u=='亥']==[1,4]
        family=(direction,tuple(sorted((u,shift(u,-d)) for u in upper)))
        families[family]+=1
        assert best(scores,[2])=={first}
        assert best(scores,[1])=={fixed[key][0]} and fixed[key]==chain(fixed[key][0],d)
        by_pattern[len(best(scores,[0])),first==fixed[key][0]]+=1
        if ''.join(shift(u,d) for u in text_chain)==fixed[key]:
            shifted.append((key,observed==text_chain))
        results['E_then_rank_equal_text']+=best(scores,[0,2])=={first}
        results['heading_equal_text_chain']+=fixed[key]==text_chain
        if '?' not in observed:
            results['complete_chart']+=1
            results['heading_equal_chart']+=observed==fixed[key]
            results['chart_equal_text_chain']+=observed==text_chain
    assert selected==set(fixed) and checked_d2==set(d2) and len(found)==29
    assert len({r['url'] for r in data['rows']})==26
    assert len({r['url'] for r in data['rows'] if r['role']=='selected'})==21
    assert conflicts==[('丁卯',10)] and partial==[('庚午',8)]
    assert results==dict(E_then_rank_equal_text=7,heading_equal_text_chain=1,
                         complete_chart=23,heading_equal_chart=2,chart_equal_text_chain=22)
    assert by_pattern=={(1,False):17,(2,False):6,(1,True):1}
    assert Counter(k[1] for k,_ in shifted)=={4:5,10:5}
    assert [k for k,same in shifted if not same]==[('丁卯',10)]
    assert len(families)==9 and sum(families.values())==24
    print('PASS: 24 keys / 9 patterns, 4 D2 controls, 1 cross-reference',dict(results))

def check_dingmao():
    # Conditional convention: D10, 丁 day noble 亥, night noble 酉.
    assert days[3]=='丁卯'
    void=set(B)-{d[1] for d in days[:10]}
    assert void==set('戌亥')
    def generals(u):
        def one(noble):
            assert shift(noble,-10) in '亥子丑寅卯辰'
            return "贵蛇朱合勾青空虎常玄阴后"[(B.index(u)-B.index(noble))%12]
        return one('亥')+one('酉')
    def layers(trans):
        relatives=''.join('比脱财鬼父'[(E[u]-E['丁'])%5] for u in trans)
        by_god=''.join('1' if u in void else '0' for u in trans)
        by_seat=''.join('1' if shift(u,-10) in void else '0' for u in trans)
        return relatives,[generals(u) for u in trans],by_god,by_seat
    row=next(r for r in data['rows'] if r['day']=='丁卯' and r['ju']==3)
    f=data['dingmao']
    main=chain(row['text_upper'],10)
    other=row['chart']
    assert other==''.join(shift(u,10) for u in main)
    assert layers(main)==('脱鬼财',['朱勾','贵朱','阴贵'],'010','001')
    assert layers(other)==('鬼财脱',['贵朱','阴贵','常阴'],'100','010')
    assert all(generals(u)[0]==v for u,v in f['visible_day_chart'].items())
    assert ''.join(f['text_first_generals'])==generals(main[0])
    assert f['chart_side_relations']==['脱',None,'财']
    assert all(layers(main)[0][i]==mark!=layers(other)[0][i]
               for i,mark in enumerate(f['chart_side_relations']) if mark is not None)
    ref=f['kejing']
    assert shift(ref['time'],10)==ref['general'] and other==ref['chart']
    assert ''.join(generals(u)[1] for u in other)==ref['generals']
    print('PASS: Dingmao chart, first-use sentence, marginal relations, two void layers and night control')

if __name__=='__main__':
    check()
    check_dingmao()
