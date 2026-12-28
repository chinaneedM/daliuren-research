"""Research-only reconciliation of transcribed chart cells, not a production engine."""
import json
import unittest
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "study" / "data"
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
ELEMENTS = dict(zip(STEMS + BRANCHES, "木木火火土土金金水水水土木木土火火土金金土水"))
CYCLE = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
LESSONS = [day + str(n) for day in CYCLE for n in range(1, 13)]


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def step(branch, amount):
    return BRANCHES[(BRANCHES.index(branch) + amount) % 12]


def four(key):
    stem, branch = key[:2]
    home = "寅辰巳未巳未申戌亥丑"[STEMS.index(stem)]
    shift = 1 - int(key[2:])
    top1, top3 = step(home, shift), step(branch, shift)
    return [top1 + stem, step(top1, shift) + top1,
            top3 + branch, step(top3, shift) + top3]


def controls(a, b):
    order = "木土水火金"
    return (order.index(ELEMENTS[b]) - order.index(ELEMENTS[a])) % 5 == 1


def diagnose(key):
    """Keep duplicate lesson positions until after the lower-over-upper test."""
    pairs = four(key)
    raw = ([t for t, low in pairs if controls(low, t)]
           or [t for t, low in pairs if controls(t, low)])
    pool = list(dict.fromkeys(raw))

    def same(values):
        parity = STEMS.index(key[0]) % 2
        return "".join(v for v in values if BRANCHES.index(v) % 2 == parity) or "".join(values)

    def rank(t):
        ground = step(t, int(key[2:]) - 1)
        return next(i for i, group in enumerate(("寅巳申亥", "子午卯酉", "辰戌丑未")) if ground in group)

    best = min(map(rank, pool))
    return "".join(raw), same(pool), same([t for t in pool if rank(t) == best])


class TestZhizhiFacsimiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = read("zhizhi-facsimile-crosscheck-2836-r1.json")
        cls.rows = {r["key"]: r for r in cls.d["rows"]}
        cls.all_cases = dict(cls.rows)
        cls.all_cases.update((r["key"], r) for r in cls.d["extra_controls"])

    def test_no_reselection(self):
        old = read(self.d["baseline"])["rows"]
        priority = read(self.d["cohort_40"])["cases"]
        self.assertEqual([r["key"] for r in self.d["rows"]], [r["key"] for r in old])
        self.assertEqual(len(self.rows), 97)
        self.assertEqual({k for k, v in self.rows.items() if v["cohort"] == "40"},
                         {r["key"] for r in priority})
        self.assertEqual(Counter(r["cohort"] for r in self.rows.values()),
                         {"40": 40, "exception": 1, "control": 56})
        self.assertEqual(len(self.all_cases), 100)
        for r in old:
            case = self.rows[r["key"]]
            for name in ("J", "G", "raw"):
                self.assertEqual(r[name], case[name])
            self.assertEqual(r["rank_first"], case["rank_then_parity"])
            self.assertEqual(r["parity_first"], case["parity_first"])
        # A new facsimile reading cannot promote the old electronic text.
        self.assertEqual(next(x["status"] for x in priority if x["key"] == "戊寅2"),
                         "PARTIAL_BRANCH_SET")

    def test_binding_and_coordinates(self):
        s = self.d["ncl_structure"]
        self.assertEqual(s["duplicated_images"]["pages"], [15, 16])
        self.assertEqual(len(set(s["duplicated_images"]["raw_dct_sha256"])), 2)
        self.assertEqual(len(s["units"]), 24)
        self.assertEqual(s["volume_starts"], [16, 164, 312, 460, 608, 756])
        self.assertEqual(len(set(s["stamp_samples"])), 49)
        self.assertEqual(s["units"][10]["last"], [414, "辛卯5"])
        self.assertEqual(s["units"][11]["first"], [422, "辛卯6"])
        self.assertEqual(s["units"][21]["exclude_left"], [814])
        positions, previous_cover = [], 0
        for i, unit in enumerate(s["units"]):
            self.assertEqual(unit["scan_order"], i + 1)
            self.assertEqual(unit["volume"], 1 + i // 4)
            front, back = unit["covers"]
            self.assertEqual(front, previous_cover + 1)
            previous_cover = back
            a, z = unit["first"][0], unit["last"][0]
            self.assertEqual(unit["closing_right"], z + 1)
            self.assertEqual((a - front, back - z), (15 if i == 0 else 3, 4))
            self.assertEqual(unit["first"][1], LESSONS[len(positions)])
            span = [p for p in range(a, z + 1) if p not in unit["exclude_left"]]
            self.assertEqual(len(span), unit["lesson_count"])
            positions.extend(span)
            self.assertEqual(unit["last"][1], LESSONS[len(positions) - 1])
        self.assertEqual(previous_cover, 901)
        self.assertEqual(len(set(positions)), 720)
        self.assertEqual(positions[::120], s["volume_starts"])
        self.assertEqual(positions[651:653], [815, 816])
        for key, r in self.all_cases.items():
            index = LESSONS.index(key)
            vol, leaf = divmod(index, 120)
            self.assertEqual(r["g417"][:2], [65 + index // 2, "上下"[index % 2]])
            self.assertEqual(r["ncl"][0], positions[index])
            self.assertEqual(r["uw"][0], self.d["uw_starts"][vol] + leaf)
            if key in self.rows:
                self.assertEqual((r["volume"], r["leaf"]), (vol + 1, leaf + 1))

    def test_three_readings_and_disagreement(self):
        same_first = same_three = both = agree = 0
        discrepancies, jg_differences, step_errors = [], [], []
        for key, row in self.rows.items():
            seqs = [row[f][-1] for f in ("g417", "ncl", "uw")]
            for source, seq in zip(("g417", "ncl", "uw"), seqs):
                self.assertEqual(len(seq), 3)
                self.assertTrue(set(seq) <= set(BRANCHES))
                if any(step(lo, 1 - int(key[2:])) != hi for lo, hi in zip(seq, seq[1:])):
                    step_errors.append((key, source))
            same_first += len({s[0] for s in seqs}) == 1
            same_three += len(set(seqs)) == 1
            if len(set(seqs)) > 1:
                discrepancies.append((key, seqs))
            old = {row["J"], row["G"]} - {"□"}
            both += "□" not in (row["J"], row["G"])
            self.assertEqual(len(old), 1)
            if seqs[0][0] in old:
                agree += 1
            else:
                jg_differences.append(key)
        self.assertEqual((same_first, same_three, both, agree), (97, 96, 94, 96))
        self.assertEqual(discrepancies, [("丙子12", ["寅辰卯", "寅卯辰", "寅卯辰"])])
        self.assertEqual(step_errors, [("丙子12", "g417")])
        self.assertEqual(jg_differences, ["乙酉6"])
        self.assertEqual(len({r["g417"][0] for r in self.rows.values()}), 90)
        fields = self.d["days"]["丙子12"]["sequence_by_field"]
        self.assertEqual(fields["g417"], ["寅辰卯", "寅卯辰", "進茹", "順茹"])
        self.assertEqual(fields["uw"][2:], ["退茹", "順茹"])
        self.assertEqual(fields["ncl"][2:], ["進茹", "順茹"])

    def test_independent_filter_replay(self):
        counts = Counter()
        multi = []
        for key, row in self.rows.items():
            raw, direct, by_rank = diagnose(key)
            self.assertEqual((raw, direct, by_rank),
                             (row["raw"], row["parity_first"], row["rank_then_parity"]), key)
            first = row["g417"][-1][0]
            self.assertEqual(first, direct, key)
            if len(by_rank) > 1:
                self.assertNotIn(first, by_rank)
                multi.append(key)
            else:
                counts[by_rank == first] += 1
        self.assertEqual(counts, {True: 56, False: 39})
        self.assertEqual(multi, ["戊子7", "戊午7"])
        self.assertEqual(diagnose("乙酉6"), ("午亥", "亥", "午"))
        self.assertEqual(diagnose("戊寅2"), ("丑子", "子", "丑"))
        self.assertEqual(diagnose("戊辰2"), ("卯卯", "卯", "卯"))

    def test_chart_and_later_manual(self):
        for k, case in self.d["days"].items():
            self.assertEqual(four(k), case["lessons_top_bottom"])
        for key, line, col, result in self.d["manual"]["table_cells"]:
            self.assertEqual((line, col), (four(key)[0][0], key[1]))
            self.assertEqual(self.all_cases[key]["ncl"][-1], result)
            self.assertEqual(self.all_cases[key]["uw"][-1], result)
        self.assertEqual(self.rows["戊寅2"]["g417"], [149, "下", "子亥戌"])
        self.assertEqual(self.all_cases["戊辰2"]["g417"], [89, "下", "卯寅丑"])
        self.assertEqual(self.rows["乙酉6"]["ncl"], [329, "亥午丑"])
        self.assertEqual({a - b for a, b, _ in self.d["manual"]["paired_anchors"]}, {4, 6, 7})
        self.assertIsNone(self.d["catalogue"]["item_provenance"])
        self.assertEqual(self.d["catalogue"]["independent_catalogue_entries"], 1)


if __name__ == "__main__":
    unittest.main()
