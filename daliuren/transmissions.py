"""Nine-gate transmissions under a named Jinzhen research ruleset.

Source: DLR-SRC-0001 printed pp17-31,43-44, DLR-C1-R014..R026.
This is a version-bound calculation, not a universally settled tradition.
Unresolved initials have conditional projections, not selected transmissions.
"""
from dataclasses import dataclass
from .foundation import BRANCHES, STEM_LODGINGS, Plate, make_plate, build_four_lessons

RULESET = "JINZHEN_R1_STRICT_MENG_ZHONG_JI"
STEMS = tuple(STEM_LODGINGS)
ELEMENT = {symbol: element for element, symbols in (
    ("wood", "甲乙寅卯"), ("fire", "丙丁巳午"), ("earth", "戊己丑辰未戌"),
    ("metal", "庚辛申酉"), ("water", "壬癸亥子")
) for symbol in symbols}
OVERCOMES = {"wood": "earth", "earth": "water", "water": "fire",
             "fire": "metal", "metal": "wood"}
PUNISH_NEXT = dict(zip(BRANCHES, "卯戌巳子辰申午丑寅酉未亥"))
HORSE = {x: horse for group, horse in (
    ("申子辰", "寅"), ("寅午戌", "申"), ("巳酉丑", "亥"), ("亥卯未", "巳")
) for x in group}
SEASON_RANK = {x: rank for rank, group in enumerate(("寅巳申亥", "子午卯酉", "丑辰未戌")) for x in group}

def shift(branch: str, steps: int) -> str:
    return BRANCHES[(BRANCHES.index(branch) + steps) % 12]

def unique(values):
    return tuple(dict.fromkeys(values))

def overcomes(a: str, b: str) -> bool:
    return OVERCOMES[ELEMENT[a]] == ELEMENT[b]

def validate_day(stem: str, branch: str) -> None:
    if stem not in STEMS or branch not in BRANCHES or STEMS.index(stem) % 2 != BRANCHES.index(branch) % 2:
        raise ValueError("Expected a valid sexagenary day pillar")

@dataclass(frozen=True)
class Overcoming:
    lesson: int
    lower: str
    upper: str
    earth: str
    direction: str

@dataclass(frozen=True)
class TransmissionResult:
    ruleset: str
    gate: str
    status: str
    selected: tuple[str, str, str] | None
    conditional_projections: tuple[tuple[str, str, str], ...]
    source_count: int
    overcoming: tuple[Overcoming, ...]
    priority_initials: tuple[str, ...]
    parity_initials: tuple[str, ...]
    ranked_sources: tuple[tuple[int, str, str, int], ...]
    remote_upper: tuple[str, ...] | None
    remote_lower: tuple[str, ...] | None
    rule_ids: tuple[str, ...]
    issue_ids: tuple[str, ...]
    reason: str

def analyze_transmissions(day_stem: str, day_branch: str, plate: Plate, *,
                          ruleset: str = RULESET) -> TransmissionResult:
    """Resolve only when the documented profile supplies a selection rule.

    conditional_projections describe what each retained initial would imply;
    they are not an assertion that any such initial is correct.
    None in a remote field means that branch of the decision was not entered.
    """
    if ruleset != RULESET:
        raise ValueError("Unknown or not implemented transmission ruleset")
    validate_day(day_stem, day_branch)
    if plate != make_plate(plate.month_general, plate.chosen_hour):
        raise ValueError("Inconsistent plate offset")
    H, E = plate.heaven_on, plate.earth_under
    lessons = build_four_lessons(day_stem, day_branch, plate)
    U = tuple(x.upper_branch for x in lessons)
    count = len({x.source_earth_branch for x in lessons})
    clashes = tuple(Overcoming(x.number, x.lower_display, x.upper_branch,
                               x.source_earth_branch, direction)
                    for x in lessons
                    for direction in ("LOWER_OVERCOMES", "UPPER_OVERCOMES")
                    if (overcomes(x.lower_display, x.upper_branch) if direction == "LOWER_OVERCOMES"
                        else overcomes(x.upper_branch, x.lower_display)))
    lower = tuple(x for x in clashes if x.direction == "LOWER_OVERCOMES")
    upper = tuple(x for x in clashes if x.direction == "UPPER_OVERCOMES")
    pool = lower or upper
    priority = unique(x.upper for x in pool)
    odd = STEMS.index(day_stem) % 2
    parity = ()
    ranked = ()
    remote_upper = remote_lower = None
    used = ["DLR-C1-R014", "DLR-C1-R015"]
    def rule(n):
        used.append(f"DLR-C1-R{n:03d}")
    def ordinary(initial):
        return (initial, H(initial), H(H(initial)))
    def result(gate, selected=None, candidates=(), reason="", issues=()):
        return TransmissionResult(
            ruleset, gate, "RESOLVED_WITHIN_RULESET" if selected is not None else "UNRESOLVED",
            selected, tuple(ordinary(x) for x in candidates),
            count, clashes, priority, parity, ranked, remote_upper, remote_lower,
            tuple(used), tuple(issues), reason)
    if plate.offset == 0:
        rule(25)
        first = priority[0] if pool else (U[2] if odd else U[0])
        middle = PUNISH_NEXT[first]
        if middle == first:
            middle = U[2] if first == U[0] else U[0]
        last = PUNISH_NEXT[middle]
        if last == middle:
            last = shift(middle, 6)
        return result("FUYIN_WITH_OVERCOMING" if pool else "FUYIN_WITHOUT_OVERCOMING",
                      (first, middle, last), reason="Ordered punishment succession; self-punishment exceptions",
                      issues=("DLR-OPEN-0008", "DLR-OPEN-0009"))
    if plate.offset == 6:
        rule(26)
        if not pool:
            return result("FANYIN_WITHOUT_OVERCOMING", (HORSE[day_branch], U[2], U[0]),
                          reason="Day-branch horse, third lesson, first lesson",
                          issues=("DLR-OPEN-0009",))
    if pool:
        if len(priority) == 1:
            rule(17)
            first = priority[0]
            gate = "DIRECT_UNIQUE"
        else:
            rule(18)
            parity = tuple(x for x in priority if BRANCHES.index(x) % 2 == odd)
            if not parity:
                rule(21)
                return result("FANYIN_ALL_UNMATCHED" if plate.offset == 6 else "DIRECT_ALL_UNMATCHED",
                              candidates=priority, reason="No matching parity; no implicit fallback",
                              issues=("DLR-OPEN-0035",))
            if len(parity) == 1:
                first, gate = parity[0], "BIYONG"
            else:
                rule(19)
                ranked = tuple((x.lesson, x.upper, x.earth, SEASON_RANK[x.earth])
                               for x in pool if x.upper in parity)
                best_rank = min(x[3] for x in ranked)
                best = unique(x[1] for x in ranked if x[3] == best_rank)
                if len(best) == 1:
                    first, gate = best[0], "SHEHAI"
                elif lower and best_rank == 0 and len(best) == 2 and len(parity) == 2:
                    # Limited p43 example: two same-Meng lower-overcoming candidates.
                    first, gate = best[0], "SHEHAI_SAME_MENG_LOWER_COURSE_ORDER"
                else:
                    rule(21)
                    return result("FANYIN_SHEHAI_TIE" if plate.offset == 6 else "SHEHAI_TIE",
                                  candidates=best, reason="Same-rank tie not settled by profile",
                                  issues=("DLR-OPEN-0035",))
        rule(21)
        return result(("FANYIN_" if plate.offset == 6 else "") + gate, ordinary(first),
                      reason="Direct overcoming, parity, then documented ranking where applicable",
                      issues=("DLR-OPEN-0009", "DLR-OPEN-0035") if "SHEHAI" in gate else ())
    if count == 2:
        rule(24)
        first = shift(U[3], -2) if odd else shift(U[0], 2)
        return result("BAZHUAN_YIN" if odd else "BAZHUAN_YANG", (first, U[0], U[0]),
                      reason="Two normalized earth sources; no remote branch",
                      issues=("DLR-OPEN-0011",))
    rule(20)
    remote_upper = unique(x for x in U if overcomes(x, day_stem))
    remote_lower = unique(x for x in U if overcomes(day_stem, x))
    remote = remote_upper or remote_lower
    if remote:
        gate = "YAOKE_HAO_SHI" if remote_upper else "YAOKE_TAN_SHE"
        priority = remote
        parity = tuple(x for x in remote if BRANCHES.index(x) % 2 == odd) if len(remote) > 1 else ()
        eligible = remote if len(remote) == 1 else parity
        rule(21)
        if len(eligible) != 1:
            return result(gate + "_UNRESOLVED", candidates=eligible or remote,
                          reason="Remote parity boundary not settled",
                          issues=("DLR-OPEN-0035",))
        return result(gate, ordinary(eligible[0]), reason="Remote upper first; use actual day stem")
    if count == 4:
        rule(22)
        return result("MAOXING_YIN" if odd else "MAOXING_YANG",
                      (E("酉"), U[0], U[2]) if odd else (H("酉"), U[2], U[0]),
                      reason="Yin reverse lookup / yang forward lookup")
    if count == 3:
        rule(23)
        first = shift(day_branch, 4) if odd else H(STEM_LODGINGS[STEMS[(STEMS.index(day_stem)+5)%10]])
        return result("BIEZE_YIN" if odd else "BIEZE_YANG", (first, U[0], U[0]),
                      reason="Yin +4 candidate or combined-stem lodging; middle and last first lesson",
                      issues=("DLR-OPEN-0009",) if odd else ())
    raise AssertionError("Unexpected source count in valid non-Fuyin/non-Fanyin geometry")
