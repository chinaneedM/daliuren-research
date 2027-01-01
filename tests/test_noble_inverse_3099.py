import json
from pathlib import Path
import runpy
import shutil
import subprocess
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
N=runpy.run_path(str(ROOT/'research/noble-inverse-3099-r1.py'))
X=runpy.run_path(str(ROOT/'research/fourth-repeat-3090-r1.py'))


def evidence(name):
    return json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8'))


class Independent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.j=evidence('fourth-inverse-3098')
        cls.n=N['audit']()

    @unittest.skipUnless(shutil.which('node'),'Node required to regenerate independent result')
    def test_node(self):
        out=subprocess.check_output(['node',str(ROOT/'research/fourth-inverse-3098-r1.mjs')])
        self.assertEqual(self.j,json.loads(out.decode('utf-8')))

    def test_direct(self):
        self.assertEqual(self.j['total'],720)
        original=X['audit']()
        self.assertEqual(set(original),set(self.j['equal']))
        for k,v in self.j['equal'].items():
            for name in ('forced','pool','positions'):
                self.assertEqual(v[name],original[k][name],k)
            for name in ('pool','positions'):
                self.assertEqual(v['short'][name],original[k]['remove_fourth'][name],k)
        self.assertEqual((len(self.j['trace']),len(self.j['changes']),len(self.j['lost'])),(16,13,9))
        self.assertEqual(set(self.j['lost'])-set(original),{'丁未5','癸丑2','癸丑3','癸丑11','癸丑12'})
        for t in X['L']['X']['tables']().values():
            for k,r in self.j['lost'].items():
                self.assertEqual(t[k][0],r['before'],k)

    def test_transfer(self):
        a=evidence('noon-chain-3094')['candidates']
        self.assertEqual({k:set(r['eligible']) for k,r in a.items()},
                         {k:set(s) for k,s in self.j['noon'].items()})
        cases=evidence('gui-reversal-3097')['S']['cases']
        self.assertEqual(len(self.j['gui']),12)
        for k,v in self.j['gui'].items():
            self.assertEqual(set(v['pool']),set(cases[k]['layer']))
            self.assertIn(cases[k]['s'],v['chains'])

    def test_inverse(self):
        self.assertEqual(self.n,evidence('noble-inverse-3099'))
        stages=self.n['stages']
        self.assertEqual(stages['other']['choices']['丙夜'],'未酉')
        self.assertEqual(stages['53']['count'],1)
        self.assertEqual(sum(len(v[0]) for v in self.n['minimum'].values()),23)
        self.assertEqual(len(self.n['critical']),10)
        self.assertEqual(''.join(stages['53']['choices'].values()),'丑未子申亥酉亥酉丑未子申丑未午寅巳卯巳卯')

    def test_forward(self):
        # Construct the ring by filling the sky from the starting branch both ways.
        z=N['Z']
        for group in self.n['records'].values():
            for name,answer in group.items():
                s=name.lstrip('0123456789')
                if len(s)==4:
                    continue
                top,base,general=s[2:]
                possible=''
                for start in z:
                    if base in '顺逆':
                        direction=base
                    else:
                        a,b=z.index(top),z.index(base)
                        mapping=dict(zip((z+z)[a:a+12],(z+z)[b:b+12]))
                        direction='逆' if mapping[start] in '巳午未申酉戌' else '顺'
                    order=z if direction=='顺' else z[::-1]
                    j=order.index(start)
                    if dict(zip((order+order)[j:j+12],N['J']))[top]==general:
                        possible+=start
                self.assertEqual(answer,possible,name)
