"""Historical chart and calendar consistency checks, not prediction rules."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
b=p.read_bytes(); assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('replay2733',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-case-evidence-2738-r1.json').read_text(encoding='utf8')); t=m.read_table(data,args.compact_table)
    for row,expected in zip(data['rows'],data['results'],strict=True):
        r=dict(zip(data['fields'],row));q=m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':r['trans']},r['general'])
        assert r['id']==expected['id'] and q==expected['chart'],r['id']
        assert [q[1]==r['uppers'],q[2]==r['lowers'],q[3]==r['trans']]==[expected[x] for x in ('upper','lower','trans')]
        s,e=map(date.fromisoformat,(r['start'],r['end']));assert m.DAYS[(s-date(2000,1,7)).days%60]==r['first']
        off=(m.DAYS.index(r['day'])-m.DAYS.index(r['first']))%60
        assert [off,(e-s).days,str(s+timedelta(days=off)) if off<(e-s).days else None]==expected['calendar']
    assert [sum(x[k] for x in data['results']) for k in ('upper','lower','trans')]==[9,9,7]
    assert sum(x['calendar'][2] is not None for x in data['results'])==7
    for _,a,b,target,length,off in data['month_bounds']:
        assert (m.DAYS.index(b)-m.DAYS.index(a))%60==length
        assert (m.DAYS.index(target)-m.DAYS.index(a))%60==off>=length
    assert t['乙酉'][m.B.index('亥')]==data['variants']['W02']['S']=='亥午丑'
    assert t['戊辰'][m.B.index('亥')]==data['variants']['W01']['old']=='亥巳亥'
    print('PASS: 9 four-lesson projections, 7 old transmission matches, 7 conditional dates, 2 primary month bounds, 2 variant controls')
if __name__=='__main__':main()
