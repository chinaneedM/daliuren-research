import runpy
import unittest
from pathlib import Path

path=Path(__file__).resolve().parent
src=path.parent/'study'/'research'/'astro-duration-3031-r1.py'
if not src.exists():
    src=path/'astro-duration-3031-r1.py'
M=runpy.run_path(str(src))

class AstroDuration3031Tests(unittest.TestCase):
    def test_empty_and_full(self):
        self.assertEqual(M['intervals']([0,1],[2,2],1),[])
        self.assertEqual(M['intervals']([0,1],[1,1],1),[(0,1)])
    def test_continuous_and_cumulative_are_distinct(self):
        s=M['intervals']([0,1,2,3,4],[2,0,2,0,2],1)
        self.assertEqual(s,[(.5,1.5),(2.5,3.5)])
        self.assertEqual(M['measures'](s,(1,3)),(2,1,1))
    def test_exact_boundary(self):
        self.assertEqual(M['intervals']([0,1,2],[2,1,2],1),[(1,1)])
        self.assertEqual(M['intervals']([0,1,2],[1,0,1],1),[(0,2)])
    def test_invalid_domain(self):
        with self.assertRaises(ValueError):
            M['intervals']([0,0],[2,1],1)
        with self.assertRaises(ValueError):
            M['intervals']([0,1],[2],1)

if __name__=='__main__': unittest.main()
