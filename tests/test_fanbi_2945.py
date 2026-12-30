from pathlib import Path
import runpy
import unittest

A = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'study/research/fanbi-2945-r1.py'))
Z, solve, trace = A['Z'], A['solve'], A['trace']


class FanbiTextAudit(unittest.TestCase):
    def test_directed_cycles_and_static_arrival_times(self):
        # Second implementation: decompose the individually attested moves into cycles.
        swap = {}
        for cycle in ('子戌','卯丑','寅巳申亥','午辰','未酉'):
            swap.update(zip(cycle,cycle[1:]+cycle[:1]))
        self.assertEqual(swap, A['MOVE'])
        for i,day in enumerate(Z):
            offset = 1 if day in '子卯午酉' else 0
            arrival = {swap[Z[(i+n)%12]]:n+1 for n in range(offset, 6+offset)}
            events = sorted((max(arrival[x],arrival[y]),g) for x,g,y in
                            ('子癸丑','寅甲卯','卯乙辰','巳丙午','午丁未','申庚酉','酉辛戌','亥壬子')
                            if x in arrival and y in arrival)
            self.assertEqual(tuple(events), solve(day).events)
            self.assertEqual(set(arrival), set(solve(day).landed))

    def test_quarter_turn_and_reuse(self):
        for i,day in enumerate(Z):
            rot = lambda seq: ''.join(Z[(Z.index(b)+3)%12] for b in seq)
            r, s = solve(day), solve(Z[(i+3)%12])
            self.assertEqual(rot(r.landed),s.landed)
            self.assertEqual(rot(r.free),s.free)
            self.assertEqual([n for n,_ in r.events], ([5,7],[4,6],[3,6])[i%3])
            self.assertEqual(len(trace(day)), 7 if i%3==0 else 6)
            self.assertEqual(len(set(r.landed)),6)
            self.assertEqual(len(r.free),2)

    def test_rivals_do_not_fix_the_table(self):
        for mode in ('none','stop_on_opposite'):
            for day in '子卯午酉':
                self.assertEqual(sum(len(e) for _,_,e in trace(day,repair=mode)),1)
        self.assertEqual(trace('丑',True)[-1][-1],{'乙','巽'})
        self.assertEqual([b for b in Z if any(len(e)>1 for _,_,e in trace(b,True))],
                         list('子丑卯辰午未酉戌'))
        self.assertFalse(any(len(e)>1 for d in Z for _,_,e in trace(d)))

    def test_variants_are_visible(self):
        self.assertEqual(A['compare'](), ({'明鉴立成':36, '演义录文':60, '书格图06':15}, [
            ('明鉴立成','寅','地户','乙','庚'), ('演义录文','申','地户','辛','甲'),
            ('演义录文','亥','取二','巳','丑')]))
        self.assertNotIn('卯',solve('寅').landed)
        self.assertNotIn('酉',solve('申').landed)
        self.assertIn('巳',A['EDGES']['丙'])
        self.assertEqual(solve('亥').free,'戌丑')

    def test_domain(self):
        for bad in ('','甲','子丑'):
            with self.assertRaises(ValueError):
                solve(bad)

    def test_reversing_all_six_pairs_fails(self):
        pairs = ('子戌','卯丑','寅巳','申亥','午辰','未酉')
        both = dict(pairs)
        both.update((b,a) for a,b in pairs)
        self.assertEqual([(z, len(A['formed'](trace(z,mapping=both)[-1][1]))) for z in Z],
                         list(zip(Z, [3,3,1,1,1,1,3,3,1,1,1,1])))

    def test_independent_sensitivity(self):
        # Only inspect occupied positions, never consult the day-by-day answer tables.
        from itertools import permutations
        from collections import Counter
        base = dict(['子戌','卯丑','寅巳','申亥','午辰','未酉'])
        totals = Counter()
        solutions = []
        def pairs(sites):
            return [p for p in ('子丑','寅卯','卯辰','巳午','午未','申酉','酉戌','亥子')
                    if set(p) <= set(sites)]
        for rest in permutations(base):
            mapping = {**base, **dict(zip(base.values(),rest))}
            initial, final = [], []
            for i,z in enumerate(Z):
                v = [mapping[x] for x in (Z+Z)[i:i+7]]
                initial.append(len(pairs(v[:6])))
                final.append(pairs(v[1:] if z in '子卯午酉' else v[:6]))
            if all(len(x)==2 for x in final):
                totals['two'] += 1
                if all(len(set(''.join(x)))==4 for x in final):
                    totals['disjoint'] += 1
            if initial==[1,2,2]*4:
                solutions.append(mapping)
        self.assertEqual(totals, {'two':8,'disjoint':6})
        self.assertEqual(solutions, [A['MOVE']])
        self.assertEqual(A['rival_counts'](),
                         ({'possible':720,'structure':1,'also_door':1,'also_five_rows':1},
                          ['戌卯巳丑午申辰酉亥未子寅']))
