"""Use one relationship at a time as a control for polarity and element."""
import json
from pathlib import Path
import runpy

K=runpy.run_path(str(Path(__file__).with_name('kinship-matrix-3247-r1.py')))
G,Z,E=K['G'],K['Z'],K['E']
matrix=K['audit']()


def element(g):
    return E[G.index(g)//2]



def audit():
    out={}
    for a,v in matrix.items():
        results={}
        for x,row in v.items():
            for g,role in row['roles'].items():
                if role not in ['父','母','祖','祖母','男','子','女']:
                    continue
                label='男' if role=='子' else role
                d={'父':-1,'母':-1,'祖':-2,'祖母':-2,'男':1,'女':1}[label]
                male=label in ('父','祖','男')
                assert label not in results
                results[label]=dict(x=x,g=g,role=role,phase=element(g),
                                    elementFits=element(g)==E[(E.index(element(a[0]))+d)%5],
                                    signFits=(Z.index(x)%2==0)==male,stemFits=(G.index(g)%2==0)==male)
        out[a]=results
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
