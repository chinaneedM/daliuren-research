"""Reproduce historical case projections and conditional calendar checks; no predictive claims."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
raw=HELPER.read_bytes(); assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('dlr2733',HELPER); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def calendar(day,start,end,first):
    a,b=map(date.fromisoformat,(start,end)); length=(b-a).days
    assert m.DAYS[(a-date(2000,1,7)).days%60]==first
    offset=(m.DAYS.index(day)-m.DAYS.index(first))%60
    return dict(monthDays=length,offset=offset,date=str(a+timedelta(days=offset)) if offset<length else None)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--compact-table',type=Path); args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-travel-correspondence-cases-2736-r1.json').read_text(encoding='utf-8')); table=m.read_table(data,args.compact_table)
    assert len(data['rows'])==len(data['expected'])==12
    computed={}
    for row,ex in zip(data['rows'],data['expected']):
        r=dict(zip(data['fields'],row)); assert r['id']==ex['id']
        q=m.chart(table,{'day':r['day'],'hour':r['hour'],'Q_trans':r['trans']},r['general'])
        assert q==ex['chart'],(r['id'],q); assert q[1:4]==[r['uppers'],r['lowers'],r['trans']]
        assert calendar(r['day'],r['start'],r['end'],r['first'])==ex['calendar']
        computed[r['id']]=q
    assert sum(x['calendar']['date'] is not None for x in data['expected'])==7
    for alt in data['calendar_alternatives']:
        assert calendar(alt['day'],alt['start'],alt['end'],alt['first'])==alt['expected'],alt
    for v in data['primary_month_bounds']:
        assert (m.DAYS.index(v['next'])-m.DAYS.index(v['first']))%60==v['length']
        off=(m.DAYS.index(v['target'])-m.DAYS.index(v['first']))%60
        assert off==v['offset'] and (off<v['length'])==v['fits']
    assert computed['R01']==computed['N02']
    assert computed['T02'][0]!=computed['V02'][0] and computed['T02'][3]!=computed['V02'][3]
    print('PASS: 12 fixed case projections; 7 compatible regular-month dates; %d alternate-month and %d month-bound checks; 2 cross-case controls' % (len(data['calendar_alternatives']),len(data['primary_month_bounds'])))
if __name__=='__main__': main()
