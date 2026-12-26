"""Replay electronic coverage arithmetic; does not validate the external text."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "data/cuiyan-s6-coverage-2748-r1.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert len(d["rows"]) == len({x["id"] for x in d["rows"]}) == 61
for key, covered, gap, shared in [("prior_range",856,49,5),("reviewed_range",855,50,6)]:
    count = [sum(x[key][0] <= i <= x[key][1] for x in d["rows"]) for i in range(28,933)]
    assert (sum(x>0 for x in count),sum(x==0 for x in count),sum(x>1 for x in count)) == (covered,gap,shared)
    assert max(count) == 2
assert [x["line"] for x in d["gaps"] if x["type"]=="heading"] == [253,269,312,816]
print("S6 locator arithmetic PASS; source text and original folio are separate obligations")
