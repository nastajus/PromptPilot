from pathlib import Path
import re

ROADMAP = Path('docs/Roadmap.md')
text = ROADMAP.read_text(encoding='utf-8')

# Replace patterns like [src: docs/transcripts/0001-...md] or [src: [label](transcripts/0001-...md)]
text = re.sub(r"\[src:\s*docs/(transcripts/(\d{4})-[^)]+)\]", r"[\2](\1)", text)
text = re.sub(r"\[src:\s*\[[^\]]*\]\((transcripts/(\d{4})-[^)]+)\)\]", r"[\2](\1)", text)
text = re.sub(r"\[src:\s*(transcripts/(\d{4})-[^)]+)\]", r"[\2](\1)", text)

ROADMAP.write_text(text, encoding='utf-8')
print('Rewrote roadmap links to index-only labels')

