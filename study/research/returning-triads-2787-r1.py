"""Read the printed Ganshang key independently of the column's position on a scan."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/returning-triads-2787-r1.json"
m = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
base = runpy.run_path(str(HERE / "first-fourth-2779-r1.py"))
# PDF page, day, printed upper on stem + transmissions, label (script normalized).
# The last two isolates extend the comparison beyond D4 and D8.
PRINT = """
61 丁卯 卯未卯亥 元首
61 丁卯 亥亥卯未 改正涉害
62 癸酉 巳酉丑巳 涉害
62 癸酉 酉巳丑酉 元首
62 甲戌 午寅午戌 元首
63 甲戌 戌戌午寅 入始
64 己卯 卯未卯亥 见机
64 己卯 亥亥卯未 改正涉害
64 庚辰 子辰申子 元首
64 庚辰 辰子申辰 重审
66 丁亥 卯未卯亥 见机
66 丁亥 亥未亥卯 重审
68 癸巳 巳酉丑巳 涉害
68 癸巳 酉巳丑酉 元首
68 甲午 午寅午戌 元首
68 甲午 戌戌午寅 重审
69 己亥 卯未卯亥 见机
69 己亥 亥亥卯未 改正涉害
69 庚子 子辰申子 元首
69 庚子 辰子申辰 入始
70 癸卯 亥亥酉未 改正涉害
70 癸卯 巳酉丑巳 涉害
"""


def harm(x, d):
    path = {}
    for j in range(-d, 0):
        site = m["shift"](x, j)
        hit = "".join(y for y in site + m["G"] if m["HOME"].get(y, y) == site
                      and m["OVER"][m["ELEM"][y]] == m["ELEM"][x])
        if hit:
            path[site] = hit
    return path


def replay():
    web = base["witnessed"]()
    scope = {k for k, x in web.items() if k[1] in (4, 8) and len(set(x["expected_top"])) == 3}
    seen, wood, diff = set(), set(), set()
    rows = []
    for line in PRINT.strip().splitlines():
        page, day, cell, label = line.split()
        d = (m["B"].index(cell[0]) - m["B"].index(m["HOME"][day[0]])) % 12
        key = day, d
        assert key not in seen
        seen.add(key)
        u, l, t, a = m["analyze"](*key)
        w = web[key]
        assert w["lesson_match"] and (u[::-1], l[::-1]) == (w["observed_top"], w["observed_bottom"])
        assert u[0] == cell[0] and m["chain"](cell[1], d) == cell[1:]
        assert base["candidates"](u, l)[2].find(cell[1]) >= 0
        if key in scope:
            is14 = u[0] == u[3]
            assert is14 != (u[1] == u[2])
            assert cell[1:] == w["prior_model_trans"]
            if set(u) == set("亥卯未"):
                wood.add(key)
                assert w["observed_trans"] == m["chain"]("未", d)
            if cell[1:] != w["observed_trans"]:
                diff.add(key)
        rows.append(dict(day=day, d=d, ju=1+(-d)%12, upper=u, lower=l,
                         pdf=int(page), print_page=int(page)-27, label=label,
                         printed=cell[1:], table=w["observed_trans"],
                         model_2524=w["prior_model_trans"], in_scope=key in scope))
    assert len(scope) == 20 and seen == scope | {("癸卯", 10), ("癸卯", 4)}
    assert wood == {(g+b, d) for g in "丁己" for b in "卯亥" for d in (4, 8)}
    assert diff == {(day, 4) for day in ("丁卯", "己卯", "己亥")}
    assert sum(x["upper"][0] == x["upper"][3] for x in rows if x["in_scope"]) == 10
    assert "".join(m["generals"]("己", 4, x)[0] for x in "未亥卯") == "青蛇玄"
    paths = {str(d): {x: harm(x, d) for x in pair} for d, pair in [(4, "未亥"), (10, "丑亥")]}
    assert paths["4"] == {"未": {"卯": "卯", "辰": "乙"}, "亥": {"未": "未己", "戌": "戌"}}
    assert ["".join(p.values()) for p in paths["10"].values()] == ["卯乙", "丑辰戊未己戌"]
    modes = {}
    for start in (True, False):
        for mode in ("all", "branches", "sites"):
            def count(x):
                hits = [s for site, s in paths["4"][x].items()
                        if start or site != m["shift"](x, -4)]
                if mode == "sites":
                    return len(hits)
                return sum(mode == "all" or c in m["B"] for c in "".join(hits))
            modes[("include_" if start else "omit_") + mode] = [count(x) for x in "未亥"]
    assert [2, 1] not in modes.values() and modes["include_all"] == [2, 3]
    return dict(table_source={"id": "DLR-SRC-0016", "work": "六壬经纬", "layer": "卷二定式网络录表",
                              "url": "https://wap.bjoshop.com/library/detail.asp?id=392364",
                              "field": "observed_trans", "inputs": "SESSION-2524", "audit": "SESSION-2776"},
                rows=rows, harm_paths=paths, counts_wei_hai=modes)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 20 keyed cells + 2 controls / 8 wood / 3 changes / 6 uniform counting conventions")
