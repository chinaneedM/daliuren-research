"""Historical chart projection and date audit; no practical prediction rules."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
b=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('replay2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def month(r):
    st,en=map(date.fromisoformat,(r['start'],r['end']))
    assert m.DAYS[(st-date(2000,1,7)).days%60]==r['first']
    off=(m.DAYS.index(r['day'])-m.DAYS.index(r['first']))%60
    return {'daysIn':(en-st).days,'off':off,'date':str(st+timedelta(days=off)) if off<(en-st).days else None}
def project(t,r):
    q=m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':r['trans']},r['general'])
    u=q[1];s,z=r['day'];lower=s+u[0]+z+u[2]
    edges=['下贼' if m.K[m.E[x]]==m.E[y] else '上克' if m.K[m.E[y]]==m.E[x] else '无' for x,y in zip(lower,u)]
    normalized=r['lowers']==q[2] or (r['id']=='C01' and r['lowers'][0]==m.L[s] and r['lowers'][1:]==q[2][1:])
    return {'id':r['id'],'chart':q,'upperMatch':u==r['uppers'],'lowerMatch':q[2]==r['lowers'],'normalizedLowerMatch':normalized,'transMatch':q[3]==r['trans'],'calendar':month(r),'edges':edges,'transChain':all(m.h(x,q[0])==y for x,y in zip(r['trans'],r['trans'][1:]))}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-case-evidence-2737-r1.json').read_text(encoding='utf-8'))
    t=m.read_table(data,args.compact_table)
    got=[project(t,dict(zip(data['fields'],row))) for row in data['rows']]
    assert got==data['expected'],got
    assert [sum(x[k] for x in got) for k in ('upperMatch','lowerMatch','normalizedLowerMatch','transMatch')]==[11,10,11,10]
    assert sum(x['calendar']['date'] is not None for x in got)==9
    for b in data['primary_month_bounds']:
        length=(m.DAYS.index(b['next'])-m.DAYS.index(b['first']))%60
        off=(m.DAYS.index(b['day'])-m.DAYS.index(b['first']))%60
        assert (length,off,off<length)==(b['length'],b['offset'],b['fits'])
    for a in data['alternatives']:
        assert month(a)==a['expected']
    j=next(x for x in got if x['id']=='J01');assert j['edges']==['下贼']*4
    d=next(x for x in got if x['id']=='D02');assert d['chart'][3]=='子申辰' and not d['transMatch']
    print('PASS: 11 chart profiles; 11 normalized four lessons; 10 fixed transmissions; 9 conditional dates; 3 primary bounds; 1 leap-month candidate; terminology and variant controls')
if __name__=='__main__':main()
