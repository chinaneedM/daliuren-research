from pathlib import Path
import runpy
import unittest

R=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/renzi-ke-2959-r1.py'))


class Renzi(unittest.TestCase):
    def test_inferred_only(self):
        for term,f,n in zip(R['HEAD'],[4,7,7,3,9],[3,5,2,4,5],strict=True):
            self.assertEqual(list(R['minute'](term).values()),[f]*n)
            self.assertEqual(R['identified']([term]),(f-14,f))
        self.assertNotIn('江南',R['local']('白露'))
        self.assertEqual(R['local']('白露')['江西'],597)
        self.assertEqual(R['local']('处暑')['朝鲜'],23*60+14)

    def test_nonidentification(self):
        self.assertEqual(R['identified'](),(-5,3))
        self.assertEqual(R['identified'](places=['朝鲜','盛京']),(-5,3))
        mei=R['Q']['mei']()
        valid=[]
        for c in range(-100,101):
            m={k:v+c for k,v in mei.items()}
            if all(0 <= x < 15 for t in R['HEAD'] for x in R['minute'](t,m).values()):
                valid.append(c)
        self.assertEqual(valid,list(range(-5,4)))
        with self.assertRaises(ValueError):
            R['identified'](places=['顺天府'])

    def test_one_ke_error(self):
        m={**R['Q']['mei'](),'朝鲜':25,'盛京':15}
        for t in R['HEAD']:
            diff=R['minute'](t,m)
            self.assertEqual(diff['朝鲜'],diff['盛京'])
            self.assertGreaterEqual(diff['朝鲜'],15)
            self.assertLess(diff['朝鲜'],30)
