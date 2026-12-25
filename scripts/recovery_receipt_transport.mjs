// Lossless, bounded transport for a complete R2 receipt; never a second state.
// The caller must still perform the independent pinned-tree/binding/R3 checks.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {parse} from './registry_pinned_replay.mjs';

export const PAGE_SCHEMA = 'DALIUREN-CONTEXT-RECOVERY-R2-PAGE-V1';
export const MAX_LINE_BYTES = 12000;
export const CHUNK_BYTES = 8192;
export const MAX_PAGES = 256;

const FULL_SCHEMA = 'DALIUREN-CONTEXT-RECOVERY-R2';
const COMPACT_SCHEMA = 'DALIUREN-CONTEXT-RECOVERY-R3-COMPACT';
const PAGE_KEYS = [
    'schema', 'head', 'tree', 'page_index', 'page_count', 'payload_utf8_bytes',
    'full_receipt_sha256', 'chunk_utf8_bytes', 'chunk_sha256', 'encoding', 'payload',
].sort();
const SHARED_KEYS = [
    'schema', 'head', 'tree', 'page_count', 'payload_utf8_bytes',
    'full_receipt_sha256', 'encoding',
];
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const hex = (value, size) => typeof value === 'string'
    && new RegExp(`^[0-9a-f]{${size}}$`).test(value);
// Keep the complete receipt's existing sorted-key canonical JSON semantics.
const canonical = value => Array.isArray(value)
    ? '[' + value.map(canonical).join(',') + ']'
    : object(value)
        ? '{' + Object.keys(value).sort().map(key => JSON.stringify(key) + ':' + canonical(value[key])).join(',') + '}'
        : JSON.stringify(value);

function legacyReceipt(value, expectedHead) {
    assert.ok(object(value), 'receipt object expected');
    assert.ok([FULL_SCHEMA, COMPACT_SCHEMA].includes(value.schema), 'unknown receipt schema');
    assert.equal(value.head, expectedHead, 'stale receipt');
    return value;
}

function pageFrames(raw) {
    const frames = [];
    let start = 0;
    while (start < raw.length) {
        const newline = raw.indexOf(0x0a, start);
        const end = newline < 0 ? raw.length : newline + 1;
        const line = raw.subarray(start, end);
        // Count original framing bytes, including LF or CRLF, before trimming.
        assert.ok(line.length <= MAX_LINE_BYTES, 'oversized receipt page');
        assert.ok(frames.length < MAX_PAGES, 'too many receipt pages');
        const text = new TextDecoder('utf-8', {fatal: true, ignoreBOM: true}).decode(line)
            .replace(/^[ \t\r\n]+|[ \t\r\n]+$/g, '');
        assert.ok(text.length, 'empty receipt page');
        const frame = parse(Buffer.from(text, 'utf8'));
        // Reject alternate numeric spellings, duplicate keys and escaped variants.
        assert.equal(JSON.stringify(frame), text, 'noncanonical receipt page frame');
        frames.push(frame);
        start = end;
    }
    return frames;
}

/** Decode one legacy receipt or one ordered R2-page stream into its full object.
 * R3 remains a single bounded JSON object. No page order is repaired or sorted.
 */
export function decodeReceipt(raw, expectedHead) {
    assert.ok(Buffer.isBuffer(raw) || raw instanceof Uint8Array, 'receipt bytes expected');
    assert.ok(hex(expectedHead, 40), 'invalid expected head');
    const bytes = Buffer.isBuffer(raw) ? raw : Buffer.from(raw);
    assert.ok(bytes.length > 0 && bytes.length <= MAX_LINE_BYTES * MAX_PAGES,
        'invalid receipt transport size');

    // Preserve old single-object formatting while retaining its original byte cap.
    if (bytes.length <= MAX_LINE_BYTES) {
        let value;
        try { value = parse(bytes); } catch { value = undefined; }
        if (value !== undefined && (!object(value) || value.schema !== PAGE_SCHEMA)) {
            return legacyReceipt(value, expectedHead);
        }
    }

    const frames = pageFrames(bytes);
    assert.ok(frames.length >= 2, 'incomplete paged receipt');
    let first;
    const chunks = [];
    for (const [index, frame] of frames.entries()) {
        assert.ok(object(frame), 'receipt page object expected');
        assert.deepEqual(Object.keys(frame).sort(), PAGE_KEYS, 'unexpected receipt page fields');
        assert.equal(frame.schema, PAGE_SCHEMA, 'mixed or unknown receipt transport');
        assert.ok(hex(frame.head, 40) && hex(frame.tree, 40), 'invalid receipt page head/tree');
        assert.equal(frame.head, expectedHead, 'stale receipt page');
        assert.ok(hex(frame.full_receipt_sha256, 64) && hex(frame.chunk_sha256, 64),
            'invalid receipt page digest');
        for (const key of ['page_index', 'page_count', 'payload_utf8_bytes', 'chunk_utf8_bytes']) {
            assert.ok(Number.isInteger(frame[key]), 'noninteger receipt page field');
        }
        assert.equal(frame.page_index, index, 'missing, duplicated or reordered receipt page');
        assert.ok(frame.page_count >= 2 && frame.page_count <= MAX_PAGES, 'invalid receipt page count');
        // A 12000-byte canonical body needs paging when its final LF is added.
        assert.ok(frame.payload_utf8_bytes >= MAX_LINE_BYTES
            && frame.payload_utf8_bytes <= CHUNK_BYTES * MAX_PAGES, 'invalid receipt payload size');
        assert.equal(frame.page_count, Math.ceil(frame.payload_utf8_bytes / CHUNK_BYTES),
            'receipt page count/size mismatch');
        assert.equal(frame.encoding, 'base64', 'unknown receipt page encoding');
        if (first === undefined) first = frame;
        for (const key of SHARED_KEYS) assert.equal(frame[key], first[key], 'mixed receipt page metadata');
        assert.ok(typeof frame.payload === 'string', 'receipt page payload must be base64 text');
        const chunk = Buffer.from(frame.payload, 'base64');
        assert.equal(chunk.toString('base64'), frame.payload, 'noncanonical receipt page base64');
        const expectedBytes = Math.min(CHUNK_BYTES, frame.payload_utf8_bytes - index * CHUNK_BYTES);
        assert.ok(expectedBytes > 0, 'extra receipt page');
        assert.equal(frame.chunk_utf8_bytes, expectedBytes, 'invalid receipt chunk size');
        assert.equal(chunk.length, expectedBytes, 'receipt chunk byte mismatch');
        assert.equal(sha(chunk), frame.chunk_sha256, 'receipt chunk digest mismatch');
        chunks.push(chunk);
    }
    assert.equal(frames.length, first.page_count, 'missing or extra receipt pages');
    const payload = Buffer.concat(chunks);
    assert.equal(payload.length, first.payload_utf8_bytes, 'receipt payload byte mismatch');
    assert.equal(sha(payload), first.full_receipt_sha256, 'receipt payload digest mismatch');
    const full = parse(payload);
    assert.ok(object(full), 'reassembled receipt object expected');
    assert.equal(full.schema, FULL_SCHEMA, 'only R2 receipts may be paged');
    assert.equal(full.head, first.head, 'receipt body/envelope head mismatch');
    assert.equal(full.tree, first.tree, 'receipt body/envelope tree mismatch');
    assert.ok(Buffer.from(canonical(full), 'utf8').equals(payload), 'noncanonical full receipt payload');
    return full;
}
