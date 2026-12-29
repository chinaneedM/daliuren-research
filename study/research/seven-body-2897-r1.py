"""Set-level coordinate consistency; diagram labels are transcriptions."""
from pathlib import Path
import json
from collections import Counter
B = "子丑寅卯辰巳午未申酉戌亥"
DATA = Path(__file__).resolve().parents[1] / "data" / "seven-body-2897-r1.json"
def shift(seq, delta):
    return "".join(B[(B.index(x)+delta)%12] for x in seq)
def fits(seq, target):
    return Counter(seq) == Counter(target)
def matching_shifts(seq, target):
    return [d for d in range(12) if fits(shift(seq,d),target)]
def min_replacements(seq, target):
    assert len(seq)==len(target)
    return len(seq)-sum((Counter(seq)&Counter(target)).values())
def verify():
    a=json.loads(DATA.read_text(encoding="utf-8"))
    target=a["candidate_heaven_set"]
    assert target=="子寅辰午申"
    rows=a["rows"]
    assert "".join(r["hour"] for r in rows)==B[:7]
    result={}
    for layer in ("prose","diagram"):
        counts=Counter()
        for r in rows:
            h=B.index(r["hour"])
            s=r[layer]
            assert len(s)==5 and s[0]==r["hour"]
            counts["direct"]+=fits(s,target)
            counts["earth"]+=fits(shift(s,-h),target)
            counts["reverse"]+=fits(shift(s,h),target)
            counts["any_shift"]+=bool(matching_shifts(s,target))
            if r["hour"] in a["exceptions"]:
                e=a["exceptions"][r["hour"]]
                land=shift(target,h)
                assert land==e["expected_earth"]
                assert min_replacements(s,land)==e[layer+"_min_replacements"]
                assert matching_shifts(s,target)==e[layer+"_shifts"]
        result[layer]=dict(counts)
    assert result==a["expected"]
    assert [r["hour"] for r in rows if r["prose"]!=r["diagram"]]==["丑","寅"]
    return result
if __name__=="__main__":
    print(verify())
