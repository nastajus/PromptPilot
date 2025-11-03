"""Validate that each Roadmap item has a transcript link."""
from pathlib import Path
import re
import sys

ROADMAP = Path('docs/Roadmap.md')
text = ROADMAP.read_text(encoding='utf-8')

sections = ['## Now', '## Next', '## Later', '## Done', '## Defer']
current = None
issues = []
for line in text.splitlines():
    if any(line.strip().startswith(s) for s in sections):
        for s in sections:
            if line.strip().startswith(s):
                current = s
                break
        continue
    if current and line.strip().startswith('- '):
        if '[src:' not in line:
            issues.append((current, line.strip()))

if issues:
    print('Roadmap items missing [src:] transcript link:')
    for sec, item in issues:
        print(f" - {sec}: {item}")
    sys.exit(1)
print('All roadmap items include [src:] links.')
"""
Validate that each Roadmap item has a transcript link.

Scans `docs/Roadmap.md` and ensures items under Now/Next/Later/Done include
a transcript link. Designed to work with index-only label `[000x](transcripts/...)`.
"""
