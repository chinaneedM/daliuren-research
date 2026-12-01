"""M06 end-to-end acceptance and screen layout invariants."""
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from itertools import product

from daliuren import (
    SelectedChartInput, CivilChartInput, build_chart_record, build_civil_charts,
    save_chart, load_chart, compare_records, replay_case, build_chart_view, build_civil_view,
)
from daliuren.case_fixtures import frozen_cases
from daliuren.chart_time import DayBoundary
from daliuren.solar_months import MonthGeneralBoundary
from daliuren.foundation import BRANCHES
from daliuren.generals import GENERAL_NAMES
from daliuren.transmissions import STEMS
from daliuren.chart_view import EARTH_GRID


class M06ClosureTests(unittest.TestCase):
    def test_fixed_grid_and_p34_alignment(self):
        r=build_chart_record(SelectedChartInput("丁","亥","戌","巳"))
        v=build_chart_view(r)
        self.assertEqual(EARTH_GRID,(("巳","午","未","申"),("辰",None,None,"酉"),
                                    ("卯",None,None,"戌"),("寅","丑","子","亥")))
        self.assertEqual(tuple(p.heaven_branch for p in v.grid[0]),tuple("戌亥子丑"))
        self.assertEqual(v.grid[0][1].general.display_name,"贵人")
        self.assertEqual(tuple(x.number for x in v.lessons),(4,3,2,1))
        self.assertEqual(tuple(x.number for x in v.selected_transmission.rows),(3,2,1))
        self.assertEqual(tuple(x.heaven_branch for x in v.selected_transmission.rows),tuple("卯戌巳"))
        self.assertIs(v.lessons[2].palace,v.selected_transmission.rows[-1].palace)
        self.assertEqual(v.lessons[2].general_name,"天空")
        self.assertEqual(v.selected_transmission.rows[-1].relative,"兄弟")

    def test_all_720_layout_and_identity(self):
        count=0
        for i,d in product(range(60),range(12)):
            r=build_chart_record(SelectedChartInput(STEMS[i%10],BRANCHES[i%12],BRANCHES[d],"子"))
            v=build_chart_view(r)
            self.assertEqual({p.earth_branch for row in v.grid for p in row if p is not None},set(BRANCHES))
            self.assertEqual(sum(p is None for row in v.grid for p in row),4)
            self.assertEqual({p.general.display_name for row in v.grid for p in row if p is not None},
                             set(GENERAL_NAMES))
            for role in v.lessons+tuple(x for group in v.transmissions for x in group.rows):
                self.assertIs(role.palace,r.for_heaven(role.heaven_branch))
            if r.selected_transmissions is None:
                self.assertIsNone(v.selected_transmission)
                self.assertEqual(len(v.transmissions),len(r.conditional_transmissions))
            else:
                count+=1
                self.assertEqual(tuple(x.heaven_branch for x in reversed(v.selected_transmission.rows)),
                                 tuple(x.heaven_branch for x in r.selected_transmissions))
            self.assertEqual(v.unknown_markers,tuple(r.marker(k) for k in r.unknown_marker_keys))
        self.assertEqual(count,713)

    def test_civil_save_read_and_manual_equivalence(self):
        batch=build_civil_charts(CivilChartInput(datetime(2026,3,20,22,46),"Asia/Shanghai",
            DayBoundary.MIDNIGHT,MonthGeneralBoundary.TERM_INSTANT_CANDIDATE))
        self.assertEqual(len(batch.scenarios),2)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"课盘.json"
            save_chart(path,batch)
            loaded=load_chart(path)
            self.assertEqual(compare_records(batch,loaded),())
            view=build_civil_view(loaded)
            self.assertIsNone(view.selected)
            self.assertEqual(tuple(key for key,_ in view.scenarios),tuple(s.key for s in batch.scenarios))
            for scenario, (_, projected) in zip(loaded.scenarios,view.scenarios):
                manual=build_chart_record(scenario.chart.inputs)
                self.assertEqual(compare_records(manual,projected.record),())
                self.assertIs(projected.record,scenario.chart)

    def test_case_replay_all_hypotheses_can_be_displayed(self):
        for case in frozen_cases():
            report=replay_case(case)
            for key,r in report.charts:
                view=build_chart_view(r)
                self.assertEqual(len(view.lessons),4)
                for result in report.comparisons:
                    if result.key==key:
                        self.assertIn(result.transmission_key,tuple(x.key for x in view.transmissions))
            self.assertEqual(report.case,case)

    def test_conditional_slots_do_not_merge(self):
        r=build_chart_record(SelectedChartInput("戊","辰","午","子"))
        v=build_chart_view(r)
        self.assertIsNone(v.selected_transmission)
        self.assertEqual(len(v.transmissions),2)
        for t in v.transmissions:
            self.assertFalse(t.is_selected)
            self.assertEqual(tuple(x.number for x in t.rows),(3,2,1))
            self.assertIs(t.rows[0].palace,t.rows[2].palace)
        self.assertTrue(all(choice.selected is None for choice in v.marker_choices))
