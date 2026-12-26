"""Verify pinned edition-index artifact. Does not validate original manuscript or predictions."""
import hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "study/data/cuiyan-edition-structure-2746-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw = (ROOT / p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\\0".replace("\\0", "\0").encode() + raw).hexdigest() == p["sha"], p["path"]
s, m = d["s_rows"], d["m_rows"]
assert len(s) == 95 and len(m) == 61
n = {}
for row in s:
    _, nid, first, last, linked, day, D, *_ = row
    assert 0 <= D < 12 and first <= last
    if nid in n:
        assert n[nid][:2] == (first, last)
    n[nid] = (first, last, bool(linked) or (nid in n and n[nid][2]))
assert len(n) == 94 and sum(v[2] for v in n.values()) == 88
assert [k for k,v in n.items() if not v[2]] == d["summary"]["S_unlinked"]
r = sorted([(k,*v[:2]) for k,v in n.items()], key=lambda x:x[1])
assert r[0][1] == 36 and r[-1][2] == 1280
ov = [[p[0],q[0],q[1],p[2]] for p,q in zip(r,r[1:]) if q[1] <= p[2]]
assert ov == d["S_shared_boundary_lines"] and len(ov) == 6 and all(v[2] == v[3] for v in ov)
sg = {f"{x[5]}D{x[6]}" for x in s}
mg = {f"{x[1]}D{x[2]}" for x in m}
mv = {f"{x[1]}D{x[4]}" for x in m}
assert (len(sg),len(mg),len(mv)) == (87,59,59)
assert sorted(sg & mg) == d["summary"]["Q_S_cross_geometry_overlap"]
assert sorted(sg & mv) == d["summary"]["S_candidate_cross_geometry_overlap"]
assert [x["Q"] for x in d["Q_mapping"]] == list(range(1,15))
assert len(d["source_slots"]) == 6
print("PASS: pinned blobs, dual-corpus index, six shared boundary lines; no original-manuscript/prediction claim")
