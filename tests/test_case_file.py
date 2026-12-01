import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from daliuren.case_file import (dumps_case, loads_case, save_case, load_case, draft_case_text)
from daliuren.case_fixtures import frozen_cases
from daliuren.case_replay import CaseRecord, Observation, ReplayInput, ComparisonStatus, replay_case
from daliuren.chart_record import SelectedChartInput


class CaseFileTests(unittest.TestCase):
    def test_frozen_roundtrip_and_replay(self):
        for case in frozen_cases():
            decoded = loads_case(dumps_case(case))
            self.assertEqual(decoded, case)
            self.assertEqual(replay_case(decoded), replay_case(case))

    def test_draft_does_not_fabricate_source_evidence(self):
        inp = SelectedChartInput("丁","亥","戌","巳")
        raw = draft_case_text(inp)
        obj = json.loads(raw)["case"]
        self.assertEqual(obj["observations"], [])
        self.assertIsNone(obj["original_header"])
        self.assertFalse(obj["replays"][0]["is_header"])
        self.assertEqual(obj["replays"][0]["inputs"]["day_stem"], "丁")
        with self.assertRaises(ValueError):
            loads_case(raw)

    def test_new_file_never_overwrites(self):
        case = frozen_cases()[0]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "课例.json"
            save_case(p, case)
            old = p.read_bytes()
            with self.assertRaises(FileExistsError):
                save_case(p, frozen_cases()[1])
            self.assertEqual(p.read_bytes(), old)
            self.assertEqual(load_case(p), case)

    def test_schema_and_duplicate_rejection(self):
        raw = dumps_case(frozen_cases()[0])
        for key, value in (("case_id", ""), ("source_id", " "), ("observations", [])):
            obj = json.loads(raw)
            obj["case"][key] = value
            with self.assertRaises(ValueError):
                loads_case(json.dumps(obj))
        obj = json.loads(raw)
        obj["case"]["replays"][0]["is_header"] = 1
        with self.assertRaises(ValueError):
            loads_case(json.dumps(obj))
        with self.assertRaises(ValueError):
            loads_case(raw.replace('"format":', '"format":"bad","format":', 1))
        obj = json.loads(raw)
        obj["case"]["replays"][0]["note"] = ""
        with self.assertRaises(ValueError):
            loads_case(json.dumps(obj))

    def test_unresolved_and_absent_vs_null(self):
        case = CaseRecord("synthetic", "SYNTHETIC", "test only", "", None, (
            Observation("/palaces/戌/xun_dun", None, "test"),
            Observation("/palaces/戌/not_recorded", None, "test"),
        ), (ReplayInput("hypothesis", SelectedChartInput("甲","子","子","子"), "test only"),))
        report = replay_case(loads_case(dumps_case(case)))
        self.assertEqual(tuple(x.status for x in report.comparisons[0].results),
                         (ComparisonStatus.MATCH, ComparisonStatus.UNAVAILABLE))
        unresolved = replace(case, observations=(Observation("/transmissions/1/heaven","亥","test"),),
                             replays=(ReplayInput("hypothesis", SelectedChartInput("戊","辰","午","子"),"test"),))
        r = replay_case(loads_case(dumps_case(unresolved)))
        self.assertEqual(len(r.comparisons), 2)
        self.assertTrue(all(not x.is_selected for x in r.comparisons))

    def test_invalid_source_input_preserved_not_silently_corrected(self):
        case = frozen_cases()[0]
        bad = replace(case.original_header, day_stem="甲", day_branch="丑")
        record = replace(case, original_header=bad,
                         replays=(replace(case.replays[0], inputs=bad),))
        loaded = loads_case(dumps_case(record))
        self.assertEqual(loaded.original_header, bad)
        with self.assertRaises(ValueError):
            replay_case(loaded)
