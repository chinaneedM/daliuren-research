from pathlib import Path
import runpy
import unittest
M=runpy.run_path(str(Path(__file__).parents[1]/"study/research/jiashen-almanac-transition-2938-r1.py"))
class JiashenAlmanacTransition2938(unittest.TestCase):
    def test_frozen_date_chain(self):
        self.assertEqual(M["verify"](),dict(civil_dates=9,jiashen_january_days=27,pingqi=3,ceremony_candidates=2))
    def test_new_law_title_is_not_new_year_caption(self):
        d=M["read"]("jiashen-almanac-transition-2938-r1.json")
        self.assertEqual(d["museum"]["directory_year"],"順治元年甲申")
        self.assertEqual(d["museum"]["web_image_caption"],"順治二年")
    def test_ceremony_not_used_as_term_date(self):
        d=M["read"]("jiashen-almanac-transition-2938-r1.json")
        self.assertEqual(d["ceremony"]["status"],"UNRESOLVED")
        self.assertNotEqual(d["ceremony"]["interpretation_same_day"],d["ceremony"]["interpretation_previous_day"])
