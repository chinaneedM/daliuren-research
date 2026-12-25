#!/usr/bin/env python3
"""Bounded checks of three supplied electronic examples, never a chart engine.

Source spellings and supplied order are inputs. Conditional plate constraints
are tested separately; a conflict withholds seats instead of repairing text.
The model's xunkong coordinates do not define the source term 空䧟.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / 'study/data/wealth-ghost-text-and-computability-2712-r1.json'


def verify_source_html(bundle, file):
    """Replay public JSON data only; never execute the containing HTML."""
    raw = file.read_bytes()
    evidence = bundle['source_evidence']
    assert hashlib.sha256(raw).hexdigest() == evidence['html_sha256']
    text = raw.decode('utf-8')
    marker = 'window._ROUTER_DATA = '
    start = text.index(marker) + len(marker)
    router, _ = json.JSONDecoder().raw_decode(text[start:])
    chapter = router['loaderData']['__session/(lang$)/book/$']
    rows = {}
    contents = {}
    for paragraph in chapter['paragraphList']:
        for line in json.loads(paragraph['content']).get('lines', []):
            key = line['lineId']
            if key.isdigit() and 466 <= int(key) <= 495:
                assert key not in rows
                contents[key] = line['content']
                rows[key] = {
                    'paragraph_id': str(paragraph['paragraphId']),
                    'line_id': key, 'line_type': line['lineType'],
                    'logic_sentence_id': line.get('logicSentenceId'),
                    'complete_content_utf8_sha256': hashlib.sha256(line['content'].encode()).hexdigest(),
                    'page_pass': line.get('pagePass'),
                }
    assert len(rows) == 30
    assert len(evidence['locators']['lines']) == 30
    assert {x['line_id'] for x in evidence['locators']['lines']} == set(rows)
    for locator in evidence['locators']['lines']:
        assert all(locator[k] == value for k, value in rows[locator['line_id']].items())
        assert locator['short_anchor'] in contents[locator['line_id']]
        if locator['line_type'] == 2:
            assert locator['special_line_literal'] == contents[locator['line_id']]


def evaluate(source):
    data = source.get('computation_input', source)
    assert data['schema'] == 'DALIUREN-WEALTH-GHOST-COMPUTATION-INPUT-2712-R1'
    convention = data['conventions']
    stems = convention['stem_order']
    branches = convention['branch_order']
    assert len(stems) == 10 and len(branches) == 12
    stem_element = dict(zip(stems, convention['stem_elements']))
    branch_element = dict(zip(branches, convention['branch_elements']))
    generates = dict(zip(convention['generate_cycle'], convention['generate_cycle'][1:] + convention['generate_cycle'][:1]))
    overcomes = dict(zip(convention['overcome_cycle'], convention['overcome_cycle'][1:] + convention['overcome_cycle'][:1]))
    cycle = [stems[i % 10] + branches[i % 12] for i in range(60)]

    def relation(a, b):
        if a == b:
            return 'SAME_ELEMENT'
        if generates[a] == b:
            return 'GENERATES'
        if generates[b] == a:
            return 'GENERATED_BY'
        if overcomes[a] == b:
            return 'OVERCOMES'
        if overcomes[b] == a:
            return 'OVERCOME_BY'
        raise ValueError('Unclassified element relation')

    records = []
    for record in data['records']:
        day = record['day']
        index = cycle.index(day)
        start = index // 10 * 10
        present = {cycle[i][1] for i in range(start, start + 10)}
        void = [b for b in branches if b not in present]
        order = list(record['transmission_source_order'])
        assert len(order) == 3 and len(set(order)) == 3
        values = [branch_element[x] for x in order]
        trine = next((element for element, members in convention['sanhe_sets'].items()
                      if set(members) == set(order)), None)
        common = values[0] if len(set(values)) == 1 else None
        objects = {'day_stem': stem_element[day[0]], 'day_branch': branch_element[day[1]]}
        objects.update({f'transmission_{i + 1}': element for i, element in enumerate(values)})
        if trine is not None:
            objects['trine_group'] = trine
        upper = record['upper_constraint']
        if upper is not None:
            objects[upper['role']] = branch_element[upper['branch']]
            if upper['role'] == 'branch_upper':
                assert upper['anchor_branch'] == day[1]
        edges = []
        for edge in record['edges']:
            a, b = objects[edge['from']], objects[edge['to']]
            edges.append({**edge, 'from_element': a, 'to_element': b, 'relation': relation(a, b)})

        successive = [(branches.index(order[i + 1]) - branches.index(order[i])) % 12 for i in [0, 1]]
        position = None if upper is None else (branches.index(upper['branch']) - branches.index(upper['anchor_branch'])) % 12
        compatible = successive[0] == successive[1] and (position is None or position == successive[0])
        delta = successive[0] if compatible else None
        seats = None if delta is None else [branches[(branches.index(x) - delta) % 12] for x in order]
        branch_void = [x in void for x in order]
        seat_void = None if seats is None else [x in void for x in seats]
        codes = None if seats is None else [int(a) + 2 * int(b) for a, b in zip(branch_void, seat_void)]
        records.append({
            'id': record['id'], 'day': day, 'source_order': order,
            'day_cycle_index': index, 'decade_start_day': cycle[start],
            'normal_void_branches': void,
            'set_classification': {'trine_element': trine, 'common_member_element': common},
            'edges': edges,
            'transmission_branch_void': branch_void,
            'upper_branch_void': None if upper is None else upper['branch'] in void,
            'conditional_plate': {
                'successive_deltas': successive, 'position_delta': position,
                'compatible': compatible, 'delta': delta,
                'candidate_seats': seats, 'seat_void': seat_void, 'void_codes': codes,
            },
        })

    assert [r['id'] for r in records] == ['CY-2712-01', 'CY-2712-02', 'CY-2712-03']
    a, b, c = records
    def edges_from_stem(record):
        return [edge['relation'] for edge in record['edges']
                if edge['from'] == 'day_stem' and edge['to'].startswith('transmission_')]
    def lookup(record, start, end):
        return next(edge['relation'] for edge in record['edges'] if edge['from'] == start and edge['to'] == end)
    c_codes = c['conditional_plate']['void_codes']
    controls = {
        'case_1_constraint_conflict': not a['conditional_plate']['compatible'],
        'case_1_single_seat_withheld': a['conditional_plate']['delta'] is None and a['conditional_plate']['candidate_seats'] is None,
        'case_2_is_not_complete_trine': b['set_classification']['trine_element'] is None,
        'case_2_all_members_day_wealth': edges_from_stem(b) == ['OVERCOMES'] * 3,
        'case_2_upper_is_branch_void': b['upper_branch_void'],
        'case_2_upper_overcomes_stem_but_generates_branch': lookup(b, 'branch_upper', 'day_stem') == 'OVERCOMES' and lookup(b, 'branch_upper', 'day_branch') == 'GENERATES',
        'case_3_not_all_members_day_ghost': edges_from_stem(c) != ['OVERCOME_BY'] * 3,
        'case_3_not_both_ends_branch_void': not (c['transmission_branch_void'][0] and c['transmission_branch_void'][2]),
        'case_3_both_ends_some_model_void': c_codes is not None and c_codes[0] > 0 and c_codes[2] > 0,
        'case_3_middle_model_solid': c_codes is not None and c_codes[1] == 0,
        'case_3_middle_day_wealth': lookup(c, 'day_stem', 'transmission_2') == 'OVERCOMES',
    }
    return {'schema': 'DALIUREN-WEALTH-GHOST-FINITE-CHECK-2712-R1', 'records': records, 'derived_controls': controls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path, default=DEFAULT)
    parser.add_argument('--source-html', type=Path, help='Optional saved public HTML with the pinned hash')
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    if args.source_html is not None:
        verify_source_html(data, args.source_html)
    output = evaluate(data)
    expected = data.get('verification', {}).get('comparison_projection')
    if expected is not None and expected != output:
        raise ValueError('Recomputed projection differs from the saved bounded verification')
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
