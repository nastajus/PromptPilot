"""
Fix transcript filenames that include an accidental extra "-10-27-" segment
in the slug (e.g., 0019-2025-11-02-10-27-auto-propose.md -> 0019-2025-11-02-auto-propose.md).

Also updates references across docs/ to the new path.
"""
from pathlib import Path

DOCS = Path('docs')
TX = DOCS / 'transcripts'


def main():
    changed = []
    for p in sorted(TX.glob('*.md')):
        stem = p.stem  # NNNN-YYYY-MM-DD-...  possibly with -10-27- immediately after date
        parts = stem.split('-')
        if len(parts) < 5:
            continue
        # parts: [idx, yyyy, mm, dd, rest...]
        idx, yyyy, mm, dd, *rest = parts
        # If the next two parts are ['10','27'], drop them
        if len(rest) >= 2 and rest[0] == '10' and rest[1] == '27':
            rest = rest[2:]
            new_stem = '-'.join([idx, yyyy, mm, dd] + rest)
            new_name = new_stem + '.md'
            new_path = p.with_name(new_name)
            old_rel = f"transcripts/{p.name}"
            new_rel = f"transcripts/{new_name}"
            p.rename(new_path)
            # Patch references in all docs/*.md
            for d in DOCS.rglob('*.md'):
                txt = d.read_text(encoding='utf-8')
                if old_rel in txt:
                    d.write_text(txt.replace(old_rel, new_rel), encoding='utf-8')
            changed.append((p.name, new_name))
    if changed:
        for o, n in changed:
            print(f"Renamed {o} -> {n}")
    else:
        print("No filenames with '-10-27-' found to fix")


if __name__ == '__main__':
    main()

