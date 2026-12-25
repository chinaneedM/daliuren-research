"""Lossless, bounded transport for the existing logical R2 recovery receipt.

R3 and small legacy receipts remain single JSON objects. Large R2 receipts
use ordered JSONL frames; no logical binding or historical field is removed.
"""
import base64
import binascii
import hashlib
import json
import re

R2_SCHEMA = 'DALIUREN-CONTEXT-RECOVERY-R2'
R3_SCHEMA = 'DALIUREN-CONTEXT-RECOVERY-R3-COMPACT'
PAGE_SCHEMA = R2_SCHEMA + '-PAGE-V1'
MAX_LINE_BYTES = 12000
CHUNK_BYTES = 8192
MAX_PAGES = 256
MAX_PAYLOAD_BYTES = CHUNK_BYTES * MAX_PAGES
FRAME_KEYS = set('schema head tree page_index page_count payload_utf8_bytes '
                 'full_receipt_sha256 chunk_utf8_bytes chunk_sha256 encoding payload'.split())
INTEGER_KEYS = ('page_index', 'page_count', 'payload_utf8_bytes', 'chunk_utf8_bytes')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def _unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON key')
        result[key] = value
    return result


def _invalid_constant(_):
    raise ValueError('invalid JSON constant')


def _parse(raw):
    obj = json.loads(raw.decode('utf-8'), object_pairs_hook=_unique,
                     parse_constant=_invalid_constant)
    require(isinstance(obj, dict), 'receipt object expected')
    return obj


def json_bytes(obj, *, canonical=False):
    return json.dumps(obj, ensure_ascii=False, sort_keys=canonical,
                      separators=(',', ':'), allow_nan=False).encode('utf-8')


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def decode_line(raw):
    require(isinstance(raw, bytes) and len(raw) <= MAX_LINE_BYTES, 'oversized receipt line')
    return _parse(raw)


def _head(obj, expected_head):
    if expected_head is not None:
        require(obj.get('head') == expected_head, 'stale receipt')
    return obj


def encode_receipt(obj):
    require(isinstance(obj, dict), 'receipt object expected')
    legacy = json_bytes(obj) + b'\n'
    if len(legacy) <= MAX_LINE_BYTES:
        return legacy
    require(obj.get('schema') == R2_SCHEMA, 'only R2 supports paged transport')
    require(all(isinstance(obj.get(k), str) and re.fullmatch(r'[0-9a-f]{40}', obj[k])
                for k in ('head', 'tree')), 'invalid receipt identity')
    payload = json_bytes(obj, canonical=True)
    require(MAX_LINE_BYTES <= len(payload) <= MAX_PAYLOAD_BYTES, 'invalid paged payload size')
    count = (len(payload) + CHUNK_BYTES - 1) // CHUNK_BYTES
    whole_hash = digest(payload)
    frames = []
    for index in range(count):
        chunk = payload[index * CHUNK_BYTES:(index + 1) * CHUNK_BYTES]
        frame = {
            'schema': PAGE_SCHEMA, 'head': obj['head'], 'tree': obj['tree'],
            'page_index': index, 'page_count': count,
            'payload_utf8_bytes': len(payload), 'full_receipt_sha256': whole_hash,
            'chunk_utf8_bytes': len(chunk), 'chunk_sha256': digest(chunk),
            'encoding': 'base64', 'payload': base64.b64encode(chunk).decode('ascii'),
        }
        raw = json_bytes(frame) + b'\n'
        require(len(raw) <= MAX_LINE_BYTES, 'oversized page frame')
        frames.append(raw)
    return b''.join(frames)


def decode_receipt(raw, expected_head=None):
    require(isinstance(raw, bytes), 'receipt bytes expected')
    require(expected_head is None or (isinstance(expected_head, str)
            and re.fullmatch(r'[0-9a-f]{40}', expected_head)), 'invalid expected head')
    require(0 < len(raw) <= MAX_LINE_BYTES * MAX_PAGES, 'invalid transport size')
    if len(raw) <= MAX_LINE_BYTES:
        try:
            single = _parse(raw)
        except json.JSONDecodeError:
            single = None
        if single is not None and single.get('schema') != PAGE_SCHEMA:
            require(single.get('schema') in (R2_SCHEMA, R3_SCHEMA), 'unknown receipt schema')
            return _head(single, expected_head)

    lines = raw.splitlines(keepends=True)
    require(2 <= len(lines) <= MAX_PAGES, 'missing or excessive receipt pages')
    require(all(line.endswith(b'\n') for line in lines[:-1]), 'invalid page line separator')
    pages = []
    chunks = []
    identity = None
    for index, line in enumerate(lines):
        require(len(line) <= MAX_LINE_BYTES, 'oversized page frame')
        frame_text = line.strip(b' \t\r\n')
        frame = _parse(frame_text)
        require(set(frame) == FRAME_KEYS and frame['schema'] == PAGE_SCHEMA,
                'mixed or unexpected page schema')
        require(json_bytes(frame) == frame_text, 'noncompact page frame')
        require(all(type(frame[k]) is int for k in INTEGER_KEYS), 'page integer expected')
        require(frame['page_index'] == index, 'out-of-order or duplicate page')
        require(frame['page_count'] == len(lines), 'missing or excessive pages')
        size = frame['payload_utf8_bytes']
        require(MAX_LINE_BYTES <= size <= MAX_PAYLOAD_BYTES, 'invalid payload size')
        require(frame['page_count'] == (size + CHUNK_BYTES - 1) // CHUNK_BYTES,
                'inconsistent page count')
        require(all(isinstance(frame[k], str) and re.fullmatch(r'[0-9a-f]{40}', frame[k])
                    for k in ('head', 'tree')), 'invalid page identity')
        require(all(isinstance(frame[k], str) and re.fullmatch(r'[0-9a-f]{64}', frame[k])
                    for k in ('full_receipt_sha256', 'chunk_sha256')), 'invalid page digest')
        _head(frame, expected_head)
        current = tuple(frame[k] for k in ('head', 'tree', 'page_count', 'payload_utf8_bytes',
                                          'full_receipt_sha256', 'encoding'))
        require(frame['encoding'] == 'base64' and isinstance(frame['payload'], str),
                'invalid page encoding')
        if identity is None:
            identity = current
        require(current == identity, 'conflicting page metadata')
        try:
            chunk = base64.b64decode(frame['payload'], validate=True)
        except (ValueError, binascii.Error) as exc:
            raise ValueError('invalid base64 page') from exc
        require(base64.b64encode(chunk).decode('ascii') == frame['payload'], 'noncanonical base64 page')
        expected_size = CHUNK_BYTES if index < len(lines) - 1 else size - index * CHUNK_BYTES
        require(frame['chunk_utf8_bytes'] == len(chunk) == expected_size, 'page byte count mismatch')
        require(digest(chunk) == frame['chunk_sha256'], 'page digest mismatch')
        pages.append(frame)
        chunks.append(chunk)
    payload = b''.join(chunks)
    first = pages[0]
    require(len(payload) == first['payload_utf8_bytes'], 'payload length mismatch')
    require(digest(payload) == first['full_receipt_sha256'], 'payload digest mismatch')
    obj = _parse(payload)
    require(obj.get('schema') == R2_SCHEMA, 'unexpected logical receipt schema')
    require(all(obj.get(k) == first[k] for k in ('head', 'tree')), 'logical identity mismatch')
    require(json_bytes(obj, canonical=True) == payload, 'noncanonical logical payload')
    return _head(obj, expected_head)
