"""Count day x rotation keys before comparing witnesses. D8 research only."""
from collections import Counter
from pathlib import Path
import runpy

C = runpy.run_path(str(Path(__file__).with_name("cuiyan-full-2851-r1.py")))
Q = C["Q"]
advance = Q["advance"]
DAYS = Q["CYCLE"]
ORDER = "酉午卯子"
# Lists before the lunar dates. Retain literal positions, even when implausible.
EARLY = {"酉":"乙卯 丁卯 己卯 辛卯 癸卯 庚午 戊午 壬午",
         "午":"甲子 丙子 丁酉 己酉 庚子 壬子 癸酉 辛酉",
         "卯":"戊子 辛酉 己酉", "子":"丁卯 丁丑 丁酉 辛卯 丙午 己卯"}
SINGLE = dict(zip(ORDER, "午酉子卯"))
# Following the date groups, not an alternative transcription of EARLY.
LATE = {"午":"丁丑 丁亥 己卯 甲子 癸酉 丙子 己丑 丁酉 庚子 己酉 壬子 辛酉",
        "酉":"乙卯 庚午 己卯 壬午 辛卯 癸卯 戊午 丁卯",
        "子":"己卯 丁卯 丁丑 己丑 辛卯 丁酉 丙子",
        "卯":"戊子 己酉 辛酉 癸酉 乙酉 丁酉"}
NAMED = dict(zip(ORDER, ("午","酉","酉","卯酉")))
# NLC A01458, image 45. Autumn ends in what looks like 己卯.
MS = {"酉":"丁卯 庚午 壬午 己卯 辛卯 癸卯 乙卯 戊午",
      "午":"甲子 癸酉 丙子 丁酉 庚子 己酉 壬子 辛酉 丁丑 丁亥 己丑 庚子 壬子",
      "卯":"戊子 辛酉 己卯", "子":"丁卯 丁丑 丁酉 己卯 己丑 辛卯 丙午"}
BOTH = dict(zip(ORDER, ("子午","卯酉","子午","卯酉")))


def tables():
    short, fifth = C["H"]["L"]["combine"](Q["read"]("tanyuan-full-table-2847-r1.json")["rows"])
    cui = C["combine"](Q["read"]("cuiyan-full-2851-r1.json")["cells"])
    return [{k:v[0] for k,v in t.items()} for t in (short,fifth)] + [cui]


def below(top, j):
    if j not in range(1,13) or top not in Q["BRANCHES"]:
        raise ValueError("bad rotation or upper branch")
    return advance(top,j-1)


def groups(table, directions=BOTH, check_dipper=True):
    """Select by transmission, upper/lower pairing and ground of 辰 separately."""
    out = {b:[] for b in ORDER}
    for j in range(1,13):
        for day in DAYS:
            first = table[day+str(j)][0]
            if check_dipper and below("辰",j) not in "丑未":
                continue
            if first == "□":
                raise ValueError("missing first transmission")
            if first in out and below(first,j) in directions[first]:
                out[first].append((day,j))
    return out


def compare(words, rows, distinct=False):
    """Return listed, matched, surplus words, unlisted keys projected to days."""
    out = {}
    for b in ORDER:
        given = Counter(words[b].split())
        assert all(x in DAYS for x in given)
        pool = Counter(d for d,j in rows[b])
        if distinct:
            pool = Counter(pool.keys())
        out[b] = (sum(given.values()),sum((given & pool).values()),
                  list((given-pool).elements()),list((pool-given).elements()))
    return out


def replay():
    return {r["key"]:C["H"]["transmission"](r)[1] for r in Q["all_choices"]()}


def checks():
    t = tables()
    ref = groups(t[0])
    calc = replay()
    assert all(groups(s) == ref for s in t[1:]+[calc])
    return {"early":compare(EARLY,groups(t[0],SINGLE)), "ms":compare(MS,ref),
            "named":compare(LATE,groups(t[0],NAMED)),
            "no_dipper":compare(LATE,groups(t[0],NAMED,False)),
            "both":compare(LATE,ref,True)}


if __name__ == "__main__":
    t = tables()[0]
    for b, rows in groups(t).items():
        print(b,[(d,j,below(b,j),t[d+str(j)]) for d,j in rows])
    for name, result in checks().items():
        print(name, result)
