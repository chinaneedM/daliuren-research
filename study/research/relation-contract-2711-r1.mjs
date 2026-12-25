#!/usr/bin/env node
/**
 * SESSION-2711 independent, bounded data-contract validator.
 * Reads only the R1 contract and four pinned JSON inputs. No relation function,
 * chart construction, general placement, or production/research engine import.
 * A structural PASS preserves declared research boundaries; it does not decide
 * historical wording, authorial meaning, original-image status, or efficacy.
 */
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { isDeepStrictEqual } from 'node:util';
import { pathToFileURL } from 'node:url';

const INPUTS = {
  F08: ['study/data/ghost-labels-and-topic-scopes-2708-r1.json', '48d447c287ef1ff6befe75b0aa24bdadb7c12133307d299236100558b2cf0392'],
  C08: ['study/data/ghost-label-scope-controls-2708-r1.json', 'a6af7e398fbb43820776af157eba06628b42f3744a7ef2bafaab5e845d388296'],
  F09: ['study/data/relation-terms-referents-and-wealth-flow-2709-r1.json', '3448a8a5833104c371034c319e0b2ad4a160b2e5add38835544887a365210e91'],
  F10: ['study/data/wealth-assistance-object-levels-2710-r1.json', 'f09c910bc3ac25455b74c29ac9bfdead96e4c982a1f9ed5e5d1c0ea2a2bac450'],
};
const IDS = ['CY-2708-01', 'CY-2708-02', 'CY-2709-01', 'CY-2709-02', 'CY-2710-01', 'CY-2710-02'];
const MEMBER_IDS = ['transmission_1', 'transmission_2', 'transmission_3'];
const RESULT_COUNTS = [2, 2, 4, 4, 4, 9];
const STEM_POSITION = { object: 'stem_upper', slot: '干上', anchor: 'day_stem' };
const BRANCH_POSITION = { object: 'branch_upper', slot: '支上', anchor: 'day_branch' };
const STATE_RULES = {
  UNREPORTED_RESCUE: ['NOT_REPORTED', 'NOT_ASSESSED', null, ['CY-2708-01:rescue', 'CY-2708-02:rescue']],
  VOID_FROM_GIVEN_DAY: ['NOT_REPORTED', 'DERIVABLE_UNDER_DECLARED_CONVENTION', null, ['CY-2709-01:void_status', 'CY-2709-02:void_status', 'CY-2710-01:void_status']],
  PLATE_FROM_GIVEN_BRANCH_PAIR: ['NOT_REPORTED', 'DERIVABLE_UNDER_DECLARED_CONVENTION', null, ['CY-2710-01:relative_plate_shift']],
  FAMILY_DAY_NOT_SELECTED: ['NOT_REPORTED', 'UNDERDETERMINED_FOR_A_SINGLE_VALUE', null, ['CY-2710-02:specific_day_branch']],
  FAMILY_VOID_NOT_UNIQUE: ['NOT_REPORTED', 'UNDERDETERMINED_FOR_A_SINGLE_VALUE', null, ['CY-2710-02:void_status']],
  GIVEN_NIGHT: ['REPORTED', 'NOT_REQUIRED', 'NIGHT', ['CY-2710-02:day_night']],
  UNREPORTED_DAY_NIGHT: ['NOT_REPORTED', 'NOT_ASSESSED', null, ['CY-2710-01:day_night']],
  GENERAL_ASSIGNMENT_UNVERIFIED: ['NOT_REPORTED', 'NOT_ASSESSED', null, ['CY-2710-01:general_assignment', 'CY-2710-02:general_assignment']],
};
const has = (object, key) => object !== null && typeof object === 'object' && Object.hasOwn(object, key);
const plain = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const same = isDeepStrictEqual;
const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const escaped = value => String(value).replaceAll('~', '~0').replaceAll('/', '~1');
const ref = (input, pointer) => ({ input, pointer });
const sortedKeys = value => plain(value) ? Object.keys(value).sort() : [];

export function pointerGet(document, pointer) {
  if (typeof pointer !== 'string' || (pointer !== '' && !pointer.startsWith('/'))) throw new Error('Invalid JSON Pointer');
  if (pointer === '') return document;
  let value = document;
  for (const encoded of pointer.slice(1).split('/')) {
    if (/~(?:[^01]|$)/u.test(encoded)) throw new Error('Invalid JSON Pointer escape');
    const key = encoded.replaceAll('~1', '/').replaceAll('~0', '~');
    if (Array.isArray(value) && !/^(0|[1-9][0-9]*)$/u.test(key)) throw new Error('Invalid array index');
    if (!has(value, key)) throw new Error(`Unreachable JSON Pointer: ${pointer}`);
    value = value[key];
  }
  return value;
}

export function loadPinnedInputs(repoRoot) {
  const loaded = {};
  for (const [id, [relativePath]] of Object.entries(INPUTS)) {
    try {
      const bytes = fs.readFileSync(path.join(repoRoot, relativePath));
      loaded[id] = { path: relativePath, sha256: sha256(bytes), document: JSON.parse(bytes.toString('utf8')) };
    } catch (error) {
      loaded[id] = { path: relativePath, error: String(error.message) };
    }
  }
  return loaded;
}

export function validateContract(bundle, sources) {
  const errors = [];
  const check = (condition, code, where, reason) => {
    if (!condition) errors.push({ code, pointer: where, reason });
    return Boolean(condition);
  };
  const eq = (actual, expected, code, where, reason) => check(same(actual, expected), code, where, reason);
  const keys = (actual, expected, code, where) => eq(sortedKeys(actual), [...expected].sort(), code, where, 'Object keys differ from the bounded R1 structure');
  let sourceBindingsChecked = 0;
  let sourcePointersChecked = 0;

  check(plain(bundle), 'M01', '', 'Contract must be an object');
  eq(bundle?.schema, 'DALIUREN-RELATION-DATA-CONTRACT-2711-R1', 'M01', '/schema', 'Wrong contract schema');
  eq(bundle?.session, 'SESSION-2711', 'M01', '/session', 'Wrong research session');
  keys(bundle?.input_manifest, Object.keys(INPUTS), 'M01', '/input_manifest');
  for (const [id, [expectedPath, expectedHash]] of Object.entries(INPUTS)) {
    const actual = sources[id];
    eq(bundle?.input_manifest?.[id]?.path, expectedPath, 'M01', `/input_manifest/${id}/path`, 'Input path changed');
    eq(bundle?.input_manifest?.[id]?.sha256, expectedHash, 'M01', `/input_manifest/${id}/sha256`, 'Input pin changed');
    if (check(actual && !actual.error, 'M01', `/input_manifest/${id}`, 'Pinned input unreadable or invalid JSON')) {
      eq(actual.sha256, expectedHash, 'M01', `/input_manifest/${id}`, 'Pinned input bytes changed');
    }
  }
  const finish = () => ({
    valid: errors.length === 0,
    error_codes: [...new Set(errors.map(error => error.code))].sort(),
    diagnostics: errors,
    source_bindings_checked: sourceBindingsChecked,
    source_pointers_checked: sourcePointersChecked,
  });
  if (!plain(bundle) || Object.keys(INPUTS).some(id => !sources[id]?.document)) return finish();

  const sourceValue = sourceRef => {
    if (!plain(sourceRef) || !same(sortedKeys(sourceRef), ['input', 'pointer']) || !has(INPUTS, sourceRef.input)) throw new Error('Invalid source reference');
    return pointerGet(sources[sourceRef.input].document, sourceRef.pointer);
  };
  const checkRef = (sourceRef, where) => {
    try {
      const value = sourceValue(sourceRef);
      sourcePointersChecked += 1;
      return { valid: true, value };
    } catch (error) {
      check(false, 'M01', where, error.message);
      return { valid: false };
    }
  };
  const bound = (actual, expectedRef, code, where) => {
    eq(actual?.source_ref, expectedRef, code, `${where}/source_ref`, 'Source identity or field reference changed');
    const expectedValue = checkRef(expectedRef, `${where}/source_ref`);
    if (expectedValue.valid) eq(actual?.value, expectedValue.value, code, `${where}/value`, 'Bound value differs from the pinned input');
  };

  // Generic bindings are checked independently of the six per-record views.
  // Embedded source values remain opaque: they are data, not new contract nodes.
  // Mutation preimages/payloads are fixture data and are not live source views.
  function walk(value, where = '') {
    if (Array.isArray(value)) {
      value.forEach((entry, index) => walk(entry, `${where}/${index}`));
      return;
    }
    if (!plain(value)) return;
    if (has(value, 'source_ref') && has(value, 'value')) {
      const resolved = checkRef(value.source_ref, `${where}/source_ref`);
      if (resolved.valid) {
        sourceBindingsChecked += 1;
        const code = /^\/records\/\d+\/(?:native_results|native_conclusions)(?:\/|$)/u.test(where) ? 'M06' : 'M02';
        eq(value.value, resolved.value, code, `${where}/value`, 'Bound value differs from its declared source');
      }
      return;
    }
    if (has(value, 'input') && has(value, 'pointer')) {
      checkRef(value, where);
      return;
    }
    for (const [key, child] of Object.entries(value)) {
      if (where === '' && key === 'mutations') continue;
      walk(child, `${where}/${escaped(key)}`);
    }
  }
  walk(bundle);

  const records = Array.isArray(bundle.records) ? bundle.records : [];
  eq(records.map(record => record?.id), IDS, 'M03', '/records', 'The six source records must be retained once and in their declared order');
  const recordSpecs = IDS.map((id, index) => ({
    id,
    input: index < 2 ? 'F08' : index < 4 ? 'F09' : 'F10',
    base: index < 4 ? `/cases/${index % 2}` : `/source_records/${index % 2}`,
    kind: index === 5 ? 'DAY_STEM_FAMILY' : 'SPECIFIC_DAY',
  }));
  recordSpecs.forEach((spec, index) => {
    const record = records[index];
    const p = `/records/${index}`;
    if (!check(plain(record), 'M03', p, 'Missing source record')) return;
    eq(record.record_kind, spec.kind, 'M03', `${p}/record_kind`, 'Specific day and day-stem family cannot be exchanged');
    eq(record.source_record_ref, ref(spec.input, spec.base), 'M03', `${p}/source_record_ref`, 'Record reference changed');
    const objects = plain(record.objects) ? record.objects : {};
    const objectSpecs = { day_stem: ['DAY_STEM', `${spec.base}/day_stem`] };
    if (index !== 5) objectSpecs.day_branch = ['DAY_BRANCH', `${spec.base}/day_branch`];
    if (index < 2 || index === 4) {
      objectSpecs.stem_upper = ['BRANCH_SPIRIT', `${spec.base}/${index === 4 ? 'given_positions/干上' : 'stem_upper'}`];
      objectSpecs.branch_upper = ['BRANCH_SPIRIT', `${spec.base}/${index === 4 ? 'given_positions/支上' : 'branch_upper'}`];
    } else if (index < 4) objectSpecs.observed = ['BRANCH_SPIRIT', `${spec.base}/observed_branch`];
    const hasTransmissions = index === 2 || index === 3 || index === 5;
    if (hasTransmissions) {
      MEMBER_IDS.forEach((id, memberIndex) => { objectSpecs[id] = ['TRANSMISSION_MEMBER', `${spec.base}/given_transmissions/${memberIndex}`]; });
      objectSpecs.transmission_group = ['TRANSMISSION_GROUP', `${spec.base}/given_transmissions`];
    }
    if (index === 5) objectSpecs.general_group = ['HEAVENLY_GENERAL_GROUP', `${spec.base}/general_names_as_given`];
    keys(objects, Object.keys(objectSpecs), 'M03', `${p}/objects`);
    for (const [objectId, [kind, pointer]] of Object.entries(objectSpecs)) {
      const object = objects[objectId];
      const op = `${p}/objects/${objectId}`;
      eq(object?.kind, kind, 'M03', `${op}/kind`, 'Object identity layer changed');
      eq(object?.origin, 'SOURCE_GIVEN', 'M03', `${op}/origin`, 'Literal origin changed');
      bound(object?.literal, ref(spec.input, pointer), 'M02', `${op}/literal`);
      const expectedKeys = ['kind', 'literal', 'origin'];
      if (objectId === 'transmission_group') expectedKeys.push('members', 'model_element');
      if (index === 5 && (MEMBER_IDS.includes(objectId) || objectId === 'general_group')) expectedKeys.push('model_element');
      keys(object, expectedKeys, hasTransmissions ? 'M04' : 'M03', op);
    }
    const expectedPositions = index < 2 || index === 4 ? [STEM_POSITION, BRANCH_POSITION]
      : index < 4 ? [{ object: 'observed', slot: index === 2 ? '干上' : '支上', anchor: index === 2 ? 'day_stem' : 'day_branch' }] : [];
    eq(record.positions, expectedPositions, 'M03', `${p}/positions`, 'Given location or anchor changed; location does not choose the model reference');
    if (hasTransmissions) {
      const group = objects.transmission_group;
      eq(group?.members, MEMBER_IDS, 'M04', `${p}/objects/transmission_group/members`, 'Group membership or original order changed');
      eq(group?.literal?.value, MEMBER_IDS.map(id => objects[id]?.literal?.value), 'M04', `${p}/objects/transmission_group/literal/value`, 'Group literal and separate member identities disagree');
      bound(group?.model_element, ref(spec.input, `${spec.base}/${index === 5 ? 'trine_element_by_usual_association' : 'group_element_by_usual_trine_association'}`), 'M04', `${p}/objects/transmission_group/model_element`);
      if (index === 5) {
        const priorBranches = sourceValue(ref(spec.input, `${spec.base}/given_transmissions`));
        MEMBER_IDS.forEach((id, memberIndex) => bound(objects[id]?.model_element, ref('F10', `${spec.base}/component_elements_retained/${escaped(priorBranches[memberIndex])}`), 'M04', `${p}/objects/${id}/model_element`));
        bound(objects.general_group?.model_element, ref('F10', `${spec.base}/general_element_as_given`), 'M04', `${p}/objects/general_group/model_element`);
      }
    }
    const labelRef = index < 2 ? ref('F08', `${spec.base}/source_context_label`)
      : index < 4 ? ref('F09', `${spec.base}/source_term`)
        : index === 4 ? ref('F10', '/source_evidence/locators/lines/0/short_anchor')
          : ref('F10', `${spec.base}/source_transmission_predicate`);
    eq(record.source_labels?.length, 1, 'M02', `${p}/source_labels`, 'Local source label coverage changed');
    bound(record.source_labels?.[0], labelRef, 'M02', `${p}/source_labels/0`);

    eq(record.reference_scope, {
      model_reference: 'day_stem',
      preferred_candidate: index === 3 ? 'day_stem' : null,
      scope: 'THIS_RECORD_DECLARED_COMPARISON',
      distinguishes: index < 2 ? false : index < 4 ? index === 3 : null,
    }, 'M05', `${p}/reference_scope`, 'The declared candidate, discrimination or local scope changed');

    const native = Array.isArray(record.native_results) ? record.native_results : [];
    eq(native.length, RESULT_COUNTS[index], 'M06', `${p}/native_results`, 'Prior result coverage changed');
    const edgeKeys = ['day_stem_to_group', 'group_to_observed', 'day_stem_to_observed', 'day_branch_to_observed'];
    for (let resultIndex = 0; resultIndex < RESULT_COUNTS[index]; resultIndex += 1) {
      const result = native[resultIndex];
      const expectedType = index < 2 ? 'POSITION_REFERENCE_COMPARISON' : index < 4 ? 'BOUNDED_DIRECTED_EDGE' : 'BOUNDED_DIRECTED_EDGE_VECTOR';
      const pointer = index < 2 ? `/case_relation_audit/rows/${index * 2 + resultIndex}`
        : index < 4 ? `${spec.base}/edges/${edgeKeys[resultIndex]}`
          : `/computation_verification/comparison_projection/rows/${index === 4 ? resultIndex : 4 + resultIndex}`;
      eq(result?.native_type, expectedType, 'M06', `${p}/native_results/${resultIndex}/native_type`, 'Different native result structures cannot be flattened together');
      bound(result?.payload, ref(spec.input, pointer), 'M06', `${p}/native_results/${resultIndex}/payload`);
    }
    if (index === 5) bound(record.native_conclusions, ref('F10', '/computation_verification/comparison_projection/conclusions'), 'M06', `${p}/native_conclusions`);
    else check(!has(record, 'native_conclusions'), 'M06', `${p}/native_conclusions`, 'No new conclusion block is authorized for this record');
  });

  // M07 checks declared R1 state rules independently from the mutable views.
  const contract = bundle.contract ?? {};
  keys(contract.machine_checks, Array.from({ length: 12 }, (_, index) => `M${String(index + 1).padStart(2, '0')}`), 'M07', '/contract/machine_checks');
  eq(contract.source_states, ['REPORTED', 'EXPLICITLY_REPORTED_ABSENT', 'NOT_REPORTED', 'READING_UNRESOLVED'], 'M07', '/contract/source_states', 'Source and absence states changed');
  eq(contract.derivability_states, ['NOT_REQUIRED', 'NOT_ASSESSED', 'DERIVABLE_UNDER_DECLARED_CONVENTION', 'UNDERDETERMINED_FOR_A_SINGLE_VALUE'], 'M07', '/contract/derivability_states', 'Derivability states changed');
  eq(contract.calculation_states, ['NOT_COMPUTED', 'REUSED_PRIOR_RESULT'], 'M07', '/contract/calculation_states', 'Calculation states changed');
  eq(contract.evidence_layer, 'PINNED_PRIOR_RECORD', 'M07', '/contract/evidence_layer', 'Current verification layer changed');
  keys(contract.status_rules, Object.keys(STATE_RULES), 'M07', '/contract/status_rules');
  const expectedFields = Object.fromEntries(IDS.map(id => [id, []]));
  for (const [ruleId, [sourceState, derivability, reportedValue, appliesTo]] of Object.entries(STATE_RULES)) {
    const rule = contract.status_rules?.[ruleId];
    const axes = { source_state: sourceState, derivability, calculation_state: 'NOT_COMPUTED', reported_value: reportedValue, research_value: null, result_ref: null };
    eq(rule, { ...axes, applies_to: appliesTo }, 'M07', `/contract/status_rules/${ruleId}`, 'State rule values or applicable record fields changed');
    for (const address of appliesTo) {
      const [recordId, fieldId] = address.split(':');
      const recordIndex = IDS.indexOf(recordId);
      const spec = recordSpecs[recordIndex];
      expectedFields[recordId].push(fieldId);
      const field = records[recordIndex]?.fields?.[fieldId];
      const fp = `/records/${recordIndex}/fields/${fieldId}`;
      if (!check(plain(field), 'M07', fp, 'A declared bounded state field is missing')) continue;
      for (const [axis, value] of Object.entries(axes)) eq(field[axis], value, 'M07', `${fp}/${axis}`, 'Source, derivability and calculation axes must stay separate');
      eq(field.rule, ruleId, 'M07', `${fp}/rule`, 'State rule used outside its declared applicability');
      eq(field.evidence_layer, 'PINNED_PRIOR_RECORD', 'M07', `${fp}/evidence_layer`, 'Evidence layer changed');
      const basis = ruleId === 'VOID_FROM_GIVEN_DAY' ? ['day_stem', 'day_branch'] : ruleId === 'PLATE_FROM_GIVEN_BRANCH_PAIR' ? ['day_branch', 'branch_upper'] : [];
      eq(field.basis, basis, 'M07', `${fp}/basis`, 'Declared derivability basis changed');
      basis.forEach(objectId => check(has(records[recordIndex]?.objects, objectId), 'M07', `${fp}/basis`, 'Derivability basis is not present in this record'));
      const nativePointer = recordIndex < 2 ? `${spec.base}/rescue_information`
        : recordIndex < 4 ? `${spec.base}/not_computed_in_this_package/void_status`
          : `${spec.base}/field_status/${fieldId === 'void_status' ? 'conventional_xun_void' : fieldId}`;
      bound(field.native_status, ref(spec.input, nativePointer), 'M02', `${fp}/native_status`);
    }
  }
  IDS.forEach((id, index) => keys(records[index]?.fields, expectedFields[id], 'M07', `/records/${index}/fields`));

  // The family remains a single family, and reported names remain an unplaced group.
  const family = records[5];
  eq(family?.record_kind, 'DAY_STEM_FAMILY', 'M08', '/records/5/record_kind', 'The six-Bing family must not be instantiated');
  check(!has(family?.objects, 'day_branch'), 'M08', '/records/5/objects/day_branch', 'No specific day branch was selected');
  eq(family?.positions, [], 'M08', '/records/5/positions', 'No actual member-to-general or family chart position is given');
  for (const fieldId of ['specific_day_branch', 'void_status']) {
    for (const key of ['reported_value', 'research_value', 'result_ref']) eq(family?.fields?.[fieldId]?.[key], null, 'M08', `/records/5/fields/${fieldId}/${key}`, 'No single family instance value is supplied or computed');
  }
  for (const index of [4, 5]) {
    const field = records[index]?.fields?.general_assignment;
    for (const key of ['reported_value', 'research_value', 'result_ref']) eq(field?.[key], null, 'M08', `/records/${index}/fields/general_assignment/${key}`, 'Element comparisons do not create an actual general assignment');
    check(!has(records[index], 'general_assignment'), 'M08', `/records/${index}/general_assignment`, 'No actual placement result is authorized');
  }

  const conditionSpecs = [
    ['CY-2708-LABEL-RULE-1', 'F08', '/cuiyan_claims/contextual_labels/0', []],
    ['CY-2708-LABEL-RULE-2', 'F08', '/cuiyan_claims/contextual_labels/1', []],
    ['CY-2710-fan_zhan_yi_tong', 'F10', '/condition_scope/fan_zhan_yi_tong', ['CY-2710-01']],
    ['CY-2710-wealth_topic', 'F10', '/condition_scope/wealth_topic', ['CY-2710-02']],
    ['CY-2710-illness_topic', 'F10', '/condition_scope/illness_topic', ['CY-2710-02']],
  ];
  const conditions = Array.isArray(bundle.condition_uses) ? bundle.condition_uses : [];
  eq(conditions.map(item => item?.id), conditionSpecs.map(spec => spec[0]), 'M09', '/condition_uses', 'Conditional source uses changed');
  conditionSpecs.forEach(([id, input, pointer, candidates], index) => {
    const item = conditions[index];
    const p = `/condition_uses/${index}`;
    bound(item?.native_clause, ref(input, pointer), 'M02', `${p}/native_clause`);
    eq(item?.context_candidate_records, candidates, 'M09', `${p}/context_candidate_records`, 'Local antecedents cannot be inherited across cases');
    eq(item?.applied_as_instance_fact_to, [], 'M09', `${p}/applied_as_instance_fact_to`, 'A source conditional is not an instance fact');
    eq(item?.scope, index < 2 ? 'SOURCE_RULE_NOT_INSTANCE_ASSERTION' : 'LOCAL_ANTECEDENT_CANDIDATE_WIDER_SCOPE_UNRESOLVED', 'M09', `${p}/scope`, 'Source rule and limited contextual candidate must remain distinct');
    eq(item?.actual_outcome_validated, false, 'M10', `${p}/actual_outcome_validated`, 'No outcome validation was performed');
  });

  eq(bundle.scope, {
    new_sources: 0, new_witnesses: 0, new_original_pages: 0, new_relation_calculations: 0,
    production_changes: false, efficacy_validated: false,
    source_records: 6, specific_day_records: 5, day_stem_family_records: 1,
    prior_result_groups: { '2708_position_comparisons': 4, '2709_directed_edges': 8, '2710_directed_edges': 13 },
  }, 'M10', '/scope', 'This package only reuses existing evidence and results');
  eq(contract.structural_pass_settles_textual_meaning, false, 'M10', '/contract/structural_pass_settles_textual_meaning', 'Structural validation cannot settle textual interpretation');
  records.forEach((record, index) => {
    eq(record.current_evidence_review, 'PINNED_PROJECT_RECORDS_ONLY', 'M10', `/records/${index}/current_evidence_review`, 'Current evidence review cannot be promoted');
    eq(record.original_page_reviewed_this_package, false, 'M10', `/records/${index}/original_page_reviewed_this_package`, 'No original page was reviewed in this package');
    eq(record.actual_outcome_validated, false, 'M10', `/records/${index}/actual_outcome_validated`, 'No observed outcome was validated');
  });
  const provenanceSpecs = {
    F08: ['F08', '/evidence/cuiyan', 'source_id', 'new_witness', 'evidence_grade'],
    F09: ['F09', '/source_evidence/cuiyan', 'source_id', 'witness_id', 'grade'],
    F10: ['F10', '/source_evidence', 'source_id', 'witness_id', 'grade'],
    TY_COMMENTARY: ['F09', '/source_evidence/tanyuan', 'source_id', 'witness_id', null],
  };
  keys(bundle.inherited_source_contexts, Object.keys(provenanceSpecs), 'M10', '/inherited_source_contexts');
  for (const [key, [input, pointer, sourceKey, witnessKey, gradeKey]] of Object.entries(provenanceSpecs)) {
    const item = bundle.inherited_source_contexts?.[key];
    const p = `/inherited_source_contexts/${key}`;
    bound(item?.source_id, ref(input, `${pointer}/${sourceKey}`), 'M10', `${p}/source_id`);
    bound(item?.witness_id, ref(input, `${pointer}/${witnessKey}`), 'M10', `${p}/witness_id`);
    eq(item?.stored_provenance_ref, ref(input, pointer), 'M10', `${p}/stored_provenance_ref`, 'Inherited provenance location changed');
    if (gradeKey) bound(item?.grade, ref(input, `${pointer}/${gradeKey}`), 'M10', `${p}/grade`);
    else eq(item?.current_original_image_reviewed, false, 'M10', `${p}/current_original_image_reviewed`, 'Earlier facsimile review is not a new review in this package');
  }

  const categories = Array.isArray(bundle.control_categories) ? bundle.control_categories : [];
  const categoryIds = Array.from({ length: 14 }, (_, index) => `K${String(index + 1).padStart(2, '0')}`);
  eq(categories.map(item => item?.id), categoryIds, 'M11', '/control_categories', 'Fourteen bounded control categories must be retained');
  const expectedControls = [
    ['C08', 'SESSION-2708', '/controls'], ['F09', 'SESSION-2709', '/semantic_controls'], ['F10', 'SESSION-2710', '/semantic_controls'],
  ].flatMap(([input, session, pointer]) => sourceValue(ref(input, pointer)).map((item, index) => ({
    qualified_key: `${session}:${item.id}`, original_id: item.id, source_ref: ref(input, `${pointer}/${index}`),
  })));
  const crosswalk = Array.isArray(bundle.control_crosswalk) ? bundle.control_crosswalk : [];
  eq(crosswalk.length, expectedControls.length, 'M11', '/control_crosswalk', 'Old control coverage has a missing or extra entry');
  eq(crosswalk.map(item => item?.qualified_key).sort(), expectedControls.map(item => item.qualified_key).sort(), 'M11', '/control_crosswalk', 'Every old control must occur exactly once as a primary member');
  const primaryCounts = Object.fromEntries(categoryIds.map(id => [id, 0]));
  crosswalk.forEach((item, index) => {
    const p = `/control_crosswalk/${index}`;
    const expected = expectedControls.find(control => control.qualified_key === item.qualified_key);
    if (check(Boolean(expected), 'M11', `${p}/qualified_key`, 'Unknown inherited control')) {
      eq(item.original_id, expected.original_id, 'M11', `${p}/original_id`, 'Inherited control identity changed');
      eq(item.source_ref, expected.source_ref, 'M11', `${p}/source_ref`, 'Inherited control source location changed');
    }
    if (check(typeof item.primary_category === 'string' && categoryIds.includes(item.primary_category), 'M11', `${p}/primary_category`, 'Each control must have one existing primary category')) primaryCounts[item.primary_category] += 1;
    check(Array.isArray(item.related_categories) && item.related_categories.every(id => categoryIds.includes(id)) && new Set(item.related_categories).size === item.related_categories.length, 'M11', `${p}/related_categories`, 'Related categories must be valid and nonrepeating');
    eq(item.meaning_settled_by_structure, false, 'M11', `${p}/meaning_settled_by_structure`, 'Coverage checks cannot settle control meaning');
  });
  categories.forEach((item, index) => {
    const p = `/control_categories/${index}`;
    for (const key of ['title', 'research_constraint']) check(typeof item[key] === 'string' && item[key].length > 0, 'M11', `${p}/${key}`, 'A category must retain its description');
    for (const key of ['programmatically_checkable_if_explicitly_encoded', 'requires_documentary_semantic_review']) check(Array.isArray(item[key]) && item[key].length > 0 && item[key].every(value => typeof value === 'string' && value.length > 0), 'M11', `${p}/${key}`, 'Mechanical and documentary boundaries must both remain explicit');
    eq(item.structural_pass_settles_textual_meaning, false, 'M11', `${p}/structural_pass_settles_textual_meaning`, 'Category meaning requires documentary review');
    check(Number.isInteger(item.primary_member_count) && item.primary_member_count > 0 && item.primary_member_count === primaryCounts[item.id], 'M11', `${p}/primary_member_count`, 'Declared count must equal the number of primary assignments');
  });
  const expectedManual = [
    ref('F08', '/tanyuan_commentary/negation_scope'), ref('F08', '/tanyuan_commentary/open_class_marker'),
    ref('F08', '/cuiyan_claims/six_places_reference'), ref('F08', '/cuiyan_claims/special_line_candidate'),
    ref('F09', '/independent_review/corrections_applied'), ref('F10', '/independent_review/correction'),
  ];
  eq(bundle.manual_review_refs, expectedManual, 'M11', '/manual_review_refs', 'Inherited manual-review boundaries must remain available');

  const termSpecs = [
    ...Array.from({ length: 4 }, (_, index) => [`TY-TERM-${index + 1}`, 'F09', `/source_evidence/tanyuan/four_clauses/${index}/original_term`, `/source_evidence/tanyuan/four_clauses/${index}`, 'LOCAL_RELATION_DEFINITION']),
    ['CY-PRINT-NAME', 'F09', '/source_evidence/cuiyan/topic_roles/2/terms/0', '/source_evidence/cuiyan/topic_roles/2', 'LOCAL_SCENE_NAME'],
    ['CY-CAI-YAO', 'F09', '/source_evidence/cuiyan/topic_roles/3/terms/4', '/source_evidence/cuiyan/topic_roles/3', 'LOCAL_GENERAL_INTERPRETATION'],
    ['CY-QIU-CAI', 'F10', '/condition_scope/wealth_topic/source_anchor', '/condition_scope/wealth_topic', 'SOURCE_TOPIC_ANCHOR'],
  ];
  const terms = Array.isArray(bundle.term_uses) ? bundle.term_uses : [];
  eq(terms.map(item => item?.id), termSpecs.map(item => item[0]), 'M12', '/term_uses', 'The seven local term uses must remain separate');
  termSpecs.forEach(([id, input, rawPointer, scopePointer, kind], index) => {
    const item = terms[index];
    const p = `/term_uses/${index}`;
    bound(item?.raw_term, ref(input, rawPointer), 'M02', `${p}/raw_term`);
    bound(item?.native_scope, ref(input, scopePointer), 'M02', `${p}/native_scope`);
    eq(item?.usage_kind, kind, 'M12', `${p}/usage_kind`, 'A local definition, scene name and source topic have different uses');
    eq(item?.global_canonical_alias, null, 'M12', `${p}/global_canonical_alias`, 'No cross-book canonical alias is authorized');
    if (index < 4) eq(item?.scope_note_ref, ref('F09', '/source_evidence/tanyuan/window'), 'M12', `${p}/scope_note_ref`, 'The local definition window must remain attached');
  });
  return finish();
}

export function applyMutation(baseline, mutation) {
  if (!['replace', 'remove'].includes(mutation.operation)) throw new Error('Unsupported mutation operation');
  if (mutation.new_source_example !== false) throw new Error('An error injection is not a new source example');
  if (!same(pointerGet(baseline, mutation.pointer), mutation.before)) throw new Error(`Mutation ${mutation.id} preimage differs`);
  const clone = structuredClone(baseline);
  const split = mutation.pointer.lastIndexOf('/');
  if (split < 0) throw new Error('Root replacement is outside the bounded fixture set');
  const parent = pointerGet(clone, mutation.pointer.slice(0, split));
  const encodedKey = mutation.pointer.slice(split + 1);
  const key = encodedKey.replaceAll('~1', '/').replaceAll('~0', '~');
  if (mutation.operation === 'replace') {
    if (!has(mutation, 'after')) throw new Error('Replacement value missing');
    parent[key] = structuredClone(mutation.after);
  } else if (Array.isArray(parent)) parent.splice(Number(key), 1);
  else delete parent[key];
  return clone;
}

export function runContractChecks(bundle, sources) {
  const baseline = validateContract(bundle, sources);
  const mutations = (Array.isArray(bundle.mutations) ? bundle.mutations : []).map(mutation => {
    try {
      const changed = applyMutation(bundle, mutation);
      const result = validateContract(changed, sources);
      const expected = mutation.expected_error_codes;
      if (!Array.isArray(expected) || expected.length === 0 || !expected.every(code => /^M(?:0[1-9]|1[0-2])$/u.test(code))) throw new Error('Expected error codes malformed');
      return {
        id: mutation.id, rejected: !result.valid,
        expected_detected: expected.every(code => result.error_codes.includes(code)),
        error_codes: result.error_codes, diagnostics: result.diagnostics,
      };
    } catch (error) {
      return { id: mutation.id, rejected: false, expected_detected: false, error_codes: [], fixture_error: error.message };
    }
  });
  return {
    schema: 'DALIUREN-RELATION-CONTRACT-2711-INDEPENDENT-VALIDATION-R1',
    baseline_valid: baseline.valid,
    baseline_error_codes: baseline.error_codes,
    baseline_diagnostics: baseline.diagnostics,
    mutations,
    summary: {
      input_files: Object.keys(INPUTS).length,
      records: IDS.length,
      native_rows_per_record: RESULT_COUNTS,
      source_bindings_checked: baseline.source_bindings_checked,
      source_pointers_checked: baseline.source_pointers_checked,
      controls: 35, primary_categories: 14,
      error_injections: mutations.length,
      all_mutations_rejected_with_expected_codes: mutations.length === 16 && mutations.every(item => item.rejected && item.expected_detected),
    },
    scope: {
      checked: ['PINNED_FILE_BYTES', 'JSON_POINTERS_AND_BOUND_VALUES', 'SIX_RECORD_IDENTITY_AND_OBJECT_LAYERS', 'NATIVE_RESULT_FIDELITY', 'DECLARED_REFERENCE_SCOPE', 'MULTI_AXIS_STATES_AND_RULE_APPLICABILITY', 'NO_FAMILY_OR_GENERAL_PLACEMENT_INSTANTIATION', 'CONDITION_CANDIDATES_NOT_INSTANCE_FACTS', 'INHERITED_EVIDENCE_BOUNDARIES', '35_CONTROLS_IN_14_CATEGORIES', 'NO_GLOBAL_TERM_ALIASES'],
      relation_calculations: 0, chart_constructions: 0, production_imports: 0,
      new_sources: 0, original_pages_reviewed: 0,
      semantic_classification_rejudged: false,
      structural_pass_settles_textual_meaning: false,
      predictive_or_efficacy_validation: false,
      rule_extent: 'ONLY_THE_SIX_DECLARED_R1_RECORDS_AND_THEIR_BOUNDED_VIEWS',
      fixture_extent: 'ONLY_THE_16_DECLARED_SINGLE_MUTATIONS_WITH_EXACT_PREIMAGES',
    },
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const repoRoot = path.resolve(process.argv[2] ?? process.cwd());
  const contractPath = path.resolve(repoRoot, process.argv[3] ?? 'study/data/relation-data-contract-2711-r1.json');
  const bundle = JSON.parse(fs.readFileSync(contractPath, 'utf8'));
  const output = runContractChecks(bundle, loadPinnedInputs(repoRoot));
  process.stdout.write(`${JSON.stringify(output, null, 2)}\n`);
  if (!output.baseline_valid || !output.summary.all_mutations_rejected_with_expected_codes) process.exitCode = 1;
}
