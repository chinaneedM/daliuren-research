"""Ideal 360-day distribution. Allocation does not fix calendar boundaries."""
import json
from math import comb
from fractions import Fraction


def audit():
    ideal={k:[30,30,12] for k in '木火金水'}
    ideal['土']=[18]*4
    tests={}
    for length in [354,355,360,365,366,384]:
        tests[str(length)]=dict(excess=length-360,each=str(Fraction(length,5)),
                                earthPerSeason=str(Fraction(length,20)),
                                residue=length%20)
    return dict(ideal=ideal,comparison=tests,
                possibleFinalMonths=comb(30,18),offsets=list(range(13)),
                orderedContiguous=2)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
