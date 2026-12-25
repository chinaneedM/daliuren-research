#!/usr/bin/env node
/**
 * SESSION-2713: one changed source order, one conditional calculation.
 * Usage: node study/research/cross-carrier-order-2713-r1.mjs [INPUT.json] [REPO_ROOT]
 * Default input: study/data/wealth-ghost-cross-carrier-collation-2713-r1.json
 * The prior result and normal void branches are read from SHA-pinned 2712 data.
 * No five-element edge, day-cycle result, other example, or full chart is run.
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isDeepStrictEqual } from 'node:util';

const INPUT_SCHEMA = 'DALIUREN-CROSS-CARRIER-ORDER-CHECK-INPUT-2713-R1';
const OUTPUT_SCHEMA = 'DALIUREN-CROSS-CARRIER-ORDER-CHECK-2713-R1';
const DEFAULT_INPUT = 'study/data/wealth-ghost-cross-carrier-collation-2713-r1.json';
const REUSED_KEYS = ['id', 'day', 'source_order', 'normal_void_branches', 'transmission_branch_void', 'conditional_plate'];
const modulo12 = value => ((value % 12) + 12) % 12;
const own = (object, key) => Object.hasOwn(object, key);

function pointerGet(document, pointer) {
  assert(typeof pointer === 'string' && (pointer === '' || pointer.startsWith('/')), 'Invalid JSON Pointer');
  if (pointer === '') return document;
  let cursor = document;
  for (const encoded of pointer.slice(1).split('/')) {
    assert(!/~(?:[^01]|$)/u.test(encoded), 'Invalid JSON Pointer escape');
    const key = encoded.replaceAll('~1', '/').replaceAll('~0', '~');
    if (Array.isArray(cursor)) assert(/^(0|[1-9][0-9]*)$/u.test(key), 'Invalid array index');
    assert(cursor !== null && typeof cursor === 'object' && own(cursor, key), 'Baseline record pointer is unreachable');
    cursor = cursor[key];
  }
  return cursor;
}

export function comparisonProjection(output) {
  return Object.fromEntries(['schema', 'prior_reused', 'new_candidate', 'comparisons'].map(key => [key, output[key]]));
}

export function verifySavedProjection(output, bundle) {
  if (bundle.verification && own(bundle.verification, 'comparison_projection')) {
    // Object field order is irrelevant; source sequence order remains material.
    assert.deepEqual(comparisonProjection(output), bundle.verification.comparison_projection,
      'Stored cross-carrier order projection differs from the independent result');
  }
}

export function evaluate(inputOrBundle, repoRoot = process.cwd()) {
  const input = own(inputOrBundle, 'comparison_input') ? inputOrBundle.comparison_input : inputOrBundle;
  assert.equal(input?.schema, INPUT_SCHEMA);
  assert.deepEqual(input.branch_order, [...'子丑寅卯辰巳午未申酉戌亥']);
  assert.equal(input.baseline.prior_result_is_not_modified, true);
  assert.match(input.baseline.sha256, /^[0-9a-f]{64}$/u);
  assert.deepEqual(input.baseline.reuse, ['day', 'normal_void_branches', 'source_order', 'conditional_plate', 'transmission_branch_void']);
  assert.equal(input.model_scope.relation_edges_recomputed, 0);
  assert.equal(input.model_scope.other_two_examples_recomputed, false);
  assert.equal(input.model_scope.full_charts, 0);
  assert.equal(input.model_scope.physical_version_adjudication, false);
  assert.equal(input.model_scope.original_text_repaired, false);

  const baselinePath = resolve(repoRoot, input.baseline.path);
  const bytes = readFileSync(baselinePath);
  const actualSha256 = createHash('sha256').update(bytes).digest('hex');
  assert.equal(actualSha256, input.baseline.sha256, 'The complete pinned 2712 JSON bytes changed');
  const baseline = JSON.parse(bytes.toString('utf8'));
  const originalRecord = pointerGet(baseline, input.baseline.record_pointer);
  assert.equal(originalRecord.id, input.baseline.record_id);
  const priorReused = Object.fromEntries(REUSED_KEYS.map(key => {
    assert(own(originalRecord, key), `The pinned prior result lacks ${key}`);
    return [key, structuredClone(originalRecord[key])];
  }));

  const branches = input.branch_order;
  const candidate = input.new_candidate;
  assert.equal(candidate.day, priorReused.day, 'The admitted change must not change the day');
  const oldGiven = baseline.computation_input.records.find(record => record.id === originalRecord.id);
  assert(oldGiven, 'The old source input must remain traceable');
  assert.equal(oldGiven.day, candidate.day);
  assert.equal(oldGiven.upper_constraint.role, 'stem_upper');
  assert.equal(candidate.given_upper, oldGiven.upper_constraint.branch, 'The admitted change must not change the upper branch');
  assert.equal(candidate.declared_stem_lodging, oldGiven.upper_constraint.anchor_branch, 'The admitted change must not change the declared lodging');
  assert.deepEqual(priorReused.source_order, oldGiven.transmission_source_order, 'The reused result must retain its own old source order');
  assert.deepEqual(candidate.carrier_ids, ['B_LIBOKANG', 'C_001H'], 'The two carriers share one admitted new order calculation');
  assert(Array.isArray(candidate.source_order) && candidate.source_order.length === 3);
  assert(candidate.source_order.every(branch => branches.includes(branch)));
  assert(branches.includes(candidate.given_upper) && branches.includes(candidate.declared_stem_lodging));
  assert.equal(priorReused.normal_void_branches.length, 2);
  assert(priorReused.normal_void_branches.every(branch => branches.includes(branch)));

  // Only the new candidate order is evaluated here. The old conditional_plate
  // and its phase flags remain copied data, without re-executing their model.
  const sourceOrder = [...candidate.source_order];
  const reusedVoidBranches = [...priorReused.normal_void_branches];
  const voidSet = new Set(reusedVoidBranches);
  const branchVoid = sourceOrder.map(branch => voidSet.has(branch));
  const successiveDeltas = sourceOrder.slice(1).map((branch, index) => modulo12(branches.indexOf(branch) - branches.indexOf(sourceOrder[index])));
  const positionDelta = modulo12(branches.indexOf(candidate.given_upper) - branches.indexOf(candidate.declared_stem_lodging));
  const compatible = successiveDeltas[0] === successiveDeltas[1] && successiveDeltas[0] === positionDelta;
  const delta = compatible ? successiveDeltas[0] : null;
  const candidateSeats = compatible ? sourceOrder.map(branch => branches[modulo12(branches.indexOf(branch) - delta)]) : null;
  const seatVoid = compatible ? candidateSeats.map(branch => voidSet.has(branch)) : null;
  const voidCodes = compatible ? branchVoid.map((value, index) => Number(value) + 2 * Number(seatVoid[index])) : null;
  const newCandidate = {
    id: candidate.id,
    day: candidate.day,
    source_order: sourceOrder,
    normal_void_branches: reusedVoidBranches,
    transmission_branch_void: branchVoid,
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

  const memberSet = sequence => [...new Set(sequence)].sort();
  const comparisons = {
    source_order_differs: !isDeepStrictEqual(priorReused.source_order, sourceOrder),
    member_set_equal: isDeepStrictEqual(memberSet(priorReused.source_order), memberSet(sourceOrder)),
    prior_conflict_kept: priorReused.conditional_plate.compatible === false
      && ['delta', 'candidate_seats', 'seat_void', 'void_codes'].every(key => priorReused.conditional_plate[key] === null),
    candidate_constraints_agree: compatible,
    branch_void_stage_assignment_changed: !isDeepStrictEqual(priorReused.transmission_branch_void, branchVoid),
  };
  const output = {
    schema: OUTPUT_SCHEMA,
    prior_reused: priorReused,
    new_candidate: newCandidate,
    comparisons,
    diagnostics: {
      baseline_relative_path: input.baseline.path,
      baseline_sha256_verified: actualSha256,
      baseline_record_pointer: input.baseline.record_pointer,
      prior_result_recomputed: false,
      normal_xunkong_recomputed: false,
      new_source_orders_computed: 1,
      carriers_sharing_new_order: [...candidate.carrier_ids],
      relation_edges_recomputed: 0,
      other_examples_recomputed: 0,
      full_charts_constructed: 0,
      transmissions_selected: 0,
      production_imports: 0,
      original_source_order_repaired: false,
      source_term_equivalence_proved: false,
      physical_version_adjudicated: false,
      scope: 'Only the supplied changed order under the declared fixed-translation and succession model; old results remain pinned, and agreement does not establish textual priority or authorial transmission rules.',
    },
  };
  verifySavedProjection(output, inputOrBundle);
  return output;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  assert(process.argv.length <= 4, 'Supply at most an input path and repository root');
  const repoRoot = resolve(process.argv[3] ?? process.cwd());
  const inputPath = process.argv[2] ? resolve(process.argv[2]) : resolve(repoRoot, DEFAULT_INPUT);
  const document = JSON.parse(readFileSync(inputPath, 'utf8'));
  const output = evaluate(document, repoRoot);
  process.stdout.write(`${JSON.stringify(output, null, 2)}\n`);
}
