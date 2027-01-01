import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["parent-birth-3443","maternal-grandchild-3444","kin-polarity-3445","kin-carriers-3446"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Kin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_birth(self):
        g=self.x['groups']
        self.assertTrue(all(v['birth']=='生' for v in g.values()))
        self.assertEqual([q for q,v in g.items() if v['song'] not in v['by_phase']],['戊己','庚辛'])
        c=[v for v in self.x['cases'].values() if 'S' in v['table']]
        self.assertEqual((len(c),sum(v['proper'] for v in c)),(41,16))
        self.assertEqual(X['gods']('庚辰4','巳寅亥'),['勾蛇阴','朱青常'])

    def test_generation(self):
        for g in self.y['groups'].values():
            self.assertEqual(g['born'],'生')
            self.assertNotIn(Y['PH'][g['song']],g['next_phases'])
        c={k[:-3] for k,v in self.y['seen'].items() if v['same'] and v['mapped'] and 'S' in v['table']}
        self.assertEqual(c,{'甲子6','乙未5','壬申5','壬辰5','癸酉6'})

    def test_parity(self):
        self.assertNotIn([True,'六'],self.z['space'].values())
        self.assertNotIn([False,'三'],self.z['space'].values())
        a=list(self.z['rows'].values())
        self.assertEqual(sum(v['on_home']==v['on_tops']=='六' for v in a),10)
        c=[v for v in a if v['equal'] and v['virtue']]
        self.assertEqual([len(c)]+[sum(v[q]=='六' for v in c) for q in ('on_ground','on_branch','on_home','on_tops')],[74,0,4,6,4])

    def test_choice(self):
        self.assertEqual(len(self.w['paths']),54)
        self.assertIn('卯戌未未',self.w['paths'])
        a=self.w['collisions']
        self.assertEqual([sorted(g for g,v in a[z].items() if h in v) for z,h in zip('申巳亥寅','卯戌未未')],
                         [['庚'],['丙'],['壬','甲'],['甲']])
        self.assertNotIn('巳',self.w['pos']['戊'])
