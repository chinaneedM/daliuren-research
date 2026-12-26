"""Historical symbolic geometry; not a housing or safety predictor."""
import argparse, hashlib, json, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
DAYS=[S[i%10]+B[i%12] for i in range(60)]
LODGE=dict(zip(S,'寅辰巳未巳未申戌亥丑'))
LU=dict(zip(S,'寅卯巳午巳午申酉亥子'))
N=[dict(zip(S,x)) for x in ('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯')]
SEQ='贵蛇朱合勾龙空虎常玄阴后'
GE=dict(zip(SEQ,'土火火木土木土金土水金水'))
E={x:e for e,g in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in g}
K=dict(zip('木火土金水','土金水木火')); G=dict(zip('木火土金水','火土金水木'))
TR={frozenset(g):e for g,e in [('申子辰','水'),('巳酉丑','金'),('寅午戌','火'),('亥卯未','木')]}
SHA='681bce6c74abcfe64645c13c9e7d714bc92c239b782c2bdccb15fb7fb7de7cec'
PIN={'path':'study/data/traveller-xuanwu-audience-2725-r1.json','sha':'e1088bb2539d101427b01b928f995941993b5d8e'}
def H(x,d): return B[(B.index(x)+d)%12]
def pinned(p):
    raw=(ROOT/p['path']).read_bytes()
    assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()==p['sha'],p
    return raw.decode('utf-8')
def table_from_archive():
    t={}
    for p in json.loads(pinned(PIN))['tanyuan_pins']:
        for line in pinned(p).splitlines():
            m=re.fullmatch(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)',line.strip())
            if not m: continue
            row=m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r'[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}',v) for v in row): continue
            values=[v[1:] for v in row]
            assert m[1] not in t or t[m[1]]==values
            t[m[1]]=values
    assert set(t)==set(DAYS)
    raw=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(t[day]))+'\n' for day in DAYS).encode()
    assert hashlib.sha256(raw).hexdigest()==SHA
    return t
def table_from_compact(p):
    raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()==SHA
    lines=raw.decode().splitlines(); assert len(lines)==60 and all(len(x)==36 for x in lines)
    return {day:[''.join(B[int(c,12)] for c in line[i:i+3]) for i in range(0,36,3)] for day,line in zip(DAYS,lines)}
def profile(t,day,d,phase):
    s,b=day; a,c=H(LODGE[s],d),H(b,d); u=a+H(a,d)+c+H(c,d); tr=t[day][B.index(a)]
    n=N[phase][s]; e=H(n,-d); direction=1 if e in '亥子丑寅卯辰' else -1
    labels={H(n,i*direction):v for i,v in enumerate(SEQ)}
    return a,c,u,tr,labels
def predicates(x,s,b):
    return [G[b]==x and G[x]==s,G[s]==x and G[x]==b,G[x]==b and K[x]==s,G[x]==s and K[x]==b]
def compute(t):
    role,flow,lu,layer,scope=(Counter() for _ in range(5)); examples={}; kinds=['branch_to_stem','stem_to_branch','generates_branch_overcomes_stem','generates_stem_overcomes_branch']
    for day in DAYS:
        s,b=day; se,be=E[s],E[b]
        for d in range(12):
            a,c,u,tr,lab=profile(t,day,d,0)
            home_to_person=a==b; person_to_home=c==LODGE[s]
            same=G[se]==E[a] and G[be]==E[c]; cross=G[se]==E[c] and G[be]==E[a]
            role.update(keys=1,home_to_person=int(home_to_person),person_to_home=int(person_to_home),both=int(home_to_person and person_to_home),self_drain=int(same),cross_drain=int(cross),both_drain=int(same and cross))
            group=TR.get(frozenset(tr)) if len(set(tr))==3 else None
            uniform=E[tr[0]] if len({E[x] for x in tr})==1 else None
            whole=group or uniform
            flow.update(trine=int(group is not None),uniform=int(uniform is not None),either_model=int(whole is not None))
            for i,name in enumerate(kinds):
                group_ok=bool(group and predicates(group,se,be)[i]); uniform_ok=bool(uniform and predicates(uniform,se,be)[i]); all_ok=all(predicates(E[x],se,be)[i] for x in tr)
                flow[name+'_trine']+=group_ok; flow[name+'_uniform']+=uniform_ok; flow[name+'_all_members']+=all_ok
            # Exact chapter examples: compare role labels without evaluating historical outcome claims.
            if whole:
                flow['whole_wealth_feeds_two_ghosts']+=K[se]==whole and K[E[a]]==se and K[E[c]]==se and G[whole]==E[a]==E[c]
            if c==LU[s]:
                lu['lu_on_branch']+=1
                lu['branch_overcomes_lu']+=K[be]==E[c]
                lu['lu_generates_branch']+=G[E[c]]==be
                tomb={'木':'未','火':'戌','土':'戌','金':'丑','水':'辰'}[E[c]]
                lu['lu_sits_own_tomb']+=b==tomb
            ts={'木':'未','火':'戌','土':'戌','金':'丑','水':'辰'}
            lu['stem_tomb_on_branch']+=c==ts[se]; lu['branch_tomb_on_branch']+=c==ts[be]; lu['both_tomb_on_branch']+=c==ts[se]==ts[be]
            # Abstract positions of neighboring symbols: equality against H(branch), not a geographical map.
            left,right=H(c,-1),H(c,1)
            direct=(u[1],u[3]); around=set(direct)=={left,right}
            scope['two_yin_strict_adjacent']+=around
            scope['middle_opposes_branch_upper']+=tr[1]==H(c,6)
            for phase in (0,1):
                _,_,_,_,labels=profile(t,day,d,phase)
                gi=lambda x:GE[labels[x]]
                shield=[K[E[H(x,-d)]]==E[x] and K[gi(x)]==E[x] for x in tr]
                strict=[K[E[H(x,-d)]]==E[x] and K[E[x]]==gi(x) for x in tr]
                layer['profiles']+=1;layer['all_clamped']+=all(shield);layer['all_strict_inner']+=all(strict)
                layer['all_clamped_not_all_strict_inner']+=all(shield) and not all(strict)
                if all(shield): examples.setdefault('clamped',[]).append([day,d,phase,tr])
                # This is an abstract bracketing of labels, not a real building assessment.
                flank=tr[0]!=tr[-1] and {tr[0],tr[-1]}=={H(c,-1),H(c,1)}
                scope['endpoints_bracket_branch_upper']+=flank
                scope['dragon_tiger_bracket_branch_upper']+=flank and {labels[tr[0]],labels[tr[-1]]}=={'龙','虎'}
                if flank and {labels[tr[0]],labels[tr[-1]]}=={'龙','虎'}: examples.setdefault('bracket',[]).append([day,d,phase,tr,c])
    return dict(role=dict(role),flow=dict(flow),lu=dict(lu),layer=dict(layer),scope=dict(scope),examples=examples)
def sample(t,day,d,phase):
    a,c,u,tr,lab=profile(t,day,d,phase)
    s,b=day; head=H(b,-S.index(s)); dun=lambda x:(B.index(x)-B.index(head))%12
    return [day,d,phase,u,tr,''.join(lab[x] for x in tr),lab[a]+lab[c],''.join(S[dun(x)] if dun(x)<10 else '空' for x in tr),TR.get(frozenset(tr)) if len(set(tr))==3 else None]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--emit',action='store_true');args=ap.parse_args()
    t=table_from_compact(args.compact_table) if args.compact_table else table_from_archive()
    specs=[('庚午',2,0),('壬辰',7,0),('甲午',8,0),('甲申',8,0),('甲戌',4,0),('癸酉',3,0),('丁未',4,0),('壬寅',8,0),('戊午',1,0),('戊午',2,0),('戊午',3,0),('乙巳',10,0),('乙酉',6,0),('辛丑',8,0),('甲午',1,0),('甲午',4,0),('甲戌',10,0),('戊午',7,1),('甲子',2,0),('甲午',5,0),('乙卯',9,0),('庚辰',11,0),('庚午',10,1),('乙亥',2,1),('丙寅',7,0),('丙午',11,0),('乙丑',5,0),('己卯',3,0),('甲寅',6,1),('甲戌',4,1)]
    out={'results':compute(t),'samples':[sample(t,*x) for x in specs]}
    if args.emit: print(json.dumps(out,ensure_ascii=False,indent=2));return
    data=json.loads((ROOT/'study/data/cuiyan-house-reference-2730-r1.json').read_text(encoding='utf-8'))
    assert out==data['replay'],out
    print('PASS 720 fixed keys; 1440 profiles; 30 targeted symbolic checks')
if __name__=='__main__':main()
