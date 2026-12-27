"""Reproduce three bounded comparisons. No prediction or production imports."""
from pathlib import Path
import runpy

folder = Path(__file__).resolve().parent
m = runpy.run_path(str(folder / "two-upper-2780-r1.py"))
B, G, E, K = m["B"], m["G"], m["ELEM"], m["OVER"]


def controls(day, ju):
    """Two readings of a repeated seat. Return all evidence before making a choice."""
    d = (1 - ju) % 12
    u, l, t, a = m["analyze"](day, d)
    pairs = [(top, m["HOME"].get(bot, bot)) for top, bot in zip(u, l, strict=True)]
    same = pairs[0] == pairs[3]
    assert same == (u[2] == m["HOME"][day[0]])
    def layer(suppress):
        def keep(seq):
            return "".join(dict.fromkeys(u[int(i)-1] for i in seq
                                         if not (suppress and same and i == "4")))
        return keep(t) or keep(a)
    yin_yang = G.index(day[0]) % 2
    raw = layer(False)
    matches = "".join(c for c in raw if B.index(c) % 2 == yin_yang)
    return u, l, t, a, same, raw, matches, layer(True)


def main():
    observed = {day: controls(day, j) for day, j in [("乙酉", 6), ("乙巳", 2), ("乙丑", 6)]}
    assert observed == {
        "乙酉": ("亥午辰亥", "乙亥酉辰", "24", "", True, "午亥", "亥", "午"),
        "乙巳": ("卯寅辰卯", "乙卯巳辰", "", "4", True, "卯", "卯", ""),
        "乙丑": ("亥午申卯", "乙亥丑申", "24", "", False, "午卯", "卯", "午卯"),
    }
    # Only test the cited remote-attack route for this single empty set.
    others = observed["乙巳"][0][1:]
    assert not any(K[E[x]] == E["乙"] for x in others)
    assert [x for x in others if K[E["乙"]] == E[x]] == ["辰"]
    for d, choices in [(7, ("亥午丑", "午丑申", "卯戌巳")), (11, ("辰卯寅", "卯寅丑"))]:
        assert all(m["chain"](q[0], d) == q for q in choices)
    assert (B.index("戌") - B.index("亥")) % 12 == 11
    # Exhaustively find all keys on which suppressing this role changes
    # the preferred direct branch set within the six Yi days.
    changed = set()
    for b in B[1::2]:
        for j in range(1, 13):
            *_, raw, _, trimmed = controls("乙"+b, j)
            if set(raw) != set(trimmed):
                changed.add(("乙"+b, j))
    assert changed == {("乙酉", 6), ("乙巳", 2)}
    print("PASS: two affected Yi keys among 72. Yichou 6 retains both.")
    print("Observed positions and test assumptions:", observed)


if __name__ == "__main__":
    main()
