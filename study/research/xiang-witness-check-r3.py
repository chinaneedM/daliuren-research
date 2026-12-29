"""Textual contrasts, never a forecasting engine."""
import json
from itertools import combinations, product
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name="xiang-witness-r3.json"):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def distinguish():
    # Only one white foot or none. These are explicit-feature readings.
    feet = ["无", "左后", "右后", "左前", "右前"]
    vectors = {(foot, raised): ("后" in foot, "左" in foot, foot == "左后", raised)
               for foot, raised in product(feet, (False, True))}
    # Every pair of proposed readings must differ on at least one input.
    def separates(cases):
        return len(set(zip(*(vectors[case] for case in cases)))) == 4

    for size in range(1, len(vectors) + 1):
        solutions = [cases for cases in combinations(vectors, size) if separates(cases)]
        if solutions:
            return size, solutions
    raise ValueError("indistinguishable readings")


def verify(d=None):
    d = read() if d is None else d
    src = d["sources"]
    check(all(v["url"].startswith("https://") and v["locator"] and v["grade"]
              for v in src.values()), "unlocated")
    old = read("xiang-semantic-evidence-r1.json")
    check(src["G"]["title"] == "大六壬苗公射覆鬼撮腳" and
          src["G"]["parallel"] == old["sources"]["sd"]["url"] and
          "鬼撮腳" in old["errata_r3"]["sd"], "wrong work")
    check(src["J"]["title"] == src["M"]["title"] == "大六壬苗公鬼撮脚" and
          src["J"]["container"] != src["M"]["container"], "container")
    check(src["D"]["grade"] == "PAGE_IMAGE" and
          all(src[x]["grade"] == "TRANSCRIPTION" for x in "JM"), "grade")
    expected = {
        ("G", "丑卯", "正文"): ("春夏", "雷雨", None),
        ("G", "丑卯", "一云"): ("旁接春夏句", "先雨後雷", "雨→雷"),
        ("G", "卯丑", "正文"): ("承接未决", "先雨後雷", "雨→雷"),
        ("D", "丑卯", "双行小字"): ("未明", "雨後雷", "雨→雷"),
        ("D", "卯丑", "双行小字"): ("未明", "雷後雨", "雷→雨"),
    }
    for s in "JM":
        expected[s, "丑卯", "正文"] = ("春夏", "雨雷", None)
        expected[s, "卯丑", "正文"] = ("承接未决", "先雷後雨", "雷→雨")
    rows = d["weather"]
    actual = {(r["source"], r["upper"] + r["lower"], r["layer"]):
              (r["condition"], r["wording"], r["order"]) for r in rows}
    check(len(actual) == len(rows) and actual == expected, "weather contrast lost")
    terms = d["same_volume"][-1]
    check(terms["reference"] is None and terms["terms"] ==
          ["加辰", "加同類", "見水船", "見土車"], "unsupported reference")
    check([x[:2] for x in d["horse"]] ==
          [["K", "后足白"], ["W", "左足白"], ["Y", "后左足白"], ["C", "悬足"]], "horse")
    check(sorted(d["dragon"]) == sorted([
        ["K", 10, "八兽", "龍"], ["K", 12, "广象", "龍"],
        ["V", 877, "八兽", "龍"], ["V", 881, "广象", "駹"]]), "wrong dragon locus")
    minimum, solutions = distinguish()
    check(minimum == 2 and (("右后", True), ("左前", True)) in solutions, "separation")
    check({tuple(x) for x in d["readings"]} == {
        ("H", "简五罚前", "型", "刑"), ("H", "简二十四于中前", "型", "形"),
        ("B", "简一仁句", "型", "形"), ("S", "仁句", "刑", "形"),
        ("Z", "简一异解", "型", "型范")}, "normalized script")
    check(d["sounds"]["型"] is None, "unsupported reconstruction")
    return {"weather_rows": len(rows), "no_order": sum(r["order"] is None for r in rows),
            "min_horse_probes": minimum, "minimal_sets": len(solutions)}


if __name__ == "__main__":
    print(verify())
