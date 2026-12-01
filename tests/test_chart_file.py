"""Stable snapshots, strict replay, complete calendar evidence and file I/O."""
import json
import tempfile
import unittest
from dataclasses import replace
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path

from daliuren import (SelectedChartInput, CivilChartInput, build_chart_record,
                      build_civil_charts, dumps_chart, loads_chart, save_chart, load_chart)
from daliuren.chart_file import ChartFileError, FORMAT
from daliuren.chart_time import DayBoundary
from daliuren.foundation import BRANCHES
from daliuren.seasonal_markers import Season
from daliuren.solar_months import MonthGeneralBoundary, bundled_solar_terms
from daliuren.transmissions import STEMS
from daliuren.year_life import AnnualDirection, YearPillar


def signed(envelope):
    payload={k:envelope[k] for k in ("format","kind","record")}
    envelope["sha256"]=sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True,
                                           separators=(",",":"),allow_nan=False).encode("utf-8")).hexdigest()
    return json.dumps(envelope,ensure_ascii=False)


def manual():
    return build_chart_record(SelectedChartInput("乙","丑","辰","子",month_branch="卯",
        season=Season.SPRING,current_year=YearPillar("丙","午"),birth_year=YearPillar("甲","子"),
        elapsed_years=42,annual_direction=AnnualDirection.MALE_FORWARD))


class ChartFileTests(unittest.TestCase):
    def test_selected_roundtrip_and_stable_order(self):
        r=manual()
        data=dumps_chart(r)
        self.assertEqual(data,dumps_chart(r))
        self.assertEqual(loads_chart(data),r)
        self.assertEqual(dumps_chart(loads_chart(data)),data)
        obj=json.loads(data)
        self.assertEqual(obj["format"],FORMAT)
        self.assertEqual(obj["record"]["inputs"]["birth_year"],{"stem":"甲","branch":"子"})
        self.assertEqual(len(obj["record"]["palaces"]),12)
        self.assertIsNone(obj["record"]["du"]["alternative"]["youdu"])
        self.assertEqual(loads_chart(json.dumps(obj,ensure_ascii=True)),r)

    def test_unresolved_transmission_roundtrip(self):
        r=build_chart_record(SelectedChartInput("戊","辰","午","子"))
        loaded=loads_chart(dumps_chart(r))
        self.assertIsNone(loaded.selected_transmissions)
        self.assertEqual(loaded.conditional_transmissions,r.conditional_transmissions)
        self.assertEqual(len(loaded.conditional_transmissions),2)
        self.assertTrue(all(x[0].palace_id==x[2].palace_id for x in loaded.conditional_transmissions))

    def test_civil_ambiguous_and_original_table(self):
        inp=CivilChartInput(datetime(2026,3,20,22,46),"Asia/Shanghai",DayBoundary.MIDNIGHT,
                            MonthGeneralBoundary.TERM_INSTANT_CANDIDATE,active_hour=7)
        table=replace(bundled_solar_terms(),source="TEST_ONLY_FROZEN_TABLE",
                      time_tolerance=timedelta(minutes=2,microseconds=3))
        r=build_civil_charts(inp,table=table)
        loaded=loads_chart(dumps_chart(r))
        self.assertEqual(loaded,r)
        self.assertEqual(loaded.table,table)
        self.assertEqual(loaded.table_fingerprint,r.table_fingerprint)
        self.assertIsNone(loaded.selected)
        self.assertEqual(len(loaded.scenarios),2)
        filtered=build_civil_charts(replace(inp,supplied_month_general="戌"),table=table)
        loaded=loads_chart(dumps_chart(filtered))
        self.assertEqual(loaded,filtered)
        self.assertEqual(len(loaded.solar_months.month_general.candidates),2)
        self.assertEqual(len(loaded.scenarios),1)

    def test_fold_and_offset_retained(self):
        inp=CivilChartInput(datetime(2024,11,3,1,30),"America/New_York",DayBoundary.MIDNIGHT,fold=1)
        r=build_civil_charts(inp)
        loaded=loads_chart(dumps_chart(r))
        self.assertEqual(loaded.clock.local_time.fold,1)
        self.assertEqual(loaded.clock.utc_time,r.clock.utc_time)
        self.assertEqual(loaded.clock.local_time.utcoffset(),r.clock.local_time.utcoffset())
        self.assertEqual(dumps_chart(loaded),dumps_chart(r))

    def test_digest_and_replay_detect_different_failures(self):
        obj=json.loads(dumps_chart(manual()))
        obj["record"]["palaces"][0]["heaven_branch"]="亥"
        with self.assertRaisesRegex(ChartFileError,"digest mismatch"):
            loads_chart(json.dumps(obj))
        with self.assertRaisesRegex(ChartFileError,"replay mismatch"):
            loads_chart(signed(obj))
        obj=json.loads(dumps_chart(manual()))
        obj["record"]["rule_traces"][0]["ruleset"]="UNSUPPORTED"
        with self.assertRaisesRegex(ChartFileError,"replay mismatch"):
            loads_chart(signed(obj))

    def test_version_duplicate_and_input_type(self):
        data=dumps_chart(manual())
        obj=json.loads(data)
        obj["format"]="DLR_CHART_FILE_R999"
        with self.assertRaisesRegex(ChartFileError,"version"):
            loads_chart(signed(obj))
        with self.assertRaisesRegex(ChartFileError,"Duplicate"):
            loads_chart('{"format":"x","format":"y"}')
        with self.assertRaises(ChartFileError):
            loads_chart('{"x":NaN}')
        obj=json.loads(data)
        obj["record"]["inputs"]["elapsed_years"]=True
        with self.assertRaises(ChartFileError):
            loads_chart(signed(obj))
        obj=json.loads(data)
        obj["record"]["inputs"]["unexpected"]="x"
        with self.assertRaises(ChartFileError):
            loads_chart(signed(obj))

    def test_file_io_no_overwrite(self):
        r=manual()
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"课盘.json"
            save_chart(p,r)
            self.assertEqual(load_chart(p),r)
            old=p.read_bytes()
            with self.assertRaises(FileExistsError):
                save_chart(p,r)
            self.assertEqual(p.read_bytes(),old)

    def test_sixty_day_cycle_and_all_offsets_roundtrip(self):
        for i in range(60):
            r=build_chart_record(SelectedChartInput(STEMS[i%10],BRANCHES[i%12],
                BRANCHES[(i//5)%12],"子",month_branch=BRANCHES[(i+1)%12],
                current_year_branch=BRANCHES[(i+2)%12]))
            data=dumps_chart(r)
            self.assertEqual(dumps_chart(loads_chart(data)),data)
