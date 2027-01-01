"""Bifa 51. Compare the two groups to every Xu-on-Hai first transmission."""
import runpy
from pathlib import Path
import json

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
T=A['T']
S=A['S']
L=A['L']
LIST='壬午 壬辰 壬子 壬戌 癸亥 乙亥 丙子 丁亥 戊子 乙未 己亥 庚子 己酉 辛亥'.split()


def audit():
    tables=L['X']['tables']()
    result={}
    for k,xy,v in S['plates']():
        if k[2:]!='2':
            continue
        q=L['Q']['analyze'](k)
        day=k[:2]
        s={n:t[k] for n,t in tables.items()}
        gs=T['D']['A']['gods'](k,'戌')
        result[day]=dict(lessons=q['lessons'],pool=q['eligible'],void=v,first=s,
                         generals=gs,two_tigers=gs==['白','白'],listed=day in LIST,
                         xu_empty='戌' in v,seat_empty='亥' in v)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
