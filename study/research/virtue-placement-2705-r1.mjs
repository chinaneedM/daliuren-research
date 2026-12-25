/* Independent controls for the printed Tian/Yue virtue placement statements.
 * Usage: node virtue-placement-2705-r1.mjs INPUT.json
 * Formula symbols, prose rule symbols and printed branches remain separate.
 * The two examples use supplied transmissions; no transmission selection,
 * plate-domain enumeration, production imports or textual emendation occurs.
 * Source eligibility is retained verbatim, including the Xinhai role variant.
 */
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

assert.equal(process.argv.length, 3, 'Supply exactly one input JSON path');
const input = JSON.parse(readFileSync(process.argv[2], 'utf8'));
assert.equal(input.schema, 'DALIUREN-VIRTUE-PLACEMENT-2705-INPUT-R1');
assert.equal(input.stem_order, '甲乙丙丁戊己庚辛壬癸');
assert.equal(input.branch_order, '子丑寅卯辰巳午未申酉戌亥');
const stems = [...input.stem_order];
const branches = [...input.branch_order];
const mod12 = n => ((n % 12) + 12) % 12;
const kinds = ['TIAN_DE', 'YUE_DE'];

for (const stem of stems) assert.ok(branches.includes(input.lodging_table[stem]), 'Invalid stem lodging');
for (const branch of Object.values(input.trigram_table)) assert.ok(branches.includes(branch), 'Invalid trigram expansion');
assert.equal(input.monthly_rules.length, 24);
const ruleIndex = new Map();

const monthlyComparison = input.monthly_rules.map(row => {
    assert.ok(kinds.includes(row.kind), 'Unknown virtue kind');
    assert.ok(Number.isInteger(row.month) && row.month >= 1 && row.month <= 12, 'Invalid month');
    assert.ok(['STEM', 'TRIGRAM'].includes(row.formula_symbol_type), 'Unknown formula symbol type');
    assert.ok(['STEM', 'BRANCH'].includes(row.rule_symbol_type), 'Unknown rule symbol type');
    assert.ok(branches.includes(row.printed_branch), 'Invalid printed branch');
    const key = `${row.kind}:${row.month}`;
    assert.ok(!ruleIndex.has(key), 'Duplicate monthly rule');

    let expanded;
    if (row.formula_symbol_type === 'TRIGRAM') {
        assert.ok(Object.hasOwn(input.trigram_table, row.formula_symbol), 'Missing trigram expansion');
        expanded = input.trigram_table[row.formula_symbol];
    } else {
        assert.ok(stems.includes(row.formula_symbol), 'Invalid formula stem');
        expanded = row.formula_symbol;
    }
    let derived, derivation;
    if (row.rule_symbol_type === 'STEM') {
        assert.ok(stems.includes(row.rule_symbol), 'Invalid prose stem');
        derived = input.lodging_table[row.rule_symbol];
        derivation = 'STEM_LODGING';
    } else {
        assert.ok(branches.includes(row.rule_symbol), 'Invalid prose branch');
        derived = row.rule_symbol;
        derivation = 'DIRECT_BRANCH';
    }
    const result = {
        kind: row.kind,
        month: row.month,
        formula_symbol: row.formula_symbol,
        formula_symbol_type: row.formula_symbol_type,
        rule_symbol: row.rule_symbol,
        rule_symbol_type: row.rule_symbol_type,
        printed_branch: row.printed_branch,
        expanded_from_formula: expanded,
        formula_expansion_matches: expanded === row.rule_symbol,
        derived_branch: derived,
        derivation,
        matches_printed: derived === row.printed_branch,
    };
    ruleIndex.set(key, result);
    return result;
});
for (const kind of kinds) {
    for (let month = 1; month <= 12; month++) assert.ok(ruleIndex.has(`${kind}:${month}`), 'Missing monthly rule');
}

function replayCase(example) {
    const day = [...example.day];
    assert.equal(day.length, 2, 'A legal stem-branch day is required');
    const stemIndex = stems.indexOf(day[0]);
    const branchIndex = branches.indexOf(day[1]);
    assert.ok(stemIndex >= 0 && branchIndex >= 0, 'Invalid day symbols');
    // Solve the two modular coordinates directly, without enumerating plate states.
    let dayIndex = stemIndex;
    while (dayIndex < 60 && dayIndex % 12 !== branchIndex) dayIndex += 10;
    assert.ok(dayIndex < 60, 'Illegal sexagenary day');
    const xunStart = dayIndex - dayIndex % 10;
    const xunBranch = xunStart % 12;
    const xun = Array(12).fill(null);
    for (let k = 0; k < 10; k++) xun[mod12(xunBranch + k)] = stems[k];
    const xunStem = branch => xun[branches.indexOf(branch)];
    const voidBranches = branches.filter(branch => xunStem(branch) === null);
    assert.equal(voidBranches.length, 2);

    const delta = example.delta;
    assert.ok(Number.isInteger(delta) && delta >= 0 && delta < 12, 'Invalid rotation');
    assert.equal(example.general === null, example.hour === null, 'Incomplete general/hour pair');
    if (example.general !== null) {
        assert.ok(branches.includes(example.general) && branches.includes(example.hour), 'Invalid general/hour');
        assert.equal(mod12(branches.indexOf(example.general) - branches.indexOf(example.hour)), delta,
            'Declared rotation disagrees with the supplied general/hour');
    }
    const sky = branch => branches[mod12(branches.indexOf(branch) + delta)];
    const earth = branch => branches[mod12(branches.indexOf(branch) - delta)];
    const stemUpper = sky(input.lodging_table[day[0]]);
    const branchUpper = sky(day[1]);
    assert.equal(stemUpper, example.expected_upper_day_stem, 'Source stem-upper mismatch');
    assert.equal(branchUpper, example.expected_upper_day_branch, 'Source branch-upper mismatch');
    const pairs = [
        [day[0], stemUpper],
        [stemUpper, sky(stemUpper)],
        [day[1], branchUpper],
        [branchUpper, sky(branchUpper)],
    ];
    const lessons = pairs.map(([lower, upper], i) => ({
        number: i + 1, lower, upper, xun_stem: xunStem(upper),
    }));
    assert.ok(Array.isArray(example.transmissions_given) && example.transmissions_given.length === 3,
        'Three source-supplied transmissions are required');
    const transmissions = example.transmissions_given.map((branch, i) => {
        assert.ok(branches.includes(branch), 'Invalid source transmission branch');
        return {stage: i + 1, branch, xun_stem: xunStem(branch)};
    });

    const references = [];
    for (const kind of kinds) {
        const rule = ruleIndex.get(`${kind}:${example.month}`);
        assert.ok(rule, 'Missing case-month rule');
        for (const method of ['LODGE', 'XUN_DUN']) {
            if (method === 'XUN_DUN' && rule.rule_symbol_type !== 'STEM') {
                references.push({
                    kind, method, symbol: rule.rule_symbol, status: 'NOT_APPLICABLE',
                    branch: null, seat: null, on_day_stem: null, on_day_branch: null,
                    lesson_numbers: [], transmission_stages: [], branch_void: null, seat_void: null,
                });
                continue;
            }
            const branch = method === 'LODGE' ? rule.derived_branch
                : branches[xun.indexOf(rule.rule_symbol)];
            assert.ok(branches.includes(branch), 'Missing reference carrier');
            const seat = earth(branch);
            references.push({
                kind,
                method,
                symbol: rule.rule_symbol,
                status: 'OK',
                branch,
                seat,
                on_day_stem: branch === stemUpper,
                on_day_branch: branch === branchUpper,
                lesson_numbers: lessons.filter(row => row.upper === branch).map(row => row.number),
                transmission_stages: transmissions.filter(row => row.branch === branch).map(row => row.stage),
                branch_void: xunStem(branch) === null,
                seat_void: xunStem(seat) === null,
            });
        }
    }
    assert.ok(Object.hasOwn(example, 'eligibility'), 'Source eligibility must be preserved');
    return {
        id: example.id,
        day_index: dayIndex,
        xun_head: stems[0] + branches[xunBranch],
        void_branches: voidBranches,
        xun_by_branch: branches.map(branch => ({branch, stem: xunStem(branch)})),
        lessons,
        transmissions,
        references,
        eligibility: example.eligibility,
    };
}

assert.equal(input.cases.length, 2, 'This control contains only the two supplied examples');
console.log(JSON.stringify({
    schema: 'DALIUREN-VIRTUE-PLACEMENT-2705-R1',
    monthly_comparison: monthlyComparison,
    cases: input.cases.map(replayCase),
}));
