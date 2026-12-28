"""Research-only finite countermodels and lexical evidence index checks."""
from pathlib import Path
import json
import runpy
from itertools import product

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data" / "xiang-analogy-evidence-r2.json"

def verify(data=None):
    data = data or json.loads(PATH.read_text(encoding="utf-8"))
    rows = data["rows"]
    assert len(rows) == len({r["id"] for r in rows}) == 27
    assert len(data["sources"]) == 19
    assert all(r["source"] in data["sources"] and r["limit"] for r in rows)
    assert len(data["phonology"]) == 7
    assert all(p["scope"] == "MEDIEVAL_RIME_BOOK_NOT_PREQIN_PRONUNCIATION" for p in data["phonology"])
    f = data["formal_checks"]
    cells = f["horse_cells"]
    assert {(r["white_hind_left_foot"],r["lifted_foot"]) for r in cells} == set(product((False,True),repeat=2))
    for r in cells:
        a,b = r["white_hind_left_foot"],r["lifted_foot"]
        assert (r["white_reading"],r["motion_reading"]) == (a,b)
        assert r["comparison"] == ("AGREE" if a==b else "DISTINGUISH")
    distinct = sum(r["comparison"]=="DISTINGUISH" for r in cells)
    assert distinct == 2
    a,b,c = (set(f["feature_objects"][k]) for k in "ABC")
    assert a & b and b & c and not (a & c)
    assert f["feature_chain"] == {"ab":sorted(a & b),"bc":sorted(b & c),"ac":sorted(a & c)}
    t = {r["id"]:r for r in f["relation_tests"]}
    assert set(t)=={"SUBCLASS","MATERIAL","SIMILARITY_CHAIN","NAME_IDENTITY"}
    assert all(r["premise"] for r in t.values())
    assert t["SUBCLASS"]["edge"][1]=="IS_A" and t["SUBCLASS"]["conclusion_entailed"]
    assert t["MATERIAL"]["edge"][1]=="MADE_OF" and not t["MATERIAL"]["conclusion_entailed"]
    assert not t["SIMILARITY_CHAIN"]["conclusion_entailed"]
    assert not t["NAME_IDENTITY"]["conclusion_entailed"]
    prior = runpy.run_path(str(ROOT/"research"/"xiang-semantic-check-r1.py"))["verify"]()
    assert f["prior_r1_replay"] == {"rows":prior["curated_rows"],"sources":prior["sources"],"agree":prior["agree"],"conflict":prior["conflict"],"food_candidates":prior["remaining_food_candidates"]}
    return {"rows":len(rows),"source_keys":len(data["sources"]),"distinct_horse_cells":distinct,"nontransitive_example":True,"prior_r1_rows":prior["curated_rows"]}

if __name__ == "__main__":
    print(verify())
