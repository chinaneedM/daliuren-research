import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['metal-ding-3172','seasonal-fire-3173','six-hiddens-3174','mounts-ding-3175']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class MetalDing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_metal(self):
        a,b=[{k for k,v in self.x.items() if v[field]} for field in ('dayHouse','both')]
        self.assertEqual((len(a),len(b)),(12,4))
        self.assertEqual(a&b,{'庚申4','辛酉5'})
        t={k for k,v in self.x.items() if v.get('tiger')}
        self.assertEqual(len(t),24)
        self.assertEqual({k[:2] for k in t},{'辛巳','辛卯','辛丑','辛亥'})
        self.assertEqual(sum(bool(self.x[k]['words']['S']['p']) for k in t),12)

    def test_fire_inverse(self):
        z='子丑寅卯辰巳午未申酉戌亥'
        nobles='丑未 子申 亥酉 亥酉 丑未 子申 丑未 午寅 巳卯 巳卯'.split()
        rev={}
        for f,seats in zip('午酉子卯',['申酉','寅卯','巳午','辰戌丑未']):
            for b in seats:
                d=(z.index(f)-z.index(b))%12
                for i in range(z.index(b)%2,10,2):
                    for h,u in zip('昼夜',nobles[i]):
                        seat=z[(z.index(u)-d)%12]
                        gap=((1 if seat in '亥子丑寅卯辰' else -1)*(z.index(f)-z.index(u)))%12
                        if gap in (1,2):
                            k='甲乙丙丁戊己庚辛壬癸'[i]+b+str((-d)%12+1)+h
                            rev[k]='蛇朱'[gap-1]
        self.assertEqual(rev,{k:v['general'] for k,v in self.y.items()})
        self.assertEqual({k[:2]+k[-1] for k in rev},Y['LIST'])
        self.assertEqual(len(rev),20)
        for n in 'KTDFSY':
            self.assertEqual({k for k,v in self.y.items() if v['counter'] and v['words'][n]['last']},
                             {'庚辰2昼'})

    def test_hidden(self):
        t={k:v for k,v in self.z.items() if v['hours']}
        self.assertEqual(len(t),48)
        for n in 'KTDFSY':
            self.assertEqual({k for k,v in t.items() if v['words'][n]['p']=='支'},{'甲子7','辛巳5'})
            self.assertEqual(t['甲子9']['words'][n]['w'],'辰申子')
        self.assertEqual(t['甲子8']['words']['S']['w'],'子巳戌')
        self.assertEqual(t['辛巳8']['words']['K']['partial'],'末')

    def test_subject(self):
        a,b,c=self.w['targets'],self.w['horses'],self.w['month']
        self.assertEqual({k for k,v in a.items() if v['stem'] and v['general']=='白'},{'己巳5夜'})
        self.assertEqual({k for k,v in a.items() if v['house'] and v['general']=='白' and v['xy'][1]==v['top']},
                         {'乙亥11夜','辛亥5夜'})
        self.assertEqual(b['戊午6']['gods'],['后','白'])
        self.assertEqual(b['戊午6']['post'],'申')
        self.assertTrue(all(not w['p'] for w in b['甲寅4']['words'].values()))
        self.assertEqual({m:len(r) for m,r in c.items()},{'4':4,'10':4})
