#!/usr/bin/env node
// Independent, finite relation check for two electronically verified examples.
// No chart construction, transmission selection, calendar, or prediction.
import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const elements = ['木', '火', '土', '金', '水'];
const generates = { 木: '火', 火: '土', 土: '金', 金: '水', 水: '木' };
const overcomes = { 木: '土', 火: '金', 土: '水', 金: '木', 水: '火' };
const inverseRelation = {
  SAME: 'SAME', GENERATES: 'GENERATED_BY', GENERATED_BY: 'GENERATES',
  OVERCOMES: 'OVERCOME_BY', OVERCOME_BY: 'OVERCOMES',
};

// Every result describes FROM -> TO, never an unspecified "self".
export function relation(from, to) {
  assert(elements.includes(from) && elements.includes(to));
  if (from === to) return 'SAME';
  if (generates[from] === to) return 'GENERATES';
  if (generates[to] === from) return 'GENERATED_BY';
  if (overcomes[from] === to) return 'OVERCOMES';
  if (overcomes[to] === from) return 'OVERCOME_BY';
  throw new Error('Unclassified five-element relation');
}

const stemElement = { 己: '土', 壬: '水' };
const branchElement = {
  子: '水', 丑: '土', 寅: '木', 卯: '木', 辰: '土', 巳: '火',
  午: '火', 未: '土', 申: '金', 酉: '金', 戌: '土', 亥: '水',
};
const branchOrder = [...'子丑寅卯辰巳午未申酉戌亥'];
const normalizedSet = xs => [...xs].sort((a, b) => branchOrder.indexOf(a) - branchOrder.indexOf(b)).join('');
const trineElements = new Map([
  [['申', '子', '辰'], '水'],
  [['亥', '卯', '未'], '木'],
  [['寅', '午', '戌'], '火'],
  [['巳', '酉', '丑'], '金'],
].map(([branches, element]) => [normalizedSet(branches), element]));

const suppliedCases = [
  {
    id: 'CY-2709-01', day: '己丑', day_stem: '己', day_branch: '丑',
    observed_position: '干上', observed_branch: '亥',
    given_transmissions: ['酉', '丑', '巳'],
    source_day_word: {
      text: '日', electronic_line_number: 511, line_type: 2,
      ordinary_web_window_displays_word: false,
      provenance: 'PUBLIC_JSON_SPECIAL_LINE_VERIFIED_BY_ROOT',
      supplied_by_inference: false,
    },
  },
  {
    id: 'CY-2709-02', day: '壬戌', day_stem: '壬', day_branch: '戌',
    observed_position: '支上', observed_branch: '午',
    given_transmissions: ['未', '卯', '亥'],
    source_day_word: {
      text: '日', electronic_line_number: 513, line_type: 2,
      ordinary_web_window_displays_word: false,
      provenance: 'PUBLIC_JSON_SPECIAL_LINE_VERIFIED_BY_ROOT',
      supplied_by_inference: false,
    },
  },
];

function edge(fromLabel, fromElement, toLabel, toElement) {
  const direct = relation(fromElement, toElement);
  // Check direction symmetry only on the requested edges; do not enumerate
  // a chart domain or a new 10-stem x 12-branch table.
  assert.equal(relation(toElement, fromElement), inverseRelation[direct]);
  return { from: fromLabel, from_element: fromElement,
    to: toLabel, to_element: toElement, relation: direct };
}

export function evaluate() {
const cases = suppliedCases.map(input => {
  const dayElement = stemElement[input.day_stem];
  const branchRefElement = branchElement[input.day_branch];
  const observedElement = branchElement[input.observed_branch];
  const groupElement = trineElements.get(normalizedSet(input.given_transmissions));
  assert(groupElement, 'The supplied branch set must be an identified usual trine set');
  const edges = {
    day_stem_to_group: edge('日干', dayElement, '给定三传合局', groupElement),
    group_to_observed: edge('给定三传合局', groupElement, '所见神', observedElement),
    day_stem_to_observed: edge('日干', dayElement, '所见神', observedElement),
    day_branch_to_observed: edge('日支', branchRefElement, '所见神', observedElement),
  };
  return {
    ...input,
    source_reading_status: 'VERIFIED_ELECTRONIC_ONLY',
    original_image_collated: false,
    group_element_by_usual_trine_association: groupElement,
    edges,
    observed_is_wealth_under_day_stem_reference:
      edges.day_stem_to_observed.relation === 'OVERCOMES',
    observed_is_wealth_under_day_branch_reference:
      edges.day_branch_to_observed.relation === 'OVERCOMES',
    observed_generates_day_stem:
      edges.day_stem_to_observed.relation === 'GENERATED_BY',
    observed_generates_day_branch:
      edges.day_branch_to_observed.relation === 'GENERATED_BY',
    reference_models_distinguishable:
      edges.day_stem_to_observed.relation !== edges.day_branch_to_observed.relation,
    interpretation_limit: 'Only relation discrimination under the stated reference candidates; no general attribution of author intent.',
  };
});

const directedRecordCount = cases.reduce((sum, item) => sum + Object.keys(item.edges).length, 0);
assert.equal(cases.length, 2);
assert.equal(directedRecordCount, 8);
return {
  schema: 'DALIUREN-WEALTH-FLOW-RELATIONS-2709-R2',
  source_evidence: {
    status: 'VERIFIED_ELECTRONIC_ONLY',
    verifier: 'ROOT_REREAD_WEB_AND_PUBLIC_JSON',
    url: 'https://www.shidianguji.com/zh/book/NCL06574A/chapter/1mjycluwkr3t5',
    ordinary_web_window: 'L190-L194',
    original_image_collated: false,
    observed_spirit_is_called_wealth_in_electronic_text: true,
    instruction_present_in_electronic_text: '勿作脱气言',
    full_day_expression_uses_special_line_records: true,
  },
  scope: {
    supplied_cases: 2,
    directed_relation_records: directedRecordCount,
    transmission_branches_are_given: true,
    transmission_selection_performed: false,
    chart_generation_performed: false,
    full_120_pair_enumeration_performed: false,
    fortune_or_efficacy_output: false,
    relation_orientation: 'FROM -> TO',
    group_element_method: 'STANDARD_FIVE_ELEMENT_PROXY_FOR_GIVEN_TRINE_BRANCH_SET',
    seasonal_or_operational_group_formation_adjudicated: false,
    reference_candidates_compared: ['DAY_STEM', 'DAY_BRANCH'],
    wealth_candidate_definition: 'The named reference element overcomes the observed branch main element.',
    generates_reference_candidate_definition: 'The observed branch main element generates the named reference element.',
  },
  cases,
  summary: {
    day_stem_generates_group: cases.filter(c => c.edges.day_stem_to_group.relation === 'GENERATES').length,
    group_generates_observed: cases.filter(c => c.edges.group_to_observed.relation === 'GENERATES').length,
    observed_is_day_stem_wealth: cases.filter(c => c.observed_is_wealth_under_day_stem_reference).length,
    observed_is_day_branch_wealth: cases.filter(c => c.observed_is_wealth_under_day_branch_reference).length,
    cases_distinguishing_reference_models: cases.filter(c => c.reference_models_distinguishable).map(c => c.id),
  },
  boundary_checks: {
    day_word_not_silently_supplied: cases.every(c => c.source_day_word.supplied_by_inference === false
      && c.source_day_word.line_type === 2),
    no_observed_spirit_generates_day_stem: cases.every(c => !c.observed_generates_day_stem),
    both_day_stems_still_generate_group: cases.every(c => c.edges.day_stem_to_group.relation === 'GENERATES'),
    two_generation_edges_do_not_mean_generation_of_original_reference: true,
    instruction_not_to_read_as_depletion_does_not_reverse_first_edge: true,
    day_branch_comparison_does_not_move_observed_spirit: true,
    source_electronic_verification_does_not_establish_original_page: true,
    interpretation_limit: 'Only the day-stem/day-branch reference candidates in these two examples are compared. No whole-book or cross-book rule, operational formation, prediction, or efficacy conclusion is assigned.',
  },
};
}

// Reusable as a pure relation/evaluate module; importing does not print or run it.
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.stdout.write(`${JSON.stringify(evaluate(), null, 2)}\n`);
}
