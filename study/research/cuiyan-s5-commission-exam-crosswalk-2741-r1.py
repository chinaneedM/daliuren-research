"""Historical textual crosswalk and deterministic projection, not efficacy testing."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
raw=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('cuiyan_2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
FIELDS=['id','narrative','section','start','end','subject','S_title_raw','S_trans_visible','guide_id','day','hour','general','guide_trans','S_trans_candidate','read_status']
def projection(t,r,tr):
    return m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':tr},r['general'])
def compute(t,rows):
    out=[]
    for line in rows:
        r=dict(zip(FIELDS,line));s=projection(t,r,r['S_trans_candidate']);g=projection(t,r,r['guide_trans'])
        out.append({'id':r['id'],'S':s,'Guide':g,'old_S_match':s[3]==r['S_trans_candidate'],'old_Guide_match':g[3]==r['guide_trans']})
    return out

def bounds(row):
    id,start,end,first,day=row;st,en=map(date.fromisoformat,(start,end))
    assert m.DAYS[(st-date(2000,1,7)).days%60]==first
    n=(en-st).days;off=(m.DAYS.index(day)-m.DAYS.index(first))%60
    return [id,n,off,str(st+timedelta(days=off)) if off<n else None]

def phase_projection(t,day,d,tr):
    # Move both hour and general to retain D while testing only the day/night label branch.
    return [m.chart(t,{'day':day,'hour':hour,'Q_trans':tr},m.h(hour,d))[6] for hour in ('寅','卯')]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-s5-commission-exam-crosswalk-2741-r1.json').read_text(encoding='utf-8'))
    rows=[line.split('|') for line in data['rows_text'].splitlines()];assert data['fields']==FIELDS and all(len(x)==len(FIELDS) for x in rows)
    assert len(rows)==11 and len({x[1] for x in rows})==10
    t=m.read_table(data,args.compact_table);got=compute(t,rows);assert got==data['results'],got
    assert sum(x['old_S_match'] for x in got)==10 and sum(x['old_Guide_match'] for x in got)==9
    assert [x['id'] for x in got if not x['old_S_match']]==['03']
    assert [x['id'] for x in got if not x['old_Guide_match']]==['03','09b']
    assert [bounds(x) for x in data['calendar_bounds']]==data['calendar_results']
    assert sum(x[-1] is not None for x in data['calendar_results'])==10
    for row in data['solar']:
        _,_,_,vals,expected=row
        assert all('戌酉申未午巳辰卯寅丑子亥'[int(v//30)]==expected for v in vals)
    assert phase_projection(t,'辛卯',4,'未亥卯')==['虎合后','蛇龙玄']
    assert phase_projection(t,'甲申',3,'申亥寅')==['蛇勾虎','龙朱后']
    if not args.compact_table:
        idx={x['id']:x for x in json.loads(m.pinned(data['guide_index_pin']))['case_rows']}
        for row,result in zip(rows,got):
            r=dict(zip(FIELDS,row));v=idx['G1925-V4-'+r['guide_id']]
            if r['id']=='09b':assert v['id']=='G1925-V4-D06-C02';continue
            assert (v['day'],v['offset'],v['three_transmissions'],v['four_upper'])==(r['day'],result['Guide'][0],r['guide_trans'],result['Guide'][1])
        for p in data['guide_archives']:m.pinned(p)
    print('PASS: 10 narratives / 11 profiles; S/Guide fixed transmissions 10/9; 11 month bounds; phase and solar mapping checks')
if __name__=='__main__':main()
