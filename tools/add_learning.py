"""Append a Learning entry to the Learning Journal.

Usage:
  python tools/add_learning.py --title "..." --notes "..." [--tags "a,b"] [--source transcripts/NNNN-YYYY-MM-DD-slug.md]

Writes a dated entry at the top of the Entries section in
docs/ai/records/Learning-Journal.md.
"""
import argparse
from datetime import datetime
from pathlib import Path

JOURNAL = Path('docs/ai/records/Learning-Journal.md')


def build_block(title: str, notes: str, tags: str | None, source: str | None) -> str:
    date = datetime.now().strftime('%Y-%m-%d')
    lines = [
        f"Date: {date}",
        f"Title: {title}",
        f"Tags: {tags or ''}",
    ]
    if source:
        # Convert to index-only display if possible
        name = Path(source).name
        idx = name.split('-', 1)[0] if '-' in name else name
        lines.append(f"Source: [{idx}]({source})")
    else:
        lines.append("Source: ")
    lines.append("Notes:")
    for b in notes.strip().split('\n'):
        b = b.strip()
        if not b:
            continue
        lines.append(f"- {b}")
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--title', required=True)
    ap.add_argument('--notes', required=True)
    ap.add_argument('--tags')
    ap.add_argument('--source')
    args = ap.parse_args()

    text = JOURNAL.read_text(encoding='utf-8')
    block = build_block(args.title, args.notes, args.tags, args.source)
    marker = '\nEntries\n\n'
    if marker in text:
        head, tail = text.split(marker, 1)
        new = head + marker + block + tail
    else:
        new = text.rstrip() + '\n\n' + block
    JOURNAL.write_text(new, encoding='utf-8')
    print('Added learning to journal')


if __name__ == '__main__':
    main()

