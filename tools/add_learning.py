"""Append a Learning entry to the Learning Journal.

Usage:
  python tools/add_learning.py --title "..." --notes "..." [--tags "a,b"] [--source transcripts/NNNN-YYYY-MM-DD-slug.md]

Writes a dated entry grouped by date with LJ index:
  ## YYYY-MM-DD
  ### [LJ-001] Title
  Tags: tag1, tag2 • [000x](transcripts/...)
  - note bullet(s)
"""
import argparse
import re
from datetime import datetime
from pathlib import Path
from tools.mentions_util import apply_policy

JOURNAL = Path('docs/ai/records/Learning-Journal.md')


def next_lj_index(text: str) -> int:
    nums = [int(m.group(1)) for m in re.finditer(r"^### \[LJ-(\d+)\]", text, flags=re.M)]
    return (max(nums) + 1) if nums else 1


def build_block(idx: int, title: str, notes: str, tags: str | None, source: str | None) -> str:
    lines = [f"### [LJ-{idx:03d}] {title}"]
    tag_text = tags or ''
    if source:
        name = Path(source).name
        sidx = name.split('-', 1)[0] if '-' in name else name
        lines.append(f"Tags: {tag_text} • [{sidx}]({source})")
    else:
        lines.append(f"Tags: {tag_text}")
    for b in notes.strip().split('\n'):
        b = b.strip()
        if not b:
            continue
        lines.append(f"- {b}")
    lines.append("")
    return "\n".join(lines)


def insert_under_date(text: str, date: str, block: str) -> str:
    # Ensure Entries marker
    if '\nEntries\n' not in text:
        text = text.rstrip() + '\n\nEntries\n\n'
    # Ensure date header exists
    date_header = f"## {date}\n"
    if date_header not in text:
        text = text.replace('Entries\n', 'Entries\n\n' + date_header + '\n', 1)
    # Insert block at end of date section
    head, tail = text.split(date_header, 1)
    if '\n## ' in tail:
        sect, rest = tail.split('\n## ', 1)
        return head + date_header + sect.rstrip() + '\n\n' + block + '\n## ' + rest
    else:
        return head + date_header + tail.rstrip() + '\n\n' + block + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--title', required=True)
    ap.add_argument('--notes', required=True)
    ap.add_argument('--tags')
    ap.add_argument('--source', action='append', help='May be repeated to include multiple transcript paths')
    args = ap.parse_args()

    text = JOURNAL.read_text(encoding='utf-8')
    date = datetime.now().strftime('%Y-%m-%d')
    idx = next_lj_index(text)
    sources = args.source or []
    selected = apply_policy(sources)
    src_text = []
    for s in selected:
        name = Path(s).name
        sidx = name.split('-', 1)[0] if '-' in name else name
        src_text.append(f"[{sidx}]({s})")
    if src_text:
        args.notes = "Sources: " + " ".join(src_text) + "\n" + args.notes
    block = build_block(idx, args.title, args.notes, args.tags, None)
    new = insert_under_date(text, date, block)
    JOURNAL.write_text(new, encoding='utf-8')
    print('Added learning to journal')


if __name__ == '__main__':
    main()

