"""
Normalize transcript filenames' dates based on file modification date.

Renames docs/transcripts/NNNN-YYYY-MM-DD-slug.md to use the file's local
modification date (YYYY-MM-DD). Updates references across docs/ accordingly.
Use --min-index to limit renames to indices >= value.
"""
import argparse
from pathlib import Path
from datetime import datetime

DOCS = Path('docs')
TX = DOCS / 'transcripts'

def rename_and_patch(min_index: int):
    changed = []
    for p in sorted(TX.glob('*.md')):
        stem = p.stem
        parts = stem.split('-', 4)
        # expected: IDX-YYYY-MM-DD-slug
        if len(parts) < 4 or not parts[0].isdigit():
            continue
        idx = int(parts[0])
        if min_index and idx < min_index:
            continue
        # compute mtime date
        mdate = datetime.fromtimestamp(p.stat().st_mtime).strftime('%Y-%m-%d')
        cur_date = f"{parts[1]}-{parts[2]}-{parts[3]}" if len(parts) >= 4 else parts[1]
        if cur_date == mdate:
            continue
        # slug is everything after IDX-YYYY-MM-DD-
        slug_start = len(parts[0]) + 1 + len(cur_date) + 1
        slug = stem[slug_start:]
        if slug.endswith('.md'):
            slug = slug[:-3]
        new_name = f"{parts[0]}-{mdate}-{slug}.md"
        new_path = p.with_name(new_name)
        old_rel = f"transcripts/{p.name}"
        new_rel = f"transcripts/{new_path.name}"
        p.rename(new_path)
        # patch references in docs
        for d in DOCS.rglob('*.md'):
            txt = d.read_text(encoding='utf-8')
            if old_rel in txt:
                d.write_text(txt.replace(old_rel, new_rel), encoding='utf-8')
        changed.append((p.name, new_path.name))
    return changed

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--min-index', type=int, default=0)
    args = ap.parse_args()
    changed = rename_and_patch(args.min_index)
    for o, n in changed:
        print('Renamed', o, '->', n)
    if not changed:
        print('No changes needed')

if __name__ == '__main__':
    main()
