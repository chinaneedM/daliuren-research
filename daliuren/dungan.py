"""旬遁、五子元遁 and positional voids for an already selected Jinzhen plate.

Source: DLR-SRC-0001 pp36–38, 92–95; C1 R031–034 and R047.
The labels describe the plate and leave interpretive rules unresolved.
"""

from dataclasses import dataclass

from .foundation import BRANCHES, Plate, make_plate
from .generals import relative_to_day_stem, stem_relative_to_day_stem
from .transmissions import STEMS, shift, validate_day

RULESET = "JINZHEN_R1_XUN_WUZI_PALACE_VOID"


@dataclass(frozen=True)
class DunganPalaceLabel:
    earth_branch: str
    heaven_branch: str
    branch_relative: str
    xun_dun_stem: str | None
    wuzi_yuandun_stem: str
    xun_dun_relative: str | None
    wuzi_dun_relative: str
    xun_void_source: str | None
    landing_void_source: str | None

    @property
    def is_xun_void(self) -> bool:
        return self.xun_void_source is not None

    @property
    def is_landing_void(self) -> bool:
        return self.landing_void_source is not None

    @property
    def void_sources(self) -> frozenset[str]:
        """Deduplicate sources while retaining the two positional fields."""
        return frozenset(source for source in (self.xun_void_source, self.landing_void_source)
                         if source is not None)


@dataclass(frozen=True)
class DunganPlate:
    ruleset: str
    day_stem: str
    day_branch: str
    plate: Plate
    xun_head_branch: str  # The head stem is 甲.
    xun_tail_branch: str  # The tail stem is 癸.
    xun_void_branches: tuple[str, str]
    palaces: tuple[DunganPalaceLabel, ...]
    rule_ids: tuple[str, ...] = (
        "DLR-C1-R031", "DLR-C1-R032", "DLR-C1-R033", "DLR-C1-R034", "DLR-C1-R047",
    )
    issue_ids: tuple[str, ...] = (
        "DLR-OPEN-0014", "DLR-OPEN-0029", "DLR-OPEN-0030", "DLR-OPEN-0041",
        "DLR-OPEN-0057", "DLR-OPEN-0058",
    )

    def on_earth(self, branch: str) -> DunganPalaceLabel:
        return self.palaces[BRANCHES.index(branch)]

    def for_heaven(self, branch: str) -> DunganPalaceLabel:
        return self.on_earth(self.plate.earth_under(branch))

    def project(self, branches: tuple[str, ...]) -> tuple[DunganPalaceLabel, ...]:
        """Look up upper branches in lesson or transmission order, including repeats."""
        return tuple(self.for_heaven(branch) for branch in branches)


def build_dungan_plate(day_stem: str, day_branch: str, plate: Plate, *,
                       ruleset: str = RULESET) -> DunganPlate:
    if ruleset != RULESET:
        raise ValueError("Unknown or not implemented dungan ruleset")
    validate_day(day_stem, day_branch)
    if plate != make_plate(plate.month_general, plate.chosen_hour):
        raise ValueError("Inconsistent plate offset")

    day_stem_index = STEMS.index(day_stem)
    xun_head = shift(day_branch, -day_stem_index)
    xun_tail = shift(xun_head, 9)
    void_branches = (shift(xun_head, 10), shift(xun_head, 11))
    xun_stems = {shift(xun_head, i): stem for i, stem in enumerate(STEMS)}
    wuzi_stems = {
        branch: STEMS[(2 * day_stem_index + i) % 10]
        for i, branch in enumerate(BRANCHES)
    }

    labels = []
    for earth, heaven in plate.pairs():
        xun_stem = xun_stems.get(heaven)
        wuzi_stem = wuzi_stems[heaven]
        labels.append(DunganPalaceLabel(
            earth_branch=earth,
            heaven_branch=heaven,
            branch_relative=relative_to_day_stem(day_stem, heaven),
            xun_dun_stem=xun_stem,
            wuzi_yuandun_stem=wuzi_stem,
            xun_dun_relative=(
                stem_relative_to_day_stem(day_stem, xun_stem) if xun_stem is not None else None
            ),
            wuzi_dun_relative=stem_relative_to_day_stem(day_stem, wuzi_stem),
            xun_void_source=heaven if heaven in void_branches else None,
            landing_void_source=earth if earth in void_branches else None,
        ))
    return DunganPlate(ruleset, day_stem, day_branch, plate, xun_head, xun_tail,
                       void_branches, tuple(labels))
