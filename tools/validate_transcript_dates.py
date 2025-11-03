"""
Validate that transcript filename dates match header dates (if present).

For each docs/transcripts/NNNN-YYYY-MM-DD-*.md, this checks the first ~30 lines
for a header date like one of:
  - Date: YYYY-MM-DD
  - DATE: YYYY-MM-DD
  - Timestamp: YYYY-MM-DD ...

If a header date is present and the filename's YYYY-MM-DD differs, prints an
error and returns non-zero. If no header date is present, the file is skipped
without error (opt-in behavior to avoid blocking older transcripts).
"""
import re
from pathlib import Path
import sys

DOCS = Path('docs')
TX = DOCS / 'transcripts'

DATE_RE = re.compile(r'(?:^|\b)(\d{4}-\d{2}-\d{2})(?:\b)')


def header_date(lines):
    for i, line in enumerate(lines[:30]):
        if line.lower().startswith(('date:', 'timestamp:', 'time:', 'created:')):
            m = DATE_RE.search(line)
            if m:
                return m.group(1)
    return None


def main():
    errors = []
    for p in sorted(TX.glob('*.md')):
        stem = p.stem
        parts = stem.split('-', 4)
        if len(parts) < 4 or not parts[0].isdigit():
            continue
        fn_date = f"{parts[1]}-{parts[2]}-{parts[3]}"
        try:
            lines = p.read_text(encoding='utf-8').splitlines()
        except Exception:
            continue
        hd = header_date(lines)
        if hd and hd != fn_date:
            errors.append(f"{p}: header date {hd} != filename date {fn_date}")
    if errors:
        print("Transcript date validation failed:\n" + "\n".join(errors))
        sys.exit(1)
    print("Transcript dates OK (no mismatches or no headers present)")


if __name__ == '__main__':
    main()

