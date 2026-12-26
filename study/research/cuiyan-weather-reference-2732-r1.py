"""Historical symbol geometry only; not a weather forecast or empirical test."""
import argparse, hashlib, json, re
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
DAYS=[S[i%10]+B[i%12] for i in range(60)]
L=dict(zip(S,'寅辰巳未巳未申戌亥丑')); N=[dict(zip(S,x)) for x in ('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯')]
SEQ='贵蛇朱合勾龙空虎常玄阴后'; E={x:e for e,g in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in g}
K=dict(zip('木火土金水','土金水木火')); SHA='681bce6c74abcfe64645c13c9e7d714bc92c239b782c2bdccb15fb7fb7de7cec'
PIN={'path':'study/data/traveller-xuanwu-audience-2725-r1.json','sha':'e1088bb2539d101427b01b928f995941993b5d8e'}
def h(x,d): return B[(B.index(x)+d)%12]
def ke(a,b): return K[E[a]]==E[b]
def pinned(p):
    raw=(ROOT/p['path']).read_bytes(); assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==p['sha'],p
    return raw.decode()
def table_read(compact):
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
            v=[x[1:] for x in row]; assert m[1] not in t or t[m[1]]==v; t[m[1]]=v
    assert set(t)==set(DAYS)
    raw=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(t[day]))+'\n' for day in DAYS).encode(); assert hashlib.sha256(raw).hexdigest()==SHA
    return t

def profile(t,day,d,phase):
    s,z=day; a,c=h(L[s],d),h(z,d); u=a+h(a,d)+c+h(c,d); tr=t[day][B.index(a)]
    n=N[phase][s]; e=h(n,-d); sign=1 if e in '亥子丑寅卯辰' else -1
    lab={h(h(e,j*sign),d):x for j,x in enumerate(SEQ)}; car={x:y for y,x in lab.items()}
    return u,tr,n,e,sign,lab,car

def compute(t):
    a,b,c,p,g,m,z=(Counter() for _ in range(7))
    for day in DAYS:
        s,branch=day
        for d in range(12):
            u,tr,*_=profile(t,day,d,0); f=tr[0]; cs=h('辰',-d); odd=B.index(cs)%2==1; seasonal=cs in '辰戌丑未'
            a.update(keys=1,chen_odd=int(odd),chen_even=int(not odd),chen_seasonal=int(seasonal),seasonal_odd=int(seasonal and odd),seasonal_even=int(seasonal and not odd))
            waters=[x for x in '亥子' if h(x,-d) in '巳午']; b.update(water_over_fire_any=int(bool(waters)),hai_over_fire=int('亥' in waters),zi_over_fire=int('子' in waters),both_over_fire=int(len(waters)==2),water_fire_initial=int(f in waters))
            pairs=[set('丑酉')<=set(tr),set('未寅')<=set(tr)]
            c.update(rain_pair_trans=int(pairs[0]),wind_pair_trans=int(pairs[1]),both_pairs_trans=int(all(pairs)),rain_pair_seven=int(set('丑酉')<=set(u+tr)),wind_pair_seven=int(set('未寅')<=set(u+tr)))
            head=h(branch,-S.index(s)); dun=lambda x:(B.index(x)-B.index(head))%12
            for phase in (0,1):
                u,tr,n,e,sign,lab,car=profile(t,day,d,phase); dr=car['龙']; ti=car['虎']; de=h(dr,-d)
                asc=de in '巳午未申'; watermother=dr in '申酉'; retreat=de in '子丑'; sky=h(car['空'],-d) in '辰戌丑未'; xuan=h(car['玄'],-d) in '亥子'; npos=e in '亥子'; nlabel=n in '亥子'
                p.update(profiles=1,noble_earth_north=int(npos),noble_carrier_north=int(nlabel),noble_both=int(npos and nlabel),noble_earth_north_chen_even=int(npos and not odd),noble_earth_north_chen_seasonal=int(npos and seasonal),chen_seasonal_xuan_seat=int(seasonal and xuan))
                g.update(dragon_temple_earth=int(de=='寅'),dragon_ascent_earth=int(asc),dragon_carrier_shen_you=int(watermother),dragon_retreat_earth=int(retreat),dragon_ascent_carrier_both=int(asc and watermother),dragon_retreat_carrier_both=int(retreat and watermother),dragon_ascent_chen_seasonal=int(asc and seasonal),dragon_retreat_noble_earth_north=int(retreat and npos),tiger_east_earth=int(h(ti,-d) in '寅卯'),tiger_carrier_wei=int(ti=='未'),bird_fire_earth=int(h(car['朱'],-d) in '巳午'),bird_fire_carrier=int(car['朱'] in '巳午'),xuan_water_earth=int(xuan),xuan_water_carrier=int(car['玄'] in '亥子'),sky_seasonal_earth=int(sky),sky_seasonal_carrier=int(car['空'] in '辰戌丑未'),sky_earth_xuan_earth=int(sky and xuan))
                z.update(taiyin_wood_first=int(lab[f]=='阴' and f in '寅卯'),taiyin_wood_first_ghost=int(lab[f]=='阴' and f in '寅卯' and ke(f,s)),tiger_he_earth_first=int(lab[f] in '虎合' and f in '戌未'),tiger_he_earth_first_ghost=int(lab[f] in '虎合' and f in '戌未' and ke(f,s)),si_with_sin_dun=int(dun('巳')==7),si_snake_sin_dun=int(dun('巳')==7 and lab['巳']=='蛇'))
            for hour in B:
                # Consistent day/night from selected hour, not an extra independent dimension.
                phase=0 if hour in '卯辰巳午未申' else 1; month=h(hour,d); u,tr,n,e,sign,lab,car=profile(t,day,d,phase)
                m.update(keys=1,sun_initial=int(month==tr[0]),sun_initial_named_general=int(month==tr[0] and lab[month] in '蛇朱贵空'),sun_four=int(month in u[0]+u[2]+tr[0]+tr[-1]),sun_seven=int(month in u+tr),hour_equals_month=int(hour==month))
    return dict(chen=dict(a),water_fire=dict(b),pairs=dict(c),noble=dict(p),general=dict(g),sun=dict(m),snow=dict(z))
SPECS=[('丁巳',9,0),('丙辰',9,0),('甲寅',11,0),('乙丑',4,0),('甲辰',5,0),('丁酉',10,0),('丙子',0,1),('庚午',6,0),('己亥',3,0),('壬子',11,1),('戊辰',10,0),('丙辰',3,0),('庚辰',10,1),('丁未',10,1),('丙辰',6,0),('丁卯',8,0)]
def sample(t,day,d,phase):
    u,tr,n,e,sign,lab,car=profile(t,day,d,phase); head=h(day[1],-S.index(day[0])); delta=lambda x:(B.index(x)-B.index(head))%12
    return dict(day=day,D=d,phase=phase,uppers=u,trans=tr,trans_generals=''.join(lab[x] for x in tr),dun=''.join(S[delta(x)] if delta(x)<10 else '空' for x in tr),seat=''.join(h(x,-d) for x in tr),noble=n,noble_earth=e,dragon=car['龙'],dragon_earth=h(car['龙'],-d),tiger=car['虎'],tiger_earth=h(car['虎'],-d))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--compact-table',type=Path); ap.add_argument('--emit',action='store_true'); args=ap.parse_args(); t=table_read(args.compact_table)
    out={'results':compute(t),'samples':[sample(t,*x) for x in SPECS]}
    if args.emit: print(json.dumps(out,ensure_ascii=False,indent=2)); return
    data=json.loads((ROOT/'study/data/cuiyan-weather-reference-2732-r1.json').read_text(encoding='utf-8')); assert out==data['replay'],out
    print('PASS 720 fixed keys / 1440 general profiles / 8640 consistent hour-general keys / 16 directed checks')
if __name__=='__main__': main()
