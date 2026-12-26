"""Historical crosswalk replay: no inference of prediction efficacy."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
raw=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('cuiyan_2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
FIELDS=['id','s_start','s_end','subject','s_year_month','s_day_raw','s_hour','s_general_raw','s_trans_raw','guide_id','guide_year_month','guide_day','guide_hour','guide_general','guide_trans']
def ym(x):
    return x+'月' if x[-1] in '正二三四五六七八九十' else x

def compute(t,rows,guide_uppers):
    out=[]
    for values,upper in zip(rows,guide_uppers):
        r=dict(zip(FIELDS,values));i=r['id'];raw_day=r['s_day_raw'];raw_general=r['s_general_raw'];raw_trans=r['s_trans_raw']
        day='己未' if i in ('07','15') else raw_day
        general='巳' if i in ('11','15','27') else raw_general
        assert day in m.DAYS and general in m.B
        g=m.chart(t,{'day':r['guide_day'],'hour':r['guide_hour'],'Q_trans':r['guide_trans']},r['guide_general'])
        s=m.chart(t,{'day':day,'hour':r['s_hour'],'Q_trans':r['guide_trans']},general)
        assert g[1]==upper
        status='exact' if raw_trans==r['guide_trans'] else 'glyph_candidate' if raw_trans.replace('己','巳')==r['guide_trans'] else 'partial'
        out.append({'id':i,'day_D_match':day==r['guide_day'] and s[0]==g[0], 'full_profile_match':s==g,'raw_day_valid':raw_day in m.DAYS,'raw_general_valid':raw_general in m.B,'transcription':status,'old_trans_match':g[3]==r['guide_trans'],'old_trans':g[3],'year_month_diff':ym(r['s_year_month'])!=r['guide_year_month'],'hour_general_diff':r['s_hour']!=r['guide_hour'] or general!=r['guide_general'],'D':s[0]})
    return out

def month_bound(x):
    id,version,start,end,first,day,n,off,expected=x
    st,en=map(date.fromisoformat,(start,end));assert m.DAYS[(st-date(2000,1,7)).days%60]==first
    actual=(m.DAYS.index(day)-m.DAYS.index(first))%60
    assert (en-st).days==n and actual==off
    assert (str(st+timedelta(days=off)) if off<n else None)==expected

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-s5-office-memorial-crosswalk-2740-r1.json').read_text(encoding='utf-8'))
    rows=[x.split('|') for x in data['rows_text'].splitlines()]
    assert len(rows)==27 and data['fields']==FIELDS and all(len(x)==len(FIELDS) for x in rows)
    t=m.read_table(data,args.compact_table);out=compute(t,rows,data['guide_uppers'])
    assert len({x[9] for x in rows})==27
    assert sum(x['day_D_match'] for x in out)==27 and sum(x['full_profile_match'] for x in out)==27
    assert [sum(x['transcription']==k for x in out) for k in ('exact','glyph_candidate','partial')]==[20,4,3]
    assert [x['id'] for x in out if not x['raw_day_valid']]==['07','15']
    assert [x['id'] for x in out if not x['raw_general_valid']]==['11','15','27']
    assert [x['id'] for x in out if x['year_month_diff']]==['02','05','18','19','20']
    assert [x['id'] for x in out if x['hour_general_diff']]==['06']
    assert [[x['id'],x['old_trans']] for x in out if not x['old_trans_match']]==[['18','亥卯未'],['24','亥卯午']]
    for x in data['calendar_bounds']:month_bound(x)
    for id,day,lon,expected in data['solar']:
        assert all('戌酉申未午巳辰卯寅丑子亥'[int(v//30)]==expected for v in lon)
    if not args.compact_table:
        g=json.loads(m.pinned(data['guide_index_pin']));idx={x['id']:x for x in g['case_rows']}
        for r,x in zip(rows,out):
            a=idx['G1925-V4-'+r[9]]
            assert (a['day'],a['offset'],a['three_transmissions'])==(r[11],x['D'],r[14])
        for pin in data['guide_archives']:m.pinned(pin)
    print('PASS 27 linked narratives; 27 projected geometry matches; exact/glyph/partial 20/4/3; old table 25/27; eight calendar bounds; solar mapping controls')
if __name__=='__main__':main()
