"""Historical source coverage and fixed-table projection; not efficacy testing."""
import argparse, hashlib, importlib.util, json
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
b=HELPER.read_bytes(); assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('replay2733',HELPER);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def prior_rows(session,d):
    raw=d.get('rows') or [x.split('|') for x in d['rows_text'].splitlines()]
    out=[]
    for line in raw:
        r=dict(zip(d['fields'],line));i=r['id'];gid=r['guide_id'];n=r.get('narrative',i)
        if session==2740:
            day,hr,g,tr=r['guide_day'],r['guide_hour'],r['guide_general'],r['guide_trans']
            st,en=r['s_start'],r['s_end'];visible=r['s_trans_raw'];guide_tr=tr
            # Same-D S hour/general pair is retained in the prior file.
        elif session==2741:
            day,hr,g,tr=r['day'],r['hour'],r['general'],r['S_trans_candidate'];st,en=r['start'],r['end'];visible=r['S_trans_visible'];guide_tr=r['guide_trans']
        elif session==2742:
            day,hr,g,tr=r['day'],r['hour'],r['general'],r['guide_trans'];st,en=r['start'],r['end'];visible=r['S_trans_visible'];guide_tr=tr
            if i=='04': tr='卯子午'
        elif session==2743:
            day,hr,g,tr=r['day'],r['S_hour_candidate'],r['S_general_candidate'],r['guide_trans'];st,en=r['start'],r['end'];visible=r['S_trans_visible'];guide_tr=tr
        else:
            day,hr,g,tr=r['day_candidate'],r['hour_candidate'],r['general_candidate'],r['guide_trans'];st,en=r['line_start'],r['line_end'];visible=r['S_trans_visible'];guide_tr=tr
        out.append([f'{session}-{i}',f'{session}-{n}',int(st),int(en),'G1925-V4-'+gid,day,hr,g,visible,tr,guide_tr])
    return out

def evaluate(t,rows,secondary):
    geom=defaultdict(list);old_s=[];old_guide=[];primary={r[1] for r in rows};links={r[4] for r in rows if r[4]};linked={r[1] for r in rows if r[4]}
    for r in rows:
        key,n,st,en,gid,day,hr,g,v,tr,gt=r;q=m.chart(t,{'day':day,'hour':hr,'Q_trans':tr},g)
        geom[(day,q[0])].append(key)
        if q[3]!=tr:old_s.append([key,tr,q[3]])
        if gid and q[3]!=gt:old_guide.append([key,gt,q[3]])
    total_ids=links|{x[1] for x in secondary}
    return {'primary_narratives':len(primary),'projections':len(rows),'primary_linked_narratives':len(linked),'unlinked_narratives':len(primary-linked),'unique_Guide_IDs_including_secondary':len(total_ids),'geometry_keys':len(geom),'S_normalized_fixed_matches':len(rows)-len(old_s),'Guide_fixed_matches':sum(bool(r[4]) for r in rows)-len(old_guide),'S_normalized_variants':old_s,'Guide_variants':old_guide,'same_geometry_groups':[v for v in geom.values() if len(v)>1]}

def final_projection(t,rows):
    out=[]
    for r in rows:
        key,n,st,en,gid,day,hr,g,v,tr,gt=r;q=m.chart(t,{'day':day,'hour':hr,'Q_trans':tr},g)
        out.append([key,q[0],q[1],q[3],q[3]==tr])
    return out

def calendar(b):
    i,st,en,first,day=b;st,en=map(date.fromisoformat,(st,en));assert m.DAYS[(st-date(2000,1,7)).days%60]==first
    n=(en-st).days;off=(m.DAYS.index(day)-m.DAYS.index(first))%60
    return [i,n,off,str(st+timedelta(days=off)) if off<n else None]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--local-prior-root',type=Path);a=ap.parse_args()
    d=json.loads((ROOT/'study/data/cuiyan-s5-corpus-2745-r1.json').read_text(encoding='utf-8'));rows=[]
    for p in d['prior_case_pins']:
        if a.local_prior_root:
            # Local core copies omit supplemental fields; remote default verifies full blobs.
            raw=(a.local_prior_root/f'dlr{p["session"]}'/p['path']).read_text(encoding='utf-8')
        else:raw=m.pinned(p)
        rows.extend(prior_rows(p['session'],json.loads(raw)))
    rows+=d['closing_rows'];assert len(rows)==95 and len({r[0] for r in rows})==95
    assert all(x[2]<=x[3] for x in rows) and all(a[2]<=b[2] for a,b in zip(rows,rows[1:]))
    t=m.read_table(d,a.compact_table);assert evaluate(t,rows,d['secondary_links'])==d['summary'];assert final_projection(t,d['closing_rows'])==d['closing_projection']
    assert [calendar(b) for b in d['calendar_bounds']]==d['calendar_results']
    for i,dt,hr,lon,gs in d['solar']:
        assert list(dict.fromkeys('戌酉申未午巳辰卯寅丑子亥'[int(x//30)] for x in lon))==gs
    if not a.local_prior_root:
        idx={x['id']:x for x in json.loads(m.pinned(d['guide_index_pin']))['case_rows']}
        for r in rows:
            if r[4] and r[0]!='2741-09b':
                q=m.chart(t,{'day':r[5],'hour':r[6],'Q_trans':r[9]},r[7]);g=idx[r[4]]
                assert (g['day'],g['offset'],g['four_upper'],g['three_transmissions'])==(r[5],q[0],q[1],r[10])
        for p in d['closing_guide_archives']:m.pinned(p)
    print('PASS: 94 primary narratives, 95 projections; crosswalk, 9 closing structures and conditional month bounds; '+('local core inputs' if a.local_prior_root else 'pinned archive inputs'))
if __name__=='__main__':main()
