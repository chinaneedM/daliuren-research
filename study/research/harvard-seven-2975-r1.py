"""D8. Compare the large labels in Harvard v.11, images 35–38 with old readings."""
import itertools
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A = runpy.run_path(str(ROOT / "five-change-appendix-2899-r1.py"))
Z, S = A["B"], A["S"]
# Transcription of large text, independent of the appendix and its model.
HV = ("子午申寅辰", "丑酉巳未卯", "寅申戌辰午", "卯未巳亥酉",
      "辰午戌申子", "巳亥未酉丑", "午寅戌子申")


def sky(rows):
    return tuple(A["shift"](row, -t) for t, row in enumerate(rows))


def mismatch(rows, other=HV):
    return tuple((Z[t], j, x, y) for t, (r, s) in enumerate(zip(rows, other, strict=True))
                 for j, (x, y) in enumerate(zip(r, s, strict=True), 1) if x != y)


def alternatives():
    old = A["read"]("seven-body-2897-r1.json")["rows"]
    appendix = A["read"]("five-change-appendix-2899-r1.json")["rows"]
    assert [r["hour"] for r in old] == [r["hour"] for r in appendix] == list(Z[:7])
    for key in ("prose", "diagram"):
        yield key, tuple(r[key] for r in old)
    yield "appendix", tuple(A["shift"](r["appendix_heaven"], t) for t, r in enumerate(appendix))
    # Use the first occurrence in the table; for 甲起 this is 子, never 戌.
    yield "M", tuple(A["shift"]("".join(x[0] for x in A["sequence"](0,t)[2]), t)
                     for t in range(7))


def candidates(order):
    if sorted(order) != [2, 4, 6, 8]:
        raise ValueError("need all four nonzero offsets")
    for t in range(7):
        used = [0]
        for _ in range(4):
            base = (used[-1] + t) % 10
            q = next(y for d in (0, *order)
                     if (y := A["origin"]((base + d) % 10)) not in used)
            used.append(q)
        yield A["shift"]("".join(Z[-o % 10] for o in used), t)


def scores():
    for order in itertools.permutations((2,4,6,8)):
        diff = mismatch(candidates(order))
        yield (len(diff), len({d[0] for d in diff}), order)


if __name__ == "__main__":
    print("heaven", *sky(HV))
    for k, rows in alternatives():
        print(k, mismatch(rows))
    print(sorted(scores()))
