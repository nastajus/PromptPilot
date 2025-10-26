from pathlib import Path
from datetime import datetime

root = Path('docs/transcripts')
today = datetime.now().strftime('%Y-%m-%d')

max_idx = 0
for p in root.glob('*.md'):
    stem = p.stem
    parts = stem.split('-')
    if len(parts) >= 2 and parts[0].isdigit():
        try:
            idx = int(parts[0])
            if idx > max_idx:
                max_idx = idx
        except ValueError:
            pass

print(f"{max_idx+1:04d}-{today}-<slug>.md")

