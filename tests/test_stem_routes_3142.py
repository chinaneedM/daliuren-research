import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['triple-progression-3142','boundary-stems-3143','noble-harm-3144']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Stems(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_progressions(self):
        p=self.x['possible']
        self.assertEqual(set(p['旬']),{'丑寅卯','卯寅丑'})
        for g in X['ST']:
            ground={w for w in p[g] if '甲' in p[g][w]['stems']}
            self.assertEqual(len(ground),6 if g in '丙辛丁壬' else 0)
            for w in ground:
                self.assertEqual(set(w),set('寅午戌' if g in '丙辛' else '申子辰'))
            self.assertEqual(len(p[g])-len(ground),2)

    def test_continuation(self):
        for n,(eligible,ties) in zip('KTDFSY',[(700,97),(632,98),(710,96),(711,98),(720,98),(720,98)]):
            r=self.y[n]
            self.assertEqual((r['eligible'],r['ambiguous']),(eligible,ties))
            self.assertEqual({k:p['adjacent'] for k,p in r['cases'].items()
                              if p['fixed']!=p['adjacent']},
                             {'乙卯2':'丁丙乙','己酉12':'乙丙丁'})
            self.assertEqual(r['cases']['辛巳5']['continuous'],'甲庚丙')
            self.assertEqual(r['cases']['己丑10']['continuous'],None)
            for field,expected in [('fixed',[4,7]),('adjacent',[6,7]),('continuous',[6,11])]:
                self.assertEqual([sum(X['classify'](v[field])==target
                                      for v in r['cases'].values() if v[field])
                                  for target in X['TARGETS']],
                                 [expected[0],expected[1]+6*(n=='K')])

    def test_two_seats(self):
        c=self.z['cases']
        for k,xy,w in [('甲申2','丑未','子亥戌'),('甲申8','未丑','子巳戌'),('乙酉8','酉寅','未子巳')]:
            self.assertEqual(c[k]['tops']['xy'],xy)
            self.assertEqual(c[k]['words']['S']['word'],w)
        self.assertEqual(c['甲申2']['nobles'][1][:2],'空贵')
        self.assertEqual(c['甲申8']['seats'][:2],'申寅')
        self.assertEqual(c['甲辰8']['words']['F']['word'],'寅未子')
        self.assertEqual([sum(n in v['words'] for v in self.z['wood'].values())
                          for n in 'KTDFSY'],[8,8,8,8,10,10])
