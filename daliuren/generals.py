"""Versioned Jinzhen pp31–35 generals and branch-relative labels.

C1 R027–029, R033. The disjoint six-palace direction partition is
the documented research candidate; historical variants remain open.
"""
from dataclasses import dataclass
from .foundation import BRANCHES, Plate, make_plate
from .transmissions import STEMS, ELEMENT, OVERCOMES, validate_day

RULESET = "JINZHEN_R1_SELECTED_HOUR_SIX_PALACE"
GENERAL_IDS = (
    "NOBLEMAN", "SNAKE", "VERMILION_BIRD", "SIX_HARMONIES", "HOOK",
    "AZURE_DRAGON", "SKY_VOID", "WHITE_TIGER", "GREAT_CONSTANCY",
    "BLACK_TORTOISE", "GREAT_YIN", "HEAVENLY_QUEEN",
)
GENERAL_NAMES = (
    "贵人", "腾蛇", "朱雀", "六合", "勾陈", "青龙", "天空", "白虎",
    "太常", "玄武", "太阴", "天后",
)
GENERAL_ELEMENTS = dict(zip(GENERAL_IDS, (
    "earth", "fire", "fire", "wood", "earth", "wood",
    "earth", "metal", "earth", "water", "metal", "water",
)))
DAY_NOBLE = dict(zip(STEMS, "丑子亥亥丑子丑午巳巳"))
NIGHT_NOBLE = dict(zip(STEMS, "未申酉酉未申未寅卯卯"))
DAY_HOURS = frozenset("卯辰巳午未申")
FORWARD_PALACES = frozenset("亥子丑寅卯辰")
GENERATES = {"wood": "fire", "fire": "earth", "earth": "metal",
             "metal": "water", "water": "wood"}


def relative_to_day_stem(day_stem: str, heaven_branch: str) -> str:
    """Five relation classes, always relative to day stem, not general."""
    if day_stem not in STEMS or heaven_branch not in BRANCHES:
        raise ValueError("Expected a heavenly stem and an earthly branch")
    return _relative_for_elements(ELEMENT[day_stem], ELEMENT[heaven_branch])


def stem_relative_to_day_stem(day_stem: str, target_stem: str) -> str:
    """Use the same five relations for a derived heavenly stem."""
    if day_stem not in STEMS or target_stem not in STEMS:
        raise ValueError("Expected two heavenly stems")
    return _relative_for_elements(ELEMENT[day_stem], ELEMENT[target_stem])


def _relative_for_elements(me: str, other: str) -> str:
    if me == other:
        return "兄弟"
    if OVERCOMES[me] == other:
        return "妻财"
    if OVERCOMES[other] == me:
        return "官鬼"
    return "子孙" if GENERATES[me] == other else "父母"


@dataclass(frozen=True)
class PalaceLabel:
    earth_branch: str
    heaven_branch: str
    general_id: str
    display_name: str
    relative: str


@dataclass(frozen=True)
class GeneralPlate:
    ruleset: str
    day_stem: str
    day_branch: str
    plate: Plate
    day_night: str
    noble_heaven_branch: str
    noble_earth_palace: str
    direction: int
    palaces: tuple[PalaceLabel, ...]
    rule_ids: tuple[str, ...] = ("DLR-C1-R027", "DLR-C1-R028",
                                 "DLR-C1-R029", "DLR-C1-R033")
    issue_ids: tuple[str, ...] = ("DLR-OPEN-0013", "DLR-OPEN-0037",
                                  "DLR-OPEN-0044")

    def on_earth(self, branch: str) -> PalaceLabel:
        return self.palaces[BRANCHES.index(branch)]

    def for_heaven(self, branch: str) -> PalaceLabel:
        return self.on_earth(self.plate.earth_under(branch))

    def project(self, branches: tuple[str, ...]) -> tuple[PalaceLabel, ...]:
        """Preserve input order and repeated roles; never select transmissions."""
        return tuple(self.for_heaven(branch) for branch in branches)


def build_general_plate(day_stem: str, day_branch: str, plate: Plate, *,
                        ruleset: str = RULESET) -> GeneralPlate:
    if ruleset != RULESET:
        raise ValueError("Unknown or not implemented general ruleset")
    validate_day(day_stem, day_branch)
    if plate != make_plate(plate.month_general, plate.chosen_hour):
        raise ValueError("Inconsistent plate offset")
    daylight = plate.chosen_hour in DAY_HOURS
    noble = (DAY_NOBLE if daylight else NIGHT_NOBLE)[day_stem]
    earth = plate.earth_under(noble)
    direction = 1 if earth in FORWARD_PALACES else -1
    labels = []
    for e, heaven in plate.pairs():
        index = direction * (BRANCHES.index(heaven) - BRANCHES.index(noble)) % 12
        labels.append(PalaceLabel(e, heaven, GENERAL_IDS[index],
                                 GENERAL_NAMES[index],
                                 relative_to_day_stem(day_stem, heaven)))
    return GeneralPlate(ruleset, day_stem, day_branch, plate,
                        "DAY" if daylight else "NIGHT", noble, earth,
                        direction, tuple(labels))
