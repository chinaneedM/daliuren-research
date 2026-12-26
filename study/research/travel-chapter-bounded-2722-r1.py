#!/usr/bin/env python3
import json,pathlib
p=pathlib.Path(__file__).resolve().parents[1]/'data'/'travel-chapter-bounded-2722-r1.json'
d=json.loads(p.read_text())
assert d['sections']==13 and len(d['lines'])==13
assert d['lines']==sorted(d['lines']) and len(set(d['lines']))==13
assert d['other_carrier']['verified_equal'] is None
assert d['other_carrier']['full_digest'] is None
assert d['new_domain_calculations']==0 and d['independent_outcome'] is None
assert d['production_frozen'] is True
assert all(x['full_chart_verified'] is False for x in d['example_inputs'])
print('PASS: bounded source rows, evidence scope, unverified second carrier and freeze')
