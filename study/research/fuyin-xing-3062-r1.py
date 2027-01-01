"""Research only. Compare hypotheses with the Daquan grouped readings and 2524."""
from collections import Counter
import json
from pathlib import Path

Z='子丑寅卯辰巳午未申酉戌亥'
G='甲乙丙丁戊己庚辛壬癸'
SEAT=dict(zip(G,'寅辰巳未巳未申戌亥丑',strict=True))
X=dict(zip(Z,'卯戌巳子辰申午丑寅酉未亥',strict=True))
OPEN={k:v for k,v in X.items() if k not in '未申'}
GEOMETRY={**OPEN,'未':'辰','申':'亥'}
DAYS=[G[i%10]+Z[i%12] for i in range(60)]
# Grouped sentences expanded separately from the algorithm. 己/巳 on a branch
# position interpreted through the parallel electronic text, never in day stems.
GROUPS={
    '甲':'寅巳申','丙戊':'巳申寅','庚':'申寅巳','癸':'丑戌未',
    '丁巳辛巳己巳':'巳申寅','丁丑辛丑己丑':'丑戌未','丁未辛未己未':'未丑戌',
    '壬辰':'亥辰戌','壬午':'亥午子','乙亥':'辰亥巳','乙酉':'辰酉卯',
    '丁卯己卯辛卯':'卯子午','壬申':'亥申寅','壬戌':'亥戌未','壬子':'亥子卯',
    '壬寅':'亥寅巳','乙丑':'辰丑戌','乙未':'辰未丑','乙巳':'辰巳申','乙卯':'辰卯子',
    '丁酉己酉':'酉未丑','辛酉':'酉戌未','丁亥己亥':'亥未丑','辛亥':'亥戌未'}
ROOT=Path(__file__).resolve().parents[1]


def attestations():
    pairs=[]
    for k,seq in GROUPS.items():
        days=([d for d in DAYS if d[0] in k] if all(x in G for x in k)
              else [k[i:i+2] for i in range(0,len(k),2)])
        pairs.extend((d,seq) for d in days)
    if len(pairs)!=60 or set(dict(pairs))!=set(DAYS):
        raise ValueError('group transcription does not partition the cycle')
    return dict(pairs)


def opposite(z):
    return Z[(Z.index(z)+6)%12]


def run(day,edges=X,repair=False,mutual=True,swap_by_sex=False):
    g,b=day
    a=SEAT[g]
    yang=G.index(g)%2==0
    origin=yang or g in '乙癸'
    first=a if origin else b
    def step(z):
        if z in edges:
            return edges[z],('刑'+z+edges[z] if z in '未申' else '刑')
        if repair:
            return opposite(z),'补冲'+z+opposite(z)
        return '?','缺'+z
    if first in '辰午酉亥':
        middle=b if (yang if swap_by_sex else origin) else a
        m='换位'
    else:
        middle,m=step(first)
    if middle=='?':
        return first+'??',m,'停'
    if middle in '辰午酉亥':
        last,t=opposite(middle),'自刑冲'
    elif mutual and {first,middle}==set('子卯'):
        last,t=opposite(middle),'互刑冲'
    else:
        last,t=step(middle)
    return first+middle+last,m,t


def audit():
    old=json.loads((ROOT/'SESSION-2524-JINGWEI-EXPLICIT-FUYIN-FANYIN-RULE-CROSSCHECK-R1.json').read_text(
        encoding='utf-8'))['fuyin_rows']
    witness=attestations()
    models={'base':{},'omit':dict(edges=OPEN),'geometry':dict(edges=GEOMETRY),
            'fallback':dict(edges=OPEN,repair=True),'literal_yin':dict(swap_by_sex=True),
            'allow_return':dict(mutual=False)}
    out={}
    for d in DAYS:
        row={k:run(d,**v) for k,v in models.items()}
        if row['base'][0]!=witness[d]:
            raise ValueError(d)
        out[d]=row
    if {r['day']:r['rule'] for r in old}!=witness:
        raise ValueError('check 2524 readings')
    return dict(columns=['三传','中传步骤','末传步骤'],
                matches={k:sum(row[k][0]==witness[d] for d,row in out.items()) for k in models},
                disputed=Counter(next((e for e in r['base'][1:] if e.startswith(('刑申','刑未'))),'无')
                                 for r in out.values()),rows=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
