"""Check chart identity and attribution boundaries, never fill a missing quotation."""
import runpy
import unittest
from pathlib import Path

C = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study/research/facsimile-choices-2838-r1.py'))
B = C['BRANCHES']
D = C['read']('bifa-cross-quotes-2843-r1.json')
A = {r['key']: r for r in C['read']('shehai-three-scans-82-2838-r1.json')['rows']}


def shifts(row):
    return [(B.index(a) - B.index(C['HOMES'].get(b, b))) % 12
            for a, b in zip(row['upper'], row['lower'])]


def triplet(start, d):
    return ''.join(B[(B.index(start) + i * d) % 12] for i in range(3))


class CrossQuotes(unittest.TestCase):
    def test_eyebrow_rows(self):
        self.assertEqual(len(D['charts']), 8)
        for chart in D['charts']:
            ref = A[chart['key']]
            with self.subTest(chart=chart):
                self.assertEqual((len(chart['upper']), len(chart['lower'])), (4, 4))
                self.assertEqual(chart['lower'][::2], ref['key'][:2])
                self.assertEqual(chart['sequence'], triplet(chart['sequence'][0], ref['delta']))
                self.assertEqual(chart['sequence'], ref['NCL'])
                if chart['consistent']:
                    self.assertEqual(shifts(chart), [ref['delta']] * 4)
                    self.assertEqual([x+y for x, y in zip(chart['upper'], chart['lower'])], ref['lessons'])
                else:
                    self.assertEqual((chart['key'], chart['page']), ('丙子6', 36))
                    self.assertEqual(shifts(chart), [8, 5, 7, 7])
        self.assertEqual(sum(r['consistent'] for r in D['charts']), 7)

    def test_which_case(self):
        self.assertEqual([r['key'] for r in D['charts'] if r['article'] == 93], ['甲戌11', '庚辰6', '庚子3'])
        self.assertEqual(C['analyze']('甲戌9')['ground']['寅'], '戌')
        self.assertEqual(A['甲戌11']['ground']['辰'], '寅')
        self.assertEqual(A['甲戌11']['ground']['子'], '戌')
        self.assertEqual(triplet('寅', -7)[::-1], '子未寅')
        for k in ('戊辰6', '丙子6'):
            self.assertEqual(A[k]['delta'], 7)
            self.assertEqual(triplet('子', A[k]['delta']), '子未寅')
        self.assertNotEqual(A['戊辰6']['lessons'], A['丙子6']['lessons'])

    def test_diagram_never_votes_for_text(self):
        terms = C['read']('bifa-93-2842-r1.json')['terms']
        bykey = {r['key']: r for r in D['charts']}
        self.assertEqual([bykey[k]['sequence'][0] for k in ('甲辰5', '甲戌11')], ['戌', '辰'])
        self.assertEqual([r['preferred_initial'] for r in terms], ['子', '子'] + [None]*14)
        self.assertEqual(D['old_use']['sequence'], triplet('寅', 7))
        self.assertEqual(D['old_use']['sequence'], next(x['other_sequence'] for x in
                         C['read']('xiyi-other-readings-2841-r1.json')['rows'] if x['key']=='丙子6'))
        self.assertEqual(A['丙子6']['depths'], {'子': 4, '寅': 4})
        self.assertEqual((B.index('午')-B.index('亥')) % 12, (B.index('亥')-B.index('辰')) % 12)

    def test_verse_and_heading(self):
        quotes = {x['article']: x for x in D['quotes']}
        self.assertEqual(set(quotes), {32, 63, 76})
        for i, offsets in ((32, []), (63, [1, 2]), (76, [])):
            q = quotes[i]
            self.assertEqual([j for j, (a, b) in enumerate(zip(q['xiyi'], q['verse']), 1) if a!=b], offsets)
            self.assertEqual([j for j, (a, b) in enumerate(zip(q['verse'], q['heading']), 1) if a!=b],
                             [5] if i==76 else [])
            self.assertEqual([len(q[k]) for k in ('xiyi', 'verse', 'heading')], [7]*3)
