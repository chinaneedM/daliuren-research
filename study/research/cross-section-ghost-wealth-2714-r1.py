"""Check two changed electronic inputs under a declared conditional model.

Old day results and old model outputs are read from hash-pinned records.
Only the new Xin-Wei day receives a new standard sexagenary void calculation.
No production engine, transmission selection, textual correction, or efficacy test.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path

DEFAULT = 'study/data/wealth-ghost-cross-section-role-audit-2714-r1.json'
FIELDS = ('day', 'source_order', 'normal_void_branches',
          'transmission_branch_void', 'conditional_plate')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pointer(document, path):
    value = document
    if path == '':
        return value
    assert path.startswith('/')
    for key in path[1:].split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def read_baselines(inp, repo):
    out = {}
    for key, spec in inp['baselines'].items():
        raw = (repo / spec['path']).read_bytes()
        assert sha(raw) == spec['sha256'], ('baseline hash mismatch', key)
        out[key] = json.loads(raw)
    assert set(out) == {'s2712', 's2713'}
    return out


def evaluate(inp, baselines):
    branches, stems = inp['branch_order'], inp['stem_order']
    assert branches == list('子丑寅卯辰巳午未申酉戌亥')
    assert stems == list('甲乙丙丁戊己庚辛壬癸')
    old_records = baselines['s2712']['verification']['comparison_projection']['records']
    old_bing = old_records[2]
    old_xin = baselines['s2713']['verification']['comparison_projection']['new_candidate']
    prior = {'bing_shen': {k: old_bing[k] for k in FIELDS},
             'xin_hai_bc': {k: old_xin[k] for k in FIELDS}}
    candidates = inp['new_candidates']
    assert len(candidates) == 2
    assert [x['id'] for x in candidates] == ['CY-2714-BINGSHEN', 'CY-2714-XINWEI']
    results, new_days = [], 0
    for item in candidates:
        day, order = item['day'], item['source_order']
        assert len(order) == 3 and all(b in branches for b in order)
        origin = item['void_origin']
        if origin['kind'] == 'REUSE_PINNED_DAY':
            previous = pointer(baselines[origin['baseline']], origin['record_pointer'])
            assert day == previous['day'] == '丙申'
            cycle = previous['day_cycle_index']
            decade = previous['decade_start_day']
            voids = list(previous['normal_void_branches'])
        else:
            assert origin['kind'] == 'ONE_NEW_DAY_STANDARD_SEXAGENARY'
            assert day == '辛未' and day != old_xin['day']
            hits = [n for n in range(60) if stems[n % 10] + branches[n % 12] == day]
            assert len(hits) == 1
            cycle = hits[0]
            start = cycle - cycle % 10
            decade = stems[start % 10] + branches[start % 12]
            voids = [branches[(start + n) % 12] for n in (10, 11)]
            new_days += 1
        indices = [branches.index(b) for b in order]
        steps = [(indices[i+1] - indices[i]) % 12 for i in (0, 1)]
        upper, lodging = item['given_upper'], item['declared_stem_lodging']
        assert (upper is None) == (lodging is None)
        position = None if upper is None else (branches.index(upper) - branches.index(lodging)) % 12
        compatible = steps[0] == steps[1] and (position is None or position == steps[0])
        delta = steps[0] if compatible else None
        branch_void = [b in voids for b in order]
        seats = [branches[(n-delta) % 12] for n in indices] if compatible else None
        seat_void = [b in voids for b in seats] if seats is not None else None
        codes = [int(a) + 2*int(b) for a,b in zip(branch_void, seat_void)] if compatible else None
        middle = item['literal_middle_branch']
        role = None if middle is None else {'declared':middle, 'listed_middle':order[1], 'matches':middle == order[1]}
        results.append({'id':item['id'], 'day':day, 'source_order':order,
                        'day_cycle_index':cycle, 'decade_start_day':decade,
                        'normal_void_branches':voids, 'void_origin':origin['kind'],
                        'transmission_branch_void':branch_void,
                        'conditional_plate':{'successive_deltas':steps, 'position_delta':position,
                          'compatible':compatible, 'delta':delta, 'candidate_seats':seats,
                          'seat_void':seat_void, 'void_codes':codes},
                        'literal_middle_check':role})
    assert new_days == 1
    bing, xin = results
    def ends_some(r):
        codes = r['conditional_plate']['void_codes']
        return codes is not None and codes[0] > 0 and codes[2] > 0
    def middle_solid(r):
        codes = r['conditional_plate']['void_codes']
        return codes is not None and codes[1] == 0
    checks = {
      'bing_same_day':bing['day'] == old_bing['day'],
      'bing_order_changed':bing['source_order'] != old_bing['source_order'],
      'bing_member_set_equal':set(bing['source_order']) == set(old_bing['source_order']),
      'bing_literal_middle_mismatch':not bing['literal_middle_check']['matches'],
      'bing_prior_both_ends_some_model_void':ends_some(old_bing),
      'bing_new_both_ends_some_model_void':ends_some(bing),
      'bing_prior_middle_model_solid':middle_solid(old_bing),
      'bing_new_middle_model_solid':middle_solid(bing),
      'xin_day_changed':xin['day'] != old_xin['day'],
      'xin_order_changed':xin['source_order'] != old_xin['source_order'],
      'xin_member_set_equal':set(xin['source_order']) == set(old_xin['source_order']),
      'xin_normal_void_changed':xin['normal_void_branches'] != old_xin['normal_void_branches'],
      'xin_same_slot_void_pattern':xin['conditional_plate']['void_codes'] == old_xin['conditional_plate']['void_codes'],
      'older_xinhai_conflict_preserved':old_records[0]['conditional_plate']['compatible'] is False,
    }
    return {'schema':'DALIUREN-CROSS-SECTION-GHOST-WEALTH-CHECK-2714-R1',
            'prior_reused':prior, 'new_candidates':results, 'comparisons':checks}


def verify_references(bundle, baselines):
    count = 0
    declared = bundle['evidence_inputs']
    blocks = bundle['source_windows']['blocks']
    def walk(value):
        nonlocal count
        if isinstance(value, list):
            for child in value: walk(child)
        elif isinstance(value, dict):
            for ref in value.get('evidence_refs', []):
                count += 1
                assert ref['input'] in declared
                if ref['input'] in baselines:
                    target = pointer(baselines[ref['input']], ref['pointer'])
                    if 'expected' in ref: assert target == ref['expected']
                else:
                    assert ref['input'] == 'snapshot'
                    block = blocks[ref['block_id']]
                    if 'span' in ref:
                        a,b = ref['span']
                        assert 0 <= a < b <= block['trimmed_codepoints']
            for key, child in value.items():
                if key != 'evidence_refs': walk(child)
    walk(bundle)
    return {'references_checked':count, 'all_inputs_declared':True, 'all_targets_resolved':True}


def verify_html(bundle, path):
    raw = path.read_bytes()
    expected = bundle['source_evidence']['snapshot']
    assert len(raw) == expected['utf8_bytes'] and sha(raw) == expected['sha256']
    class Paragraphs(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.rows, self.headings, self.active, self.heading = [], [], None, None
        def handle_starttag(self, tag, attrs):
            if tag == 'p':
                self.active = [dict(attrs), []]; self.rows.append(self.active)
            if tag == 'h2':
                self.heading = [dict(attrs), []]; self.headings.append(self.heading)
        def handle_data(self, text):
            if self.active is not None: self.active[1].append(text)
            if self.heading is not None: self.heading[1].append(text)
        def handle_endtag(self, tag):
            if tag == 'p': self.active = None
            if tag == 'h2': self.heading = None
    parser = Paragraphs(); parser.feed(raw.decode('utf-8'))
    for key, spec in bundle['source_windows']['blocks'].items():
        if spec['element_tag'] == 'p':
            attrs, parts = parser.rows[spec['paragraph_ordinal']-1]
        else:
            assert spec['element_tag'] == 'h2'
            attrs, parts = parser.headings[spec['h2_ordinal']-1]
            assert attrs.get('id') == spec['html_id']
        text = ''.join(parts); trimmed = text.strip()
        assert attrs.get('class') == spec['class']
        assert sha(text.encode()) == spec['raw_text_sha256']
        assert sha(trimmed.encode()) == spec['trimmed_text_sha256']
        assert len(trimmed) == spec['trimmed_codepoints']
        for anchor in spec.get('anchors', []):
            a,b = anchor['span']
            assert sha(trimmed[a:b].encode()) == anchor['sha256']
        if key == 'QIUCAI_TARGET':
            assert sha(trimmed.encode()) == bundle['source_evidence']['live_read']['target_trimmed_sha256']
            for candidate in bundle['comparison_input']['new_candidates']:
                assert candidate['day'] + '日' in trimmed
                assert ''.join(candidate['source_order']) in trimmed
    return {'snapshot_verified':True, 'blocks_verified':len(bundle['source_windows']['blocks'])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=DEFAULT)
    parser.add_argument('repo_root', nargs='?', default='.')
    parser.add_argument('--libokang-html', type=Path)
    args = parser.parse_args()
    bundle = json.loads(Path(args.input).read_text())
    inp = bundle.get('comparison_input', bundle)
    baselines = read_baselines(inp, Path(args.repo_root))
    result = evaluate(inp, baselines)
    if 'comparison_input' in bundle:
        assert result == bundle['verification']['comparison_projection'], 'saved projection mismatch'
        refs = verify_references(bundle, baselines)
        expected = bundle['verification'].get('evidence_reference_check')
        if expected is not None: assert refs == expected
        if args.libokang_html: verify_html(bundle, args.libokang_html)
    elif args.libokang_html:
        raise ValueError('HTML verification requires the final bundle')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
