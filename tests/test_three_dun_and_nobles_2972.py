import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/three-dun-and-nobles-2972-r1.py'))
Z=M['Z']
P=M['PANELS']


class WitnessReconstruction(unittest.TestCase):
    def test_plot_windows(self):
        a,b=M['window'](-2),M['window'](8)
        self.assertEqual((a,b),('丙丁戊己庚辛壬癸··甲乙','戊己庚辛壬癸··甲乙丙丁'))
        self.assertEqual(a[2]+b[2]+a[-1]+b[-1],'戊庚乙丁')
        self.assertEqual(M['conflict'](a,b),'子丑寅卯辰巳戌亥')
        self.assertEqual(M['TIAN'],''.join(x if x!='·' else y for x,y in zip(a,b)))
        self.assertNotEqual(M['LINEAR'],''.join(y if y!='·' else x for x,y in zip(a,b)))
        self.assertEqual(M['conflict'](M['TIAN'],M['LINEAR']),'戌亥')
        self.assertEqual(M['LINEAR'],M['strip']('丙'))

    def test_three_strips(self):
        self.assertEqual(M['EARTH'],M['strip']('甲'))
        self.assertEqual(M['PERSON'],M['strip']('壬'))
        self.assertEqual(M['EARTH'][7:],'辛壬癸甲乙')
        self.assertEqual(M['PERSON'][9],'辛')
        self.assertEqual(M['PERSON'][0],'壬')
        self.assertEqual(M['PERSON'][10:],'壬癸')

    def test_inversion(self):
        self.assertEqual(len({M['placement'](p,s) for p in Z for s in (1,-1)}),24)
        self.assertEqual([M['replay'](c) for c in P],
                         [('酉','戌',-1,'阳'),('丑','巳',-1,'阳'),('卯','午',-1,'阴')])
        with self.assertRaises(ValueError):
            M['recover']('贵'*12)

    def test_independent_anchors(self):
        for (_,g,h,chart),subset in zip(P,[{'申':'蛇','未':'朱','子':'玄'},
                                           {'寅':'后','午':'虎','戌':'六','申':'青','辰':'玄'},
                                           {'戌':'青','未':'常','辰':'后'}]):
            self.assertEqual(M['palace'](g,g,h),h)
            for p,mark in subset.items():
                self.assertEqual(chart[Z.index(p)],mark)

    def test_no_uniform_swap(self):
        for swap,expected in [(False,[10,10,0]),(True,[0,0,12])]:
            errors=[len(M['conflict'](c[3],M['forecast'](c,swap))) for c in P]
            self.assertEqual(errors,expected)
        # The opposite choice in the third case also gives reverse motion.
        self.assertEqual(M['palace']('巳','丑','辰'),'申')
        self.assertEqual([M['palace'](p,g,h) for p,g,h in [('亥','亥','子'),('未','戌','寅')]],['子','亥'])

    def test_keep_transmission_discrepancy(self):
        def mismatch(index,pairs):
            chart=P[index][3]
            return [(p,mark,chart[Z.index(p)]) for p,mark in pairs if chart[Z.index(p)]!=mark]
        self.assertEqual(mismatch(1,['寅后','午六','戌虎']),[('午','六','虎'),('戌','虎','六')])
        self.assertEqual(mismatch(1,['丑贵','酉勾','午虎','寅后']),[])
        self.assertEqual(mismatch(2,['戌青','未常','辰后']),[])
