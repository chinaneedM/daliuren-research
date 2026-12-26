"""Historical source crosswalk and symbolic replay, not efficacy testing."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
b=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('replay2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def calculate(t,d):
    out=[]
    for line in d['rows_text'].splitlines():
        r=dict(zip(d['fields'],line.split('|')));tr=r['guide_trans'];v=r['S_trans_visible']
        q=m.chart(t,{'day':r['day_candidate'],'hour':r['hour_candidate'],'Q_trans':tr},r['general_candidate'])
        assert q[1]==r['guide_uppers']
        reading='exact' if v==tr else 'glyph' if v.replace('己','巳')==tr else 'partial'
        out.append([r['id'],q[0],q[1],q[3],reading,q[3]==tr])
    cal=[]
    for line in d['bounds_text'].splitlines():
        i,version,a,z,first,day,hr,g=line.split('|');a,z=map(date.fromisoformat,(a,z))
        assert m.DAYS[(a-date(2000,1,7)).days%60]==first
        n=(z-a).days;off=(m.DAYS.index(day)-m.DAYS.index(first))%60
        cal.append([i,version,n,off,str(a+timedelta(days=off)) if off<n else None])
    return out,cal

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);a=ap.parse_args()
    d=json.loads((ROOT/'study/data/cuiyan-s5-remainder-crosswalk-2744-r1.json').read_text(encoding='utf-8'))
    t=m.read_table(d,a.compact_table);out,cal=calculate(t,d)
    assert out==d['results'] and cal==d['calendar_results']
    assert len(out)==22 and len({x[0] for x in out})==22
    assert [sum(x[4]==s for x in out) for s in ('exact','glyph','partial')]==[18,1,3]
    assert sum(x[5] for x in out)==22
    assert len(cal)==19 and sum(x[-1] is not None for x in cal)==14
    assert len(d['solar'])==14
    for i,v,dt,hr,lon,gs,g,match in d['solar']:
        assert any(c[:2]==[i,v] and c[-1]==dt for c in cal)
        assert list(dict.fromkeys('戌酉申未午巳辰卯寅丑子亥'[int(x//30)] for x in lon))==gs and (gs==[g])==match
    if not a.compact_table:
        idx={x['id']:x for x in json.loads(m.pinned(d['guide_index_pin']))['case_rows']}
        for line,x in zip(d['rows_text'].splitlines(),out):
            r=dict(zip(d['fields'],line.split('|')));g=idx['G1925-V4-'+r['guide_id']]
            assert (g['day'],g['offset'],g['four_upper'],g['three_transmissions'])==(r['day_candidate'],x[1],r['guide_uppers'],r['guide_trans'])
        for p in d['guide_archives']:m.pinned(p)
    print('PASS: 22 crosswalks; exact/glyph/partial 18/1/3; 22 old-table matches; 19 month bounds; 14 solar mapping checks')
if __name__=='__main__':main()
