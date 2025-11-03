"""
Backfill and enforce a minimal header for transcripts.

Adds (if missing) at the very top of each transcript:

  Date: YYYY-MM-DD
  Index: NNNN

The date and index are derived from the filename `NNNN-YYYY-MM-DD-...md`.
Existing content is preserved below a blank line.
"""
from pathlib import Path

DOCS = Path('docs')
TX = DOCS / 'transcripts'


def ensure_header(p: Path):
    stem = p.stem
    parts = stem.split('-', 4)
    if len(parts) < 4 or not parts[0].isdigit():
        return False
    index = parts[0]
    fn_date = f"{parts[1]}-{parts[2]}-{parts[3]}"
    text = p.read_text(encoding='utf-8')
    lines = text.splitlines()
    # If a Date header already present in first few lines, skip
    head = "\n".join(lines[:5]).lower()
    if 'date:' in head:
        return False
    header = f"Date: {fn_date}\nIndex: {index}\n\n"
    p.write_text(header + text, encoding='utf-8')
    return True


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

