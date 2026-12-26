"""Replay historical symbol geometry. No diagnosis, prognosis or new transmission selection."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
B = '子丑寅卯辰巳午未申酉戌亥'
S = '甲乙丙丁戊己庚辛壬癸'
DAYS = [S[i%10]+B[i%12] for i in range(60)]
L = dict(zip(S, '寅辰巳未巳未申戌亥丑'))
N = [dict(zip(S, v)) for v in ('丑子亥亥丑子丑午巳巳', '未申酉酉未申未寅卯卯')]
GN = '贵蛇朱合勾龙空虎常玄阴后'
E = {x:e for e,g in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in g}
K = dict(zip('木火土金水','土金水木火'))
G = dict(zip('木火土金水','火土金水木'))
TR = [set(x) for x in ('申子辰','巳酉丑','寅午戌','亥卯未')]

def shift(x,d): return B[(B.index(x)+d)%12]

def pinned(pin):
    raw=(ROOT/pin['path']).read_bytes()
    assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==pin['sha'], pin['path']
    return raw.decode('utf-8')

def read_table(data, compact):
    if compact:
        raw=compact.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==data['compact_sha256']
        lines=raw.decode().splitlines()
        assert len(lines)==60 and all(len(x)==36 for x in lines)
        return {day:[''.join(B[int(c,12)] for c in line[i:i+3]) for i in range(0,36,3)] for day,line in zip(DAYS,lines)}
    previous=json.loads(pinned(data['prior_table_pin']))
    table={}
    for pin in previous['tanyuan_pins']:
        for line in pinned(pin).splitlines():
            m=re.fullmatch(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)',line.strip())
            if not m: continue
            row=m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r'[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}',x) for x in row): continue
            t=[x[1:] for x in row]
            assert m[1] not in table or table[m[1]]==t
            table[m[1]]=t
    assert set(table)==set(DAYS)
    encoded=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(table[day]))+'\n' for day in DAYS).encode()
    assert hashlib.sha256(encoded).hexdigest()==data['compact_sha256']
    return table

def profile(table,day,d,phase):
    stem,branch=day; plate=dict(zip(B,B[d:]+B[:d])); inverse={v:k for k,v in plate.items()}
    a,c=plate[L[stem]],plate[branch]; u=a+plate[a]+c+plate[c]; t=table[day][B.index(a)]
    e=inverse[N[phase][stem]]; direction=1 if e in '亥子丑寅卯辰' else -1
    labels={plate[shift(e,direction*j)]:name for j,name in enumerate(GN)}
    return a,c,u,t,plate,inverse,labels,{v:k for k,v in labels.items()}

def calculate(table):
    C=Counter(); stems=defaultdict(Counter); tx=defaultdict(Counter); xa=Counter(); xb=Counter()
    mourn=Counter(); mday=defaultdict(set); med=Counter(); rescue=Counter()
    for day in DAYS:
        stem,branch=day; me=E[stem]
        for d in range(12):
            a,c,u,t,p,inv,_,_=profile(table,day,d,0); f=t[0]
            firstghost=K[E[f]]==me
            fullghost=any(set(t)==tr and K[E[next(x for x in tr if x in '子午卯酉')]]==me for tr in TR)
            child=G[me] in {E[a],E[c]}
            rescue.update(firstGhost=int(firstghost),fullGhostGroup=int(fullghost),firstGhost_child_upper=int(firstghost and child),fullGhostGroup_child_upper=int(fullghost and child))
            for year in B:
                front,back=shift(year,2),shift(year,-2)
                for k,roles in [('F',(back,front)),('R',(front,back))]:
                    if (a,c)==roles:
                        mourn['geometry'+k]+=1;mourn['firstEither'+k]+=f in (a,c);mday[k].add(day)
            for month in range(1,13):
                doctor=shift('辰',month-1)
                for v in (doctor,shift(doctor,6)):
                    birth=inv[v]; ghost=K[E[v]]==me; born=G[E[v]]==E[birth]
                    med.update(pairs=1,stemGhost=int(ghost),birthGen=int(born),both=int(ghost and born),stemGhost_on_stem_upper=int(ghost and v==a),stemGhost_on_stem_upper_and_gen=int(ghost and born and v==a))
            for phase in (0,1):
                a,c,u,t,p,inv,lab,il=profile(table,day,d,phase); tiger,dragon,xuan=(il[x] for x in '虎龙玄')
                ghost=K[E[tiger]]==me; ghost_label=K['金']==me
                ga=dict(zip('木火土金水','亥寅申巳申'))[me]; gb='寅' if me=='土' else ga
                ta,tb=shift(ga,8),shift(gb,8); core=a+c+t[0]+t[-1]
                vals={'all':1,'tiger_water':E[tiger]=='水','tiger_ghost':ghost,'tiger_water_ghost':ghost and E[tiger]=='水','tiger_ghost_vis7':ghost and tiger in u+t,'tiger_ghost_core4':ghost and tiger in core,'tiger_ghost_first':ghost and tiger==t[0],'tiger_element_ghost':ghost_label,'tiger_element_ghost_not_branch_ghost':ghost_label and not ghost,'dragon_growth_water_earth':dragon==ga,'dragon_growth_fire_earth':dragon==gb,'dragon_growth_diff':(dragon==ga)!=(dragon==gb),'tomb_xuanwu_water_earth':xuan==ta,'tomb_xuanwu_fire_earth':xuan==tb,'tomb_xuanwu_fire_first':xuan==tb==t[0],'tomb_xuanwu_water_first':xuan==ta==t[0],'tomb_fire_upper':xuan==tb and tb in core,'tomb_xuanwu_both':xuan==ta==tb}
                C.update({k:int(v) for k,v in vals.items()})
                stems[stem].update(tiger_ghost=int(ghost),tiger_water=int(E[tiger]=='水'),ghost_first=int(ghost and tiger==t[0]),ghost_vis7=int(ghost and tiger in u+t))
                if ghost: tx[E[tiger]][tiger]+=1
                if xuan==ta: xa[stem]+=1
                if xuan==tb: xb[stem]+=1
    return dict(counts=dict(C),stems=dict(stems),tiger_elements=dict(tx),xuanA=dict(xa),xuanB=dict(xb),mourn=dict(mourn),mourn_days={k:sorted(v) for k,v in mday.items()},med=dict(med),rescue=dict(rescue))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-disease-reference-2727-r1.json').read_text(encoding='utf-8'))
    table=read_table(data,args.compact_table)
    got=calculate(table)
    assert got==data['results'], got
    for day,d,phase,u,t,g,tiger,dragon,xuan,ac in data['samples']:
        a,c,up,tr,p,inv,lab,il=profile(table,day,d,phase)
        assert [up,tr,''.join(lab[x] for x in tr),il['虎'],il['龙'],il['玄'],lab[a]+lab[c]]==[u,t,g,tiger,dragon,xuan,ac], (day,d,phase)
    assert all(profile(table,x,3,0)[3]=='申亥寅' for x in DAYS if x[0]=='丙')
    assert all(profile(table,x,7,0)[3]=='子未寅' for x in DAYS if x[0]=='戊')
    print('PASS 720 fixed keys / 1440 profiles / 17280 abstract marker placements /',len(data['samples']),'sample checks')

if __name__=='__main__': main()
