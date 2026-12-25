#!/usr/bin/env python3
"""Finite object-level checks of two electronically verified source records.

The second record is a day-stem family, not a selected sexagenary day. Trine
association is a comparison model, not a finding of actual transformation.
General-to-component edges compare elements only; they do not assign generals
to transmission positions. No chart, void calculation or prediction is made.
"""
import json
from collections import Counter


CYCLE = "木火土金水"
RELATIONS = ("SAME", "GENERATES", "OVERCOMES", "OVERCOME_BY", "GENERATED_BY")
BRANCH_ELEMENTS = {"卯": "木", "辰": "土", "申": "金", "酉": "金", "丑": "土", "巳": "火"}


def edge(from_object, from_element, to_object, to_element):
    difference = (CYCLE.index(to_element) - CYCLE.index(from_element)) % 5
    return {"from_object": from_object, "from_element": from_element,
            "to_object": to_object, "to_element": to_element,
            "relation": RELATIONS[difference]}


def calculate():
    branch_case = {
        "id": "CY-2710-01", "record_kind": "NAMED_SEXAGENARY_DAY",
        "source_day_label": "丁卯", "day_stem": "丁", "day_branch": "卯",
        "given_positions": {"干上": "申", "支上": "辰"},
        "given_transmissions": None, "night_in_source": None,
        "edges": {
            "day_to_wealth_spirit": edge("日干丁", "火", "干上申", "金"),
            "branch_spirit_to_wealth_spirit": edge("支上辰", "土", "干上申", "金"),
            "day_to_branch_spirit": edge("日干丁", "火", "支上辰", "土"),
            "day_branch_to_branch_spirit": edge("日支卯", "木", "支上辰", "土"),
        },
    }
    transmissions = ["酉", "丑", "巳"]
    # Recognize only the source-supplied set, retaining its source order.
    assert frozenset(transmissions) == frozenset("巳酉丑")
    group_element = "金"
    general_case = {
        "id": "CY-2710-02", "record_kind": "DAY_STEM_FAMILY",
        "source_day_label": "六丙", "day_stem": "丙", "day_branch": None,
        "given_positions": None, "given_transmissions": transmissions,
        "night_in_source": True, "general_names_as_given": ["贵", "勾", "常"],
        "general_element_as_given": "土",
        "general_to_transmission_assignment": None,
        "trine_element_by_usual_association": group_element,
        "edges": {
            "day_to_trine": edge("日干丙", "火", "给定三传金局候选", group_element),
            "generals_to_trine": edge("所列土神", "土", "给定三传金局候选", group_element),
            "day_to_generals": edge("日干丙", "火", "所列土神", "土"),
        },
    }
    for label, branch in (("you", "酉"), ("chou", "丑"), ("si", "巳")):
        element = BRANCH_ELEMENTS[branch]
        general_case["edges"][f"day_to_{label}"] = edge("日干丙", "火", branch, element)
        general_case["edges"][f"generals_to_{label}"] = edge("所列土神", "土", branch, element)

    component_day = [general_case["edges"][f"day_to_{x}"]["relation"] for x in ("you", "chou", "si")]
    component_general = [general_case["edges"][f"generals_to_{x}"]["relation"] for x in ("you", "chou", "si")]
    a, b = branch_case["edges"], general_case["edges"]
    conclusions = {
        "branch_case_day_overcomes_wealth_spirit": a["day_to_wealth_spirit"]["relation"] == "OVERCOMES",
        "branch_case_helper_generates_wealth_spirit": a["branch_spirit_to_wealth_spirit"]["relation"] == "GENERATES",
        "branch_case_day_generates_helper": a["day_to_branch_spirit"]["relation"] == "GENERATES",
        "branch_case_day_branch_overcomes_helper": a["day_branch_to_branch_spirit"]["relation"] == "OVERCOMES",
        "family_day_overcomes_trine": b["day_to_trine"]["relation"] == "OVERCOMES",
        "family_generals_generate_trine": b["generals_to_trine"]["relation"] == "GENERATES",
        "family_day_generates_generals": b["day_to_generals"]["relation"] == "GENERATES",
        "all_individual_branches_are_day_wealth": all(r == "OVERCOMES" for r in component_day),
        "all_individual_branches_generated_by_general_element": all(r == "GENERATES" for r in component_general),
        "day_to_component_relation_counts": dict(Counter(component_day)),
        "general_element_to_component_relation_counts": dict(Counter(component_general)),
    }
    cases = [branch_case, general_case]
    count = sum(len(case["edges"]) for case in cases)
    assert count == 13
    return {
        "schema": "DALIUREN-WEALTH-ASSISTANCE-OBJECT-LEVELS-2710-R1",
        "source_status": "VERIFIED_ELECTRONIC_ONLY_ORIGINAL_IMAGE_UNSEEN",
        "scope": {"source_records": 2, "named_day_records": 1, "day_stem_family_records": 1,
                  "directed_relation_records": count, "chart_count": 0,
                  "family_expanded_into_six_days": False,
                  "general_assignment_calculated": False,
                  "component_comparison_is_actual_general_assignment": False,
                  "trine_association_proves_actual_transformation": False,
                  "void_calculation_performed": False, "efficacy_validation_performed": False},
        "cases": cases, "conclusions": conclusions,
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), ensure_ascii=False, indent=2))
