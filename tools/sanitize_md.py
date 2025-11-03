"""Normalize problematic Unicode punctuation in Markdown files."""
from pathlib import Path
import sys

REPLACEMENTS = {
    '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
    '\u2013': '-', '\u2014': '-', '\u2026': '...', '\u00a0': ' ',
}

def sanitize_path(p: Path):
    try:
        text = p.read_text(encoding='utf-8')
    except Exception:
        return False
    orig = text
    for k, v in REPLACEMENTS.items():
        text = text.replace(k, v)
    if text != orig:
        p.write_text(text, encoding='utf-8')
        return True
    return False

def main():
    docs = Path('docs')
    changed = 0
    for p in docs.rglob('*.md'):
        if 'transcripts' in p.parts:
            continue
        if sanitize_path(p):
            changed += 1
    print(f'Sanitized {changed} files')

if __name__ == '__main__':
    main()
"""
Normalize problematic Unicode punctuation in Markdown files.

Replaces smart quotes/dashes/ellipsis/nbsp with ASCII equivalents to avoid
formatting artifacts across platforms.
"""
