"""Extract bounded provenance metadata from an already obtained public chapter HTML.

This parser makes no network requests, executes no page JavaScript, and emits no
signed image URLs. Listed preview pages are not a claim of image inspection.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = None
        self.values = []

    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.active = []

    def handle_data(self, value):
        if self.active is not None:
            self.active.append(value)

    def handle_endtag(self, tag):
        if tag == 'script' and self.active is not None:
            self.values.append(''.join(self.active))
            self.active = None


def extract(html, book_id, chapter_id, needles):
    parser = Scripts()
    parser.feed(html)
    prefix = 'window._ROUTER_DATA = '
    candidates = [s.strip() for s in parser.values if s.strip().startswith(prefix)]
    if len(candidates) != 1:
        raise ValueError('public router data missing or ambiguous')
    payload = candidates[0][len(prefix):]
    data, end = json.JSONDecoder().raw_decode(payload)
    if payload[end:].strip() not in ('', ';'):
        raise ValueError('unexpected router-data suffix')
    reader = data['loaderData']['__session/(lang$)/book/$']
    book = reader['bookInfo']
    if book['bookId'] != book_id or reader['ssrChapterId'] != chapter_id:
        raise ValueError('book/chapter identity mismatch')
    chapters = [c for c in book['catalog']['chapters'] if c['chapterId'] == chapter_id]
    if len(chapters) != 1:
        raise ValueError('chapter navigation missing or ambiguous')
    chapter = chapters[0]
    previews = []
    for item in book['previewPages']:
        previews.append({'display_page': item['pageNum'], 'public_page_id': item['pageId'],
                         'listed_relative_uri': item['uri']})
    if len({p['display_page'] for p in previews}) != len(previews):
        raise ValueError('duplicate displayed preview page')
    matches = []
    for needle in needles:
        found = []
        for paragraph in reader['paragraphList']:
            content = json.loads(paragraph['content'])
            for line in content.get('lines', []):
                text = line.get('content', '')
                if needle in text:
                    found.append({
                        'anchor': needle, 'paragraph_id': paragraph['paragraphId'],
                        'paragraph_start_page_id': paragraph['startPageId'],
                        'paragraph_end_page_id': paragraph['endPageId'],
                        'electronic_line_id': line['lineId'],
                        'electronic_line_utf8_sha256': hashlib.sha256(text.encode()).hexdigest(),
                    })
        if len(found) != 1:
            raise ValueError('target anchor missing or ambiguous: ' + needle)
        matches.extend(found)
    result = {
        'schema': 'DALIUREN-PUBLIC-CHAPTER-PROVENANCE-2706-R1',
        'scope': 'PUBLIC_HTML_METADATA_ONLY_NOT_PAPER_FOLIO_OR_ORIGINAL_CHARACTER_PROOF',
        'book_id': book_id, 'chapter_id': chapter_id,
        'book_name_label': book['bookName'],
        'platform_edition_label': book['edition']['edition'],
        'platform_total_page_count': book['totalPage'],
        'chapter_navigation': {
            'displayed_name': ''.join(x['content'] for x in chapter['chapterName']),
            'start_display_page': chapter['startPageNum'],
            'end_display_page': chapter['endPageNumWithoutSubchapter'],
        },
        'public_preview_list': previews, 'target_electronic_matches': matches,
    }
    wire = json.dumps(result, ensure_ascii=False)
    if 'x-signature' in wire or 'x-expires' in wire or 'picUrl' in wire:
        raise ValueError('signed URL unexpectedly included')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--html', type=Path, required=True)
    parser.add_argument('--book-id', default='NCL06574A')
    parser.add_argument('--chapter-id', default='1lytk8dw7rfux')
    parser.add_argument('--needle', action='append')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    needles = args.needle or ['庚辰十月辛亥', '日德驿馬長生']
    result = extract(args.html.read_text(encoding='utf-8'), args.book_id,
                     args.chapter_id, needles)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n',
                           encoding='utf-8')
    print(json.dumps({'result': 'EXTRACTED', 'preview_count': len(result['public_preview_list']),
                      'target_anchor_count': len(result['target_electronic_matches'])},
                     ensure_ascii=False))


if __name__ == '__main__':
    main()
