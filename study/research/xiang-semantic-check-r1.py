"""Research-only replay of curated semantic records and logical counterexamples."""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "data" / "xiang-semantic-evidence-r1.json"

def verify(data=None):
    data = data or json.loads(PATH.read_text(encoding="utf-8"))
    rows = data["rows"]
    assert len(rows) == 30
    assert len({r["id"] for r in rows}) == len(rows)
    assert all(r["source"] in data["sources"] and r["locator"] and r["role"] for r in rows)
    f = data["formal_checks"]
    cells = f["season_period"]
    assert {(r["season"],r["period"]) for r in cells} == {(s,p) for s in ("春夏","秋冬") for p in ("旦","暮")}
    for r in cells:
        a = "龙" if r["season"] == "春夏" else "鱼"
        b = "龙" if r["period"] == "旦" else "鱼"
        assert r["season_rule"] == a and r["period_rule"] == b
        assert set(r["intersection"]) == ({a} & {b})
        assert set(r["union"]) == ({a} | {b})
        assert r["status"] == ("AGREE" if a == b else "CONFLICT_UNRESOLVED")
    assert sum(r["status"] == "AGREE" for r in cells) == 2
    food = f["food_filter"]
    assert [x["name"] for x in food["candidates"] if x["in_defined_menu_domain"]] == food["remaining"]
    assert len(food["remaining"]) > 1 and food["selection"] == "UNDERDETERMINED"
    order = {(r["source"],r["upper"],r["lower"]): r["reported_order"] for r in f["ordered_variants"]}
    assert order["dlr","丑","卯"] != order["dlr","卯","丑"]
    assert order["dlr","卯","丑"] != order["sd","卯","丑"]
    assert order["dlr","卯","丑"] == order["jk","卯","丑"]
    return {"curated_rows": len(rows), "sources": len(data["sources"]), "agree": 2,
            "conflict": 2, "remaining_food_candidates": len(food["remaining"]),
            "opposed_order_readings": True}

if __name__ == "__main__":
    print(verify())
