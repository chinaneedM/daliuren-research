from pathlib import Path
import runpy
import unittest

I = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study' / 'research' /
                       'cuiyan-figure-2850-r1.py'))


class CuiyanFigure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = I['audit']()
        cls.cells = I['index'](I['read']('cuiyan-figure-2850-r1.json')['cells'])

    def test_f_only(self):
        self.assertEqual(len(self.cells), 179)
        self.assertEqual(self.cells['丁卯9'], '□亥卯')
        self.assertEqual(self.cells['辛酉8'], '□□□')
        self.assertEqual(self.cells['癸酉8'], '□子巳')
        view = self.result['views']['figure']
        self.assertEqual(view['counts'], {'same_G': 173})
        self.assertEqual(view['diff'], [['乙酉6', '亥', '午'], ['乙卯6', '午', '戌']])
        self.assertEqual(len(view['skipped']), 4)
        self.assertEqual(view['broken'], [])

    def test_alternatives(self):
        p = self.result['candidates']
        self.assertEqual(len(p), 24)
        for x, m, z in p.values():
            self.assertEqual(x, m)
            self.assertNotEqual(x, z)
        self.assertEqual(p['乙卯6'], ['午', '午', '戌'])

    def test_conditional(self):
        view = self.result['views']['conjecture']
        self.assertEqual(view['counts'], {'same_G': 176})
        self.assertEqual(view['splits'], {'比': 97, '孟': 54, '仲': 25, '並': 3})
        self.assertEqual(view['skipped'], ['甲子6'])
        self.assertEqual(view['broken'], [])

    def test_repeated(self):
        self.assertEqual([self.cells[k] for k in ('戊辰6', '戊辰7', '戊戌7')],
                         ['子未寅', '巳亥巳', '巳亥巳'])
        self.assertEqual(self.cells['丁卯3'], '丑亥酉')
        self.assertEqual(I['locate']('乙卯6'), (97, '上右六乙圖左上格'))
        self.assertEqual(I['locate']('癸酉4'), (101, '上右六癸圖左下二格'))
