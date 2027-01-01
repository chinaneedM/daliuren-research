"""Manual collation of seven loci. A and B are transcription channels, not votes."""
import json
from itertools import combinations

LOCI=['类后','凶中前','两征','吉则','凶有救','至致','祸福尾']
READINGS={
    'A':['言之','','无','观','而','至','大深'],
    'B':['言之','','无','观','而','至','大深'],
    'W':['','或','有','视','而','致','成生'],
    'J':['','或','有','视','则','致','成生'],
    'T':['','或','有','视','则','致','成生']
}


def audit():
    dif={a+b:[l for l,x,y in zip(LOCI,READINGS[a],READINGS[b]) if x!=y]
         for a,b in combinations(READINGS,2)}
    groups={}
    for i,l in enumerate(LOCI):
        d={}
        for s,v in READINGS.items():
            d.setdefault(v[i],[]).append(s)
        groups[l]=list(d.values())
    return dict(loci=LOCI,readings=READINGS,differences=dif,partitions=groups)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
