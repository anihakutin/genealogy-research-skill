#!/usr/bin/env python3
"""Find candidates in authorized local UTF-8 newspaper text. No network or edits."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import unicodedata as ud


def fold(text):
    text = ud.normalize('NFKC', text).casefold().replace('ł', 'l')
    return ''.join(c for c in ud.normalize('NFD', text) if not ud.combining(c))


def scan(path, terms):
    """Return a coverage entry even for missing, broken and empty inputs."""
    row = dict(file=str(path), terms=terms, hits=[], reviewed=False,
               searched_utc=datetime.now(timezone.utc).isoformat())
    try:
        raw = path.read_bytes()
        row['sha256'] = hashlib.sha256(raw).hexdigest()
        text = raw.decode('utf-8-sig')
    except (UnicodeDecodeError, OSError) as e:
        return dict(row, status='unreadable', reason=type(e).__name__)
    if re.match(r'(?is)\s*(?:<!doctype html|<html\b|<\?xml|%PDF-|[45]\d\d\s+\w+\s+error)', text) or '\x00' in text:
        return dict(row, status='unexpected_format')
    if not any(c.isalpha() for c in text):
        return dict(row, status='no_text')
    patterns = [(t, re.compile(r'(?<!\w)' + re.escape(fold(t)) + r'(?!\w)')) for t in terms]
    for page, block in enumerate(text.split('\f'), 1):
        lines = block.splitlines()
        for i, line in enumerate(lines):
            # Only join visible end-of-line breaks. Never join across form feeds.
            joined = re.search(r'(?<=\w)[\u00ad‐-]\s*$', line)
            folded = fold(line)
            for term, pattern in patterns:
                match = pattern.search(folded)
                if not match and joined and i + 1 < len(lines):
                    prefix = fold(line[:joined.start()])
                    m = pattern.search(prefix + fold(lines[i+1].lstrip()))
                    if m and m.start() < len(prefix) < m.end():
                        match = m
                if match:
                    row['hits'].append(dict(term=term, block=page, line=i+1,
                                            context=lines[max(i-1, 0):i+3]))
    return dict(row, status='candidates' if row['hits'] else 'no_text_match')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--term', action='append', required=True, help='literal variant, repeat as needed')
    p.add_argument('files', type=Path, nargs='+')
    a = p.parse_args()
    if any(not fold(t).strip() for t in a.term):
        p.error('Empty term')
    for path in a.files:
        print(json.dumps(scan(path, a.term), ensure_ascii=False))
