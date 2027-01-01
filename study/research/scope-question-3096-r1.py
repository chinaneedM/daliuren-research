"""Bifa 97-99. Evaluate presence in observed positions without inventing a question."""
from pathlib import Path
from collections import Counter
import runpy
import json

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
S=T['S']
L=T['L']
Z=T['Z']


def categories(g,z):
    # Water general is a role, not the element used for these two relations.
    return ('泄' if S['feeds'](g,z) else '鬼' if S['relations'](z,g)=='克' else '')


def audit():
    tables=L['X']['tables']()
    out={n:dict(triples=[],incomplete=[],branch=[],readings={},absence=Counter(),example={}) for n in tables}
    for k,xy,void in S['plates']():
        gs=T['D']['A']['gods'](k,Z)
        for i,h in enumerate('昼夜'):
            black=Z[gs[i].index('玄')]
            tiger=Z[gs[i].index('白')]
            for n,t in tables.items():
                rec=out[n]
                s=t[k]
                if tiger==xy[1]=='寅':
                    rec['branch'].append(k+h)
                    rec['readings'][k+h]=s
                    if s[0]==tiger:
                        rec['triples'].append(k+h)
                    elif s[0] not in Z:
                        rec['incomplete'].append(k+h)
                if L['X']['D']['kind'](s)!='三支':
                    continue
                word=xy+s
                present={categories(k[0],c) for c in word}
                absent=('玄' if black not in word else '')+''.join(c for c in '泄鬼' if c not in present)
                rec['absence'][absent or '无']+=1
                if absent=='玄泄鬼' and not rec['example']:
                    free=''.join(z for z in Z if z!=black and categories(k[0],z)=='')
                    rec['example']=dict(key=k+h,black=black,word=word,possible_extra_tops=free)
    for rec in out.values():
        rec['absence']=dict(rec['absence'])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
