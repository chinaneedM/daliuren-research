"""Electronic ordinal-label tests, not an astronomical coordinate solver."""
import json
from pathlib import Path
from fractions import Fraction
d=json.loads((Path(__file__).resolve().parents[2]/"study/data/cuiyan-mansion-table-coordinate-2750-r1.json").read_text(encoding="utf-8"))
m=d["numeric_reading_model"]
assert len(m["rows"])==len(m["edge_tests"])==12
assert [r["palace"] for r in m["rows"]]==list("丑子亥戌酉申未午巳辰卯寅")
assert {k:sum(sum(r[k]) for r in m["rows"]) for k in ("C","Q","T")}=={"C":343,"Q":313,"T":329}==m["totals"]
assert [r["palace"] for r in m["rows"] if r["C"]!=r["Q"]]==list("丑子亥戌酉申")
def classify(a,b):
    if a is None or b is None:return "missing_endpoint"
    if b==a+1:return "adjacent_label"
    if b>a+1:return "gap"
    return "overlap_or_reversal"
for k,n in (("C",12),("Q",8),("T",9)):
    counts={v:0 for v in ("adjacent_label","missing_endpoint","gap","overlap_or_reversal")}
    for row in m["edge_tests"]:counts[classify(*row[k])]+=1
    assert counts==m["edge_counts"][k] and counts["adjacent_label"]==n
p=d["precession"]
assert Fraction(3600,51)==Fraction(1200,17)
assert Fraction(108000,51)==Fraction(36000,17)
assert p["nominal_label_year_difference"]==1826-1723
assert p["nominal_increment_arcsec"]==51*103
assert all(abs(p[k]-float(v))<1e-10 for k,v in (("years_per_degree",Fraction(3600,51)),("years_per_30_degrees",Fraction(108000,51)),("nominal_increment_degree",Fraction(5253,3600))))
print("PASS: conditional numeric labels, 12 boundary pairs and historical constant arithmetic; no source-image or prediction claim")
