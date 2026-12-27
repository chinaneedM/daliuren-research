"""Conditional coordinate check. No claim about readings or method precedence."""
from itertools import product

B = "子丑寅卯辰巳午未申酉戌亥"
def derive(general, hour):
    # Same palace on 己未. The two upper gods repeat in lessons 3 and 4.
    d = (B.index(general) - B.index(hour)) % 12
    one, two = B[(7+d)%12], B[(7+2*d)%12]
    return d, one+two, B[(B.index(two)-2)%12] + one*2

# The map is tested even outside its eligible domain, solely for inversion.
pairs = {g+h for g,h in product(B,repeat=2) if derive(g,h)[2]=="酉酉酉"}
assert len(pairs)==12 and {derive(*p)[0] for p in pairs}=={2}
assert {p for p in pairs if p[0]=="酉" or p[1]=="亥"}=={"酉未","丑亥"}
assert derive("酉","亥")==derive("申","戌")==(10,"巳卯","丑巳巳")
assert derive("亥","酉")==derive("酉","未")==(2,"酉亥","酉酉酉")
assert derive("亥","巳")== (6,"丑未","巳丑丑")
assert [B[(B.index("亥")+6)%12],B[(7+6)%12]]==["巳","丑"]
# Distinct kinds of changes must not be silently conflated.
assert {p for p in pairs if set(p)==set("酉亥")}=={"亥酉"}
assert (54*2+1)-(41*2+1)==142-116==143-117==26
print("PASS: 144 inputs, 12 inverse pairs, 2 one-slot changes, 1 role swap, D2/6/10")
