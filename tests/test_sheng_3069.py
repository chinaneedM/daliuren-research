import json
from pathlib import Path
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
W=runpy.run_path(str(ROOT/'research/wang-jue-3070-r1.py'))
S=W['S']


class Bifa(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=S['audit']()
        cls.w=W['audit']()
        cls.st=cls.w['stats']

    def test_tables(self):
        for model,n in [(self.p,'sheng-bai-3069'),(self.w,'wang-jue-3070')]:
            self.assertEqual(model,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))
        for k,tops,void in S['plates']():
            delta=1-int(k[2:])
            self.assertEqual(tops,''.join(W['SHIFT'](c,delta) for c in [W['J'][k[0]],k[1]]))
            first=S['Z'].index(k[1])-S['ST'].index(k[0])
            used={(i+first)%12 for i in range(10)}
            self.assertEqual(set(void),{v for i,v in enumerate(S['Z']) if i not in used})

    def test_generation(self):
        p=self.p
        self.assertEqual([len(p[k]) for k in ('cross','own','both','free','details')],[25,35,12,12,21])
        self.assertEqual(set(p['extra_free']),{'庚戌11','辛丑10'})
        self.assertEqual({k[:2] for k in p['free']},set(S['FREE'])|{'庚戌','辛丑'})
        for k in set(p['cross'])|set(p['own']):
            self.assertEqual(k in p['both'],W['E'][k[0]]==W['E'][k[1]])
        for w,marks in {'庚子酉丑':'X支败 Y干墓','庚午卯丑':'X支败 Y干墓','丁酉丑卯':'X支墓 Y干败',
                        '己酉辰午':'X干墓 Y支克','辛巳卯戌':'X支败 Y支墓','辛亥酉戌':'X支败 Y支克',
                        '壬午寅酉':'Y干败 Y干空','丙寅卯子':'X干败 Y支败','丁卯卯亥':'X干败 Y支空',
                        '乙卯子亥':'X干败 X干空 Y支生','己巳巳卯':'Y支败','丙子寅酉':'Y支败 Y支空',
                        '丙午寅卯':'X干空 Y支空'}.items():
            for m in marks.split():
                c=p['details'][w]['cells'][m[:2]]
                self.assertTrue(c['empty'] if m[2]=='空' else c['relation']=='克'
                                if m[2]=='克' else c['stage']==m[2],(w,m))
        self.assertEqual(p['details']['己酉辰午']['cells']['X干']['fire_earth'],'带')

    def test_stage_rotation(self):
        for earth,values in [('申',[13,11]),('寅',[15,9])]:
            stats=self.st[earth]
            for mode,count in zip(('own','cross'),values):
                bases=stats['旺'][mode]
                self.assertEqual(len(bases),count)
                for stage,step in [('死',3),('绝',5)]:
                    self.assertEqual({k[:2]+str((int(k[2:])-step-1)%12+1):
                                      ''.join(W['SHIFT'](v,step) for v in s) for k,s in bases.items()},
                                     stats[stage][mode])
            sel=stats['旺']['cross']
            self.assertEqual(sum(W['E'][k[0]]!=W['E'][k[1]] for k in sel),8 if earth=='申' else 6)
            self.assertEqual({k for k in sel if '土' not in map(W['E'].get,k[:2])
                             and W['E'][k[0]]!=W['E'][k[1]]},{'甲申6','庚寅6'})

    def test_jue(self):
        cases=self.w['examples']
        self.assertEqual(set(cases),set(W['TEXT']))
        self.assertEqual([sum(v['stage'][e]=='绝绝' for v in cases.values()) for e in '申寅'],[9,15])
        self.assertEqual([sum(v['noble'].get(p)==v['tops'][0] for v in cases.values()) for p in 'ABC'],[7,6,5])
        self.assertEqual(set(cases)-set(self.st['寅']['绝']['own']),
                         {'己未3','丙辰7','丙戌7','壬辰7','壬戌7'})
        self.assertEqual(self.st['申']['绝']['cross']['丁丑3'],'巳亥')
        for e in '申寅':
            self.assertNotIn('丁丑9',self.st[e]['绝']['cross'])
        for t in S['H']['X']['tables']().values():
            self.assertEqual(t['庚辰10'],'寅巳申')

    def test_dead(self):
        named=set('庚寅9 庚申9 辛丑11 乙丑11 甲申9 甲寅9 己未5 壬申9 壬寅9 丙寅9 丙申9 丁丑11'.split())
        water=self.st['申']['死']
        fire=self.st['寅']['死']
        self.assertEqual(set(water['own'])-named,{'癸丑11'})
        self.assertEqual(len(set(fire['own'])&named),8)
        self.assertEqual(water['cross']['甲寅9'],'午午')
        self.assertEqual(water['cross']['戊申6'],'子卯')
        self.assertNotIn('戊申6',fire['cross'])
        self.assertEqual({k for k,xy,v in S['plates']() if k in water['own'] and set(xy)<=set(v)},
                         {'庚申9','癸丑11'})
