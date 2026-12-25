// Independent Node verifier for the Python recovery receipts, not a second state.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {loadPinned} from './registry_pinned_replay.mjs';
import {decodeReceipt} from './recovery_receipt_transport.mjs';

const STATE = 'docs/PROJECT-CURRENT-STATE-R1.json';
const ISSUES = 'docs/OPEN-QUESTIONS-R1.json';
const sha = data => createHash('sha256').update(data).digest('hex');
const canonical = value => Array.isArray(value)
    ? '[' + value.map(canonical).join(',') + ']'
    : value !== null && typeof value === 'object'
        ? '{' + Object.keys(value).sort().map(k => JSON.stringify(k) + ':' + canonical(value[k])).join(',') + '}'
        : JSON.stringify(value);
const equal = (a,b,label) => assert.equal(canonical(a),canonical(b),label);
const git = (...args) => execFileSync('git', ['--no-replace-objects', ...args], {maxBuffer: 32*1024*1024});
const decode = bytes => new TextDecoder('utf-8', {fatal:true, ignoreBOM:true}).decode(bytes);
const [head, fullPath, compactPath] = process.argv.slice(2);
assert.match(head, /^[0-9a-f]{40}$/);
assert.equal(git('rev-parse', head+'^{commit}').toString().trim(), head);
const tree = git('rev-parse', head+'^{tree}').toString().trim();
const blobs = new Map();
for (const row of decode(git('ls-tree','-rz','--full-tree',tree)).split('\0').filter(Boolean)) {
    const sep = row.indexOf('\t');
    const [mode,type,id] = row.slice(0,sep).split(' ');
    if (type === 'blob' && ['100644','100755'].includes(mode)) blobs.set(row.slice(sep+1),id);
}
const read = path => {
    assert.ok(blobs.has(path), 'path absent from pinned tree: '+path);
    return git('cat-file','blob',head+':'+path);
};
const state = JSON.parse(decode(read(STATE)));
const opened = JSON.parse(decode(read(ISSUES))).entries.filter(x => x.status==='OPEN');
const full = decodeReceipt(readFileSync(fullPath),head);
const compact = decodeReceipt(readFileSync(compactPath),head);
const done = /^(?:SESSION|STUDY)-(\d+)(?:[-_]|$)/.exec(state.last_completed_work_unit);
const sessions = state.current_work_files.filter(p=>done && p.startsWith('study/SESSION-'+done[1]+'-'));
if (done) assert.ok(sessions.length);
const policy = 'docs/PROJECT-CONTINUITY-PROTOCOL-R1-FULL-20261214.md';
const expected = [STATE, ISSUES, policy, 'README.md', 'study/SESSION-TEMPLATE-R1.md',
    ...sessions, ...['PROJECT-CHARTER-R1','RESEARCH-ROADMAP-R1','SOFTWARE-ARCHITECTURE-R1',
    'DIGITAL-SOURCE-POLICY-R1','JOINT-STUDY-METHOD-R1','LONG-TERM-RESEARCH-VISION-R1',
    'PROJECT-CONTINUITY-PROTOCOL-R1','PROJECT-CONTINUITY-PROTOCOL-R2',
    'PROJECT-WORK-PACKAGE-EXECUTION-R1',
    'CROSS-PROJECT-CONTEXT-GOVERNANCE-R3','CONTEXT-ARCHIVE-R3-PILOT'].map(n=>'docs/'+n+'.md'),
    'docs/SOURCE-REGISTRY-R1.json','docs/continuity/review-r3.jsonl','docs/continuity/checkpoint-r3.json'];
if (typeof state.current_study_location !== 'string') expected.push(state.current_study_location.archive_path);
const registry = loadPinned(path => {
    const m = /^100644 blob ([0-9a-f]{40})\t([^\0]+)\0$/.exec(decode(git('ls-tree','-z',head,'--',path)));
    assert.ok(m && m[2] === path && m[1] === blobs.get(path), 'invalid pinned registry path');
    const b = git('cat-file','blob',m[1]);
    assert.equal(createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex'),m[1]);
    return b;
});
equal(Object.keys(full.bindings).sort(),[...new Set([...expected,...registry.paths])].sort(),'required bindings');
assert.equal(blobs.get(policy),'e8e66a4762ebbe4ae179053e6af60f646afece1f');
assert.equal(new Set(state.current_work_files).size,state.current_work_files.length);
assert.equal(full.schema,'DALIUREN-CONTEXT-RECOVERY-R2');
assert.equal(compact.schema,'DALIUREN-CONTEXT-RECOVERY-R3-COMPACT');
const policyLines = decode(read('docs/PROJECT-CONTINUITY-PROTOCOL-R1.md')).split(/\r?\n/);
const start = '<!-- DALIUREN-ACTION -->', end = '<!-- DALIUREN-ACTION-END -->';
for (const tag of [start, end]) assert.equal(policyLines.filter(line=>line===tag).length,1);
assert.equal(policyLines.indexOf(end),policyLines.indexOf(start)+2);
const directive = policyLines[policyLines.indexOf(start)+1];
assert.ok(directive.trim() && [...directive].length<=320);
for (const receipt of [full,compact]) {
    assert.equal(receipt.current_instruction,directive,'active instructions');
    assert.equal(receipt.head,head);
    assert.equal(receipt.tree,tree);
    assert.equal(receipt.authority,'DERIVED_ONLY');
    assert.equal(receipt.state_version,state.state_version);
    assert.equal(receipt.phase,state.phase);
    equal(receipt.current_session_paths,sessions,'current session paths');
    assert.equal(receipt.last_completed_work_unit,state.last_completed_work_unit);
    assert.equal(receipt.work_files_checked,state.current_work_files.length);
    assert.equal(receipt.open_issue_count,opened.length);
    equal(receipt.p0,opened.filter(x=>x.priority==='P0').map(x=>({id:x.id,title:x.title})), 'P0');
}
assert.equal(sha(canonical(full)),compact.full_receipt_sha256);
for (const key of ['joint_reading','assistant_review','legacy_location_placeholder','ci'])
    equal(full[key],compact[key],key);
assert.equal(sha(canonical(full.bindings)),compact.bindings_sha256);
assert.equal(Object.keys(full.bindings).length,compact.binding_count);
assert.equal(full.bindings[STATE],compact.state_blob);
assert.equal(full.bindings[ISSUES],compact.issues_blob);
for (const [path,id] of Object.entries(full.bindings)) assert.equal(blobs.get(path),id,path);
assert.ok(state.current_work_files.every(path=>blobs.has(path)));
equal([...state.pending_issue_ids].sort(),opened.map(x=>x.id).sort(),'OPEN identities');
const location = state.current_study_location;
if (typeof location !== 'string') {
    assert.equal(location.schema,'R3-LOCATION-REFERENCE-V1');
    assert.match(location.archive_sha256,/^[0-9a-f]{64}$/);
    assert.equal(location.archive_path,'docs/context-archive/location/'+location.archive_sha256+'.txt');
    assert.equal(full.bindings[location.archive_path],blobs.get(location.archive_path));
    const raw = read(location.archive_path);
    assert.equal(raw.length,location.archive_utf8_bytes);
    assert.equal(sha(raw),location.archive_sha256);
    assert.equal([...decode(raw)].length,location.archive_codepoints);
    assert.equal(typeof location.append_suffix,'string');
}
const next = state.highest_priority_next_action;
assert.equal(sha(next),compact.next_full_sha256);
const projection = full.next_action_projection;
if (projection) {
    assert.equal(projection.full_sha256,sha(next));
    assert.equal(projection.full_codepoints,[...next].length);
    assert.equal(projection.full_utf8_bytes,Buffer.byteLength(next));
    assert.equal(compact.next_mode,projection.mode);
    if (projection.mode==='ACTIVE_PREFIX_ONLY') {
        const first = next.indexOf('\n');
        assert.ok(first>=0);
        const lines = next.split('\n');
        let sequence = Number(done[1])+1, i = 0;
        assert.ok([...lines[0]].length <= 800);
        while (/^SESSION-/.test(lines[i])) {
            const match = /^SESSION-([0-9]{1,9})[：:](.+)$/u.exec(lines[i++]);
            assert.ok(match && match[2].trim() && Number(match[1])===sequence--);
        }
        assert.ok(i>0 && /^原有NEXT(?:完整|（完整）|\(完整\))?保留[：:]$/u.test(lines[i]));
        assert.ok(lines.slice(i+1).some(line=>line.trim()));
        assert.equal(full.next_action,next.slice(0,first));
        assert.equal(projection.head_codepoints,[...full.next_action].length);
        assert.equal(projection.historical_tail_first_line,2);
        assert.equal(projection.omitted_codepoints,[...next].length-projection.head_codepoints);
        assert.equal(compact.next_navigation,full.next_action);
        assert.equal(sha(next.slice(first+1)),projection.historical_tail_sha256);
        assert.equal(compact.next_history_sha256,projection.historical_tail_sha256);
    } else {
        assert.equal(projection.mode,'HEAD_TAIL_PREVIEW');
        const chars = [...next];
        assert.equal(full.next_action,chars.slice(0,320).join('') +
            '\n[... PREVIEW ONLY: read the exact canonical field ...]\n'+chars.slice(-480).join(''));
        assert.equal(compact.next_history_sha256,null);
        assert.equal(compact.next_navigation,null);
    }
} else {
    assert.equal(compact.next_mode,'FULL');
    assert.equal(full.next_action,next);
    assert.ok([...next].length<=800);
    assert.equal(compact.next_navigation,next);
}
assert.ok([...JSON.stringify(compact)].length+1<=3000);
console.log(JSON.stringify({schema:'R3-INDEPENDENT-RECOVERY-AUDIT-V1',head,tree,
    bindings:compact.binding_count,work_paths:state.current_work_files.length,open:opened.length,
    p0:compact.p0.length,full_characters:[...JSON.stringify(full)].length,
    compact_characters:[...JSON.stringify(compact)].length,result:'PASS',
    scope:'PINNED_TREE_STATE_RECEIPTS_AND_ARCHIVE'}));
