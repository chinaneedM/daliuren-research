"""Compare the independently expanded JS record to all six Python table cells by day."""
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
E=runpy.run_path(str(ROOT/'research/empty-gain-3116-r1.py'))
Z=E['S']['Z']
J=ROOT/'research/six-independent-3218-r1.mjs'
DATA=json.loads((ROOT/'data/six-independent-3218-r1.json').read_text(encoding='utf8'))


class IndependentSix(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'),'Node required for JS replay')
    def test_regenerate(self):
        self.assertEqual(json.loads(subprocess.check_output(['node',str(J)]).decode('utf8')),DATA)

    def test_readings(self):
        books=E['L']['X']['tables']()
        for n,t in books.items():
            self.assertEqual(t,{k:a[5+'KTDFSY'.index(n)] for k,a in DATA['rows'].items()},n)

    def test_geometry(self):
        self.assertEqual(len(DATA['rows']),720)
        for k,rec in DATA['rows'].items():
            up=''.join(p[0] for p in E['L']['Q']['analyze'](k)['lessons'])
            top=''.join(E['S']['shift'](c,1-int(k[2:])) for c in Z)
            self.assertEqual(rec[:5],[up,top,E['flags'](k,Z)['mask'],*E['T']['D']['A']['gods'](k,Z)],k)

    def test_census(self):
        self.assertEqual(DATA['hist'],{'6/1/1':571,'3/1/1':8,'6/2/1':20,'5/1/1':71,
                       '4/1/1':12,'6/2/2':30,'5/2/2':4,'5/2/1':4})
