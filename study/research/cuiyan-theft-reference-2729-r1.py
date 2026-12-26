"""Historical text/geometry replay. Not a predictor or real-world attribution tool."""
from collections import Counter
from pathlib import Path
import argparse, hashlib, json, re

ROOT = Path(__file__).resolve().parents[2]
B = '子丑寅卯辰巳午未申酉戌亥'
S = '甲乙丙丁戊己庚辛壬癸'
DAYS = [S[i%10]+B[i%12] for i in range(60)]
LODGE = dict(zip(S, '寅辰巳未巳未申戌亥丑'))
VIRTUE = dict(zip(S, '寅申巳亥巳寅申巳亥巳'))
NOBLE = [dict(zip(S, x)) for x in ('丑子亥亥丑子丑午巳巳', '未申酉酉未申未寅卯卯')]
E = {x: e for e, group in [('木','甲乙寅卯'),('火','丙丁巳午'),('土','戊己辰戌丑未'),('金','庚辛申酉'),('水','壬癸亥子')] for x in group}
K = dict(zip('木火土金水','土金水木火'))
G = dict(zip('木火土金水','火土金水木'))
SEQ = '贵蛇朱合勾龙空虎常玄阴后'
SHA = '681bce6c74abcfe64645c13c9e7d714bc92c239b782c2bdccb15fb7fb7de7cec'

def shift(x, d): return B[(B.index(x)+d)%12]

def pinned(pin):
    raw = (ROOT / pin['path']).read_bytes()
    assert hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest() == pin['sha']
    return raw.decode('utf-8')

def table_from_archive():
    prev = json.loads(pinned({'path':'study/data/traveller-xuanwu-audience-2725-r1.json','sha':'e1088bb2539d101427b01b928f995941993b5d8e'}))
    t = {}
    for pin in prev['tanyuan_pins']:
        for line in pinned(pin).splitlines():
            m = re.fullmatch(r'([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)',line.strip())
            if not m: continue
            row = m[2].split()
            if len(row)!=12 or not all(re.fullmatch(r'[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}',v) for v in row): continue
            values = [v[1:] for v in row]
            assert m[1] not in t or t[m[1]]==values
            t[m[1]] = values
    assert set(t)==set(DAYS)
    return t

def table_from_compact(path):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SHA
    lines=raw.decode().splitlines()
    assert len(lines)==60 and all(len(line)==36 for line in lines)
    return {day:[''.join(B[int(c,12)] for c in line[i:i+3]) for i in range(0,36,3)] for day,line in zip(DAYS,lines)}

def compute(t):
    total=0
    seat,carrier,pair,inner,nine,refs,aux = (Counter() for _ in range(7))
    for day in DAYS:
        stem,branch=day
        for d in range(12):
            H=dict(zip(B,B[d:]+B[:d])); I={v:k for k,v in H.items()}
            a,c=H[LODGE[stem]],H[branch]
            u=a+H[a]+c+H[c]
            old=t[day][B.index(a)]
            for phase in (0,1):
                n=NOBLE[phase][stem]; e=I[n]
                sign=1 if e in '亥子丑寅卯辰' else -1
                by={name:H[shift(e,j*sign)] for j,name in enumerate(SEQ)}
                x,y=by['玄'],by['勾']; f=I[x]
                total+=1;seat[f]+=1;carrier[x]+=1
                vx,vy,vf=E[x],E[y],E[f]
                tag = ('hook_overcomes' if K[vy]==vx else 'xuan_overcomes' if K[vx]==vy else 'hook_generates' if G[vy]==vx else 'xuan_generates' if G[vx]==vy else 'same')
                pair[tag]+=1
                low=K[vf]==vx; high=K[vx]=='水'
                inner.update(lower_over_upper=int(low),carrier_over_general=int(high),strict=int(low and high),lower_only=int(low and not high))
                va=x==VIRTUE[stem] and x==a; vc=x==VIRTUE[stem] and x==c
                nine.update(virtue_on_stem=int(va),virtue_on_branch=int(vc),both=int(va and vc),either=int(va or vc),either_and_night=int((va or vc) and phase==1))
                ghost=K[vx]==E[stem]; fixed=K['水']==E[stem]
                refs.update(carrier_same_general=int(vx=='水'),carrier_ghost=int(ghost),fixed_general_ghost=int(fixed),both_ghost=int(ghost and fixed),base4_visible=int(x in a+c+old[0]+old[2]),broad7_visible=int(x in u+old))
                special=x+H[x]+H[H[x]]
                aux.update(same_order=int(special==old),different=int(special!=old),same_first=int(x==old[0]),same_first_different_chain=int(x==old[0] and special!=old),non_H_chain_old=int(old[1]!=H[old[0]] or old[2]!=H[old[1]]))
    return {'profiles':total,'seat':dict(seat),'carrier':dict(carrier),'pair':dict(pair),'inner':dict(inner),'nine':dict(nine),'refs':dict(refs),'aux':dict(aux)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--compact-table',type=Path);ap.add_argument('--emit',action='store_true');args=ap.parse_args()
    t=table_from_compact(args.compact_table) if args.compact_table else table_from_archive()
    encoded=''.join(''.join('0123456789ab'[B.index(c)] for c in ''.join(t[day]))+'\n' for day in DAYS).encode()
    assert hashlib.sha256(encoded).hexdigest()==SHA
    got=compute(t)
    if args.emit: print(json.dumps(got,ensure_ascii=False,indent=2));return
    expected=json.loads((ROOT/'study/data/cuiyan-theft-reference-2729-r1.json').read_text(encoding='utf-8'))['results']
    assert got==expected,(got,expected)
    print('PASS: 720 fixed historical keys; 1440 profiles; independent element and coordinate layers')

if __name__=='__main__': main()
