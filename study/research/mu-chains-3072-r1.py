"""Literal charts from six transcriptions vs. a local tomb rule, Bifa 81."""
from pathlib import Path
import json
import runpy

S=runpy.run_path(str(Path(__file__).with_name('sheng-bai-3069-r1.py')))
X=S['H']['X']
Z=S['Z']
MOVE=S['shift']
CHAINS='寅未子 巳戌卯 申丑午 亥辰酉 未卯亥 戌午寅 丑酉巳 辰子申'.split()
CASES={'巳戌卯':'辛未 己巳 己卯 己未 己亥 己丑 丙子 癸未 壬子 戊子 庚子 乙未',
       '申丑午':'丙戌 庚戌 戊戌','寅未子':'庚辰 戊辰'}
DE='寅申巳亥巳寅申巳亥巳'
LU='寅卯巳午巳午申酉亥子'


def explain(day,word):
    g=day[0]
    i=S['ST'].index(g)
    p,m,r=word
    return dict(element=S['relations'](p,g),virtue=DE[i]==p,
                virtue_positions={v:word.find(w)+1 for v,w in
                                  [("regular",DE[i]),("xu_if_bing_xin","戌" if g in "丙辛" else DE[i])]},
                salary=LU[i]==p,
                life={e:S['stage'](g,p,e)=='生' for e in '申寅'},
                mid_tombs_first=S['stage'](p,m)=='墓',mid_tombs_day=S['stage'](g,m)=='墓',
                last_seat=MOVE(r,-5),mid_tombs_last=S['stage'](r,m)=='墓')


def audit():
    books=X['tables']()
    examples={}
    for w,days in CASES.items():
        for day in days.split():
            k=day+'8'
            examples[k]=dict(expected=w,**explain(day,w),readings={n:t[k] for n,t in books.items()})
    chains={n:{s:sorted(k for k,w in t.items() if w==s) for s in CHAINS} for n,t in books.items()}
    contrasts={k:[t[k] for t in books.values()] for k in books['S']
               if any(t[k] in CHAINS for t in books.values()) and len({t[k] for t in books.values()})>1}
    return dict(order=list(books),examples=examples,chains=chains,contrasts=contrasts,
                negative={g+'酉8':[t[g+'酉8'] for t in books.values()] for g in '己丁'})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
