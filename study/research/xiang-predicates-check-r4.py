"""Replay interpretive alternatives. Charts are historical table entries, not outcomes."""
import json
import runpy
from pathlib import Path
from itertools import product

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "xiang-predicates-r4.json"


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def need(condition, label):
    if not condition:
        raise ValueError(label)


def shapes(s):
    codes = s["codes"]
    need(codes == {"旅": "001101", "離": "101101", "履": "110111", "夬": "111110"},
         "check bottom to top against the six lines")
    all_six = ["".join(row) for row in product("01", repeat=6)]
    high = [x for x in all_six if x[3:] == "101"]
    pair = [x for x in high if x[1:4] == "011"]
    double = [x for x in high if x[:3] == "101"]
    need(len(high) == s["upper_li"] == 8, "upper trigram")
    need(pair == s["upper_li_and_inner_xun"] == [codes["旅"], codes["離"]], "mutual Xun")
    need(double == s["doubled_li"] == [codes["離"]] and set(double) <= set(pair), "redundancy")
    lu = codes["履"]
    need((lu[1:4], lu[2:5], lu[3:] + lu[:3]) == ("101", "011", codes["夬"]), "positions")
    return [len(high), len(pair), len(double)]


def tables(c):
    previous = runpy.run_path(str(HERE / "daquan-charts-2852-r1.py"))
    q, read = previous["Q"], previous["read"]
    # Retain the strict assignment only. Do not resolve holes from the comparison books.
    rows = read("daquan-charts-2852-r1.json")["plates"]
    books = {b: {k: r[0] for k, r in previous["expand"](b, rows[b]).items()} for b in "KTD"}
    books["F"] = previous["K"]["combine"](read("cuiyan-full-2851-r1.json")["cells"])
    need(list(books) == c["plate_order"], "plate order")
    B = q["BRANCHES"]
    offset = (B.index("卯") - B.index("申")) % 12
    need(c["offset"] == offset == 7 and c["initial"] == "卯", "direction")
    need(c["direction"] == "天盘卯加地盘申", "orientation")
    for shift, start, key in [(offset, "申", "chain"), (6, "酉", "control")]:
        chain = "".join(B[(B.index(start) + n*shift) % 12] for n in (1, 2, 3))
        need(c[key] == chain, "conditional chain")
    days = q["CYCLE"]
    direct = [day for day in days if set(q["analyze"](day+"6")["raw"]) == {"卯"}
              and q["analyze"](day+"6")["layer"] == "贼"]
    need(direct == c["direct_days"], "sole distinct thief")
    need(q["analyze"]("丁丑6")["lessons"] == ["寅丁", "酉寅", "申丑", "卯申"], "sample")
    need(q["analyze"]("癸丑6")["raw"] == "卯卯", "repeat")
    need(q["analyze"]("庚午6")["eligible"] == "戌", "not sufficient")
    targets = {}
    for suffix, result in [("6", c["chain"]), ("7", c["control"])]:
        bad = []
        for book, chart in books.items():
            values = {d: chart[d+suffix] for d in days}
            bad.append(sum(previous["kind"](v) != "三支" for v in values.values()))
            hits = [d for d, v in values.items() if v.startswith("卯")]
            need(all(values[d] == result for d in hits), "unexpected transmission")
            targets[book+suffix] = hits
            if suffix == "6":
                need(hits == c["plate_days"] and set(direct) < set(hits), "table coverage")
        need(bad == c["unreadable"][suffix], "missing table cells")
    common = set(targets["F7"])
    need(len(common) == 10 and all(set(targets[k+"7"]) == common for k in "TD"), "control")
    need(set(targets["K7"]) == common | {"乙巳"}, "control exception")
    need(c["exception"] == {"乙巳7": [v["乙巳7"] for v in books.values()]}, "exception")
    lists = c["lists"]
    first = set(lists["six"]) | {lists["example"]}
    need(len(lists["six"]) == len(lists["seven"]) == 9, "day list")
    need(first - set(targets["K6"]) == {"辛巳"} and set(targets["K6"]) - first == {"癸卯"},
         "unresolved day mismatch")
    need(all(v["辛巳6"] == "未寅酉" and v["辛丑6"] == "卯戌巳" for v in books.values()),
         "separate the witness and the rule")
    need(common - set(lists["seven"]) == {"癸酉"} and not set(lists["seven"]) - common,
         "seven list")
    need(lists["special"] == "卯酉子" != c["control"], "special ending")
    need(set(targets["K6"]) & {d for d in days if d[0] in "庚辛"} == {"辛丑"}, "metal day")
    stems = q["STEMS"]
    you = {s: stems[(2 * (i % 5) + 9) % 10] + "酉" for i, s in enumerate(stems)}
    need(c["hours"]["conditional_yous"] == {g: you[g] for g in "庚辛"} and
         c["hours"]["literal_xinyou_days"] == [g for g in stems if you[g] == "辛酉"], "hour")
    return len(direct), len(targets["K6"]), len(common)


def verify(data=None):
    d = load() if data is None else data
    rows = d["predicates"]
    need([x["id"] for x in rows] == [f"P{i}" for i in range(1, 26)], "index")
    need(all(r["source"] in d["sources"] and r["subject"] and r["object"] and r["anchor"]
             for r in rows), "unlocated")
    need(set("觀取立設繫效") == {s[0] for s in d["sounds"]} <= {r["verb"] for r in rows}, "verbs")
    need([rows[i]["object"] for i in (2, 3, 12, 23)] == ["物象","卦之象","象","卦"], "referents")
    need([x["subject"] for x in rows if x["verb"] == "效"] == ["圣人", "爻"], "agent")
    need([x["context"] for x in rows if x["verb"] == "取"] == ["身","物","离","此"], "source")
    need(rows[-1]["anchor"] == "蓋取諸此也", "quotation")
    need({a[2] for a in d["net"] if a[0] == "丁"} ==
         {"两目相承","边实中虚","中虚"}, "joint readings")
    need(d["boat"]["join"] == "或" and d["boat"]["alternatives"] ==
         [["遁", "壬癸"], ["加", "亥子"]], "boat")
    return {"rows": len(rows), "shapes": shapes(d["shape"]), "cart": tables(d["cart"])}


if __name__ == "__main__":
    print(verify())
