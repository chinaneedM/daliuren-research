#!/usr/bin/env python3
"""Recompute and validate the D8 97-case parity-first audit."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'study/data/jingwei-parity-2812-r1.json'
OUTPUT = ROOT / 'study/data/zhizhi-single-97-audit-2821-r1.json'
STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
CYCLE = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
RANK_ORDER = {'孟': 0, '仲': 1, '季': 2}

def uniq(value):
    return ''.join(dict.fromkeys(value or ''))

def rank_of_ground(branch):
    if branch in '寅巳申亥':
        return '孟'
    if branch in '子卯午酉':
        return '仲'
    return '季'

def parity_filter(pool, day_stem):
    result = ''.join(b for b in pool if BRANCHES.index(b) % 2 == STEMS.index(day_stem) % 2)
    return result or pool

def main():
    source = json.loads(SOURCE.read_text(encoding='utf-8'))
    audit = json.loads(OUTPUT.read_text(encoding='utf-8'))
    source_rows = [r for r in source['rows'] if len(r['eligible']) == 1]
    assert len(source_rows) == 97
    source_by_key = {r['key']: r for r in source_rows}
    assert len(source_by_key) == 97
    rows = audit['rows']
    assert len(rows) == 97
    for row in rows:
        original = source_by_key[row['key']]
        day = row['key'][:2]
        lesson = int(row['key'][2:])
        day_index = CYCLE.index(day)
        raw = uniq(original['raw'])
        parity = parity_filter(raw, day[0])
        ranks = {upper: rank_of_ground(ground) for upper, ground in original['ground'].items()}
        best = min(RANK_ORDER[ranks[b]] for b in raw)
        rank_pool = ''.join(b for b in raw if RANK_ORDER[ranks[b]] == best)
        rank_then_parity = parity_filter(rank_pool, day[0])
        observed_values = {v for v in (original.get('J'), original.get('G')) if v and v != '□'}
        assert len(observed_values) == 1
        observed = next(iter(observed_values))
        assert parity == original['eligible'] == row['audit']['parity_first']
        assert rank_pool == row['audit']['rank_pool_before_parity']
        assert rank_then_parity == original['rank_first'] == row['audit']['rank_then_parity']
        assert observed == original['observed'] == row['audit']['observed']
        assert row['audit']['day_index'] == day_index
        assert row['audit']['page'] == 65 + day_index * 6 + (lesson - 1) // 2
        assert row['audit']['half'] == ('上' if lesson % 2 else '下')
    summary = audit['summary']
    assert summary['cases'] == 97
    assert summary['parity_first_matches_JG'] == 96
    assert summary['rank_then_parity_matches_JG'] == 57
    assert summary['order_differences'] == 41
    assert summary['divergent_parity_matches'] == 40
    assert summary['divergent_rank_matches'] == 1
    assert summary['parity_exception'] == ['乙酉6']
    assert summary['priority_after_乙酉六'] == 40
    assert summary['controls'] == 56
    assert len(audit['priority_cases']) == 40
    assert len(audit['control_cases']) == 56
    assert len(audit['latest_2819_2820_overlap_audit']) == 16
    assert summary['latest_batch_same_slot'] == 1
    assert summary['latest_batch_anchor'] == 1
    assert summary['latest_batch_other_half'] == 14
    direct = audit['direct_417_same_slot']
    assert direct['witness_id'] == 'DLR-WIT-6293'
    assert direct['page'] == 193 and direct['half'] == '下'
    assert '亥水乘丁发用' in ' '.join(direct['facts_checked'])
    assert [r['key'] for r in rows if r['J'] == '□'] == ['戊子7', '壬子7']
    assert [r['key'] for r in rows if r['G'] == '□'] == ['甲子6']
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))

if __name__ == '__main__':
    main()
