#!/usr/bin/env python3
"""Check the one changed Xin-Hai order; reuse the pinned prior day result.

No five-element relations, day void computation, chart, or transmission
selection is run. Compatibility with this model does not adjudicate a text.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / 'study/data/wealth-ghost-cross-carrier-collation-2713-r1.json'
BASELINE_PATH = 'study/data/wealth-ghost-text-and-computability-2712-r1.json'


def verify_evidence_references(bundle, root=ROOT):
    """Resolve committed-record references and pinned snapshot-block locators."""
    if 'evidence_inputs' not in bundle:
        return {'references_checked':0}
    declared = bundle['evidence_inputs']
    metadata = declared['2712_data']
    assert metadata['path'] == BASELINE_PATH
    raw = (root / BASELINE_PATH).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == metadata['sha256']
    baseline = json.loads(raw)
    lines = {x['line_id']:x for x in baseline['source_evidence']['locators']['lines']}
    blocks = {x['id']:x for x in bundle['source_windows']['blocks']}
    assert len(blocks) == len(bundle['source_windows']['blocks'])
    count = 0
    def resolve(pointer):
        value = baseline
        for key in pointer.strip('/').split('/'):
            key = key.replace('~1','/').replace('~0','~')
            value = value[int(key)] if isinstance(value,list) else value[key]
        return value
    def visit(value):
        nonlocal count
        if isinstance(value,dict):
            if 'input' in value:
                assert value['input'] in declared, 'Undeclared evidence input'
                count += 1
                if value['input'] == '2712_data':
                    if 'pointer' in value:
                        target = resolve(value['pointer'])
                        if 'line_id' in value:
                            assert target['line_id'] == value['line_id']
                        if 'edge_id' in value:
                            assert target['id'] == value['edge_id']
                        if 'recorded_relation' in value:
                            assert target['relation'] == value['recorded_relation']
                    for line_id in value.get('electronic_line_ids',[]):
                        assert line_id in lines
                else:
                    block = blocks[value['block_id']]
                    if 'unicode_codepoint_start' in value:
                        assert 0 <= value['unicode_codepoint_start'] <= value['unicode_codepoint_end_exclusive'] <= block['trimmed_codepoints']
            for child in value.values():
                visit(child)
        elif isinstance(value,list):
            for child in value:
                visit(child)
    visit(bundle)
    return {'references_checked':count,'all_inputs_declared':True,'all_targets_resolved':True}


class Paragraphs(HTMLParser):
    """The declared DOM-text extraction, with no script execution."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self.active = None
    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            self.active = {'attributes':dict(attrs), 'parts':[]}
        elif tag == 'br' and self.active is not None:
            self.active['parts'].append('\n')
    def handle_data(self, value):
        if self.active is not None:
            self.active['parts'].append(value)
    def handle_endtag(self, tag):
        if tag == 'p' and self.active is not None:
            row = self.active
            row['dom_text'] = ''.join(row.pop('parts'))
            self.rows.append(row)
            self.active = None


def verify_source_snapshots(bundle, libokang, one_h):
    files = {'B_LIBOKANG':libokang, 'C_001H':one_h}
    blocks = {}
    for carrier_id, file in files.items():
        raw = file.read_bytes()
        metadata = bundle['carriers'][carrier_id]['snapshot']
        assert len(raw) == metadata['utf8_bytes']
        assert hashlib.sha256(raw).hexdigest() == metadata['sha256']
        parser = Paragraphs()
        parser.feed(raw.decode('utf-8'))
        for block in bundle['source_windows']['blocks']:
            if block['carrier_id'] != carrier_id:
                continue
            row = parser.rows[block['p_ordinal_1based']-1]
            text = row['dom_text']
            assert hashlib.sha256(text.encode()).hexdigest() == block['dom_text_utf8_sha256']
            assert hashlib.sha256(text.strip().encode()).hexdigest() == block['trimmed_text_utf8_sha256']
            if block['kind'] == 'SOURCE_TEXT':
                if carrier_id == 'B_LIBOKANG':
                    assert 'o' in row['attributes'].get('class','').split()
                else:
                    assert 'data-py' in row['attributes']
            blocks[block['id']] = text.strip()
    for alignment in bundle['source_windows']['alignments']:
        left = ''.join(blocks[key] for key in alignment['left_blocks'])
        right = ''.join(blocks[key] for key in alignment['right_blocks'])
        assert (left == right) == alignment['equal_after_declared_operation']
    new_order = ''.join(bundle['comparison_input']['new_candidate']['source_order'])
    for block_id in ['B_WEALTH_GHOST','C_WEALTH_GHOST']:
        assert '辛亥日三传'+new_order in blocks[block_id]


def evaluate(bundle, root=ROOT):
    data = bundle.get('comparison_input', bundle)
    assert data['schema'] == 'DALIUREN-CROSS-CARRIER-ORDER-CHECK-INPUT-2713-R1'
    reference = data['baseline']
    assert reference['path'] == BASELINE_PATH
    assert reference['record_pointer'] == '/verification/comparison_projection/records/0'
    raw = (root / BASELINE_PATH).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == reference['sha256']
    baseline = json.loads(raw)
    old = baseline['verification']['comparison_projection']['records'][0]
    old_input = baseline['computation_input']['records'][0]
    assert old['id'] == reference['record_id'] == 'CY-2712-01'
    candidate = data['new_candidate']
    branches = data['branch_order']
    assert branches == baseline['computation_input']['conventions']['branch_order']
    assert candidate['day'] == old['day'] == old_input['day']
    assert candidate['given_upper'] == old_input['upper_constraint']['branch']
    assert candidate['declared_stem_lodging'] == old_input['upper_constraint']['anchor_branch']
    order = candidate['source_order']
    assert len(order) == 3 and len(set(order)) == 3
    assert set(order) == set(old['source_order'])
    void = list(old['normal_void_branches'])
    steps = [(branches.index(order[i+1])-branches.index(order[i])) % 12 for i in [0,1]]
    position = (branches.index(candidate['given_upper'])-branches.index(candidate['declared_stem_lodging'])) % 12
    compatible = steps[0] == steps[1] == position
    delta = steps[0] if compatible else None
    seats = None if delta is None else [branches[(branches.index(x)-delta) % 12] for x in order]
    own_void = [x in void for x in order]
    seat_void = None if seats is None else [x in void for x in seats]
    codes = None if seat_void is None else [int(a)+2*int(b) for a,b in zip(own_void,seat_void)]
    prior = {k:old[k] for k in ['id','day','source_order','normal_void_branches','transmission_branch_void','conditional_plate']}
    new = {
        'id':candidate['id'], 'day':candidate['day'], 'source_order':order,
        'normal_void_branches':void, 'transmission_branch_void':own_void,
        'conditional_plate':{'successive_deltas':steps,'position_delta':position,
                             'compatible':compatible,'delta':delta,'candidate_seats':seats,
                             'seat_void':seat_void,'void_codes':codes},
    }
    controls = {
        'source_order_differs':order != prior['source_order'],
        'member_set_equal':set(order) == set(prior['source_order']),
        'prior_conflict_kept':not prior['conditional_plate']['compatible'] and prior['conditional_plate']['candidate_seats'] is None,
        'candidate_constraints_agree':compatible,
        'branch_void_stage_assignment_changed':own_void != prior['transmission_branch_void'],
    }
    result = {'schema':'DALIUREN-CROSS-CARRIER-ORDER-CHECK-2713-R1',
              'prior_reused':prior, 'new_candidate':new, 'comparisons':controls}
    expected = bundle.get('verification',{}).get('comparison_projection')
    if expected is not None and result != expected:
        raise ValueError('The one-candidate check differs from the saved projection')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path, default=DEFAULT)
    parser.add_argument('repo_root', nargs='?', type=Path, default=ROOT)
    parser.add_argument('--libokang-html', type=Path)
    parser.add_argument('--001h-html', type=Path, dest='one_h_html')
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    verify_evidence_references(source,args.repo_root)
    if args.libokang_html is not None or args.one_h_html is not None:
        assert args.libokang_html is not None and args.one_h_html is not None
        verify_source_snapshots(source,args.libokang_html,args.one_h_html)
    print(json.dumps(evaluate(source,args.repo_root),ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
