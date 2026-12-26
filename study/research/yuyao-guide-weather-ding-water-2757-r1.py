"""Replay the conditional Ding/Water discriminator from pinned Tanyuan records.
No claim of historical emendation, source authentication, or weather predictive validity."""
import hashlib,json,re
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/yuyao-guide-weather-ding-water-2757-r1.json").read_text(encoding="utf-8"))
for pin in d["pins"]:
    raw=(root/pin["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==pin["sha"],pin["path"]
idx=json.loads((root/"study/data/traveller-xuanwu-audience-2725-r1.json").read_text(encoding="utf-8"))
pat=re.compile(r"^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]\s+(?:[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}\s*){12}$")
table={}; n=0
for pin in idx["tanyuan_pins"]:
    for raw in (root/pin["path"]).read_text(encoding="utf-8").splitlines():
        line=raw.strip()
        if not pat.fullmatch(line):continue
        day,*a=line.split();n+=1
        if day in table:assert table[day]==a
        table[day]=a
m=d["model"];G=m["G"];B=m["B"];L=m["L"]
assert n==83 and len(table)==60
ding=[]; water=[]; any_ding=0; counts=Counter(); wd=Counter()
for i in range(60):
    g,b=i%10,i%12;day=G[g]+B[b];di=B[(b-g+3)%12]
    assert B.index(di)%2==1
    for D in range(12):
        tr=table[day][(L[g]+D)%12][1:]
        a=tr[0]==di; w=set(tr)==set("申子辰") and len(tr)==3
        id=day+"D"+str(D)
        if a:ding.append(id)
        any_ding+=di in tr
        if w:water.append([id,tr,di]);wd[str(D)]+=1
        assert not (w and di in tr)
        counts["both" if a and w else "ding_only" if a else "water_only" if w else "neither"]+=1
assert ding==m["ding_initial"] and water==m["water_rows"]
assert any_ding==166==m["ding_any_count"]
assert dict(wd)==m["water_delta"]=={"4":13,"8":15}
assert sum(counts.values())==720 and {k:counts[k] for k in m["counts"]}==m["counts"]
assert len(d["sources"]["images"])==9
print("PASS: 720 pinned reference keys, 60 initial Ding, 28 water groups, zero intersection; no weather efficacy claim")
