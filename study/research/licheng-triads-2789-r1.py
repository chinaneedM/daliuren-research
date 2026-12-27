"""Independent manual readings, compared by day/ju rather than by page order."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
m = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
base = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))


def missing(upper, order):
    seen = set()
    for index in order:
        x = upper[int(index)-1]
        if x in seen:
            return "阳" if index in "13" else "阴"
        seen.add(x)
    return None


def main():
    panels = json.loads((DATA / "licheng-triads-2789-r1.json").read_bytes())
    prior = json.loads((DATA / "returning-triads-2787-r1.json").read_bytes())
    assert [panels[name] for name in ("licheng", "jingwei", "tanyuan")] == [
        "DLR-SRC-0027", "DLR-SRC-0016", "DLR-SRC-0024"]
    assert panels["jingwei"] == prior["table_source"]["id"]
    web = base["witnessed"]()
    printed = {(r["day"], r["ju"]): r for r in prior["rows"]}
    rows = {(r["day"], r["ju"]): r for r in panels["rows"]}
    assert len(rows) == len(panels["rows"]) == len(printed) == 22 and rows.keys() == printed.keys()
    assert len({r["witness"] for r in rows.values()}) == len({r["url"] for r in rows.values()}) == 22
    scope, different, titled, uncertain = set(), set(), set(), set()
    for key, row in rows.items():
        day, ju = key
        d = (1-ju) % 12
        u, l, t, a = m["analyze"](day, d)
        x = printed[key]
        url = ("https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_"
               f"{row['volume']}_(1700-1725).djvu/{row['page']}")
        assert url == row["url"] and row["heading"] in ("不備", "陽不備", "未见不備")
        assert row["reading"] in ("可读", "暂读")
        assert x["d"] == d and u == x["upper"]
        if d in (4, 8) and len(set(u)) == 3:
            scope.add(key)
        assert (key in scope) == x["in_scope"]
        if row["heading"] != "未见不備":
            titled.add(key)
        if row["reading"] == "暂读":
            uncertain.add(key)
        if row["diagram"] != x["printed"]:
            different.add(key)
        assert row["diagram"] == web[day, d]["observed_trans"] == x["table"]
        assert row["diagram"] == m["chain"](row["diagram"][0], d)
    assert uncertain == {("癸巳", 9)}
    assert len(scope) == 20 and len(scope - uncertain) == 19
    assert scope - titled == {("甲午", 9)}
    assert rows.keys() - titled == {("甲午", 9), ("癸卯", 9)}
    assert different == {("丁卯", 9), ("己卯", 9), ("己亥", 9), ("癸卯", 3)}
    assert len((scope - uncertain) - different) == 16 and len(scope - different) == 17
    assert {k for k, r in rows.items() if r["heading"] == "陽不備"} == {("癸酉", 5)}
    # Cross-text probes. A reading compatible with an order does not prove its use.
    for day, ju, fixed, branch_first in [("癸酉", 5, "阳", "阴"), ("癸酉", 9, "阴", "阳"),
                                         ("癸卯", 3, "阴", "阳")]:
        u = printed[day, ju]["upper"]
        assert (missing(u, "1234"), missing(u, "3412")) == (fixed, branch_first)
    u, l, _, _ = m["analyze"]("丁卯", 8)
    assert (u, l) == ("卯亥亥未", "丁卯卯亥")
    assert m["shift"]("亥", 8) == "未" and m["shift"]("卯", 8) == "亥"
    assert m["shift"]("卯", 4) == "未" and rows["丁卯", 9]["diagram"] == "未亥卯"
    print("PASS 22 diagrams / 20 main, 19 clear / 19 titles / 3 vs 4 differences by scope")


if __name__ == "__main__":
    main()
