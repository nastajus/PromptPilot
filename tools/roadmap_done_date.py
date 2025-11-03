"""Append missing `(YYYY-MM-DD)` dates to Done items in docs/Roadmap.md."""
from pathlib import Path
from datetime import datetime
import re

ROADMAP = Path('docs/Roadmap.md')
today = datetime.now().strftime('%Y-%m-%d')

content = ROADMAP.read_text(encoding='utf-8').splitlines()
out = []
in_done = False
item_re = re.compile(r"^\s*-\s+~~.+?~~(.*)$")
date_re = re.compile(r"\(\d{4}-\d{2}-\d{2}\)")
for line in content:
    if line.strip().startswith('## '):
        in_done = line.strip() == '## Done'
        out.append(line)
        continue
    if in_done and item_re.match(line):
        if not date_re.search(line):
            # insert date before any [src: ...] link if present
            if '[src:' in line:
                parts = line.split('[src:')
                line = parts[0].rstrip() + f" ({today}) " + '[src:' + '[src:'.join(parts[1:])
            else:
                line = line.rstrip() + f" ({today})"
    out.append(line)

ROADMAP.write_text("\n".join(out) + "\n", encoding='utf-8')
print('Updated Done dates where missing to', today)
"""
Append missing completion dates to Roadmap Done items.

Edits `docs/Roadmap.md` and adds `(YYYY-MM-DD)` to any Done entries lacking
a date, preserving existing transcript links.
"""
