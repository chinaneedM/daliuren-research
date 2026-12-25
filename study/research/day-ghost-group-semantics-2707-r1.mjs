#!/usr/bin/env node
// SESSION-2707 independent symbol relation control, outside the repository.
// This models only the explicitly listed main elements and yin/yang signs.
// It does not model charts, hidden stems, seasonal strength, or textual scope.
import assert from 'node:assert/strict';

const stems = [
  ['甲', 'WOOD', 'YANG'], ['乙', 'WOOD', 'YIN'],
  ['丙', 'FIRE', 'YANG'], ['丁', 'FIRE', 'YIN'],
  ['戊', 'EARTH', 'YANG'], ['己', 'EARTH', 'YIN'],
  ['庚', 'METAL', 'YANG'], ['辛', 'METAL', 'YIN'],
  ['壬', 'WATER', 'YANG'], ['癸', 'WATER', 'YIN'],
].map(([symbol, element, polarity]) => ({ symbol, element, polarity }));

const branches = [
  ['子', 'WATER', 'YANG'], ['丑', 'EARTH', 'YIN'],
  ['寅', 'WOOD', 'YANG'], ['卯', 'WOOD', 'YIN'],
  ['辰', 'EARTH', 'YANG'], ['巳', 'FIRE', 'YIN'],
  ['午', 'FIRE', 'YANG'], ['未', 'EARTH', 'YIN'],
  ['申', 'METAL', 'YANG'], ['酉', 'METAL', 'YIN'],
  ['戌', 'EARTH', 'YANG'], ['亥', 'WATER', 'YIN'],
].map(([symbol, element, polarity]) => ({ symbol, element, polarity }));

const overcomes = {
  WOOD: 'EARTH', FIRE: 'METAL', EARTH: 'WATER',
  METAL: 'WOOD', WATER: 'FIRE',
};

const rows = stems.flatMap(day => branches.map(branch => {
  const relationGhost = overcomes[branch.element] === day.element;
  const samePolarity = day.polarity === branch.polarity;
  return {
    stem: day.symbol,
    branch: branch.symbol,
    relation_ghost: relationGhost,
    same_polarity: samePolarity,
    strict_same_polarity_ghost: relationGhost && samePolarity,
    opposite_polarity_overcoming: relationGhost && !samePolarity,
  };
}));

const candidates = stems.map(({ symbol }) => {
  const own = rows.filter(row => row.stem === symbol);
  const names = key => own.filter(row => row[key]).map(row => row.branch);
  return {
    stem: symbol,
    relation_ghost: names('relation_ghost'),
    strict_same_polarity_ghost: names('strict_same_polarity_ghost'),
    opposite_polarity_overcoming: names('opposite_polarity_overcoming'),
  };
});

const totals = {
  symbol_pairs: rows.length,
  relation_ghost: rows.filter(row => row.relation_ghost).length,
  strict_same_polarity_ghost: rows.filter(row => row.strict_same_polarity_ghost).length,
  opposite_polarity_overcoming: rows.filter(row => row.opposite_polarity_overcoming).length,
};

// These transcriptions were supplied by the parent after visual reading.
// Preserve the printed ordering; do not reorder the Fire/Metal groups to fit
// the comparison table or fill the final two-stem/four-branch group by zip.
const cuiyanGroups = [
  { group: 1, stems: ['甲', '乙'], branches: ['申', '酉'] },
  { group: 2, stems: ['丙', '丁'], branches: ['亥', '子'] },
  { group: 3, stems: ['戊', '己'], branches: ['寅', '卯'] },
  { group: 4, stems: ['庚', '辛'], branches: ['巳', '午'] },
  { group: 5, stems: ['壬', '癸'], branches: ['辰', '戌', '丑', '未'] },
];
const tanyuanPrinted = [
  ['甲', '庚', '申'], ['乙', '辛', '酉'],
  ['丙', '壬', '子'], ['丁', '癸', '亥'],
  ['戊', '甲', '寅'], ['己', '乙', '卯'],
  ['庚', '丙', '午'], ['辛', '丁', '巳'],
  ['壬', '戊', '辰'], ['癸', '己', '未'],
].map(([stem, ghost_stem, branch]) => ({ stem, ghost_stem, branch }));

const key = row => `${row.stem}${row.branch}`;
const relationByKey = new Map(rows.map(row => [key(row), row]));
const stemBySymbol = new Map(stems.map(row => [row.symbol, row]));
const branchBySymbol = new Map(branches.map(row => [row.symbol, row]));
const pair = (stem, branch) => ({ ...relationByKey.get(`${stem}${branch}`) });
const asSet = pairs => new Set(pairs.map(key));
// Set differences follow the fixed day-stem then 子..亥 order in `rows`.
const difference = (left, right) => {
  const a = asSet(left), b = asSet(right);
  return rows.filter(row => a.has(key(row)) && !b.has(key(row)));
};
const intersection = (left, right) => {
  const a = asSet(left), b = asSet(right);
  return rows.filter(row => a.has(key(row)) && b.has(key(row)));
};
const summarize = pairs => ({
  pairs: pairs.length,
  unique_pairs: asSet(pairs).size,
  relation_ghost: pairs.filter(row => row.relation_ghost).length,
  strict_same_polarity_ghost: pairs.filter(row => row.strict_same_polarity_ghost).length,
  opposite_polarity_overcoming: pairs.filter(row => row.opposite_polarity_overcoming).length,
});
const allRelationGhosts = rows.filter(row => row.relation_ghost);
const allStrictGhosts = rows.filter(row => row.strict_same_polarity_ghost);

const cartesianPairs = cuiyanGroups.flatMap(group =>
  group.stems.flatMap(stem => group.branches.map(branch => pair(stem, branch))));
const cartesianMissing = difference(allRelationGhosts, cartesianPairs);
const cartesianExtra = difference(cartesianPairs, allRelationGhosts);

const tanyuanRows = tanyuanPrinted.map(printed => {
  const day = stemBySymbol.get(printed.stem);
  const ghostStem = stemBySymbol.get(printed.ghost_stem);
  const ghostBranch = branchBySymbol.get(printed.branch);
  return {
    ...printed,
    ...pair(printed.stem, printed.branch),
    ghost_stem_overcomes_day: overcomes[ghostStem.element] === day.element,
    ghost_stem_same_polarity_as_day: ghostStem.polarity === day.polarity,
    ghost_stem_and_branch_same_element: ghostStem.element === ghostBranch.element,
    ghost_stem_and_branch_same_polarity: ghostStem.polarity === ghostBranch.polarity,
  };
});

const zippedGroups = cuiyanGroups.map(group => {
  if (group.stems.length !== group.branches.length) {
    return {
      group: group.group,
      status: 'CARDINALITY_MISMATCH',
      stem_count: group.stems.length,
      branch_count: group.branches.length,
      pairs: null,
    };
  }
  return {
    group: group.group,
    status: 'COMPUTED_AS_EXPLANATORY_CANDIDATE',
    stem_count: group.stems.length,
    branch_count: group.branches.length,
    pairs: group.stems.map((stem, index) => pair(stem, group.branches[index])),
  };
});
const zipFirstFour = zippedGroups.slice(0, 4).flatMap(group => group.pairs);
const tanyuanFirstEight = tanyuanRows.slice(0, 8);
const cartesianSet = asSet(cartesianPairs);
const tanyuanSet = asSet(tanyuanRows);

const controls = [['甲', '酉'], ['丙', '亥'], ['丙', '子'], ['壬', '戌'], ['癸', '丑']]
  .map(([stem, branch]) => {
    const group = cuiyanGroups.find(item => item.stems.includes(stem));
    const zip = zippedGroups.find(item => item.group === group.group);
    return {
      ...pair(stem, branch),
      cuiyan_group: group.group,
      in_group_cartesian_candidate: cartesianSet.has(`${stem}${branch}`),
      in_tanyuan_printed_rows: tanyuanSet.has(`${stem}${branch}`),
      positional_zip_status: zip.status,
      in_group_positional_zip: zip.pairs === null ? null : asSet(zip.pairs).has(`${stem}${branch}`),
    };
  });

const minimalCounterexample = rows.find(row => row.relation_ghost && !row.strict_same_polarity_ghost);
const sharedPositive = rows.find(row => row.strict_same_polarity_ghost);
assert.equal(totals.symbol_pairs, 120);
assert.equal(totals.relation_ghost, totals.strict_same_polarity_ghost + totals.opposite_polarity_overcoming);
assert.deepEqual([minimalCounterexample.stem, minimalCounterexample.branch], ['甲', '酉']);
assert.deepEqual([sharedPositive.stem, sharedPositive.branch], ['甲', '申']);
assert.equal(cartesianPairs.length, asSet(cartesianPairs).size);
assert.equal(cartesianMissing.length + cartesianExtra.length, 0);
assert.equal(difference(tanyuanRows, allStrictGhosts).length, 0);
assert.equal(zipFirstFour.length, 8);
assert.equal(zippedGroups[4].status, 'CARDINALITY_MISMATCH');
assert.equal(zippedGroups[4].pairs, null);

const result = {
  schema: 'DALIUREN-DAY-GHOST-SYMBOL-RELATIONS-2707-R2',
  scope: {
    domain: '10 day-stem symbols × 12 branch symbols',
    relation_ghost: 'The branch main element overcomes the day-stem element.',
    excluded: ['720 chart positions', 'hidden stems', 'seasonal strength', 'exhaustiveness of practical divination rules'],
    grouped_classical_table_alignment: 'NOT_ASSUMED',
    classical_author_intent: 'UNADJUDICATED',
    transcription_origin: 'Parent-provided visual transcription; independently checked here only as symbol relations.',
  },
  stems,
  branches,
  overcomes,
  totals,
  candidates,
  minimal_counterexample: minimalCounterexample,
  shared_positive_control: sharedPositive,
  source_transcriptions: {
    cuiyan_figure7_right_line: '甲乙用申酉丙丁用亥子戊己用寅卯庚辛用',
    cuiyan_figure7_left_continuation: '巳午壬癸用辰戌丑未',
    cuiyan_groups: cuiyanGroups,
    tanyuan_print23_rows: tanyuanPrinted,
    tanyuan_print21_condition: '阳克阳阴克阴',
    tanyuan_print22_broad_relation_wording: '克我者为鬼又为官杀',
  },
  grouped_cartesian_candidate: {
    status: 'EXPLANATORY_CANDIDATE_NOT_AUTHOR_INTENT',
    pairs: cartesianPairs,
    summary: summarize(cartesianPairs),
    all_relation_ghosts_missing_from_candidate: cartesianMissing,
    candidate_outside_all_relation_ghosts: cartesianExtra,
    set_equals_all_relation_ghosts: cartesianMissing.length === 0 && cartesianExtra.length === 0,
  },
  tanyuan_printed_comparison: {
    rows: tanyuanRows,
    summary: summarize(tanyuanRows),
    strict_candidate_count: allStrictGhosts.length,
    strict_candidates_not_printed: difference(allStrictGhosts, tanyuanRows),
    printed_outside_strict_candidates: difference(tanyuanRows, allStrictGhosts),
    all_relation_ghosts_not_printed: difference(allRelationGhosts, tanyuanRows),
    scope: 'Set inclusion does not establish that the printed table intends an exhaustive list.',
  },
  positional_zip_candidate: {
    status: 'EXPLANATORY_CANDIDATE_NOT_AUTHOR_INTENT',
    groups: zippedGroups,
    first_four_summary: summarize(zipFirstFour),
    tanyuan_first_eight_summary: summarize(tanyuanFirstEight),
    common_pairs_with_tanyuan_first_eight: intersection(zipFirstFour, tanyuanFirstEight),
    first_four_zip_not_in_tanyuan_first_eight: difference(zipFirstFour, tanyuanFirstEight),
    tanyuan_first_eight_not_in_first_four_zip: difference(tanyuanFirstEight, zipFirstFour),
    scope: 'The first four groups can be zipped mechanically, but positional pairing is not stated. The final group is not zipped or truncated.',
  },
  distinguishing_controls: controls,
  rows,
};

process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
