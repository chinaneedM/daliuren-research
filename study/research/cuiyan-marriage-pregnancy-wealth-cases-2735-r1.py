"""Historical case projection and conditional calendar checks only."""
import argparse, hashlib, importlib.util, json
from datetime import date, timedelta
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
HELPER = ROOT / 'study/research/cuiyan-office-cases-2733-r1.py'
raw = HELPER.read_bytes()
assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest() == '9e0c943c96f1a8d2c093b5bc709180802764c441'
spec = importlib.util.spec_from_file_location('cuiyan_2733', HELPER)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
G = dict(zip('木火土金水','火土金水木'))
def focus(records):
    def cross_he(r, q):
        a,c=q[1][0],q[1][2]; s,z=r['day']; return (m.B.index(m.L[s])+m.B.index(c))%12==1 and (m.B.index(z)+m.B.index(a))%12==1
    def head(r): return m.h(r['day'][1],-m.S.index(r['day'][0]))
    r,q=records['M01']; first=r['trans'][0]
    out={'M01_first_clamp':q[10][0]=='1' and m.K[m.E[q[9][0]]]==m.E[first], 'M01_same_self_punishing_yins':q[1][1]==q[1][3]=='午','M01_general_over_carrier_all':q[10]=='111'}
    for id in ('P02','F03'):
        r,q=records[id];out[id+'_both_cross_harmony']=cross_he(r,q)
    r,q=records['P03'];out['P03_void_states']=q[8]
    for id in ('F01','F04'):
        r,q=records[id];out[id+'_xun_head_branch']=head(r);out[id+'_hai_marker_initial']=head(r) in '辰寅' and r['trans'][0]=='亥';out[id+'_hai_marker_final']=head(r) in '辰寅' and r['trans'][-1]=='亥'
    r,q=records['F02'];tr=r['trans'];out['F02_forward_generation']=all(G[m.E[x]]==m.E[y] for x,y in zip(tr,tr[1:]));out['F02_void_states']=q[8];out['F02_metal_sits_chou_tomb']=m.E[tr[-1]]=='金' and q[9][-1]=='丑'
    r,q=records['F05'];out['F05_initial_ding_and_day_horse']=q[7][0]=='丁' and r['day'][1] in '亥卯未' and r['trans'][0]=='巳';out['F05_final_overcomes_initial_and_clashes']=m.K[m.E[r['trans'][-1]]]==m.E[r['trans'][0]] and (m.B.index(r['trans'][-1])-m.B.index(r['trans'][0]))%12==6
    r,q=records['F06'];out['F06_wood_trine_completed_by_branch_upper']=set('亥卯未')<=set(r['trans']+q[1][2]) and not set('亥卯未')<=set(r['trans'])
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);args=ap.parse_args()
    data=json.loads((ROOT/'study/data/cuiyan-marriage-pregnancy-wealth-cases-2735-r1.json').read_text(encoding='utf-8'));t=m.read_table(data,args.compact_table)
    assert len(data['rows'])==len(data['expected'])==10
    records={};valid=0
    for row,ex in zip(data['rows'],data['expected']):
        r=dict(zip(data['fields'],row));assert r['id']==ex['id']
        q=m.chart(t,{'day':r['day'],'hour':r['hour'],'Q_trans':r['trans']},r['general']);assert q==ex['chart'],(r['id'],q);assert q[1:4]==[r['uppers'],r['lowers'],r['trans']]
        st,en=map(date.fromisoformat,(r['start'],r['end']));assert m.DAYS[(st-date(2000,1,7)).days%60]==r['first_day'];off=(m.DAYS.index(r['day'])-m.DAYS.index(r['first_day']))%60;dt=st+timedelta(days=off);cal=ex['calendar'];assert cal['offset']==off and cal['month_days']==(en-st).days and cal['date']==(str(dt) if dt<en else None);valid+=dt<en
        records[r['id']]=(r,q)
    assert valid==8 and focus(records)==data['focus'],focus(records)
    for item in data['primary_month_bounds']:
        assert (m.DAYS.index(item['next'])-m.DAYS.index(item['first']))%60==item['length']
        off=(m.DAYS.index(item['target'])-m.DAYS.index(item['first']))%60;assert off==item['offset'] and (off<item['length'])==item['fits']
    print(f'PASS: 10 fixed case projections, 8 regular-month dates, 3 primary month bounds, {len(data["focus"])} focus fields')
if __name__=='__main__':main()
