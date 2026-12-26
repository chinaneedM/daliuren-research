"""Historical textual crosswalk, not efficacy testing."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
raw=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('cuiyan_2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
FIELDS=['id','section','start','end','subject','S_title','S_trans_visible','guide_id','day','hour','general','guide_trans','guide_uppers','start_date','end_date','first_day']
def compute(t,rows):
    out=[]
    for row in rows:
        r=dict(zip(FIELDS,row));tr=r['guide_trans'];q=m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':tr},r['general'])
        assert q[1]==r['guide_uppers'],r
        st,en=map(date.fromisoformat,(r['start_date'],r['end_date']));assert m.DAYS[(st-date(2000,1,7)).days%60]==r['first_day'],r
        off=(m.DAYS.index(r['day'])-m.DAYS.index(r['first_day']))%60;n=(en-st).days
        v=r['S_trans_visible'];status='exact' if v==tr else 'glyph_candidate' if v.replace('己','巳')==tr else 'variant'
        out.append({'id':r['id'],'chart':q,'reading':status,'calendar':[n,off,str(st+timedelta(days=off)) if off<n else None],'old_match':q[3]==tr})
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--emit',action='store_true');args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-s5-family-travel-crosswalk-2742-r1.json').read_text(encoding='utf-8'));rows=data['rows'];assert data['fields']==FIELDS and len(rows)==12
    t=m.read_table(data,args.compact_table);out=compute(t,rows)
    if args.emit:print(json.dumps(out,ensure_ascii=False,separators=(',',':')));return
    assert out==data['results'],out
    assert len({r[7] for r in rows})==12
    for id,day,hr,lon,expected in data['solar']:
        assert all('戌酉申未午巳辰卯寅丑子亥'[int(v//30)]==expected for v in lon)
    if not args.compact_table:
        idx={x['id']:x for x in json.loads(m.pinned(data['guide_index_pin']))['case_rows']}
        for r,x in zip(rows,out):
            g=idx['G1925-V4-'+r[7]];assert (g['day'],g['offset'],g['three_transmissions'],g['four_upper'])==(r[8],x['chart'][0],r[11],r[12])
        for p in data['guide_archives']:m.pinned(p)
    print('PASS 12 linked historical narratives, structure, calendar bounds and solar mapping')
if __name__=='__main__':main()
