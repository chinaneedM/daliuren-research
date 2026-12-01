import unittest
from pathlib import Path
from dataclasses import replace

from daliuren import SelectedChartInput, build_chart_record, build_civil_charts, CivilChartInput
from daliuren.case_replay import (CaseRecord, Observation, ReplayInput, ComparisonStatus,
                                  replay_case, compare_records)
from daliuren.case_fixtures import frozen_cases
from daliuren.chart_time import DayBoundary
from datetime import datetime


class CaseReplayTests(unittest.TestCase):
    def test_frozen_five_cases(self):
        cases=frozen_cases()
        self.assertEqual(len(cases),5)
        root=Path(__file__).resolve().parents[1]
        for case in cases:
            self.assertTrue((root/case.archive_path).is_file())
        reports=[replay_case(c) for c in cases]
        a,b,c,d,e=[r.comparisons for r in reports]
        self.assertEqual((a[0].match_count,a[0].different_count),(7,7))
        self.assertEqual((b[0].match_count,b[0].different_count),(10,4))
        self.assertEqual((c[0].match_count,c[0].different_count),(0,4))
        self.assertTrue(c[1].all_match)
        self.assertEqual((d[0].match_count,d[0].different_count),(0,4))
        self.assertTrue(d[1].all_match)
        self.assertEqual((e[0].match_count,e[0].different_count),(11,1))
        self.assertEqual(e[0].results[-1].observation.path,"/transmissions/2/general")
        self.assertEqual(e[0].results[-1].actual,"贵人")
        self.assertEqual(cases[2].original_header.chosen_hour,"申")
        self.assertEqual(len(reports[2].charts),2)

    def test_unresolved_candidate_not_combined(self):
        inp=SelectedChartInput("戊","辰","午","子")
        case=CaseRecord("synthetic","DLR-SRC-0001","synthetic test","",None,(
            Observation("/transmissions/1/heaven","亥","test"),
            Observation("/transmissions/2/heaven","亥","test"),
        ),(ReplayInput("hypothesis",inp,"test"),))
        report=replay_case(case)
        self.assertEqual(len(report.comparisons),2)
        self.assertTrue(all(not r.is_selected and r.match_count==1 and not r.all_match
                            for r in report.comparisons))
        self.assertIsNone(report.charts[0][1].selected_transmissions)

    def test_null_vs_unavailable(self):
        inp=SelectedChartInput("甲","子","子","子")
        case=CaseRecord("synthetic","DLR-SRC-0001","synthetic test","",None,(
            Observation("/palaces/戌/xun_dun",None,"test"),
            Observation("/palaces/戌/not_recorded",None,"test"),
        ),(ReplayInput("hypothesis",inp,"test"),))
        report=replay_case(case).comparisons[0]
        self.assertEqual(tuple(r.status for r in report.results),
                         (ComparisonStatus.MATCH,ComparisonStatus.UNAVAILABLE))
        self.assertFalse(report.all_match)

    def test_full_snapshot_path_diff(self):
        inp=SelectedChartInput("甲","子","子","子")
        a=build_chart_record(inp)
        b=build_chart_record(replace(inp,month_branch="卯"))
        self.assertEqual(compare_records(a,a),())
        ds=compare_records(a,b)
        index={d.path:d for d in ds}
        self.assertIn("/inputs/month_branch",index)
        self.assertIsNone(index["/inputs/month_branch"].left)
        self.assertEqual(index["/inputs/month_branch"].right,"卯")
        self.assertTrue(index["/inputs/month_branch"].left_present)
        self.assertTrue(any(not d.left_present and d.right_present for d in ds))
        self.assertEqual(tuple(d.path for d in ds),tuple(d.path for d in compare_records(a,b)))
        civil=build_civil_charts(CivilChartInput(datetime(2026,3,20,9),"Asia/Shanghai",DayBoundary.MIDNIGHT))
        with self.assertRaises(ValueError):
            compare_records(a,civil)

    def test_same_kind_civil_diff_preserves_candidate_paths(self):
        from daliuren.solar_months import MonthGeneralBoundary
        inp=CivilChartInput(datetime(2026,3,20,22,46),"Asia/Shanghai",DayBoundary.MIDNIGHT,
                            MonthGeneralBoundary.TERM_INSTANT_CANDIDATE)
        a=build_civil_charts(inp)
        b=build_civil_charts(replace(inp,supplied_month_general="亥"))
        ds=compare_records(a,b)
        self.assertTrue(any(d.path=="/scenarios/1" and d.left_present and not d.right_present for d in ds))
        self.assertIsNone(a.selected)
        self.assertEqual(b.selected.chart,a.scenarios[0].chart)

    def test_source_header_and_duplicate_observation_validation(self):
        case=frozen_cases()[2]
        with self.assertRaises(ValueError):
            replace(case,replays=case.replays[1:])
        with self.assertRaises(ValueError):
            replace(case,observations=case.observations+(case.observations[0],))
