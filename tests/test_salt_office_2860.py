import runpy
import unittest
from datetime import date, timedelta
from pathlib import Path

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'guimao-calendar-2859-r1.py'))
d = R['Q']['read']('salt-office-2860-r1.json')


class SaltOffice(unittest.TestCase):
    def test_dates_and_boundaries(self):
        for _, _, start, event, n, _, _ in d['chronology']:
            self.assertEqual(R['day_in_month'](start, event, 30), n)
        a, b = d['chronology'][-2:]
        self.assertEqual((a[5], b[5]), ('abolish_office', 'transfer_sun'))
        self.assertEqual(R['cycle'][(R['cycle'].index(a[3])+1) % 60], b[3])
        self.assertEqual(date(1650, 5, 1) + timedelta(days=a[4]), date(1650, 5, 30))
        self.assertEqual(d['chronology'][1][4], R['comparison']()['lunar_day'])

    def test_evidence_limits(self):
        self.assertEqual(d['assignments'], {'实录六年十月': ['孫塔', '楊起祥'], '府志六年九月': ['孫塔', '楊麒']})
        self.assertEqual(d['presence_at_transfer'], ['孫塔'])
        self.assertEqual(d['unverified'], ['both_arrive_in_month_4', 'local_receipt_in_month_5',
                                           'joint_departure_in_month_6', 'return_to_capital',
                                           'yang_identity_equivalence', 'prior_record'])
        self.assertEqual(d['validation'], 'NOT_ESTABLISHED')

    def test_locations(self):
        for event in d['chronology']:
            if event[5] != 'case_date_conditional':
                self.assertIn('DLR-WIT-' + str(event[6]), d['witness_ids'])
        self.assertEqual(len(d['previews']), 3)
        self.assertEqual(len({v['preview_sha256'] for v in d['previews'].values()}), 3)
