"""M05 closure: registered references and cross-module coordinate contracts."""
import json
import re
import unittest
from pathlib import Path
from itertools import product

from scripts.registry_compat import load_workspace
from daliuren.annual_markers import build_annual_markers
from daliuren.binding_markers import build_binding_markers
from daliuren.calendar_markers import build_calendar_markers
from daliuren.compound_features import build_compound_features
from daliuren.course_features import build_course_features
from daliuren.du_markers import build_du_markers
from daliuren.dungan import build_dungan_plate
from daliuren.foundation import BRANCHES, make_plate
from daliuren.horses import build_horses
from daliuren.lifecycle import build_lifecycle
from daliuren.month_qi import build_month_qi
from daliuren.pardon_markers import build_pardon_markers, PardonKind
from daliuren.seasonal_markers import build_seasonal_markers, SeasonalKind, Season
from daliuren.shensha import build_shensha
from daliuren.strength import build_strength
from daliuren.structure import build_chart_structure
from daliuren.transmissions import STEMS
from daliuren.year_life import resolve_year_life

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class M05ClosureTests(unittest.TestCase):
    def test_registered_references_and_scope(self):
        coverage = read_json("docs/SOFTWARE-M05-SCOPE-R1.json")
        rule_paths = ("study/JINZHEN-C1-RULE-INDEX-R1.json",
                      "study/JINZHEN-C2-RULE-INDEX-DELTA-R1.json",
                      "study/JINZHEN-C3-RULE-INDEX-DELTA-R1.json")
        rules = {x["id"] for path in rule_paths for x in read_json(path)["entries"]}
        registry = load_workspace(ROOT)
        questions = read_json("docs/OPEN-QUESTIONS-R1.json")
        ids = rules | {x["id"] for key in ("entries","external_witnesses")
                       for x in registry[key]} | {x["id"] for x in questions["entries"]}
        self.assertEqual(len(coverage["modules"]), 15)
        for row in coverage["modules"]:
            self.assertTrue((ROOT / (row["module"].replace(".","/")+".py")).is_file())
            self.assertTrue((ROOT / row["test"]).is_file())
        for path in (ROOT / "daliuren").glob("*.py"):
            refs = set(re.findall(r"DLR-(?:C[123]-R\d{3}|OPEN-\d{4}|WIT-\d{4}|SRC-\d{4})",
                                  path.read_text(encoding="utf-8")))
            self.assertFalse(refs - ids, (path.name, refs-ids))
        for gap in coverage["unresolved"]:
            self.assertTrue(set(gap["issues"]) <= ids)

    def test_cross_module_720_coordinates(self):
        # One rotating month/year per structural input. Each month and year
        # appears, but this is not a full Cartesian calendar sweep.
        for i,d in product(range(60),range(12)):
            stem,branch=STEMS[i%10],BRANCHES[i%12]
            month,year=BRANCHES[(i+d)%12],BRANCHES[(i+2*d)%12]
            hour="卯" if (i+d)%2 else "子"
            plate=make_plate(BRANCHES[(BRANCHES.index(hour)+d)%12],hour)
            chart=build_chart_structure(stem,branch,plate)
            dp=build_dungan_plate(stem,branch,plate)
            sh=build_shensha(chart)
            cal=build_calendar_markers(chart,current_year_branch=year,month_branch=month)
            horse=build_horses(chart,current_year_branch=year,month_branch=month)
            binding=build_binding_markers(chart,month_branch=month)
            annual=build_annual_markers(chart,current_year_branch=year)
            qi=build_month_qi(chart,month_branch=month)
            du=build_du_markers(chart)
            seasonal=build_seasonal_markers(chart,month_branch=month)
            pardon=build_pardon_markers(chart,month_branch=month)
            life=build_lifecycle(chart)
            strength=build_strength(chart,month_branch=month)
            course=build_course_features(chart)
            compound=build_compound_features(chart)
            self.assertEqual(sh.day_horse.position,horse.day_horse.position)
            self.assertEqual(sh.day_horse.palace_labels,horse.day_horse.palace_labels)
            self.assertEqual(cal.year,annual.year)
            self.assertEqual(cal.year_break,annual.year_break)
            self.assertIn("大耗",cal.year_break.aliases)
            self.assertEqual(cal.month_break_jinzhen_p246.position,binding.twist.position)
            self.assertEqual(chart.day_lu,life.day_lu)
            self.assertEqual(sh.xun_head.position.branch,dp.xun_head_branch)
            self.assertEqual(sh.xun_tail.position.branch,dp.xun_tail_branch)
            markers=(sh.markers+cal.markers+horse.markers+binding.markers+annual.markers+
                     qi.markers+du.primary.markers+du.alternative.markers+
                     seasonal.markers(travel_rule=SeasonalKind.TRAVEL_GUIDE)+
                     seasonal.markers(travel_rule=SeasonalKind.TRAVEL_DAQUAN)+
                     pardon.markers(grace_rule=PardonKind.JINZHEN_GRACE)+
                     pardon.markers(grace_rule=PardonKind.CUNYAN_GRACE))
            for marker in markers:
                b=marker.position.branch
                self.assertEqual(marker.position,chart.project((b,))[0])
                self.assertEqual(marker.palace_labels,dp.for_heaven(b))
            for p in strength.positions:
                l=life.for_heaven(p.position.branch)
                self.assertEqual(p.day_stem_to_heaven.lifecycle,l.day_stem_to_heaven)
                self.assertEqual(p.day_branch_to_heaven.lifecycle,l.day_branch_to_heaven)
                self.assertEqual(p.heaven_to_earth.lifecycle,l.heaven_to_earth)
            self.assertEqual(course.selected,compound.selected.ordered if compound.selected else None)
            self.assertEqual(course.conditional,tuple(x.ordered for x in compound.conditional))

    def test_missing_is_not_false_or_guessed(self):
        chart=build_chart_structure("乙","丑",make_plate("辰","子"))
        self.assertIsNone(build_calendar_markers(chart).month)
        self.assertIsNone(build_calendar_markers(chart).year)
        self.assertIsNone(build_horses(chart).month_horse)
        self.assertIsNone(build_horses(chart).year_horse)
        self.assertIsNone(build_month_qi(chart).life_qi)
        self.assertIsNone(build_seasonal_markers(chart).month_virtue)
        self.assertIsNone(build_pardon_markers(chart).is_pardon_day)
        self.assertIsNone(build_strength(chart).primary.ruling_element)
        self.assertEqual(build_binding_markers(chart).markers,())
        self.assertEqual(build_annual_markers(chart).markers,())
        self.assertIsNone(build_du_markers(chart).alternative.youdu)
        self.assertIsNone(resolve_year_life(chart).natal)
        self.assertIsNone(resolve_year_life(chart).current_year_branch)

    def test_alternative_tables_not_flattened(self):
        chart=build_chart_structure("丙","寅",make_plate("辰","子"))
        seasonal=build_seasonal_markers(chart,month_branch="申")
        self.assertNotEqual(seasonal.travel_guide.position,seasonal.travel_daquan.position)
        self.assertNotIn(seasonal.travel_daquan,seasonal.markers(travel_rule=SeasonalKind.TRAVEL_GUIDE))
        pardon=build_pardon_markers(chart,month_branch="申")
        self.assertNotIn(pardon.cunyan_grace,pardon.markers(grace_rule=PardonKind.JINZHEN_GRACE))
        du=build_du_markers(chart)
        self.assertNotEqual(du.primary.youdu.position,du.alternative.youdu.position)
        self.assertNotIn(du.alternative.youdu,du.primary.markers)
        self.assertIsNone(build_strength(chart,season=Season.AUTUMN).sensitivity.ruling_element)

    def test_unresolved_transmission_is_preserved_across_modules(self):
        chart=build_chart_structure("戊","辰",make_plate("午","子"))
        course=build_course_features(chart)
        compound=build_compound_features(chart)
        self.assertIsNone(course.selected)
        self.assertIsNone(compound.selected)
        self.assertEqual(len(course.conditional),2)
        self.assertEqual(course.conditional,tuple(x.ordered for x in compound.conditional))
