"""
Backfill and enforce a minimal header for transcripts.

Adds (if missing) at the very top of each transcript:

  Date: YYYY-MM-DD
  Index: NNNN
  Title: <derived from filename slug>

The date and index are derived from the filename `NNNN-YYYY-MM-DD-...md`.
Existing content is preserved below a blank line.
"""
from pathlib import Path

DOCS = Path('docs')
TX = DOCS / 'transcripts'


def slug_to_title(stem: str) -> str:
    parts = stem.split('-', 4)
    slug = parts[4] if len(parts) >= 5 else ''
    title = slug.replace('-', ' ').strip()
    if not title:
        return 'Transcript'
    return title[:1].upper() + title[1:]


def ensure_header(p: Path):
    stem = p.stem
    parts = stem.split('-', 4)
    if len(parts) < 4 or not parts[0].isdigit():
        return False
    index = parts[0]
    fn_date = f"{parts[1]}-{parts[2]}-{parts[3]}"
    text = p.read_text(encoding='utf-8')
    lines = text.splitlines()
    # If a Date header already present in first few lines, we still may add Title
    head = "\n".join(lines[:8]).lower()
    has_date = 'date:' in head
    has_title = 'title:' in head or 'summary:' in head
    added_any = False
    header_lines = []
    if not has_date:
        header_lines.append(f"Date: {fn_date}")
        header_lines.append(f"Index: {index}")
        header_lines.append(f"Title: {slug_to_title(stem)}")
        header_lines.append(f"Summary: {slug_to_title(stem)}")
        header_lines.append("")
        p.write_text("\n".join(header_lines) + text, encoding='utf-8')
        return True
    if not has_title:
        # Insert Title after existing first header line block
        title_line = f"Title: {slug_to_title(stem)}"
        summary_line = f"Summary: {slug_to_title(stem)}"
        # find insertion point: after any initial non-empty header lines (<10)
        insert_at = 0
        for i, line in enumerate(lines[:10]):
            if line.strip() == '':
                insert_at = i + 1
                break
        else:
            insert_at = 0
        new_lines = lines[:insert_at] + [title_line, summary_line, ""] + lines[insert_at:]
        p.write_text("\n".join(new_lines), encoding='utf-8')
        added_any = True
    return added_any


def main():
    changed = 0
    for p in sorted(TX.glob('*.md')):
        if p.name.lower().startswith('0000-'):
            continue
        try:
            if ensure_header(p):
                changed += 1
        except Exception:
            continue
    print(f"Transcript headers ensured; files updated: {changed}")


if __name__ == '__main__':
    main()
