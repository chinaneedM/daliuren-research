#!/usr/bin/env node
/**
 * SESSION-2714 independent finite check.
 * Usage: node cross-section-ghost-wealth-2714-r1.mjs [INPUT.json] [REPO_ROOT]
 * Default input is study/data/wealth-ghost-cross-section-role-audit-2714-r1.json.
 * Only two supplied orders and one new day's normal voids are computed.
 * The Bingshen voids, both comparison records and the older Xinhai conflict are
 * copied from complete SHA-verified prior JSON files. No element edge is run.
 */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isDeepStrictEqual } from 'node:util';

const INPUT_SCHEMA = 'DALIUREN-CROSS-SECTION-GHOST-WEALTH-INPUT-2714-R1';
const OUTPUT_SCHEMA = 'DALIUREN-CROSS-SECTION-GHOST-WEALTH-CHECK-2714-R1';
const DEFAULT_INPUT = 'study/data/wealth-ghost-cross-section-role-audit-2714-r1.json';
const REUSED_FIELDS = ['day', 'source_order', 'normal_void_branches', 'transmission_branch_void', 'conditional_plate'];
const own = (object, key) => Object.hasOwn(object, key);
const modulo12 = value => ((value % 12) + 12) % 12;

function getPointer(document, pointer) {
  assert(typeof pointer === 'string' && (pointer === '' || pointer.startsWith('/')), 'Invalid baseline pointer');
  if (pointer === '') return document;
  let value = document;
  for (const encoded of pointer.slice(1).split('/')) {
    assert(!/~(?:[^01]|$)/u.test(encoded), 'Invalid pointer escape');
    const key = encoded.replaceAll('~1', '/').replaceAll('~0', '~');
    if (Array.isArray(value)) assert(/^(0|[1-9][0-9]*)$/u.test(key), 'Invalid array index');
    assert(value !== null && typeof value === 'object' && own(value, key), 'Unreachable baseline pointer');
    value = value[key];
  }
  return value;
}

function priorProjection(record) {
  return Object.fromEntries(REUSED_FIELDS.map(key => {
    assert(own(record, key), `The prior result lacks ${key}`);
    return [key, structuredClone(record[key])];
  }));
}

function computeOneNewDay(day, stems, branches) {
  const symbols = [...day];
  assert.equal(symbols.length, 2);
  const stemIndex = stems.indexOf(symbols[0]);
  const branchIndex = branches.indexOf(symbols[1]);
  assert(stemIndex >= 0 && branchIndex >= 0, 'Illegal day symbols');
  // Solve only this supplied day, keeping its stem fixed; no day-family or
  // chart-domain enumeration is performed.
  let cycleIndex = stemIndex;
  while (cycleIndex < 60 && cycleIndex % 12 !== branchIndex) cycleIndex += 10;
  assert(cycleIndex < 60, 'The supplied stem and branch do not form a cycle day');
  const startIndex = cycleIndex - stemIndex;
  const occupied = new Set(Array.from({ length: 10 }, (_, offset) => branches[(startIndex + offset) % 12]));
  const normalVoid = branches.filter(branch => !occupied.has(branch));
  assert.equal(normalVoid.length, 2);
  return {
    day_cycle_index: cycleIndex,
    decade_start_day: stems[0] + branches[startIndex % 12],
    normal_void_branches: normalVoid,
  };
}

function conditionalPlate(source, branches, voidBranches) {
  const order = source.source_order;
  const voidSet = new Set(voidBranches);
  const branchVoid = order.map(branch => voidSet.has(branch));
  const differences = order.slice(1).map((branch, index) => modulo12(branches.indexOf(branch) - branches.indexOf(order[index])));
  assert.equal(source.given_upper === null, source.declared_stem_lodging === null, 'An upper-position constraint needs both branches');
  if (source.given_upper !== null) {
    assert(branches.includes(source.given_upper));
    assert(branches.includes(source.declared_stem_lodging));
  }
  const positionDelta = source.given_upper === null ? null
    : modulo12(branches.indexOf(source.given_upper) - branches.indexOf(source.declared_stem_lodging));
  const compatible = differences[0] === differences[1]
    && (positionDelta === null || differences[0] === positionDelta);
  const delta = compatible ? differences[0] : null;
  const seats = compatible ? order.map(branch => branches[modulo12(branches.indexOf(branch) - delta)]) : null;
  const seatVoid = compatible ? seats.map(branch => voidSet.has(branch)) : null;
  const codes = compatible ? branchVoid.map((flag, index) => Number(flag) + 2 * Number(seatVoid[index])) : null;
  return {
    transmission_branch_void: branchVoid,
    conditional_plate: {
      successive_deltas: differences,
      position_delta: positionDelta,
      compatible,
      delta,
      candidate_seats: seats,
      seat_void: seatVoid,
      void_codes: codes,
    },
  };
}

function bothEndsSomeModelVoid(record) {
  const plate = record.conditional_plate;
  return plate.compatible === true && plate.void_codes[0] > 0 && plate.void_codes[2] > 0;
}

function middleModelSolid(record) {
  const plate = record.conditional_plate;
  return plate.compatible === true && plate.void_codes[1] === 0;
}

export function comparisonProjection(output) {
  return Object.fromEntries(['schema', 'prior_reused', 'new_candidates', 'comparisons'].map(key => [key, output[key]]));
}

export function verifySavedProjection(output, bundle) {
  if (bundle.verification && own(bundle.verification, 'comparison_projection')) {
    assert.deepEqual(comparisonProjection(output), bundle.verification.comparison_projection,
      'Stored cross-section ghost-wealth projection differs from the independent result');
  }
}

export function evaluate(inputOrBundle, repoRoot = process.cwd()) {
  const input = own(inputOrBundle, 'comparison_input') ? inputOrBundle.comparison_input : inputOrBundle;
  assert.equal(input?.schema, INPUT_SCHEMA);
  const branches = input.branch_order;
  const stems = input.stem_order;
  assert.deepEqual(branches, [...'子丑寅卯辰巳午未申酉戌亥']);
  assert.deepEqual(stems, [...'甲乙丙丁戊己庚辛壬癸']);
  assert.deepEqual(Object.keys(input.baselines).sort(), ['s2712', 's2713']);
  assert.deepEqual(input.new_candidates.map(record => record.id), ['CY-2714-BINGSHEN', 'CY-2714-XINWEI']);
  assert.deepEqual(input.new_candidates.map(record => record.void_origin.kind), ['REUSE_PINNED_DAY', 'ONE_NEW_DAY_STANDARD_SEXAGENARY']);
  for (const [key, expected] of Object.entries({
    new_source_orders: 2, new_day_void_calculations: 1, old_day_void_recalculations: 0,
    relation_edge_recalculations: 0, full_charts: 0, production_imports: 0,
    source_cases_merged: false, original_text_repaired: false,
  })) assert.equal(input.model_scope[key], expected, `Unexpected admitted scope: ${key}`);

  const baselines = {};
  const verifiedFiles = {};
  for (const [key, pin] of Object.entries(input.baselines)) {
    assert.match(pin.sha256, /^[0-9a-f]{64}$/u);
    const bytes = readFileSync(resolve(repoRoot, pin.path));
    const digest = createHash('sha256').update(bytes).digest('hex');
    assert.equal(digest, pin.sha256, `Complete baseline SHA mismatch: ${key}`);
    baselines[key] = JSON.parse(bytes.toString('utf8'));
    verifiedFiles[key] = { path: pin.path, sha256: digest };
  }
  const referenced = input.new_candidates.map(source => {
    assert(own(baselines, source.reference_result.baseline));
    return getPointer(baselines[source.reference_result.baseline], source.reference_result.pointer);
  });
  assert.equal(referenced[0].id, 'CY-2712-03');
  assert.equal(referenced[1].id, 'XINHAI-LIBOKANG-001H-2713');
  const priorReused = { bing_shen: priorProjection(referenced[0]), xin_hai_bc: priorProjection(referenced[1]) };
  const olderXinhai = getPointer(baselines.s2712, '/verification/comparison_projection/records/0');
  assert.equal(olderXinhai.id, 'CY-2712-01');
  const olderStoredCompatible = olderXinhai.conditional_plate.compatible;

  let newDayVoidComputations = 0;
  let reusedDayVoidResults = 0;
  const newCandidates = input.new_candidates.map(source => {
    assert(Array.isArray(source.source_order) && source.source_order.length === 3);
    assert(source.source_order.every(branch => branches.includes(branch)));
    let dayResult;
    if (source.void_origin.kind === 'REUSE_PINNED_DAY') {
      assert(own(baselines, source.void_origin.baseline));
      const old = getPointer(baselines[source.void_origin.baseline], source.void_origin.record_pointer);
      assert.equal(source.day, old.day, 'A prior day result can only be reused for the same supplied day');
      dayResult = Object.fromEntries(['day_cycle_index', 'decade_start_day', 'normal_void_branches'].map(key => {
        assert(own(old, key));
        return [key, structuredClone(old[key])];
      }));
      reusedDayVoidResults += 1;
    } else {
      assert.equal(source.void_origin.kind, 'ONE_NEW_DAY_STANDARD_SEXAGENARY');
      dayResult = computeOneNewDay(source.day, stems, branches);
      newDayVoidComputations += 1;
    }
    const phase = conditionalPlate(source, branches, dayResult.normal_void_branches);
    // The stated middle-branch label is an independent text check. It is not
    // silently substituted for the ordered list or used to repair that list.
    const middleCheck = source.literal_middle_branch === null ? null : {
      declared: source.literal_middle_branch,
      listed_middle: source.source_order[1],
      matches: source.literal_middle_branch === source.source_order[1],
    };
    return {
      id: source.id,
      day: source.day,
      source_order: [...source.source_order],
      day_cycle_index: dayResult.day_cycle_index,
      decade_start_day: dayResult.decade_start_day,
      normal_void_branches: dayResult.normal_void_branches,
      void_origin: source.void_origin.kind,
      transmission_branch_void: phase.transmission_branch_void,
      conditional_plate: phase.conditional_plate,
      literal_middle_check: middleCheck,
    };
  });
  assert.equal(newDayVoidComputations, 1);
  assert.equal(reusedDayVoidResults, 1);

  const [bing, xin] = newCandidates;
  const oldBing = priorReused.bing_shen;
  const oldXin = priorReused.xin_hai_bc;
  const memberSet = order => [...new Set(order)].sort();
  const comparisons = {
    bing_same_day: bing.day === oldBing.day,
    bing_order_changed: !isDeepStrictEqual(bing.source_order, oldBing.source_order),
    bing_member_set_equal: isDeepStrictEqual(memberSet(bing.source_order), memberSet(oldBing.source_order)),
    bing_literal_middle_mismatch: bing.literal_middle_check !== null && bing.literal_middle_check.matches === false,
    bing_prior_both_ends_some_model_void: bothEndsSomeModelVoid(oldBing),
    bing_new_both_ends_some_model_void: bothEndsSomeModelVoid(bing),
    bing_prior_middle_model_solid: middleModelSolid(oldBing),
    bing_new_middle_model_solid: middleModelSolid(bing),
    xin_day_changed: xin.day !== oldXin.day,
    xin_order_changed: !isDeepStrictEqual(xin.source_order, oldXin.source_order),
    xin_member_set_equal: isDeepStrictEqual(memberSet(xin.source_order), memberSet(oldXin.source_order)),
    xin_normal_void_changed: !isDeepStrictEqual(xin.normal_void_branches, oldXin.normal_void_branches),
    xin_same_slot_void_pattern: isDeepStrictEqual(xin.conditional_plate.void_codes, oldXin.conditional_plate.void_codes),
    older_xinhai_conflict_preserved: olderStoredCompatible === false,
  };
  const output = {
    schema: OUTPUT_SCHEMA,
    prior_reused: priorReused,
    new_candidates: newCandidates,
    comparisons,
    diagnostics: {
      verified_baseline_files: verifiedFiles,
      new_day_void_computations: newDayVoidComputations,
      old_day_void_results_reused: reusedDayVoidResults,
      old_day_void_results_recomputed: 0,
      source_order_candidates_computed: newCandidates.length,
      relation_edges_computed: 0,
      production_imports: 0,
      full_charts_constructed: 0,
      transmissions_selected: 0,
      older_xinhai_stored_compatible: olderStoredCompatible,
      source_record_identities_merged: false,
      source_order_repaired: false,
      mathematical_compatibility_settles_textual_consistency: false,
      all_comparison_flags_required_true: false,
      predictive_or_efficacy_validation: false,
      scope: 'Two new source records remain separate from pinned earlier examples; one new normal-day void calculation, one reused day result, and only the stated conditional sequence model. Literal middle-role disagreement remains independent of arithmetic compatibility.',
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
  process.stdout.write(`${JSON.stringify(evaluate(document, repoRoot), null, 2)}\n`);
}
