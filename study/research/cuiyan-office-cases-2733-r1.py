"""Historical chart replay, not a prediction or legal/medical judgment."""
import argparse, hashlib, json, re
from pathlib import Path
from datetime import date,timedelta
ROOT=Path(__file__).resolve().parents[2]
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; DAYS=[S[i%10]+B[i%12] for i in range(60)]
L=dict(zip(S,'寅辰巳未巳未申戌亥丑')); N=[dict(zip(S,x)) for x in ('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯')]
GN='贵蛇朱合勾龙空虎常玄阴后'; GE=dict(zip(GN,'土火火木土木土金土水金水')); E={x:e for e,g in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in g}; K=dict(zip('木火土金水','土金水木火'))
def h(x,d):return B[(B.index(x)+d)%12]
def pinned(p):
    raw=(ROOT/p['path']).read_bytes();assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==p['sha'],p
    return raw.decode('utf-8')
def read_table(data,compact):
    if compact:
        raw=compact.read_bytes();assert hashlib.sha256(raw).hexdigest()==data['compact_sha256'];lines=raw.decode().splitlines();assert len(lines)==60 and all(len(x)==36 for x in lines)
        return {day:[''.join(B[int(c,12)] for c in row[i:i+3]) for i in range(0,36,3)] for day,row in zip(DAYS,lines)}
    t={}
    for p in json.loads(pinned(data['prior_table_pin']))['tanyuan_pins']:
        for line in pinned(p).splitlines():
            m=re.fullmatch(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)',line.strip())
            if not m:continue
            row=m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r'[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}',x) for x in row):continue
            v=[x[1:] for x in row];assert m[1] not in t or t[m[1]]==v;t[m[1]]=v
    assert set(t)==set(DAYS)
    raw=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(t[day]))+'\n' for day in DAYS).encode();assert hashlib.sha256(raw).hexdigest()==data['compact_sha256']
    return t
def chart(t,r,m):
    s,z=r['day'];hr=r['hour'];d=(B.index(m)-B.index(hr))%12;plate={x:h(x,d) for x in B};a,c=plate[L[s]],plate[z];u=a+plate[a]+c+plate[c];inv={v:k for k,v in plate.items()};phase=0 if hr in '卯辰巳午未申' else 1;n=N[phase][s];e=inv[n];direction=1 if e in '亥子丑寅卯辰' else -1;lab={plate[h(e,k*direction)]:name for k,name in enumerate(GN)};head=h(z,-S.index(s));voids=h(head,10)+h(head,11);qt=r['Q_trans'];dun=lambda x:(B.index(x)-B.index(head))%12
    return [d,u,s+a+z+c,t[r['day']][B.index(a)],n,e,''.join(lab[x] for x in qt),''.join(S[dun(x)] if dun(x)<10 else '空' for x in qt),''.join(str(int(x in voids)+2*int(inv[x] in voids)) for x in qt),''.join(inv[x] for x in qt),''.join(str(int(K[GE[lab[x]]]==E[x])) for x in qt)]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args();data=json.loads((ROOT/'study/data/cuiyan-office-cases-2733-r1.json').read_text(encoding='utf-8'));t=read_table(data,args.compact_table)
    counters=[0,0,0,0,0]
    for row,x in zip(data['rows'],data['expected']):
        r=dict(zip(data['fields'],row));assert r['id']==x['id'];q=chart(t,r,r['Q_general']);assert q==x['Q'],(r['id'],q)
        alt=chart(t,r,r['S_general_variant']) if r['S_general_variant'] else q
        if r['S_general_variant']:assert alt==x['S_variant']
        counters[0]+=q[1:3]==[r['Q_uppers'],r['Q_lowers']];counters[1]+=q[3]==r['Q_trans'];counters[2]+=alt[1:3]==[r['Q_uppers'],r['Q_lowers']];counters[3]+=alt[3]==r['Q_trans']
        st,en=map(date.fromisoformat,(r['month_start'],r['month_end_exclusive']));assert DAYS[(st-date(2000,1,7)).days%60]==r['month_start_day'];off=(DAYS.index(r['day'])-DAYS.index(r['month_start_day']))%60;valid=str(st+timedelta(days=off)) if off<(en-st).days else None;assert off==x['calendar']['offset'] and valid==x['calendar']['date'];counters[4]+=valid is not None
    assert counters==[11,10,12,11,9],counters
    for d in (1,11):
        masks={};both=0
        for day in DAYS:
            s,z=day;u=h(L[s],d)+h(L[s],2*d)+h(z,d)+h(z,2*d);tr=t[day][B.index(u[0])];k=str(int('午' in u))+str(int('巳' in u));masks[k]=masks.get(k,0)+1;both+=('午' in u+tr and '巳' in u+tr)
        assert {'four_mask':masks,'seven_both':both}==data['agriculture'][str(d)]
    assert {'ordinary':t['乙未'][B.index(h(L['乙'],11))],'aux':'午'+h('午',11)+h('午',22)}==data['agriculture']['silk_special']
    print('PASS: 12 cases, Q geometry 11 / trans 10, S variant geometry 12 / trans 11, conditional lunar dates 9; agriculture controls')
if __name__=='__main__':main()
