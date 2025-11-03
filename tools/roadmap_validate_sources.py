"""Validate that each Roadmap item has a transcript link.

Accepts index-only labels like `[0001](transcripts/0001-...)` and does not
require the old `[src: ...]` format.
"""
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
        ls = line.strip()
        has_index_link = bool(re.search(r"\[(\d{4})\]\(transcripts/\1-", ls))
        if not has_index_link:
            issues.append((current, ls))

if issues:
    print('Roadmap items missing [src:] transcript link:')
    for sec, item in issues:
        print(f" - {sec}: {item}")
    sys.exit(1)
print('All roadmap items include transcript index links.')
