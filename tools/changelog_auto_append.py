"""
Auto-append concise Unreleased bullets to docs/CHANGELOG.md based on staged files.

Heuristics (non-exhaustive):
 - If tools/*transcripts* or docs/transcripts/* staged: add a Transcripts bullet
 - If tools/gen_tools_doc.py or docs/Tools-Guide.md staged: add a Tools-Guide bullet
 - If docs/ai/policy/* or docs/ai/records/* staged: add a Policy/Records bullet

Runs before the enforcer so that CHANGELOG is staged automatically.
"""
import subprocess
from pathlib import Path

CL = Path('docs/CHANGELOG.md')


def staged_files():
    out = subprocess.check_output(['git','diff','--cached','--name-only'], text=True)
    return [l.strip() for l in out.splitlines() if l.strip()]


def ensure_unreleased_section(txt: str) -> str:
    if '## [Unreleased]' in txt:
        return txt
    return txt.replace('\n# Changelog\n', '\n# Changelog\n\n## [Unreleased]\n', 1)


def append_bullets(txt: str, bullets: list[str], source_link: str | None) -> str:
    lines = txt.splitlines()
    out = []
    inserted = False
    i = 0
    while i < len(lines):
        out.append(lines[i])
        if not inserted and lines[i].startswith('## [Unreleased]'):
            # insert bullets after this line
            for b in bullets:
                if b not in txt:
                    out.append(f"- {b}")
            if source_link:
                out.append(f"- Source: {source_link}")
            inserted = True
        i += 1
    if not inserted:
        # if missing section, append at end
        out.append('')
        out.append('## [Unreleased]')
        for b in bullets:
            if b not in txt:
                out.append(f"- {b}")
        if source_link:
            out.append(f"- Source: {source_link}")
    return "\n".join(out) + "\n"


def main():
    files = staged_files()
    bullets = []
    # Find newly added transcript to use as source link (highest index wins if multiple)
    tx_files = [f for f in files if f.startswith('docs/transcripts/')]
    source_link = None
    if tx_files:
        def idx_of(path: str) -> int:
            name = Path(path).name
            try:
                return int(name.split('-', 1)[0])
            except Exception:
                return -1
        tx = max(tx_files, key=idx_of)
        name = Path(tx).name
        idx = name.split('-', 1)[0]
        source_link = f"[{idx}](transcripts/{name})"
    if any(f.startswith('docs/transcripts/') or ('transcript' in f and f.startswith('tools/')) for f in files):
        bullets.append('Transcripts: headers/validator/index and date normalization updates')
    if any(f.endswith('gen_tools_doc.py') or f == 'docs/Tools-Guide.md' for f in files):
        bullets.append('Tools-Guide: linked sections and auto-regeneration')
    if any(f.startswith('docs/ai/policy/') or f.startswith('docs/ai/records/') for f in files):
        bullets.append('Governance updates across Policy/Records')
    if not bullets:
        return
    txt = CL.read_text(encoding='utf-8')
    txt = ensure_unreleased_section(txt)
    new_txt = append_bullets(txt, bullets, source_link)
    if new_txt != txt:
        CL.write_text(new_txt, encoding='utf-8')
        print('CHANGELOG: appended bullets under Unreleased')
    else:
        print('CHANGELOG: no new bullets appended')


if __name__ == '__main__':
    main()
