#!/usr/bin/env node
/**
 * SESSION-2712: independent finite check of three supplied electronic examples.
 * Usage: node study/research/wealth-ghost-computability-2712-r1.mjs [INPUT_OR_RESEARCH_DATA.json]
 * Default input is study/data/wealth-ghost-text-and-computability-2712-r1.json
 * relative to the working directory (the repository root).
 *
 * The input fixes all 18 directed edges and preserves the transmission order.
 * No chart engine, transmission selection, general placement, calendar date,
 * missing-text repair, or other research implementation is imported or run.
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const INPUT_SCHEMA = 'DALIUREN-WEALTH-GHOST-COMPUTATION-INPUT-2712-R1';
const OUTPUT_SCHEMA = 'DALIUREN-WEALTH-GHOST-FINITE-CHECK-2712-R1';
const IDS = ['CY-2712-01', 'CY-2712-02', 'CY-2712-03'];
const EDGE_COUNTS = [6, 8, 4];
const modulo = (value, modulus) => ((value % modulus) + modulus) % modulus;
const own = (object, key) => Object.hasOwn(object, key);

function cycleSuccessors(cycle, elements) {
  assert.equal(cycle.length, elements.length, 'An element cycle must have five entries');
  assert.deepEqual([...cycle].sort(), [...elements].sort(), 'Each element must occur once in a cycle');
  return Object.fromEntries(cycle.map((element, index) => [element, cycle[(index + 1) % cycle.length]]));
}

function classifyRelation(from, to, generates, overcomes) {
  assert(own(generates, from) && own(generates, to), 'An edge endpoint has no declared element');
  if (from === to) return 'SAME_ELEMENT';
  if (generates[from] === to) return 'GENERATES';
  if (generates[to] === from) return 'GENERATED_BY';
  if (overcomes[from] === to) return 'OVERCOMES';
  if (overcomes[to] === from) return 'OVERCOME_BY';
  throw new Error('The declared cycles do not classify this directed pair');
}

function normalDecade(day, stems, branches) {
  const symbols = [...day];
  assert.equal(symbols.length, 2, 'A supplied day must contain one stem and one branch');
  const stemIndex = stems.indexOf(symbols[0]);
  const branchIndex = branches.indexOf(symbols[1]);
  assert(stemIndex >= 0 && branchIndex >= 0, 'Invalid supplied day symbols');
  // Keep the supplied stem fixed, and solve the branch coordinate in at most
  // six jumps. This is not a plate-domain or family-day enumeration.
  let dayIndex = stemIndex;
  while (dayIndex < 60 && dayIndex % 12 !== branchIndex) dayIndex += 10;
  assert(dayIndex < 60, 'The supplied stem/branch pair is not a legal cycle day');
  const decadeStartIndex = dayIndex - stemIndex;
  const presentBranches = new Set(Array.from({ length: 10 }, (_, offset) => branches[(decadeStartIndex + offset) % 12]));
  const voidBranches = branches.filter(branch => !presentBranches.has(branch));
  assert.equal(voidBranches.length, 2, 'A normal ten-day decade must omit two branches');
  return {
    dayIndex,
    startDay: stems[0] + branches[decadeStartIndex % 12],
    voidBranches,
  };
}

function sameBranchSet(left, right) {
  return left.length === 3 && right.length === 3 && new Set(left).size === 3
    && new Set(right).size === 3 && left.every(branch => right.includes(branch));
}

function requiredEdge(record, from, to) {
  const matches = record.edges.filter(edge => edge.from === from && edge.to === to);
  assert.equal(matches.length, 1, 'A derived control requires exactly one declared edge');
  return matches[0];
}

export function evaluate(inputOrBundle) {
  const input = own(inputOrBundle, 'computation_input') ? inputOrBundle.computation_input : inputOrBundle;
  assert.equal(input?.schema, INPUT_SCHEMA, 'Wrong finite-computation input schema');
  const conventions = input.conventions;
  const branches = conventions.branch_order;
  const stems = conventions.stem_order;
  const elements = conventions.elements;
  assert.deepEqual(branches, [...'子丑寅卯辰巳午未申酉戌亥']);
  assert.deepEqual(stems, [...'甲乙丙丁戊己庚辛壬癸']);
  assert.deepEqual(elements, ['木', '火', '土', '金', '水']);
  assert.equal(conventions.branch_elements.length, branches.length);
  assert.equal(conventions.stem_elements.length, stems.length);
  assert([...conventions.branch_elements, ...conventions.stem_elements].every(value => elements.includes(value)));
  assert.equal(conventions.source_term_equivalence_asserted, false);
  assert.equal(conventions.full_chart_or_transmission_selection, false);
  assert.deepEqual(input.records.map(record => record.id), IDS, 'Only the three admitted records may be evaluated');

  const branchElement = Object.fromEntries(branches.map((branch, index) => [branch, conventions.branch_elements[index]]));
  const stemElement = Object.fromEntries(stems.map((stem, index) => [stem, conventions.stem_elements[index]]));
  const generates = cycleSuccessors(conventions.generate_cycle, elements);
  const overcomes = cycleSuccessors(conventions.overcome_cycle, elements);
  for (const [element, group] of Object.entries(conventions.sanhe_sets)) {
    assert(elements.includes(element));
    assert.equal(group.length, 3);
    assert(group.every(branch => branches.includes(branch)));
    assert.equal(new Set(group).size, 3);
  }

  const records = input.records.map((source, recordIndex) => {
    assert.equal(source.edges.length, EDGE_COUNTS[recordIndex], 'Only the admitted edge list may be computed');
    assert.equal(new Set(source.edges.map(edge => edge.id)).size, source.edges.length);
    const sourceOrder = [...source.transmission_source_order];
    assert.equal(sourceOrder.length, 3);
    assert(sourceOrder.every(branch => branches.includes(branch)));
    const decade = normalDecade(source.day, stems, branches);
    const voidSet = new Set(decade.voidBranches);
    const matchingTrines = Object.entries(conventions.sanhe_sets).filter(([, group]) => sameBranchSet(sourceOrder, group));
    assert(matchingTrines.length <= 1, 'The source set cannot acquire multiple conventional trine labels');
    const trineElement = matchingTrines.length ? matchingTrines[0][0] : null;
    const memberElements = sourceOrder.map(branch => branchElement[branch]);
    const commonMemberElement = memberElements.every(value => value === memberElements[0]) ? memberElements[0] : null;

    const objects = {
      day_stem: stemElement[[...source.day][0]],
      day_branch: branchElement[[...source.day][1]],
      ...Object.fromEntries(memberElements.map((element, index) => [`transmission_${index + 1}`, element])),
    };
    if (trineElement !== null) objects.trine_group = trineElement;
    const upper = source.upper_constraint;
    if (upper !== null) {
      assert(['stem_upper', 'branch_upper'].includes(upper.role));
      assert(branches.includes(upper.branch) && branches.includes(upper.anchor_branch));
      if (upper.role === 'branch_upper') assert.equal(upper.anchor_branch, [...source.day][1], 'A branch-upper anchor must remain the supplied day branch');
      objects[upper.role] = branchElement[upper.branch];
    }
    const edges = source.edges.map(edge => {
      assert(own(objects, edge.from) && own(objects, edge.to), 'An edge may only use a declared, determinate object');
      const fromElement = objects[edge.from];
      const toElement = objects[edge.to];
      return { id: edge.id, from: edge.from, to: edge.to,
        from_element: fromElement, to_element: toElement,
        relation: classifyRelation(fromElement, toElement, generates, overcomes) };
    });

    const transmissionBranchVoid = sourceOrder.map(branch => voidSet.has(branch));
    const successiveDeltas = sourceOrder.slice(1).map((branch, index) => modulo(branches.indexOf(branch) - branches.indexOf(sourceOrder[index]), 12));
    const positionDelta = upper === null ? null : modulo(branches.indexOf(upper.branch) - branches.indexOf(upper.anchor_branch), 12);
    const compatible = successiveDeltas[0] === successiveDeltas[1]
      && (positionDelta === null || positionDelta === successiveDeltas[0]);
    // A common displacement is withheld whenever either sequence step or the
    // supplied upper-position constraint conflicts. No source order is repaired.
    const delta = compatible ? successiveDeltas[0] : null;
    const candidateSeats = compatible ? sourceOrder.map(branch => branches[modulo(branches.indexOf(branch) - delta, 12)]) : null;
    const seatVoid = compatible ? candidateSeats.map(branch => voidSet.has(branch)) : null;
    const voidCodes = compatible ? transmissionBranchVoid.map((branchVoid, index) => Number(branchVoid) + 2 * Number(seatVoid[index])) : null;
    return {
      id: source.id,
      day: source.day,
      source_order: sourceOrder,
      day_cycle_index: decade.dayIndex,
      decade_start_day: decade.startDay,
      normal_void_branches: decade.voidBranches,
      set_classification: { trine_element: trineElement, common_member_element: commonMemberElement },
      edges,
      transmission_branch_void: transmissionBranchVoid,
      upper_branch_void: upper === null ? null : voidSet.has(upper.branch),
      conditional_plate: {
        successive_deltas: successiveDeltas,
        position_delta: positionDelta,
        compatible,
        delta,
        candidate_seats: candidateSeats,
        seat_void: seatVoid,
        void_codes: voidCodes,
      },
    };
  });

  const [first, second, third] = records;
  const firstPlate = first.conditional_plate;
  const thirdPlate = third.conditional_plate;
  const secondDayEdges = [1, 2, 3].map(stage => requiredEdge(second, 'day_stem', `transmission_${stage}`));
  const thirdDayEdges = [1, 2, 3].map(stage => requiredEdge(third, 'day_stem', `transmission_${stage}`));
  const derivedControls = {
    case_1_constraint_conflict: !firstPlate.compatible,
    case_1_single_seat_withheld: ['delta', 'candidate_seats', 'seat_void', 'void_codes'].every(key => firstPlate[key] === null),
    case_2_is_not_complete_trine: second.set_classification.trine_element === null,
    case_2_all_members_day_wealth: secondDayEdges.every(edge => edge.relation === 'OVERCOMES'),
    case_2_upper_is_branch_void: second.upper_branch_void === true,
    case_2_upper_overcomes_stem_but_generates_branch: requiredEdge(second, 'branch_upper', 'day_stem').relation === 'OVERCOMES'
      && requiredEdge(second, 'branch_upper', 'day_branch').relation === 'GENERATES',
    case_3_not_all_members_day_ghost: !thirdDayEdges.every(edge => edge.relation === 'OVERCOME_BY'),
    case_3_not_both_ends_branch_void: !(third.transmission_branch_void[0] && third.transmission_branch_void[2]),
    case_3_both_ends_some_model_void: thirdPlate.compatible && thirdPlate.void_codes[0] > 0 && thirdPlate.void_codes[2] > 0,
    case_3_middle_model_solid: thirdPlate.compatible && thirdPlate.void_codes[1] === 0,
    case_3_middle_day_wealth: requiredEdge(third, 'day_stem', 'transmission_2').relation === 'OVERCOMES',
  };

  const output = {
    schema: OUTPUT_SCHEMA,
    records,
    derived_controls: derivedControls,
    diagnostics: {
      input_schema: input.schema,
      source_snapshot_sha256_declared: input.source_snapshot_sha256,
      source_line_range: input.source_line_range,
      source_reading_statuses: input.records.map(source => ({ id: source.id, day_reading_status: source.day_reading_status, source_lines: source.source_lines })),
      record_count: records.length,
      directed_edge_counts: records.map(record => record.edges.length),
      directed_edge_total: records.reduce((total, record) => total + record.edges.length, 0),
      conditional_compatible_record_count: records.filter(record => record.conditional_plate.compatible).length,
      source_order_repaired: false,
      source_terms_equated_to_void_codes: false,
      original_layout_verified: false,
      production_imports: 0,
      chart_constructions: 0,
      transmissions_selected: 0,
      actual_general_assignments: 0,
      day_family_instantiations: 0,
      predictive_or_efficacy_validation: false,
      scope: 'Only supplied days, eighteen directed edges, normal model voids, and explicitly conditional fixed-translation compatibility; no textual emendation or inference of authorial rule.',
    },
  };
  if (inputOrBundle.verification && own(inputOrBundle.verification, 'comparison_projection')) {
    // Deep comparison ignores object-key order but preserves array/source order.
    // A failed stored-projection check throws before the CLI writes any output.
    assert.deepEqual({
      schema: output.schema,
      records: output.records,
      derived_controls: output.derived_controls,
    }, inputOrBundle.verification.comparison_projection, 'Stored finite comparison projection differs from this independent computation');
  }
  return output;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  assert(process.argv.length <= 3, 'Supply at most one input JSON path');
  const inputPath = resolve(process.argv[2] ?? 'study/data/wealth-ghost-text-and-computability-2712-r1.json');
  const input = JSON.parse(readFileSync(inputPath, 'utf8'));
  process.stdout.write(`${JSON.stringify(evaluate(input), null, 2)}\n`);
}
