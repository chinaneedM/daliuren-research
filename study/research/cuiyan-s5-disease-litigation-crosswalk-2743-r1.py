"""Historical corpus crosswalk and symbolic replay, not outcome prediction."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
b=HELPER.read_bytes(); assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('replay2733',HELPER);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
FIELDS=['id','start','end','subject','S_title','S_trans_visible','guide_id','day','S_hour_candidate','S_general_candidate','Guide_hour_candidate','Guide_general_candidate','guide_trans','guide_uppers']
def compute(t,rows):
    out=[]
    for row in rows:
        r=dict(zip(FIELDS,row));tr=r['guide_trans'];day=r['day'];v=r['S_trans_visible']
        a=m.chart(t,{'day':day,'hour':r['S_hour_candidate'],'Q_trans':tr},r['S_general_candidate'])
        g=m.chart(t,{'day':day,'hour':r['Guide_hour_candidate'],'Q_trans':tr},r['Guide_general_candidate'])
        status='exact' if v==tr else 'glyph' if v.replace('己','巳').replace('已','巳')==tr else 'partial'
        out.append({'id':r['id'],'S':a,'Guide':g,'same_geometry':a[:4]==g[:4],'same_projection':a==g,'guide_upper_match':g[1]==r['guide_uppers'],'old_match':g[3]==tr,'reading':status})
    return out

def calendar(row):
    id,version,day,start,end,first,hour,general=row
    st,en=map(date.fromisoformat,(start,end)); assert m.DAYS[(st-date(2000,1,7)).days%60]==first,(id,version)
    n=(en-st).days;off=(m.DAYS.index(day)-m.DAYS.index(first))%60
    return [id,version,n,off,str(st+timedelta(days=off)) if off<n else None]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--emit',action='store_true');a=ap.parse_args()
    d=json.loads((ROOT/'study/data/cuiyan-s5-disease-litigation-crosswalk-2743-r1.json').read_text(encoding='utf-8'))
    assert d['fields']==FIELDS and len(d['rows'])==14
    t=m.read_table(d,a.compact_table);out=compute(t,d['rows']);cal=[calendar(r) for r in d['calendar_bounds']]
    if a.emit: print(json.dumps({'results':out,'calendar_results':cal},ensure_ascii=False,separators=(',',':')));return
    assert out==d['results'] and cal==d['calendar_results']
    assert all(x['same_geometry'] and x['guide_upper_match'] for x in out)
    assert len({x[6] for x in d['rows']})==14 and len(d['secondary_links'])==1
    for id,version,dt,hr,lon,g in d['solar']:
        assert all('戌酉申未午巳辰卯寅丑子亥'[int(x//30)]==g for x in lon)
    if not a.compact_table:
        idx={x['id']:x for x in json.loads(m.pinned(d['guide_index_pin']))['case_rows']}
        for row,x in zip(d['rows'],out):
            r=dict(zip(FIELDS,row));g=idx['G1925-V4-'+r['guide_id']];assert (g['day'],g['offset'],g['four_upper'],g['three_transmissions'])==(r['day'],x['Guide'][0],r['guide_uppers'],r['guide_trans'])
        for p in d['guide_archives']:m.pinned(p)
    print('PASS 14 primary historical narratives, 15 Guide links, projections, calendar bounds and solar mapping')
if __name__=='__main__':main()
