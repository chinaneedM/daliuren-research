"""Check all 20 upper-only keys. Keep legends apart from the choice of first."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"


def pinned(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)


def main():
    m = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
    paired = pinned(DATA / "two-upper-2780-r1.json",
                    "572fd278f48354ef712153bc7317523c7012235a6cfc9cf35b193b47e068a3e3")
    src = pinned(DATA / "first-fourth-2779-r1.json", paired["selection_sha256"])
    choices = {(x["day"], x["d"]): x for x in src["rows"]
               if x["upper_attack"] and not x["thief"]}
    single = json.loads((DATA / "single-upper-2781-r1.json").read_bytes())["rows"]
    assert len(single) == 13 and len(paired["rows"]) == 7 and len(choices) == 20
    excluded, doubled, wrong, no_match = set(), set(), {}, set()
    stats = Counter()
    for size, group in [(1, single), (2, paired["rows"])]:
        for x in group:
            day, d = x["day"], (1-x["ju"]) % 12
            a = choices.pop((day, d))
            u, l, thief, att = m["analyze"](day, d)
            assert (u, l) == (x["upper"], x["lower"]) and u[0] == u[3]
            assert not thief and a["upper_attack"] == att
            cand = "".join(dict.fromkeys(u[int(k)-1] for k in att))
            assert cand == a["priority"] and len(cand) == size
            f, seat = x["pair"]
            assert f in cand and f == x["diagram"][0] and x["diagram"] == a["table"]
            if seat == "?":
                assert day == "癸丑"
            else:
                assert m["shift"](seat, d) == f
            if size == 1:
                assert f == cand and x["diagram"] == a["model_2524"]
                if len(att) > 1:
                    assert att == "14"
                    doubled.add(day)
                if not a["comparable"]:
                    no_match.add(day)
                if not a["lesson_matches"]:
                    excluded.add(day)
                if d in (0, 6):
                    assert (day, d, x["heading"], x["diagram"]) in {
                        ("癸丑", 0, "伏吟", "丑戌未"), ("癸未", 6, "返吟", "未丑未")}
                else:
                    assert x["heading"] == "元首"
            if d not in (0, 6):
                assert m["chain"](f, d) == x["diagram"]
            actual = m["generals"](day[0], d, f)
            if x["generals"] == "??":
                assert day == "辛亥" and x["undivided"] * 2 == actual == "常常"
                stats["undivided"] += 1
            elif x["generals"] != actual:
                wrong[day] = x["generals"], actual
            else:
                stats["both"] += 1
    assert not choices
    assert excluded == {"戊午"} and doubled == {"庚戌", "壬子"}
    assert no_match == {"丙申", "壬寅", "丙午", "辛亥", "戊午"}
    assert wrong == {"壬寅": ("贵朱", "贵阴")}
    assert stats == {"both": 18, "undivided": 1}
    assert m["generals"]("壬", 9, "巳") == "贵阴"
    assert m["generals"]("壬", 9, "卯") == "朱贵"
    print("PASS: 13+7 = 20. Two duplicate attacks, five single nonmatches.")
    print("General pairs:", dict(stats), wrong)


if __name__ == "__main__":
    main()
