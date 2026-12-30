from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                      'study/research/xinchou-wheel-2953-r1.py'))


class Wheel(unittest.TestCase):
    def test_inverse(self):
        self.assertEqual(R['displacement']('卯','申'),7)
        self.assertEqual([g for g in R['BRANCHES']
                          if R['advance']('申',R['displacement'](g,'辰'))=='卯'],['亥'])

    def test_same_chain_different_evidence(self):
        self.assertEqual(R['trace']('戌'),('巳子申卯',[(4,'卯')],'巳子','卯戌巳'))
        self.assertEqual(R['trace']('丑'),('申卯申卯',[(2,'卯'),(4,'卯')],'','卯戌巳'))

    def test_third_lesson_and_unresolved_ties(self):
        rows = {s:R['trace'](s) for s in R['BRANCHES']}
        self.assertEqual({x[0][2:] for x in rows.values()},{'申卯'})
        self.assertEqual(''.join(s for s,x in rows.items() if x[3] is None),'酉')
        self.assertEqual(sum(x[3]=='卯戌巳' for x in rows.values()),11)
        self.assertEqual(sum({hi for _,hi in x[1]}=={'卯'} for x in rows.values()),8)
