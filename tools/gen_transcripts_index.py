"""
Generate docs/transcripts/0000-INDEX.md grouped by date with index-only links.

Each date section lists items as: - [NNNN](transcripts/NNNN-YYYY-MM-DD-slug.md) — slug
"""
from collections import defaultdict
from pathlib import Path

TX = Path('docs/transcripts')
OUT = TX / '0000-INDEX.md'


def main():
    by_date = defaultdict(list)
    for p in sorted(TX.glob('*.md')):
        if p.name == OUT.name:
            continue
        stem = p.stem
        parts = stem.split('-', 4)
        if len(parts) < 4 or not parts[0].isdigit():
            continue
        idx = parts[0]
        date = f"{parts[1]}-{parts[2]}-{parts[3]}"
        slug = parts[4] if len(parts) >= 5 else ''
        # Try to read Title header
        title = ''
        try:
            lines = p.read_text(encoding='utf-8').splitlines()
            for ln in lines[:10]:
                if ln.lower().startswith('title:') or ln.lower().startswith('summary:'):
                    title = ln.split(':', 1)[1].strip()
                    break
        except Exception:
            pass
        display = title or slug
        by_date[date].append((idx, p.name, display))

    lines = ["# Transcript Index", "", "Grouped summaries by date.", ""]
    for date in sorted(by_date.keys()):
        lines.append(f"## {date}")
        for idx, fname, display in by_date[date]:
            lines.append(f"- [{idx}](transcripts/{fname}) — {display}")
        lines.append("")

    OUT.write_text("\n".join(lines) + "\n", encoding='utf-8')
    print('Updated', OUT)


if __name__ == '__main__':
    main()
