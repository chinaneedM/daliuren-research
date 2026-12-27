"""Cross-reference the initial seat with the triple, lesson position and general pair."""
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data/initial-seat-2794-r1.json"
M = runpy.run_path(str(HERE / "two-upper-2780-r1.py"))
B = M["B"]


def replay():
    scans = json.loads((DATA.parent / "licheng-triads-2789-r1.json").read_bytes())["rows"]
    prior = {(r["day"], r["ju"]): r for r in scans}
    # None means no literal X加Y encoded. Labels describe readings, not corrected seats.
    notes = [
        ("丁卯", 5, 733, 772, 5882, "未卯亥", "卯", "常阴", "4"),
        ("丁卯", 9, 733, 832, 5730, "未亥卯", "卯", "勾朱", "3"),
        ("己卯", 5, 736, 204, 5852, "未卯亥", "亥", "虎后", "4"),
        ("丁亥", 5, 737, 695, 5807, "未卯亥", "亥", "常阴", "3"),
        ("乙丑", 9, 733, 468, 5798, "酉丑巳", "巳", "合蛇", "4"),
        ("癸酉", 9, 734, 987, 5652, "酉丑巳", "日", "勾空", "2"),
        ("癸巳", 9, 738, 936, 5883, "酉丑巳", "巳", "勾空", "23"),
        ("癸酉", 5, 734, 914, 5766, "巳丑酉", None, None, "23")]
    rows = []
    for day, j, volume, line, wit, diagram, word, pair, seats in notes:
        witness = f"DLR-WIT-{wit}"
        if (day, j) in prior:
            p = prior[day, j]
            assert (p["diagram"], p["witness"]) == (diagram, witness)
            reading = p["reading"]
        else:
            assert (day, j, wit) == ("乙丑", 9, 5798)
            reading = "下栏图文对读"
        d = (1-j) % 12
        u, l, t, a = M["analyze"](day, d)
        f = diagram[0]
        assert M["chain"](f, d) == diagram
        under = M["shift"](f, -d)
        assert seats == "".join(str(i+1) for i in range(4) if u[i] == f)
        assert all(l[int(i)-1] == under and i in (t or a) for i in seats)
        possible = []
        if pair:
            possible = [x for x in range(12) if M["generals"](day[0], x, f) == pair]
            assert d in possible
        rows.append(dict(day=day, ju=j, d=d, upper=u, lower=l, thief=t, attack=a, seats=seats,
                         first_over=under, literal_after_jia=word, general_pair=pair,
                         compatible_shifts=possible, volume=volume, line=line, witness=witness,
                         triple=diagram, reading=reading))
    assert [x["first_over"] for x in rows] == list("亥卯亥亥巳巳巳酉")
    assert [(r["day"], r["ju"]) for r in rows
            if r["literal_after_jia"] and r["literal_after_jia"] != r["first_over"]] == [
        ("丁卯", 5), ("癸酉", 9)]
    assert set(rows[0]["compatible_shifts"]).isdisjoint(rows[1]["compatible_shifts"])
    assert M["shift"](M["HOME"]["癸"], 4) == "巳" and M["shift"]("巳", 4) == "酉"
    charts = []
    for i, wit, anchors, diagram, note in [
            (0, 5904, "卯亥", "未卯亥", "一下剋下"), (7, 5906, "酉巳", "巳丑酉", "一上剋下"),
            (5, 5908, "巳丑", "酉丑巳", "二下剋上")]:
        row = rows[i]
        assert row["upper"][::2] == anchors and row["triple"] == diagram
        charts.append(dict(day=row["day"], ju=row["ju"], witness=f"DLR-WIT-{wit}",
                           continuation=f"DLR-WIT-{wit+1}", anchors=anchors, triple=diagram,
                           caption_reading=note))
    assert not rows[0]["thief"] and rows[0]["attack"] == "4"
    assert not rows[7]["thief"] and rows[7]["attack"] == "23"
    assert rows[5]["thief"] == "12" and rows[6]["thief"] == "123"
    return dict(licheng=rows, jiying=charts)


if __name__ == "__main__":
    assert replay() == json.loads(DATA.read_bytes())
    print("PASS 8 seat controls / 7 day-night pairs / 3 manuscript parallels / 2 retained disputes")
