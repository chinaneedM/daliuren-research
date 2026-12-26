"""Pure geometric counterfactual, not an ancient-text reconstruction or efficacy test."""
from collections import Counter
from itertools import product

GROUPS=({0,2,6,8},{4,10},{3,9},{5,11},{1,7})
GROUP={x:i for i,s in enumerate(GROUPS) for x in s}
counts=Counter()
rows={i:Counter() for i in range(12)}
for g,t,a,x in product(range(12), repeat=4):
    age=(x+g-a)%12
    time=(x+g-t)%12
    kind="same_palace" if age==time else "same_group_only" if GROUP[age]==GROUP[time] else "different_group"
    counts[kind]+=1
    rows[(a-t)%12][kind]+=1
assert counts=={"same_palace":1728,"same_group_only":2880,"different_group":16128}
assert all(sum(x.values())==1728 for x in rows.values())
assert rows[0]=={"same_palace":1728}
assert rows[6]=={"same_group_only":1728}
assert all(rows[d]=={"different_group":1728} for d in (1,3,5,7,9,11))
print(dict(counts))
for d,c in rows.items():print(d,dict(c))
