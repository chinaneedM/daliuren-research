"""Read-only structure and chronology checks; not a source-image authentication test."""
from pathlib import Path
import hashlib, json
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/cuiyan-frontmatter-guo-bibliography-2749-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()==p["sha"],p["path"]
rows=d["frontmatter"]["rows"]
assert [r["id"] for r in rows]==list(range(1,11))
assert len({r["topic"] for r in rows})==10
for r in rows:
    assert r["Q"][0]<=r["Q"][1] and r["C0"][0]<=r["C0"][1]
assert rows[0]["C0"][0]==243 and rows[-1]["C0"][1]==301
assert len(d["frontmatter"]["table_variants"])==5
def year_name(y):
    n=(y-1984)%60
    return "甲乙丙丁戊己庚辛壬癸"[n%10]+"子丑寅卯辰巳午未申酉戌亥"[n%12]
assert year_name(1644)==year_name(1704)=="甲申"
assert year_name(1826)=="丙戌"
assert 1704-1644==60 and 1860-1826==34
assert d["guo"]["direct_source_for_cuiyan_cases"]=="OPEN"
print("PASS: pinned archive references, ten topics, chronology arithmetic and unresolved boundaries")
