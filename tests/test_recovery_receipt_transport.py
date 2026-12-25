import base64
import copy
import hashlib
import json
from io import BytesIO
from pathlib import Path
import subprocess
import unittest

from scripts.context_resume import SCHEMAS, extract
from scripts.recovery_receipt_transport import (
    CHUNK_BYTES, MAX_LINE_BYTES, PAGE_SCHEMA, decode_receipt, encode_receipt, json_bytes,
)
from scripts.verify_project_state import canonical_sha256

ROOT = Path(__file__).resolve().parents[1]
HEAD, TREE = 'e' * 40, 'd' * 40
NODE = """
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {decodeReceipt} from './scripts/recovery_receipt_transport.mjs';
const canonical = value => Array.isArray(value) ? '['+value.map(canonical).join(',')+']'
  : value !== null && typeof value === 'object'
  ? '{'+Object.keys(value).sort().map(k=>JSON.stringify(k)+':'+canonical(value[k])).join(',')+'}'
  : JSON.stringify(value);
const value = decodeReceipt(readFileSync(0), process.argv[1]);
console.log(JSON.stringify({digest:createHash('sha256').update(canonical(value)).digest('hex'),
  bindings:Object.keys(value.bindings || {}).length}));
"""


def receipt(large=False):
    obj = {'schema': SCHEMAS[0], 'authority': 'DERIVED_ONLY', 'head': HEAD, 'tree': TREE,
           'bindings': {'docs/example.md': 'a' * 40}, 'unicode': '甲𠮷', 'typed': [True, 1, None]}
    if large:
        obj['bindings'] = {f'study/原页𠮷/control-{i:04d}.md': 'a' * 40 for i in range(180)}
        obj['unicode'] = '甲𠮷' * 1800
    return obj


def node(raw, head=HEAD):
    return subprocess.run(['node', '--input-type=module', '-e', NODE, head],
                          input=raw, cwd=ROOT, capture_output=True)


def frame_bytes(frames):
    return b''.join(json_bytes(frame) + b'\n' for frame in frames)


def repack_payload(frames, payload):
    count = (len(payload) + CHUNK_BYTES - 1) // CHUNK_BYTES
    result = []
    for index in range(count):
        frame = copy.deepcopy(frames[0])
        chunk = payload[index * CHUNK_BYTES:(index + 1) * CHUNK_BYTES]
        frame.update(page_index=index, page_count=count, payload_utf8_bytes=len(payload),
                     full_receipt_sha256=hashlib.sha256(payload).hexdigest(),
                     chunk_utf8_bytes=len(chunk), chunk_sha256=hashlib.sha256(chunk).hexdigest(),
                     payload=base64.b64encode(chunk).decode('ascii'))
        result.append(frame)
    return frame_bytes(result)


class ReceiptTransportTests(unittest.TestCase):
    def setUp(self):
        self.full = receipt(True)
        self.raw = encode_receipt(self.full)
        self.frames = [json.loads(line) for line in self.raw.splitlines()]

    def accepted_by_both(self, raw, original):
        value = decode_receipt(raw, HEAD)
        self.assertEqual(value, original)
        result = node(raw)
        self.assertEqual(result.returncode, 0, result.stderr.decode()[-900:])
        summary = json.loads(result.stdout)
        self.assertEqual(summary['digest'], canonical_sha256(original))
        self.assertEqual(summary['bindings'], len(original.get('bindings', {})))

    def rejected_by_both(self, raw):
        with self.assertRaises(ValueError):
            decode_receipt(raw, HEAD)
        result = node(raw)
        self.assertNotEqual(result.returncode, 0, 'Node accepted an invalid transport')

    def test_small_legacy_is_unchanged_and_pretty_json_is_accepted(self):
        small = receipt()
        self.assertEqual(encode_receipt(small), json_bytes(small) + b'\n')
        self.accepted_by_both(encode_receipt(small), small)
        self.accepted_by_both((json.dumps(small, ensure_ascii=False, indent=2)+'\n').encode(), small)

    def test_large_unicode_roundtrip_preserves_every_binding_and_canonical_hash(self):
        self.assertGreater(len(json_bytes(self.full)), MAX_LINE_BYTES)
        self.assertGreater(len(self.frames), 1)
        self.assertTrue(all(len(line) <= MAX_LINE_BYTES for line in self.raw.splitlines(keepends=True)))
        self.assertTrue(all(frame['schema'] == PAGE_SCHEMA for frame in self.frames))
        self.accepted_by_both(self.raw, self.full)
        self.accepted_by_both(self.raw.replace(b'\n', b'\r\n'), self.full)
        self.assertEqual(self.frames[0]['full_receipt_sha256'], canonical_sha256(self.full))

    def test_exact_newline_budget_boundary(self):
        for target in (MAX_LINE_BYTES - 1, MAX_LINE_BYTES, MAX_LINE_BYTES + 1):
            obj = receipt()
            obj['padding'] = ''
            obj['padding'] = 'x' * (target - len(json_bytes(obj, canonical=True)))
            self.assertEqual(len(json_bytes(obj, canonical=True)), target)
            raw = encode_receipt(obj)
            self.assertEqual(len(raw.splitlines()) == 1, target + 1 <= MAX_LINE_BYTES)
            self.accepted_by_both(raw, obj)

    def test_oversized_unpaged_input_and_oversized_frames_are_rejected(self):
        self.rejected_by_both(json_bytes(self.full) + b'\n')
        lines = self.raw.splitlines(keepends=True)
        lines[0] = b' ' * MAX_LINE_BYTES + lines[0]
        self.rejected_by_both(b''.join(lines))

    def test_missing_duplicate_reordered_and_truncated_pages_are_rejected(self):
        lines = self.raw.splitlines(keepends=True)
        for invalid in (b''.join(lines[:-1]), b''.join([lines[0], *lines]),
                        b''.join(reversed(lines)), self.raw[:-33], self.raw.replace(b'\n', b'\r')):
            with self.subTest(length=len(invalid)):
                self.rejected_by_both(invalid)

    def test_cross_head_tree_metadata_and_wrong_numeric_types_are_rejected(self):
        for key, value in [('head', 'f'*40), ('tree', 'f'*40), ('page_count', 2),
                           ('payload_utf8_bytes', 12001), ('page_index', False),
                           ('page_index', 0.0), ('encoding', 'hex')]:
            frames = copy.deepcopy(self.frames)
            frames[0][key] = value
            with self.subTest(field=key, value=value):
                self.rejected_by_both(frame_bytes(frames))

    def test_hash_payload_and_noncanonical_base64_are_rejected(self):
        for key, value in [('chunk_sha256', '0'*64), ('full_receipt_sha256', '0'*64),
                           ('payload', self.frames[-1]['payload'] + '\n')]:
            frames = copy.deepcopy(self.frames)
            frames[-1][key] = value
            with self.subTest(field=key):
                self.rejected_by_both(frame_bytes(frames))

    def test_duplicate_frame_keys_and_mixed_formats_are_rejected(self):
        repeated = self.raw.replace(b'"page_index":0', b'"page_index":0,"page_index":0', 1)
        for invalid in (repeated, encode_receipt(receipt()) + self.raw,
                        self.raw + encode_receipt(receipt()),
                        json_bytes({'schema': 'UNKNOWN', 'head': HEAD}) + b'\n'):
            self.rejected_by_both(invalid)

    def test_valid_hashes_do_not_authorize_invalid_or_noncanonical_json(self):
        payload = json_bytes(self.full, canonical=True)
        for invalid in (payload + b' ', payload.replace(b'"authority":', b'"authority":null,"authority":', 1),
                        payload[:-1] + b'\xff'):
            self.rejected_by_both(repack_payload(self.frames, invalid))

    def test_log_extraction_accepts_noise_and_r3_order_but_not_mixed_r2(self):
        compact = {'schema': SCHEMAS[1], 'head': HEAD, 'tree': TREE}
        small = encode_receipt(receipt())
        stamp = b'2026-12-25T11:40:00.0000000Z '

        def log(lines):
            return b'\xef\xbb\xbf' + b''.join(stamp + line for line in lines)

        pages = self.raw.splitlines(keepends=True)
        r3 = encode_receipt(compact)
        for lines in ([r3, *pages], [*pages, r3], [pages[0], r3, *pages[1:]]):
            result = extract(BytesIO(log([b'job noise\n', *lines])), HEAD)
            self.assertEqual(result, [self.full, compact])
        for lines in ([small, *pages, r3], [*pages, small, r3], [*pages, r3, r3],
                      [*pages[:-1], r3], [*reversed(pages), r3]):
            with self.assertRaises(ValueError):
                extract(BytesIO(log(lines)), HEAD)

    def test_log_and_file_both_count_padding_and_actual_line_ending(self):
        lines = self.raw.splitlines(keepends=True)
        first = lines[0]
        padding = b' ' * (MAX_LINE_BYTES + 1 - len(first))
        compact = encode_receipt({'schema': SCHEMAS[1], 'head': HEAD, 'tree': TREE})
        stamp = b'2026-12-25T11:40:00.0000000Z '
        for oversized in (first[:-1] + padding + b'\n', padding + first):
            self.assertEqual(len(oversized), MAX_LINE_BYTES + 1)
            frames = [oversized, *lines[1:]]
            self.rejected_by_both(b''.join(frames))
            for prefix in (b'', stamp):
                log = b''.join(prefix + row for row in [*frames, compact])
                with self.assertRaises(ValueError):
                    extract(BytesIO(log), HEAD)


if __name__ == '__main__':
    unittest.main()
