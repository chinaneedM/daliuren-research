"""Reconcile the D6 Fanyin/Wuyi case against the separate Bazhuan rule.
Finite plate calculation only; not a prediction or efficacy test."""
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
INDEX = {b:i for i,b in enumerate(BRANCHES)}
LODGES = {"甲":"寅","乙":"辰","丙":"巳","丁":"未","戊":"巳",
          "己":"未","庚":"申","辛":"戌","壬":"亥","癸":"丑"}

def upper(earth, shift):
    return BRANCHES[(INDEX[earth] + shift) % 12]

def reverse_three_inclusive(branch):
    # Start at the branch itself, then count two positions backward.
    return BRANCHES[(INDEX[branch] - 2) % 12]

def yin_bazhuan_first(day_branch_upper, shift):
    # Ming witness: reverse three from 辰上, then take the upper神
    # of the resulting earthly branch.
    counted = reverse_three_inclusive(day_branch_upper)
    return upper(counted, shift), counted

results = {}
for day in ("丁未", "己未"):
    shift = 6  # 亥将加巳时
    stem_lodge = LODGES[day[0]]
    stem_upper = upper(stem_lodge, shift)
    branch_upper = upper(day[1], shift)
    four_upper = "".join((upper(stem_lodge, shift), stem_lodge,
                          upper(day[1], shift), day[1]))
    jinglan_first = upper("亥", shift)  # 未冲亥，取亥上神
    bazhuan_first, counted = yin_bazhuan_first(branch_upper, shift)
    results[day] = {
        "shift": shift,
        "four_upper": four_upper,
        "stem_upper": stem_upper,
        "branch_upper": branch_upper,
        "jinglan": jinglan_first + branch_upper + stem_upper,
        "bazhuan_general": bazhuan_first + stem_upper + stem_upper,
        "daquan_literal_variant": stem_upper + branch_upper + branch_upper,
        "reverse_count_result": counted,
        "upper_of_count_result": bazhuan_first,
    }

assert results["丁未"]["four_upper"] == "丑未丑未"
assert results["己未"]["four_upper"] == "丑未丑未"
assert results["丁未"]["jinglan"] == "巳丑丑"
assert results["己未"]["jinglan"] == "巳丑丑"
assert results["丁未"]["bazhuan_general"] == "巳丑丑"
assert results["己未"]["bazhuan_general"] == "巳丑丑"
assert results["丁未"]["daquan_literal_variant"] == "丑丑丑"
assert results["己未"]["daquan_literal_variant"] == "丑丑丑"

# Control: the Ming witness's general Bazhuan example:
# 己未日申将戌时 -> D10 -> 丑巳巳.
shift = (INDEX["申"] - INDEX["戌"]) % 12
branch_upper = upper("未", shift)
first, counted = yin_bazhuan_first(branch_upper, shift)
control = first + upper("未", shift) + upper("未", shift)
assert shift == 10
assert branch_upper == "巳"
assert counted == "卯"
assert control == "丑巳巳"

print("D6 丁未/己未:", results)
print("General Bazhuan control: D10, branch上巳 -> reverse-three 卯 -> upper丑; transmission", control)
print("PASS")
