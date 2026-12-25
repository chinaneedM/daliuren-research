#!/usr/bin/env python3
"""Finite, independent checks of two electronically verified source examples.

Cycle offsets implement the relation calculation; no chart or transmission is
constructed. The given transmission order remains intact. A trine element is
an ordinary five-element association, not a finding that transformation occurs.
"""
import json


CYCLE = "木火土金水"
RELATIONS = ("SAME", "GENERATES", "OVERCOMES", "OVERCOME_BY", "GENERATED_BY")
STEMS = {"己": "土", "壬": "水"}
BRANCHES = {
    branch: element
    for element, branches in (("木", "寅卯"), ("火", "巳午"), ("土", "辰戌丑未"),
                              ("金", "申酉"), ("水", "亥子"))
    for branch in branches
}
TRINES = {frozenset(branches): element for branches, element in
          (("申子辰", "水"), ("亥卯未", "木"), ("寅午戌", "火"), ("巳酉丑", "金"))}
INPUTS = (
    {"id": "CY-2709-01", "day": "己丑", "day_stem": "己", "day_branch": "丑",
     "observed_position": "干上", "observed_branch": "亥",
     "given_transmissions": ["酉", "丑", "巳"]},
    {"id": "CY-2709-02", "day": "壬戌", "day_stem": "壬", "day_branch": "戌",
     "observed_position": "支上", "observed_branch": "午",
     "given_transmissions": ["未", "卯", "亥"]},
)


def edge(from_label, from_element, to_label, to_element):
    offset = (CYCLE.index(to_element) - CYCLE.index(from_element)) % 5
    return {"from": from_label, "from_element": from_element,
            "to": to_label, "to_element": to_element, "relation": RELATIONS[offset]}


def calculate():
    cases = []
    for item in INPUTS:
        day = STEMS[item["day_stem"]]
        branch = BRANCHES[item["day_branch"]]
        seen = BRANCHES[item["observed_branch"]]
        group = TRINES[frozenset(item["given_transmissions"])]
        edges = {
            "day_stem_to_group": edge("日干", day, "给定三传合局", group),
            "group_to_observed": edge("给定三传合局", group, "所见神", seen),
            "day_stem_to_observed": edge("日干", day, "所见神", seen),
            "day_branch_to_observed": edge("日支", branch, "所见神", seen),
        }
        stem_relation = edges["day_stem_to_observed"]["relation"]
        branch_relation = edges["day_branch_to_observed"]["relation"]
        cases.append({
            **item,
            "group_element_by_usual_trine_association": group,
            "edges": edges,
            "observed_is_wealth_under_day_stem_reference": stem_relation == "OVERCOMES",
            "observed_is_wealth_under_day_branch_reference": branch_relation == "OVERCOMES",
            "observed_generates_day_stem": stem_relation == "GENERATED_BY",
            "observed_generates_day_branch": branch_relation == "GENERATED_BY",
            "reference_models_distinguishable": stem_relation != branch_relation,
        })
    return {
        "schema": "DALIUREN-WEALTH-FLOW-RELATIONS-2709-R1",
        "source_status": "VERIFIED_ELECTRONIC_ONLY_ORIGINAL_IMAGE_UNSEEN",
        "scope": {"supplied_cases": 2, "directed_relation_records": 8,
                  "relation_orientation": "FROM -> TO",
                  "transmissions_are_source_given": True,
                  "trine_element_is_association_not_transformation_proof": True,
                  "chart_generation_performed": False,
                  "full_120_pair_enumeration_performed": False,
                  "fortune_or_efficacy_output": False},
        "cases": cases,
        "summary": {
            "day_stem_generates_group": sum(c["edges"]["day_stem_to_group"]["relation"] == "GENERATES" for c in cases),
            "group_generates_observed": sum(c["edges"]["group_to_observed"]["relation"] == "GENERATES" for c in cases),
            "observed_is_day_stem_wealth": sum(c["observed_is_wealth_under_day_stem_reference"] for c in cases),
            "observed_is_day_branch_wealth": sum(c["observed_is_wealth_under_day_branch_reference"] for c in cases),
            "cases_distinguishing_reference_models": [c["id"] for c in cases if c["reference_models_distinguishable"]],
        },
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), ensure_ascii=False, indent=2))
