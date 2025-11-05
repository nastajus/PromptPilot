"""Ensure transcript files include required sections.

Required level-3 sections:
- ### Prompt Summary
- ### Actions Summary
- ### User Prompt (verbatim)

If missing, append placeholders to the end of the file so authors can fill in.
"""
from pathlib import Path

TX = Path('docs/transcripts')


def ensure_sections(p: Path) -> bool:
    text = p.read_text(encoding='utf-8')
    needed = []
    for h in ("### Prompt Summary", "### Actions Summary", "### User Prompt (verbatim)"):
        if h not in text:
            needed.append(h)
    if not needed:
        return False
    add = ["", "---"]
    for h in needed:
        add.extend([h, "(to be filled)", ""])
    p.write_text(text.rstrip() + "\n" + "\n".join(add) + "\n", encoding='utf-8')
    return True


def main():
    changed = 0
    for p in sorted(TX.glob('*.md')):
        if p.name == 'README.md':
            continue
        try:
            if ensure_sections(p):
                changed += 1
        except Exception:
            pass
    print('Transcript sections ensured; files updated:', changed)


if __name__ == '__main__':
    main()



