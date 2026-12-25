/* Independent research geometry: day-stem and day-branch virtues.
 * A: the 188-page Tanyuan reading / combined yang-stem lu formula.
 * B: the 158-page Tanyuan reading retained as a version-bound candidate.
 * C: the older Jinzhen comparison table, retained without harmonization.
 * These are position controls, not a complete Deqing-course definition.
 * No production imports, transmissions, day/night, or prediction claims.
 * Default: compact JSON. --rows: include all 2160 geometry rows.
 */
const BRANCHES = [...'子丑寅卯辰巳午未申酉戌亥'];
const STEMS = [...'甲乙丙丁戊己庚辛壬癸'];
const LODGINGS = [2,4,5,7,5,7,8,10,11,1];
const TABLES = {
  A: [...'寅申巳亥巳寅申巳亥巳'],
  B: [...'寅申戌亥巳寅申戌亥巳'],
  C: [...'寅申巳亥巳亥申戌亥巳'],
};
const mod = n => ((n % 12) + 12) % 12;
const assert = (ok, message) => { if (!ok) throw new Error(message); };

function geometry(profile, n, delta) {
  const stem = n % 10;
  const dayBranch = n % 12;
  const dayVirtue = BRANCHES.indexOf(TABLES[profile][stem]);
  const branchVirtue = mod(dayBranch + 5);
  const stemUpper = mod(LODGINGS[stem] + delta);
  const branchUpper = mod(dayBranch + delta);
  const dayOnStem = dayVirtue === stemUpper;
  const branchOnBranch = branchVirtue === branchUpper;
  return {
    profile, day_index: n, day: STEMS[stem] + BRANCHES[dayBranch], delta,
    day_virtue: BRANCHES[dayVirtue], branch_virtue: BRANCHES[branchVirtue],
    stem_upper: BRANCHES[stemUpper], branch_upper: BRANCHES[branchUpper],
    coincident_virtues: dayVirtue === branchVirtue,
    day_virtue_on_stem: dayOnStem,
    branch_virtue_on_branch: branchOnBranch,
    both_positions: dayOnStem && branchOnBranch,
  };
}

const members = rows => rows.map(r => `${r.day}:D${r.delta}`);
const rows = {};
const summaries = {};
for (const profile of ['A', 'B', 'C']) {
  const rr = [];
  for (let n = 0; n < 60; n++) {
    for (let d = 0; d < 12; d++) rr.push(geometry(profile, n, d));
  }
  rows[profile] = rr;
  const same = rr.filter(r => r.coincident_virtues);
  const onStem = rr.filter(r => r.day_virtue_on_stem);
  const onBranch = rr.filter(r => r.branch_virtue_on_branch);
  const both = rr.filter(r => r.both_positions);
  const sameDays = [...new Set(same.map(r => r.day))];
  const required = Object.fromEntries(STEMS.map((s, i) => [s, mod(BRANCHES.indexOf(TABLES[profile][i])-LODGINGS[i])]));
  assert(rr.length === 720, 'Each table has 60 legal days by 12 offsets');
  assert(onStem.length === 60, 'Exactly one day-virtue-on-stem offset per day');
  assert(onBranch.length === 60 && onBranch.every(r => r.delta === 5), 'Branch virtue on day branch requires D5');
  assert(same.length === sameDays.length * 12, 'Virtue identity is independent of the offset');
  assert(both.every(r => required[r.day[0]] === 5), 'Simultaneous positions require both offset equations');
  summaries[profile] = {
    day_virtue_table: TABLES[profile].join(''),
    geometric_configurations: rr.length,
    coincident_virtue_days: sameDays,
    coincident_virtue_configurations: same.length,
    day_virtue_on_stem_count: onStem.length,
    branch_virtue_on_branch_count: onBranch.length,
    both_positions_count: both.length,
    required_day_virtue_offset_by_stem: required,
    day_virtue_on_stem_members: members(onStem),
    branch_virtue_on_branch_members: members(onBranch),
    both_position_members: both,
  };
}
assert(summaries.A.both_positions_count === 0, 'A has no simultaneous position');
assert(summaries.B.both_positions_count === 6, 'B has six Bing-day simultaneous positions');
assert(summaries.B.both_position_members.every(r => r.day[0] === '丙' && r.delta === 5), 'B witnesses are exactly Bing D5');
assert(summaries.C.both_positions_count === 0, 'C has no simultaneous position');

const result = {
  schema_version: 1,
  scope: 'FORMAL_GEOMETRY_NOT_A_COMPLETE_DEQING_DEFINITION',
  branch_virtue_rule: 'day_branch_plus_5_mod_12',
  table_status: {A:'DECLARED_COMPARISON_TABLE', B:'VERSION_READING_CANDIDATE', C:'HISTORICAL_JINZHEN_COMPARISON'},
  summaries,
};
if (process.argv.includes('--rows')) result.rows = rows;
console.log(JSON.stringify(result));
