"""Historical symbolic replay, not site selection, engineering or empirical prediction."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
DAYS=[S[i%10]+B[i%12] for i in range(60)]
LODGE=dict(zip(S,'寅辰巳未巳未申戌亥丑'))
N=[dict(zip(S,x)) for x in ('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯')]
SEQ='贵蛇朱合勾龙空虎常玄阴后'; GE=dict(zip(SEQ,'土火火木土木土金土水金水'))
E={x:e for e,g in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in g}
K=dict(zip('木火土金水','土金水木火')); G=dict(zip('木火土金水','火土金水木'))
GROWTH=dict(zip('木火土金水','亥寅寅巳申')) # fire-earth model, not production choice
PUNISH=dict(zip(B,'卯戌巳子辰申午丑寅酉未亥'))
BREAK={frozenset(x) for x in ('子酉','丑辰','寅亥','卯午','巳申','未戌')}
SHA='681bce6c74abcfe64645c13c9e7d714bc92c239b782c2bdccb15fb7fb7de7cec'
PIN={'path':'study/data/traveller-xuanwu-audience-2725-r1.json','sha':'e1088bb2539d101427b01b928f995941993b5d8e'}
def H(x,d): return B[(B.index(x)+d)%12]
def he(x,y): return (B.index(x)+B.index(y))%12==1
def ke(x,y): return K[E[x]]==E[y]
def gen(x,y): return G[E[x]]==E[y]
def relations(x,y):
    return {'六合':he(x,y),'六冲':(B.index(x)-B.index(y))%12==6,'六害':(B.index(x)+B.index(y))%12==7,'六破':frozenset((x,y)) in BREAK,'刑':PUNISH[x]==y or PUNISH[y]==x}
def pinned(p):
    raw=(ROOT/p['path']).read_bytes()
    assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==p['sha'],p
    return raw.decode('utf-8')
def read_table(compact):
    if compact:
        raw=compact.read_bytes(); assert hashlib.sha256(raw).hexdigest()==SHA
        rows=raw.decode().splitlines(); assert len(rows)==60 and all(len(x)==36 for x in rows)
        return {day:[''.join(B[int(c,12)] for c in row[i:i+3]) for i in range(0,36,3)] for day,row in zip(DAYS,rows)}
    t={}
    for p in json.loads(pinned(PIN))['tanyuan_pins']:
        for line in pinned(p).splitlines():
            m=re.fullmatch(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)',line.strip())
            if not m: continue
            row=m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r'[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}',v) for v in row): continue
            values=[v[1:] for v in row]; assert m[1] not in t or t[m[1]]==values; t[m[1]]=values
    assert set(t)==set(DAYS)
    raw=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(t[day]))+'\n' for day in DAYS).encode()
    assert hashlib.sha256(raw).hexdigest()==SHA
    return t

def profile(t,day,d,phase):
    s,z=day; r=LODGE[s]; a,c=H(r,d),H(z,d); u=a+H(a,d)+c+H(c,d); tr=t[day][B.index(a)]
    n=N[phase][s]; e=H(n,-d); direct=1 if e in '亥子丑寅卯辰' else -1
    # Construct labels by moving around earth positions, independently from direct heavenly indexing.
    pairs={H(H(e,k*direct),d):v for k,v in enumerate(SEQ)}
    carriers={v:k for k,v in pairs.items()}
    return a,c,u,tr,n,e,direct,pairs,carriers

def compute(t):
    pos,relation,he_count,he_masks,ke_count,ming,water,earth_generals,season,water_trine,child=(Counter() for _ in range(11))
    for day in DAYS:
        s,z=day; r=LODGE[s]
        for d in range(12):
            a,c,u,tr,*_=profile(t,day,d,0); y=u[3]
            pos.update(keys=1,yin_same_as_base=int(y==z),yin_same_as_yang=int(y==c),yin_equals_fixed_chen_yin=int(y==H('辰',2*d)))
            for k,v in relations(z,c).items(): relation['base_yang_'+k]+=v
            for k,v in relations(c,y).items(): relation['yang_yin_'+k]+=v
            relation['base_to_yang_growth']+=c==GROWTH[E[z]]; relation['yang_to_yin_growth']+=y==GROWTH[E[c]]
            relation['both_growth']+=c==GROWTH[E[z]] and y==GROWTH[E[c]]
            b0,b1,b2,b3=he(r,z),he(a,c),he(r,a) and he(z,c),he(r,c) and he(z,a)
            mask=''.join(str(int(v)) for v in (b0,b1,b2,b3)); he_masks[mask]+=1
            for k,v in zip(('base','uppers','both_own','both_cross','base_and_uppers','any_upper_family'),(b0,b1,b2,b3,b0 and b1,b1 or b2 or b3)): he_count[k]+=v
            own=[ke(a,s),ke(c,z)]; cross=[ke(a,z),ke(c,s)]; upper=ke(a,c) or ke(c,a)
            for k,v in [('own_any',any(own)),('own_both',all(own)),('cross_any',any(cross)),('cross_both',all(cross)),('upper_any',upper),('all_three_families',any(own) and any(cross) and upper)]: ke_count[k]+=v
            first=tr[0]; g=G[E[s]]
            child['initial_child']+=E[first]==g
            child['initial_child_and_branch_growth']+=E[first]==g and first==GROWTH[E[z]]
            child['any_child_and_branch_growth']+=any(E[x]==g and x==GROWTH[E[z]] for x in tr)
            for phase in (0,1):
                a,c,u,tr,n,e,direct,lab,car=profile(t,day,d,phase)
                hook=car['勾']; hook_yin=H(hook,d)
                ming.update(profiles=1,hook_yin_equals_taiyin=int(hook_yin==car['阴']),hook_yin_equals_hook=int(hook_yin==hook),hook_on_four_uppers=int(hook in u),hook_yin_on_four_uppers=int(hook_yin in u),hook_yin_equals_branch_yin=int(hook_yin==u[3]),hook_seasonal_branch_on_four_uppers=int(hook in '辰戌丑未' and hook in u))
                for name in ('玄','后'):
                    x=car[name]; seat=H(x,-d); h=E[x]=='水'; f=E[seat]=='水'; water.update(roles=1,heaven_water=int(h),earth_water=int(f),both=int(h and f),heaven_only=int(h and not f),earth_only=int(f and not h))
                for name in ('贵','常','勾','空'):
                    x=car[name]; seat=H(x,-d); h=x in '辰戌丑未'; f=seat in '辰戌丑未'; earth_generals.update(roles=1,heaven_seasonal=int(h),earth_seasonal=int(f),both=int(h and f),heaven_only=int(h and not f),earth_only=int(f and not h))
                earth_generals['all_trans_generals_earth']+=all(GE[lab[x]]=='土' for x in tr)
                for marker in '辰未戌丑':
                    season['profiles']+=1; season['marker_equals_dragon']+=marker==car['龙']; season['marker_on_branch']+=marker==c; season['dragon_on_branch']+=car['龙']==c; season['both_on_branch']+=marker==c==car['龙']; season['marker_on_branch_yin']+=marker==u[3]
                if set(tr)==set('申子辰') and len(set(tr))==3:
                    water_trine['profiles']+=1; water_trine['noble_forward']+=direct==1; water_trine['noble_reverse']+=direct==-1
                    order=1 if H(tr[0],4)==tr[1] and H(tr[1],4)==tr[2] else -1
                    water_trine['order_matches_noble']+=order==direct
    return dict(positions=dict(pos),branch_relations=dict(relation),harmony=dict(he_count),harmony_mask=dict(he_masks),overcoming=dict(ke_count),mingtang=dict(ming),water_roles=dict(water),earth_general_roles=dict(earth_generals),seasonal_dragon=dict(season),water_trine=dict(water_trine),child_growth=dict(child))

def sample(t,day,d,phase):
    a,c,u,tr,n,e,direct,lab,car=profile(t,day,d,phase)
    return dict(day=day,D=d,phase=phase,four=u,trans=tr,trans_generals=''.join(lab[x] for x in tr),upper_generals=lab[a]+lab[c],noble=n,noble_earth=e,noble_forward=direct==1,hook=car['勾'],hook_yin=H(car['勾'],d),taiyin=car['阴'],xuanwu=car['玄'],snake=car['蛇'],dragon=car['龙'])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--emit',action='store_true');args=ap.parse_args()
    t=read_table(args.compact_table)
    specs=[('壬申',9,0),('癸巳',1,0),('辛未',3,0),('癸巳',7,0),('乙酉',0,0),('癸亥',9,0),('丁酉',7,0),('丁酉',7,1),('乙酉',10,1),('乙丑',10,1),('乙卯',1,1),('丁丑',4,1),('乙酉',8,0)]
    out={'results':compute(t),'samples':[sample(t,*x) for x in specs]}
    if args.emit: print(json.dumps(out,ensure_ascii=False,indent=2));return
    data=json.loads((ROOT/'study/data/cuiyan-yindi-reference-2731-r1.json').read_text(encoding='utf-8'))
    assert out==data['replay'],out
    print('PASS: 720 fixed keys, 1440 general profiles, 13 coordinate checks')
if __name__=='__main__':main()
