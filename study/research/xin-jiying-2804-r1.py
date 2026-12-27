"""Match the general names before comparing the interlinear commentary."""
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/xin-jiying-2804-r1.json"
X = runpy.run_path(str(HERE / "xin-eleven-2803-r1.py"))
M = X["M"]
PLATES = [
    ("辛未", 5997, 5998, "弹射", "寅辰午", ["常贵", "阴朱", "贵勾"]),
    ("辛巳", 5999, 5835, "弹射", "寅辰午", ["常贵", "阴朱", "贵勾"]),
    ("辛卯", 5992, 5993, "蒿矢", "巳未酉", ["后合", "蛇青", "合虎"]),
    ("辛亥", 6000, 6001, "知一", "丑卯巳", ["虎后", "玄蛇", "后合"]),
    ("辛酉", 6002, 5869, "元首", "丑卯巳", ["虎后", "玄蛇", "后合"])]


def replay():
    previous = {r["day"]: r for r in X["replay"]()["rows"]}
    out = []
    for day, wid, cont, heading, trip, pairs in PLATES:
        row = previous.pop(day)
        assert row["triple"] == trip and row["regular"] == pairs
        night = X["fit"]([(b, p[1]) for b, p in zip(trip, pairs, strict=True)])
        assert night == ["寅顺"]
        assert X["fit"]([(b, p[0]) for b, p in zip(trip, pairs, strict=True)]) == ["午顺"]
        out.append(dict(day=day, diagram=wid, gloss=cont, heading=heading,
                        triple=trip, ink=pairs, attacks=row["direct_attacks"], inferred=night))
    assert list(previous) == ["辛丑"]
    assert out[-2]["attacks"] == "34" and out[-1]["attacks"] == "4"
    # Do not expand the small uncertain glyph at 未. Only the left names enter the fit.
    taipei = ["后六", "□青", "六白"]
    left = [p.translate(X["NORM"])[1] for p in taipei]
    assert X["fit"](list(zip("巳未酉", left, strict=True))) == ["寅顺"]
    assert left == [p[1] for p in out[2]["ink"]]
    assert all(a != b for a, b in zip(left, X["replay"]()["xinmao_night_reverse_predictions"],
                                      strict=True))
    # The quotations have independent scopes. An unqualified 天 is not a night marker.
    words = [{"witness": 5993, "word": "夜將"}, {"witness": 6004, "word": "天將"}]
    assert [x["word"].startswith("夜") for x in words] == [True, False]
    return dict(blue=out, taipei=dict(day="辛卯", witnesses=[6003, 6004, 6005], ink=taipei,
                                      night_normalized=left), gloss=words, absent_in_blue="辛丑")


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 5 blue scans, 15 pairs / 1 parallel diagram / 2 distinct wordings")
