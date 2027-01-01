"""Bifa 44. Count branches, positions and seats separately."""
from pathlib import Path
import json
import runpy

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
R=T['R']
L=T['L']
S=T['S']
EXAMPLES='丁酉11 辛巳5 丁卯11 乙亥5 乙亥11'.split()


def noble(g):
    return L['PROFILES']['A'].split()[S['ST'].index(g)]


def measure(k,pair,word):
    ground=R['voids'](k,word)['seats']
    return ''.join('双' if a in pair and b in pair else '乘' if a in pair else
                   '坐' if b in pair else '无' for a,b in zip(word,ground))


def audit():
    tables=L['X']['tables']()
    result={n:dict(lesson_incident=[],unknown=[],strict=[],all_seven={},triple=[],incident=[],both=[],four=[],joint=[],examples={})
            for n in tables}
    for k,xy,v in S['plates']():
        p=noble(k[0])
        x,y=xy
        move=lambda z:S['shift'](z,1-int(k[2:]))
        lessons=x+move(x)+y+move(y)
        for n,t in tables.items():
            r=result[n]
            if set(lessons)<=set(p):
                r['four'].append(k)
            possible='无' not in measure(k,p,lessons)
            if possible:
                r['lesson_incident'].append(k)
            word=t[k]
            if L['X']['D']['kind'](word)!='三支':
                if possible:
                    r['unknown'].append(k)
                continue
            mark=measure(k,p,lessons+word)
            if '无' not in mark:
                r['all_seven'][k]=dict(lessons=lessons,word=word,mark=mark)
            if set(lessons+word)<=set(p):
                r['strict'].append(k)
            if set(word)<=set(p):
                r['triple'].append(k)
            if '无' not in mark[4:]:
                r['incident'].append(k)
            if set(p)<=set(word):
                r['both'].append(k)
            if set(p)<=set(word) and set(p)<=set(lessons):
                r['joint'].append(k)
            if k in EXAMPLES:
                r['examples'][k]=dict(pair=p,lessons=lessons,word=word,mask=mark,
                      seats=R['voids'](k,lessons+word)['seats'],void=v,
                      layers=L['Q']['analyze'](k)['eligible'])
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
