/* Independent, small research controls for SESSION-2704.
 * Thirty declared day-virtue rows plus one source-conditioned Wuzi example.
 * No production imports, 720-configuration scan, transmission selection,
 * historical-edition normalization, or prediction validation.
 * Table B remains a candidate reading awaiting its second target inspection.
 * C is the user's printed p67 reading; no private source identifiers are stored.
 * Default output: all 30 rows and the complete small-example JSON.
 */

const STEMS = [...'甲乙丙丁戊己庚辛壬癸'];
const BRANCHES = [...'子丑寅卯辰巳午未申酉戌亥'];
// Element cycle: wood, fire, earth, metal, water. Generate +1; overcome +2.
const STEM_ELEMENTS = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4];
const BRANCH_ELEMENTS = [4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4];
const LODGINGS = [2, 4, 5, 7, 5, 7, 8, 10, 11, 1];
const TABLES = {
  A: [...'寅申巳亥巳寅申巳亥巳'],
  B: [...'寅申戌亥巳寅申戌亥巳'],
  C: [...'寅申巳亥巳亥申戌亥巳'],
};
const mod = (n, base) => ((n % base) + base) % base;
const assert = (condition, message) => {
  if (!condition) throw new Error(message);
};

function relationToStem(virtueElement, stemElement) {
  if (virtueElement === stemElement) return 'SAME';
  if (mod(virtueElement + 1, 5) === stemElement) return 'GENERATES_DAY';
  if (mod(stemElement + 1, 5) === virtueElement) return 'DAY_GENERATES';
  if (mod(virtueElement + 2, 5) === stemElement) return 'OVERCOMES_DAY';
  if (mod(stemElement + 2, 5) === virtueElement) return 'DAY_OVERCOMES';
  throw new Error('Unclassified five-element relationship');
}

const dayVirtueRows = Object.entries(TABLES).flatMap(([profile, virtues]) =>
  STEMS.map((stem, stemIndex) => {
    const virtue = virtues[stemIndex];
    const branchIndex = BRANCHES.indexOf(virtue);
    const relation = relationToStem(BRANCH_ELEMENTS[branchIndex], STEM_ELEMENTS[stemIndex]);
    const overcomesDay = relation === 'OVERCOMES_DAY';
    const samePolarity = branchIndex % 2 === stemIndex % 2;
    return {
      profile,
      stem,
      virtue,
      relation_to_stem: relation,
      overcomes_day: overcomesDay,
      same_polarity: samePolarity,
      strict_same_polarity_ghost: overcomesDay && samePolarity,
      opposite_polarity_overcoming: overcomesDay && !samePolarity,
    };
  })
);

function wuziSourceControl() {
  const day = '戊子';
  const delta = 5;
  const stemIndex = STEMS.indexOf(day[0]);
  const dayBranchIndex = BRANCHES.indexOf(day[1]);
  // Find the legal sexagenary index from the two independently supplied symbols.
  let dayIndex = stemIndex;
  while (dayIndex % 12 !== dayBranchIndex && dayIndex < 60) dayIndex += 10;
  assert(dayIndex < 60, 'The source day must be a legal sexagenary pair');
  const xunStartDayIndex = dayIndex - dayIndex % 10;
  const xunStartBranchIndex = xunStartDayIndex % 12;
  const xun = '甲' + BRANCHES[xunStartBranchIndex];
  const xunDun = Object.fromEntries(BRANCHES.map(branch => [branch, null]));
  for (let k = 0; k < 10; k++) {
    xunDun[BRANCHES[mod(xunStartBranchIndex + k, 12)]] = STEMS[k];
  }
  const voidBranches = BRANCHES.filter(branch => xunDun[branch] === null);
  const sky = branch => BRANCHES[mod(BRANCHES.indexOf(branch) + delta, 12)];
  const seat = branch => BRANCHES[mod(BRANCHES.indexOf(branch) - delta, 12)];
  const annotation = branch => xunDun[branch] === null ? null : xunDun[branch] + branch;
  const stemLodging = BRANCHES[LODGINGS[stemIndex]];
  const stemUpper = sky(stemLodging);
  const branchUpper = sky(day[1]);
  const lessonPairs = [
    [day[0], stemUpper],
    [stemUpper, sky(stemUpper)],
    [day[1], branchUpper],
    [branchUpper, sky(branchUpper)],
  ];
  const fourLessons = lessonPairs.map(([lower, upper], i) => ({
    number: i + 1,
    lower,
    upper,
    xun_dun_stem: xunDun[upper],
    xun_dun_annotation: annotation(upper),
  }));

  // This sequence is the previously checked source control, not a new selection.
  const transmissionsGiven = [...'巳戌卯'];
  const stages = ['INITIAL', 'MIDDLE', 'FINAL'];
  const transmissionRows = transmissionsGiven.map((branch, i) => ({
    stage: stages[i],
    branch,
    xun_dun_stem: xunDun[branch],
    xun_dun_annotation: annotation(branch),
  }));
  assert(transmissionsGiven.slice(1).every((branch, i) => sky(transmissionsGiven[i]) === branch),
    'The supplied sequence must be positionally coherent at D5');

  // Ninth-month Tian/Yue virtue Bing is a source-supplied condition here.
  const referenceStem = '丙';
  const carrierBranches = BRANCHES.filter(branch => xunDun[branch] === referenceStem);
  assert(carrierBranches.length === 1, 'One branch carries the reference stem in this xun');
  const references = [
    ['XUN_DUN_CARRIER', carrierBranches[0]],
    ['STEM_LODGING', BRANCHES[LODGINGS[STEMS.indexOf(referenceStem)]]],
  ].map(([interpretation, branch]) => {
    const lessonNumbers = fourLessons.filter(row => row.upper === branch).map(row => row.number);
    const transmissionStages = transmissionRows.filter(row => row.branch === branch).map(row => row.stage);
    return {
      interpretation,
      reference_stem: referenceStem,
      selected_branch: branch,
      seat: seat(branch),
      xun_dun_stem_at_selected_branch: xunDun[branch],
      xun_dun_annotation: annotation(branch),
      on_day_stem: branch === stemUpper,
      on_day_branch: branch === branchUpper,
      in_four_lessons: lessonNumbers.length > 0,
      lesson_numbers: lessonNumbers,
      in_transmissions: transmissionStages.length > 0,
      transmission_stages: transmissionStages,
    };
  });

  assert(voidBranches.length === 2, 'The xun has ten stem carriers and two void branches');
  assert(annotation(stemUpper) === '丙戌' && annotation(branchUpper) === '癸巳',
    'The source control must preserve the two distinct annotated upper positions');
  return {
    day,
    day_index: dayIndex,
    month_number: 9,
    delta,
    xun,
    xun_start_day_index: xunStartDayIndex,
    xun_dun_by_branch: xunDun,
    void_branches: voidBranches,
    four_lessons: fourLessons,
    transmissions_given: transmissionsGiven.join(''),
    transmission_selection_computed: false,
    transmission_rows: transmissionRows,
    stem_upper: annotation(stemUpper),
    branch_upper: annotation(branchUpper),
    tian_de_stem: referenceStem,
    yue_de_stem: referenceStem,
    monthly_virtue_input_status: 'SOURCE_SUPPLIED_NINTH_MONTH_BING_NOT_A_CALENDAR_DERIVATION',
    reference_interpretations: references,
    scope_limit: 'Presence in lessons and transmissions does not select a unique reference method or define a complete Deqing course.',
  };
}

assert(dayVirtueRows.length === 30, 'Three ten-stem profiles, without a plate-domain scan');
const result = {
  schema_version: 1,
  scope: 'DECLARED_ELEMENT_POLARITY_AND_REFERENCE_CONTROLS_NOT_PREDICTION',
  table_status: {
    A: 'DECLARED_COMPARISON_TABLE',
    B: 'VERSION_READING_CANDIDATE_SECOND_TARGET_INSPECTION_PENDING',
    C: 'USER_PHYSICAL_P67_TARGET_OBSERVED_EDITION_UNVERIFIED',
  },
  strict_ghost_definition: 'Virtue branch overcomes the day stem and has the same yin-yang polarity; this explicit predicate is not a universal textual naming rule.',
  day_virtue_rows: dayVirtueRows,
  wuzi_control: wuziSourceControl(),
};
console.log(JSON.stringify(result));
