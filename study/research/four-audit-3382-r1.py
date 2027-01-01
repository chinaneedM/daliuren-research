"""Recompute from the two transcribed S inputs with sky/ground rows, no production chart imports."""
import json
from pathlib import Path
from collections import Counter

Z='子丑寅卯辰巳午未申酉戌亥'
G='甲乙丙丁戊己庚辛壬癸'
H='寅辰巳未巳未申戌亥丑'
RING='贵蛇朱六勾青空白常玄阴后'
SEASONS=[('寅卯','巳午','辰戌丑未','申酉','子亥'),
         ('巳午','辰戌丑未','申酉','子亥','寅卯'),
         ('申酉','子亥','寅卯','巳午','辰戌丑未'),
         ('子亥','寅卯','巳午','辰戌丑未','申酉')]
YEARS={x:y for group,y in [('子亥','巳午'),('寅卯','丑辰未戌'),('巳午','申酉'),
                           ('辰戌丑未','子亥'),('申酉','寅卯')] for x in group}


def read(stem):
    return json.loads((Path(__file__).resolve().parents[1]/'data'/(stem+'-r1.json')).read_text(encoding='utf8'))


def audit():
    words={a['key']:a['seq'] for a in read('tanyuan-editions-2846')['cells']}
    for k,_,_,_,(word,_),_ in read('tanyuan-full-table-2847')['rows']:
        assert k not in words
        words[k]=word
    assert len(words)==720
    natural={0:'亥戌酉申未午巳辰卯寅丑子',1:'子亥戌酉申未午巳辰卯寅丑'}
    totals={}
    anyOdd=[]
    three={}
    output={True:{},False:{}}
    diff={True:[],False:[]}
    for k,w in words.items():
        j=int(k[2:])-1
        earth=Z[j:]+Z[:j]
        upper=dict(zip(earth,Z))
        g=G.index(k[0])
        if (Z.index(w[0])+Z.index(w[2]))%2:
            anyOdd.append(k)
        for off,generals in natural.items():
            for i,gen in enumerate(generals):
                h=earth[Z.index(gen)]
                no=('丑子亥亥丑子丑午巳巳' if h in '卯辰巳午未申' else '未申酉酉未申未寅卯卯')[g]
                rev=earth[Z.index(no)] in '巳午未申酉戌'
                order=Z[Z.index(no):]+Z[:Z.index(no)]
                if rev:
                    order=order[0]+order[:0:-1]
                table=dict(zip(order,RING))
                generals3=''.join(table[z] for z in w)
                phase={z:a for a,group in zip('旺相死囚休',SEASONS[i//3]) for z in group}
                state=''.join(phase[z] for z in w)
                key=k+'/'+str(i+1)+'/'+h
                if rev and all(table[upper[z]] in '白常玄阴后' for z in H[g]+k[1]):
                    if generals3[0] in '白玄' and state[0] in '囚死':
                        three[key]=[off,gen,w,generals3,state,YEARS[h]]
                good,evil=(0,2) if rev else (2,0)
                if state[good] not in '旺相' or state[evil] in '旺相' or generals3[evil] not in '蛇勾白玄':
                    continue
                hit={'朱':'b','阴':'a'}.get(generals3[good],'ab' if generals3[good] in '贵六青常后' else '')
                if not hit:
                    continue
                output[rev][key]=[off,gen,no,generals3,w,state,hit]
                if state[evil]=='休' or generals3[-1] not in ('白常玄阴后' if rev else '蛇朱六勾青'):
                    continue
                if hit!='ab':
                    diff[rev].append(key)
                d=totals.setdefault(('逆' if rev else '顺')+str(off),Counter())
                d[hit]+=1
                d['pair'+generals3[::2]]+=1
                if k in anyOdd:
                    d['odd']+=1
    assert three==read('sanyin-coupled-3370')['hits']
    assert output[True]==read('four-reverse-3380')['rows']
    assert output[False]==read('four-forward-3381')['rows']
    return dict(three=len(three),forward=len(output[False]),reverse=len(output[True]),counts=totals,
                odd=sorted(anyOdd),changes={'顺':sorted(diff[False]),'逆':sorted(diff[True])})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
