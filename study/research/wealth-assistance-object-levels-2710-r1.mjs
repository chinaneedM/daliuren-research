#!/usr/bin/env node
// Two source units: one stated day example and one uninstantiated stem-day group.
// Only the requested 13 directed element relations are evaluated.
import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ELEMENTS = ['木', '火', '土', '金', '水'];
const GENERATES = { 木: '火', 火: '土', 土: '金', 金: '水', 水: '木' };
const OVERCOMES = { 木: '土', 火: '金', 土: '水', 金: '木', 水: '火' };
const INVERSE = {
  SAME: 'SAME', GENERATES: 'GENERATED_BY', GENERATED_BY: 'GENERATES',
  OVERCOMES: 'OVERCOME_BY', OVERCOME_BY: 'OVERCOMES',
};
const BRANCH_ELEMENTS = { 卯: '木', 申: '金', 辰: '土', 酉: '金', 丑: '土', 巳: '火' };

export function relation(from, to) {
  assert(ELEMENTS.includes(from) && ELEMENTS.includes(to));
  if (from === to) return 'SAME';
  if (GENERATES[from] === to) return 'GENERATES';
  if (GENERATES[to] === from) return 'GENERATED_BY';
  if (OVERCOMES[from] === to) return 'OVERCOMES';
  if (OVERCOMES[to] === from) return 'OVERCOME_BY';
  throw new Error('Unclassified element relation');
}

function edge(id, from, fromElement, to, toElement) {
  const r = relation(fromElement, toElement);
  assert.equal(relation(toElement, fromElement), INVERSE[r]);
  return { id, from, from_element: fromElement, to, to_element: toElement, relation: r };
}

export function evaluate() {
  const sourceA = {
    id: 'CY-2710-01', source_unit_type: 'SPECIFIC_DAY_EXAMPLE',
    day: '丁卯', day_stem: '丁', day_branch: '卯',
    stem_top_branch: '申', branch_top_branch: '辰',
    source_day_night: null,
    source_day_word: {
      text: '日', electronic_line_number: 517, line_type: 1,
      ordinary_web_window_displays_word: true,
      supplied_by_inference: false,
    },
  };
  const sourceB = {
    id: 'CY-2710-02', source_unit_type: 'UNINSTANTIATED_STEM_DAY_GROUP',
    day_group_as_supplied: '六丙日组', day_stem: '丙', day_branch: null,
    source_day_group_main_text: '六丙',
    source_day_word: {
      text: '日', electronic_line_number: 520, line_type: 2,
      ordinary_web_window_displays_word: false,
      supplied_by_inference: false,
    },
    given_transmissions: ['酉', '丑', '巳'], source_day_night: 'NIGHT',
    source_relation_wording_for_transmissions: '三传作财',
    source_general_symbols: ['贵', '勾', '常'],
    common_general_element_as_supplied: '土',
  };

  const aEdges = {
    day_stem_to_stem_top: edge('A1', '日干丁', '火', '干上申', '金'),
    branch_top_to_stem_top: edge('A2', '支上辰', '土', '干上申', '金'),
    day_stem_to_branch_top: edge('A3', '日干丁', '火', '支上辰', '土'),
    day_branch_to_branch_top: edge('A4', '日支卯', '木', '支上辰', '土'),
  };

  // Recognize only the given branch set; do not select or reorder transmissions.
  assert.deepEqual([...sourceB.given_transmissions].sort(), [...'巳酉丑'].sort());
  const groupElement = '金';
  const bGroupEdges = {
    day_stem_to_group: edge('B1', '日干丙', '火', '给定三传通常合局', groupElement),
    general_group_to_group: edge('B2', '源给土将群', '土', '给定三传通常合局', groupElement),
    day_stem_to_general_group: edge('B3', '日干丙', '火', '源给土将群', '土'),
  };
  const bMemberComparisons = sourceB.given_transmissions.map((branch, index) => ({
    branch,
    branch_element: BRANCH_ELEMENTS[branch],
    day_stem_to_branch: edge(`B${4 + index}`, '日干丙', '火', `给定三传支${branch}`, BRANCH_ELEMENTS[branch]),
    general_group_to_branch: edge(`B${7 + index}`, '源给土将群', '土', `给定三传支${branch}`, BRANCH_ELEMENTS[branch]),
  }));

  const directedRecords = [
    ...Object.values(aEdges), ...Object.values(bGroupEdges),
    ...bMemberComparisons.map(x => x.day_stem_to_branch),
    ...bMemberComparisons.map(x => x.general_group_to_branch),
  ];
  assert.equal(directedRecords.length, 13);
  const bWealthMembers = bMemberComparisons.filter(x => x.day_stem_to_branch.relation === 'OVERCOMES').map(x => x.branch);
  const bGeneratedMembers = bMemberComparisons.filter(x => x.general_group_to_branch.relation === 'GENERATES').map(x => x.branch);

  return {
    schema: 'DALIUREN-WEALTH-ASSISTANCE-OBJECT-LEVELS-2710-R1',
    source_evidence: {
      status: 'VERIFIED_ELECTRONIC_ONLY',
      verifier: 'ROOT_REREAD_WEB_AND_FIXED_PUBLIC_JSON',
      url: 'https://www.shidianguji.com/zh/book/NCL06574A/chapter/1mjycluwkr3t5',
      ordinary_web_window: 'L196-L198',
      electronic_line_window: [516, 522],
      original_image_collated: false,
      current_session_source_characters_confirmed: true,
    },
    scope: {
      source_units: 2,
      specific_day_examples: 1,
      uninstantiated_stem_day_groups: 1,
      directed_relation_records: 13,
      group_element_is_usual_association_only: true,
      source_explicitly_states_metal_group: false,
      source_explicitly_states_each_branch_is_metal: false,
      operational_group_transformation_adjudicated: false,
      complete_chart_generated: false,
      transmissions_selected: false,
      day_group_expanded_into_six_charts: false,
      heavenly_generals_arranged: false,
      full_120_pair_enumeration_performed: false,
      prediction_or_efficacy_output: false,
      direction: 'FROM -> TO',
    },
    units: {
      A: {
        ...sourceA,
        edges: aEdges,
        relation_flags: {
          stem_top_is_day_stem_wealth_candidate: aEdges.day_stem_to_stem_top.relation === 'OVERCOMES',
          branch_top_generates_stem_top: aEdges.branch_top_to_stem_top.relation === 'GENERATES',
          day_stem_generates_helper: aEdges.day_stem_to_branch_top.relation === 'GENERATES',
          helper_generates_day_stem: aEdges.day_stem_to_branch_top.relation === 'GENERATED_BY',
          branch_top_is_day_branch_wealth_candidate: aEdges.day_branch_to_branch_top.relation === 'OVERCOMES',
        },
        not_reported_source_fields: {
          calendar_date: null, occupied_hour: null, month_general: null,
          day_night: null, year_and_fate: null,
        },
        uncomputed_properties: {
          conventional_xun_void: {
            value: null,
            status: 'DERIVABLE_FROM_GIVEN_DAY_UNDER_STANDARD_CONVENTION_NOT_COMPUTED',
          },
          relative_plate_shift: {
            value: null,
      status: 'DERIVABLE_FROM_GIVEN_BRANCH_PAIR_UNDER_DECLARED_PLATE_CONVENTION_NOT_COMPUTED',
          },
          general_assignments: { value: null, status: 'NOT_ARRANGED_OR_VERIFIED' },
        },
      },
      B: {
        ...sourceB,
        group_element_by_usual_trine_association: groupElement,
        group_edges: bGroupEdges,
        member_comparisons: bMemberComparisons,
        relation_flags: {
          group_is_day_stem_wealth_candidate: bGroupEdges.day_stem_to_group.relation === 'OVERCOMES',
          all_members_are_day_stem_wealth_candidates: bWealthMembers.length === sourceB.given_transmissions.length,
          general_group_generates_trine_group: bGroupEdges.general_group_to_group.relation === 'GENERATES',
          general_group_generates_every_member: bGeneratedMembers.length === sourceB.given_transmissions.length,
          day_stem_generates_helper: bGroupEdges.day_stem_to_general_group.relation === 'GENERATES',
          helper_generates_day_stem: bGroupEdges.day_stem_to_general_group.relation === 'GENERATED_BY',
        },
        not_reported_source_fields: {
          calendar_date: null, specific_day_branch: null,
          occupied_hour: null, month_general: null, year_and_fate: null,
        },
        uncomputed_properties: {
          conventional_xun_void: {
            value: null,
            status: 'NO_SINGLE_DAY_INSTANTIATED_FROM_SOURCE_DAY_GROUP',
          },
          general_to_transmission_assignment: {
            value: null,
            status: 'NOT_ARRANGED_NOT_INFERRED_FROM_LIST_ORDER',
          },
        },
        member_comparison_limit: 'The source gives the three named generals one common earth element. Each branch is compared with that element, without assigning any named general to any transmission position.',
      },
    },
    summary: {
      directed_relation_records: directedRecords.length,
      A_directed_relation_records: Object.keys(aEdges).length,
      B_directed_relation_records: Object.keys(bGroupEdges).length + bMemberComparisons.length * 2,
      B_day_stem_wealth_members: bWealthMembers,
      B_members_generated_by_source_earth_element: bGeneratedMembers,
      assistants_generate_day_stem: {
        A: aEdges.day_stem_to_branch_top.relation === 'GENERATED_BY',
        B: bGroupEdges.day_stem_to_general_group.relation === 'GENERATED_BY',
      },
    },
    boundary_checks: {
      only_given_source_units_used: true,
      given_transmission_order_preserved: true,
      collective_and_member_relations_separated: true,
      element_comparison_does_not_require_named_general_pairing: true,
      night_is_given_only_for_B: true,
      source_missing_fields_are_separate_from_uncomputed_derivatives: true,
      missing_hour_is_not_claimed_to_make_every_derived_property_impossible: true,
      author_intent_and_practical_effect_not_adjudicated: true,
    },
  };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.stdout.write(`${JSON.stringify(evaluate(), null, 2)}\n`);
}
