#!/usr/bin/env python3
"""Finite symbol relations; source grouping remains an interpretation candidate.

No production modules, calendars, chart generation, or source-intent inference.
The five-element cycle is encoded by indices, independently of the JS audit.
"""
import argparse
import hashlib
import json
from pathlib import Path


STEMS = tuple("甲乙丙丁戊己庚辛壬癸")
BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
# Element indices follow 木、火、土、金、水; index + 2 is the element overcome.
BRANCH_ELEMENTS = (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4)
DEFAULT_INPUT = Path(__file__).parents[1] / "data/day-ghost-group-semantics-2707-r1.json"


def relation(stem, branch):
    si, bi = STEMS.index(stem), BRANCHES.index(branch)
    overcoming = (BRANCH_ELEMENTS[bi] + 2) % 5 == si // 2
    same = si % 2 == bi % 2
    return {
        "stem": stem,
        "branch": branch,
        "relation_ghost": overcoming,
        "same_polarity": same,
        "strict_same_polarity_ghost": overcoming and same,
        "opposite_polarity_overcoming": overcoming and not same,
    }


def ordered(pairs):
    return sorted(set(pairs), key=lambda p: (STEMS.index(p[0]), BRANCHES.index(p[1])))


def pair_records(pairs):
    return [relation(s, b) for s, b in ordered(pairs)]


def counts(rows):
    return {
        "pairs": len(rows),
        "relation_ghost": sum(r["relation_ghost"] for r in rows),
        "strict_same_polarity_ghost": sum(r["strict_same_polarity_ghost"] for r in rows),
        "opposite_polarity_overcoming": sum(r["opposite_polarity_overcoming"] for r in rows),
    }


def printed_relation(row):
    si = STEMS.index(row["stem"])
    gi = STEMS.index(row["ghost_stem"])
    bi = BRANCHES.index(row["branch"])
    return {
        **row,
        **relation(row["stem"], row["branch"]),
        "ghost_stem_overcomes_day": (gi // 2 + 2) % 5 == si // 2,
        "ghost_stem_same_polarity_as_day": gi % 2 == si % 2,
        "ghost_stem_and_branch_same_element": gi // 2 == BRANCH_ELEMENTS[bi],
        "ghost_stem_and_branch_same_polarity": gi % 2 == bi % 2,
    }


def evaluate(data):
    rows = [relation(s, b) for s in STEMS for b in BRANCHES]
    broad = {(r["stem"], r["branch"]) for r in rows if r["relation_ghost"]}
    strict = {(r["stem"], r["branch"]) for r in rows if r["strict_same_polarity_ghost"]}
    groups = data["cuiyan"]["groups"]
    assert [s for g in groups for s in g["stems"]] == list(STEMS)
    cartesian = {(s, b) for g in groups for s in g["stems"] for b in g["branches"]}
    printed_rows = data["tanyuan"]["printed_rows"]
    assert [r["stem"] for r in printed_rows] == list(STEMS)
    printed = {(r["stem"], r["branch"]) for r in printed_rows}
    positional_groups, positional = [], set()
    for group in groups:
        if len(group["stems"]) != len(group["branches"]):
            positional_groups.append({**group, "status": "CARDINALITY_MISMATCH", "pairs": None})
            continue
        pairs = list(zip(group["stems"], group["branches"]))
        positional.update(pairs)
        positional_groups.append({**group, "status": "INTERPRETATION_CANDIDATE", "pairs": pair_records(pairs)})
    first_eight = {(r["stem"], r["branch"]) for r in printed_rows[:8]}
    candidates = [{
        "stem": s,
        "relation_ghost": [r["branch"] for r in rows if r["stem"] == s and r["relation_ghost"]],
        "strict_same_polarity_ghost": [r["branch"] for r in rows if r["stem"] == s and r["strict_same_polarity_ghost"]],
        "opposite_polarity_overcoming": [r["branch"] for r in rows if r["stem"] == s and r["opposite_polarity_overcoming"]],
    } for s in STEMS]
    controls = []
    for control in data["distinguishing_controls"]:
        s, b = control["stem"], control["branch"]
        group = next(g for g in groups if s in g["stems"])
        available = len(group["stems"]) == len(group["branches"])
        controls.append({
            **relation(s, b),
            "in_group_cartesian_candidate": (s, b) in cartesian,
            "in_tanyuan_printed_rows": (s, b) in printed,
            "positional_zip_status": "INTERPRETATION_CANDIDATE" if available else "CARDINALITY_MISMATCH",
            "in_group_positional_zip": (s, b) in positional if available else None,
        })
    return {
        "schema": "DALIUREN-DAY-GHOST-GROUP-SEMANTICS-2707-CALC-R1",
        "author_intent": "UNADJUDICATED",
        "rows": rows,
        "candidates": candidates,
        "summary": counts(rows),
        "grouped_cartesian_candidate": {
            "status": "INTERPRETATION_CANDIDATE",
            "pairs": pair_records(cartesian),
            "summary": counts(pair_records(cartesian)),
            "set_equals_all_relation_ghosts": cartesian == broad,
            "all_relation_ghosts_missing_from_candidate": pair_records(broad - cartesian),
            "candidate_outside_all_relation_ghosts": pair_records(cartesian - broad),
        },
        "tanyuan_printed_comparison": {
            "rows": [printed_relation(r) for r in printed_rows],
            "summary": counts(pair_records(printed)),
            "strict_candidate_count": len(strict),
            "strict_candidates_not_printed": pair_records(strict - printed),
            "printed_outside_strict_candidates": pair_records(printed - strict),
            "all_relation_ghosts_not_printed": pair_records(broad - printed),
        },
        "positional_zip_candidate": {
            "status": "INTERPRETATION_CANDIDATE",
            "groups": positional_groups,
            "first_four_summary": counts(pair_records(positional)),
            "common_pairs_with_tanyuan_first_eight": pair_records(positional & first_eight),
            "first_four_zip_not_in_tanyuan_first_eight": pair_records(positional - first_eight),
            "tanyuan_first_eight_not_in_first_four_zip": pair_records(first_eight - positional),
        },
        "distinguishing_controls": controls,
    }


def compare_independent(actual, independent, source):
    """Compare shared mathematical fields; schema labels may differ."""
    checked = []

    def check(name, left, right):
        if left != right:
            raise ValueError("independent comparison mismatch: " + name)
        checked.append(name)

    def canonical(rows):
        fields = ("stem", "branch", "relation_ghost", "same_polarity",
                  "strict_same_polarity_ghost", "opposite_polarity_overcoming")
        return sorted(tuple(r[k] for k in fields) for r in rows)

    check("120_relation_rows", actual["rows"], independent["rows"])
    check("10_candidate_rows", actual["candidates"], independent["candidates"])
    check("source_tanyuan_10_rows", source["tanyuan"]["printed_rows"],
          independent["source_transcriptions"]["tanyuan_print23_rows"])
    check("cuiyan_right_line", source["cuiyan"]["normalized_right_line_first"],
          independent["source_transcriptions"]["cuiyan_figure7_right_line"])
    check("cuiyan_left_line", source["cuiyan"]["normalized_left_line_continuation"],
          independent["source_transcriptions"]["cuiyan_figure7_left_continuation"])
    sections = {
        "grouped_cartesian_candidate": ["pairs", "all_relation_ghosts_missing_from_candidate", "candidate_outside_all_relation_ghosts"],
        "tanyuan_printed_comparison": ["rows", "strict_candidates_not_printed", "printed_outside_strict_candidates", "all_relation_ghosts_not_printed"],
        "positional_zip_candidate": ["common_pairs_with_tanyuan_first_eight", "first_four_zip_not_in_tanyuan_first_eight", "tanyuan_first_eight_not_in_first_four_zip"],
    }
    for section, keys in sections.items():
        for key in keys:
            check(section + "." + key,
                  canonical(actual[section][key]), canonical(independent[section][key]))
    check("printed_stem_and_branch_fields", actual["tanyuan_printed_comparison"]["rows"],
          independent["tanyuan_printed_comparison"]["rows"])
    check("strict_candidate_count", actual["tanyuan_printed_comparison"]["strict_candidate_count"],
          independent["tanyuan_printed_comparison"]["strict_candidate_count"])
    check("cartesian_set_equality", actual["grouped_cartesian_candidate"]["set_equals_all_relation_ghosts"],
          independent["grouped_cartesian_candidate"]["set_equals_all_relation_ghosts"])
    for section, key in [("grouped_cartesian_candidate", "summary"),
                         ("tanyuan_printed_comparison", "summary"),
                         ("positional_zip_candidate", "first_four_summary")]:
        own = actual[section][key]
        check(section + "." + key, own, {k: independent[section][key][k] for k in own})
    check("all_relation_counts", actual["summary"], {
        "pairs": independent["totals"]["symbol_pairs"],
        **{k: independent["totals"][k] for k in actual["summary"] if k != "pairs"},
    })
    left = actual["positional_zip_candidate"]["groups"]
    right = independent["positional_zip_candidate"]["groups"]
    check("group_count", len(left), len(right))
    for index, (a, b) in enumerate(zip(left, right), 1):
        check("group_sizes_" + str(index), (len(a["stems"]), len(a["branches"])),
              (b["stem_count"], b["branch_count"]))
        check("mismatch_status_" + str(index), a["status"] == "CARDINALITY_MISMATCH",
              b["status"] == "CARDINALITY_MISMATCH")
        check("positional_pairs_" + str(index),
              None if a["pairs"] is None else canonical(a["pairs"]),
              None if b["pairs"] is None else canonical(b["pairs"]))
    check("control_count", len(actual["distinguishing_controls"]), len(independent["distinguishing_controls"]))
    for a, b in zip(actual["distinguishing_controls"], independent["distinguishing_controls"]):
        keys = [k for k in a if k != "positional_zip_status"]
        check("control_" + a["stem"] + a["branch"],
              {k: a[k] for k in keys}, {k: b[k] for k in keys})
        check("control_status_" + a["stem"] + a["branch"],
              a["positional_zip_status"] == "CARDINALITY_MISMATCH",
              b["positional_zip_status"] == "CARDINALITY_MISMATCH")
    return {
        "schema": "DALIUREN-DAY-GHOST-INDEPENDENT-COMPARISON-2707-R1",
        "result": "PASS",
        "relation_rows": 120,
        "printed_rows": 10,
        "group_states": 5,
        "distinguishing_controls": 5,
        "checks": checked,
        "normalization": "集合数组按符号排序；解释候选的状态名称跨schema归一。原图意图不在数学核验范围。",
        "summary": actual["summary"],
        "cartesian_summary": actual["grouped_cartesian_candidate"]["summary"],
        "printed_summary": actual["tanyuan_printed_comparison"]["summary"],
        "positional_first_four_summary": actual["positional_zip_candidate"]["first_four_summary"],
        "strict_candidates_not_printed": actual["tanyuan_printed_comparison"]["strict_candidates_not_printed"],
        "controls": actual["distinguishing_controls"],
        "author_intent": "UNADJUDICATED",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--independent-json", type=Path)
    parser.add_argument("--audit-output", type=Path)
    args = parser.parse_args()
    source = json.loads(args.input.read_text(encoding="utf-8"))
    result = evaluate(source)
    if args.audit_output and not args.independent_json:
        parser.error("--audit-output requires --independent-json")
    if args.independent_json:
        audit = compare_independent(result, json.loads(args.independent_json.read_text(encoding="utf-8")), source)
        audit["input_sha256"] = hashlib.sha256(args.input.read_bytes()).hexdigest()
        if args.audit_output:
            args.audit_output.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
