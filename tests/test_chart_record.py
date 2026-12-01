"""One selected-input record, lossless role references and isolated choices."""
import unittest
from itertools import product

from daliuren import SelectedChartInput, build_chart_record
from daliuren.chart_record import MarkerStatus, SCHEMA
from daliuren.foundation import BRANCHES
from daliuren.seasonal_markers import Season
from daliuren.transmissions import STEMS
from daliuren.year_life import YearPillar


class ChartRecordTests(unittest.TestCase):
    def test_manual_example_p106(self):
        r = build_chart_record(SelectedChartInput("癸","酉","未","子",month_branch="卯"))
        self.assertEqual(r.schema,SCHEMA)
        self.assertEqual(tuple(x.lesson.upper_branch for x in r.lessons),tuple("申卯辰亥"))
        self.assertEqual(tuple(x.heaven_branch for x in r.selected_transmissions),tuple("卯戌巳"))
        self.assertEqual(r.lessons[1].palace_id,r.selected_transmissions[0].palace_id)
        self.assertIs(r.on_earth(r.lessons[1].palace_id),r.for_heaven("卯"))
        self.assertTrue(r.for_heaven("戌").dungan.is_xun_void)
        self.assertTrue(r.for_heaven("巳").dungan.is_landing_void)
        self.assertEqual(len(r.rule_traces),19)

    def test_shared_identity_and_isolated_choices(self):
        r = build_chart_record(SelectedChartInput("丙","寅","辰","子",month_branch="申",
                                                 current_year=YearPillar("丙","午")))
        self.assertEqual(r.explicit_calendar_year_branch,"午")
        self.assertEqual(r.marker("horse.day").source_paths,("day_markers.day_horse","horses.day_horse"))
        self.assertEqual(r.marker("calendar.year_break").aliases,("大耗",))
        self.assertEqual(r.marker("binding.twist").source_paths,
                         ("bindings.twist","calendar.month_break_jinzhen_p246"))
        self.assertEqual(len({m.key for m in r.markers}),len(r.markers))
        common={k for p in r.palaces for k in p.common_marker_keys}
        alternatives={k for p in r.palaces for k in p.candidate_marker_keys}
        self.assertFalse(common & alternatives)
        self.assertIn("binding.twist",common)
        self.assertIn("month_break.opposition",alternatives)
        self.assertTrue(all(choice.selected is None for choice in r.marker_choices))
        for choice in r.marker_choices:
            for option in choice.options:
                for key in option.marker_keys:
                    self.assertIn(key,{m.key for m in r.markers})
        self.assertNotEqual(r.marker("season.travel_guide").position,r.marker("season.travel_daquan").position)

    def test_missing_and_inferred_year_do_not_fill_calendar(self):
        r=build_chart_record(SelectedChartInput("乙","丑","辰","子",natal_branch="子",elapsed_years=5))
        self.assertEqual(r.year_life.current_year_branch,"巳")
        self.assertIsNone(r.explicit_calendar_year_branch)
        self.assertIsNone(r.calendar.year)
        self.assertIsNone(r.horses.year_horse)
        self.assertEqual(r.marker("calendar.year").status,MarkerStatus.UNKNOWN)
        self.assertIn("du.alternative.youdu",r.unknown_marker_keys)
        self.assertIsNone(r.strength.primary.ruling_element)
        self.assertIsNone(r.pardons.is_pardon_day)
        self.assertFalse(set(r.unknown_marker_keys)&{k for p in r.palaces for k in p.common_marker_keys+p.candidate_marker_keys})

    def test_season_only_and_conflicts(self):
        r=build_chart_record(SelectedChartInput("甲","子","辰","子",season=Season.SPRING))
        self.assertIsNotNone(r.seasonal.heaven_joy)
        self.assertIsNone(r.seasonal.month_virtue)
        self.assertIsNone(r.strength.sensitivity.ruling_element)
        for inputs in (
            SelectedChartInput("甲","丑","辰","子"),
            SelectedChartInput("甲","子","辰","子",month_branch="卯",season=Season.AUTUMN),
            SelectedChartInput("甲","子","辰","子",current_year=YearPillar("丙","午"),current_year_branch="未"),
        ):
            with self.assertRaises(ValueError):
                build_chart_record(inputs)

    def test_unresolved_role_references(self):
        r=build_chart_record(SelectedChartInput("戊","辰","午","子"))
        self.assertIsNone(r.selected_transmissions)
        self.assertEqual({tuple(x.heaven_branch for x in c) for c in r.conditional_transmissions},
                         {tuple("亥巳亥"),tuple("巳亥巳")})
        for c in r.conditional_transmissions:
            self.assertEqual(c[0].palace_id,c[2].palace_id)
            self.assertEqual(tuple(x.number for x in c),(1,2,3))

    def test_all_720_manual_chart_records(self):
        count=0
        for i,d in product(range(60),range(12)):
            hour="卯" if (i+d)%2 else "子"
            r=build_chart_record(SelectedChartInput(
                STEMS[i%10], BRANCHES[i%12], BRANCHES[(BRANCHES.index(hour)+d)%12],hour,
                month_branch=BRANCHES[(i+d)%12], current_year_branch=BRANCHES[(i+2*d)%12]))
            self.assertEqual(tuple(p.earth_branch for p in r.palaces),BRANCHES)
            self.assertEqual(len({p.heaven_branch for p in r.palaces}),12)
            self.assertEqual(len({p.general.general_id for p in r.palaces}),12)
            index={m.key:m for m in r.markers}
            for p in r.palaces:
                self.assertIs(r.for_heaven(p.heaven_branch),p)
                self.assertEqual(p.dungan,r.dungan.for_heaven(p.heaven_branch))
                self.assertEqual(p.general.relative,p.dungan.branch_relative)
                self.assertEqual(p.strength.position,p.lifecycle.heaven_position)
                for key in p.common_marker_keys+p.candidate_marker_keys:
                    self.assertEqual(index[key].position.earth_palace,p.earth_branch)
            for l in r.lessons:
                self.assertEqual(r.on_earth(l.palace_id).heaven_branch,l.lesson.upper_branch)
            for seq in ((r.selected_transmissions,) if r.selected_transmissions is not None
                        else r.conditional_transmissions):
                for t in seq:
                    self.assertEqual(r.on_earth(t.palace_id).heaven_branch,t.heaven_branch)
            count += r.selected_transmissions is not None
        self.assertEqual(count,713)
