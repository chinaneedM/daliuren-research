"""Historical corpus projection and source-variant audit, not efficacy testing."""
import argparse, hashlib, importlib.util, json
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HELPER=ROOT/'study/research/cuiyan-office-cases-2733-r1.py'
raw=HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()=='9e0c943c96f1a8d2c093b5bc709180802764c441'
spec=importlib.util.spec_from_file_location('cuiyan_2733',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
FIELDS=['id','day','hour','general','uppers','lowers','trans','start','end','first','S_general_variant','S_trans_variant']
CHAPTERS=[('仕宦',12),('考试',3),('婚姻',1),('孕产',3),('求财',6),('出行',2),('行人',6),('音讯',2),('趋谒',2),('捕亡',2),('疾病',6),('公讼',3),('盗贼',3),('墓穴',2),('晴雨',4),('杂占',2),('射覆',2)]
def archive_rows(data):
    out=[]
    for k,p in enumerate(data['prior_case_pins']):
        d=json.loads(m.pinned(p));fs=d.get('fields',d.get('case_fields'))
        for row in d.get('rows',d.get('exam_cases')):
            q=dict(zip(fs,row));id=('O%02d'%q['id']) if k==0 else q['id']
            st=q.get('start',q.get('month_start'));en=q.get('end',q.get('month_end_exclusive'));f=q.get('first',q.get('first_day',q.get('month_start_day')))
            if k==1: st,en,f=('1820-11-06','1820-12-06','甲申') if id=='EX03' else ('1820-05-12','1820-06-11','丙戌')
            out.append([id,q['day'],q['hour'],q.get('general',q.get('Q_general')),q.get('uppers',q.get('Q_uppers')),q.get('lowers',q.get('Q_lowers')),q.get('trans',q.get('Q_trans')),st,en,f,q.get('S_general_variant') or '', '亥午丑' if id=='W02' else ''])
    return out

def month(r):
    st,en=map(date.fromisoformat,(r['start'],r['end']));assert m.DAYS[(st-date(2000,1,7)).days%60]==r['first'],r
    off=(m.DAYS.index(r['day'])-m.DAYS.index(r['first']))%60;n=(en-st).days
    return [off,n,str(st+timedelta(days=off)) if off<n else None]

def calculate(t,rows,variant=False):
    out=[]
    for row in rows:
        r=dict(zip(FIELDS,row));id=r['id'];tr=(r['S_trans_variant'] or r['trans']) if variant else r['trans'];general=(r['S_general_variant'] or r['general']) if variant else r['general']
        q=m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':tr},general)
        lower=q[2]==r['lowers'];norm=lower or (id=='C01' and r['lowers'][0]==m.L[r['day'][0]] and r['lowers'][1:]==q[2][1:])
        out.append({'id':id,'chart':q,'strict':q[1]==r['uppers'] and lower,'normalized':q[1]==r['uppers'] and norm,'trans':q[3]==tr,'book_trans':tr,'calendar':month(r)})
    return out

def summary(t,rows):
    q=calculate(t,rows);a=calculate(t,rows,True)
    groups=defaultdict(list)
    for r,x in zip(rows,a):groups[(r[1],x['chart'][0])].append(x['id'])
    result={'records':len(rows),'chapters':[n for _,n in CHAPTERS],'Q_four_strict':sum(x['strict'] for x in q),'Q_four_normalized':sum(x['normalized'] for x in q),'Q_trans':sum(x['trans'] for x in q),'variant_four_normalized':sum(x['normalized'] for x in a),'variant_trans':sum(x['trans'] for x in a),'candidate_dates':sum(x['calendar'][2] is not None for x in q),'month_missing_or_conflict':sum(x['calendar'][2] is None for x in q),'distinct_day_D_Q':len({(r[1],x['chart'][0]) for r,x in zip(rows,q)}),'distinct_day_D_variant':len(groups)}
    return result,q,a,[v for v in groups.values() if len(v)>1]

def focus(t,rows,q):
    r={x[0]:x for x in rows}; c={x['id']:x['chart'] for x in q}
    # In the incomplete S6 account, a fixed D6 allows 12 hour/general pairs;
    # requiring 后 to label the middle 子 leaves six under this general convention.
    compatible=[]
    for hr in m.B:
        g=m.h(hr,6);v=m.chart(t,{'day':'丙子','hour':hr,'Q_trans':'午子午'},g)
        if v[6][1]=='后':compatible.append(hr+g)
    gen=dict(zip('木火土金水','火土金水木'));tr=r['M16-01'][6]
    return {'M16-01_forward_generation':all(gen[m.E[x]]==m.E[y] for x,y in zip(tr,tr[1:])),'M16-02_ju_carrier_chou':m.chart(t,{'day':'丁卯','hour':'巳','Q_trans':'丑辰子'},'寅')[6]=='朱龙蛇','S17-01_day_pairs_with_tianhou':compatible,'S17-02_initial_void':c['S17-02'][8][0],'S17-02_number_product':4*7,'S17-02_number_sum':4+7}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-munong-corpus-2739-r1.json').read_text(encoding='utf-8'))
    rows=[line.split('|') for line in data['rows_text'].splitlines()];assert all(len(r)==len(FIELDS) for r in rows)
    assert len({r[0] for r in rows})==61 and data['fields']==FIELDS
    if not args.compact_table:assert archive_rows(data)==rows[:-4]
    t=m.read_table(data,args.compact_table)
    s,q,a,groups=summary(t,rows);assert s==data['summary'],s
    assert groups==data['duplicate_day_D_groups'],groups
    assert [x['id'] for x in q if not x['strict']]==data['strict_four_fail']
    assert [[x['id'],x['book_trans'],x['chart'][3]] for x in q if not x['trans']]==data['Q_trans_fail']
    assert [[x['id'],x['book_trans'],x['chart'][3]] for x in a if not x['trans']]==data['variant_trans_fail']
    assert [x['id'] for x in q if x['calendar'][2] is None]==data['no_date']
    assert [x['chart'] for x in q[-4:]]==data['new_charts']
    assert [x['calendar'] for x in q[-4:]]==data['new_calendar']
    assert focus(t,rows,q)==data['focus'],focus(t,rows,q)
    for b in data['primary_month_bounds']:
        _,first,next_,day,length,offset,fits=b
        assert (m.DAYS.index(next_)-m.DAYS.index(first))%60==length
        assert (m.DAYS.index(day)-m.DAYS.index(first))%60==offset and (offset<length)==fits
    print('PASS 61 records; strict four 59; normalized variants 61; Q/variant transmissions 56/58; conditional calendar 44; 59 geometry keys; four closing cases and boundary checks')
if __name__=='__main__':main()
