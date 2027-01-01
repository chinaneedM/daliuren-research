"""Spouse, secondary spouse and mediator: identify the precise class to which a pattern fits."""
import json
from pathlib import Path
import runpy

K=runpy.run_path(str(Path(__file__).with_name('kinship-matrix-3247-r1.py')))
G,Z,E=K['G'],K['Z'],K['E']
matrix=K['audit']()


def element(g):
    return E[G.index(g)//2]


M=runpy.run_path(str(Path(__file__).with_name('kinship-roles-3240-r1.py')))


def audit():
    out={}
    records=M['audit']()
    for a,v in matrix.items():
        items=[]
        first=a[0]
        wealth=records['rows'][first]['wealth']
        partner=G[(G.index(first)+5)%10]
        for x,row in v.items():
            for g,role in row['roles'].items():
                if role not in ['妻','继妻','妾','婢妾']:
                    continue
                items.append(dict(x=x,g=g,role=role,signWealth=x in wealth,
                                  stemWealth=element(g)==E[(E.index(element(first))+2)%5],
                                  tomb=records['rows'][first]['tomb']==x,
                                  yangSign=Z.index(x)%2==0,yangStem=G.index(g)%2==0,
                                  partner=g==partner))
        med=records['mediators'][partner]
        yang=G[2*((E.index(element(partner))+1)%5)]
        out[a]=dict(items=items,partner=partner,byStep=med['byStep'],record=med['record'],
                    byGeneration=yang)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
