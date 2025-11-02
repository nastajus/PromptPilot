import sys
from pathlib import Path
from datetime import datetime

today = datetime.now().strftime('%Y-%m-%d')
transcripts = list(Path('docs/transcripts').glob(f'*-{today}-*.md'))
if not transcripts:
    print(f'Error: No transcript file for today ({today}) staged/added. Please add a transcript for this prompt.', file=sys.stderr)
    sys.exit(1)
print('Transcript check passed for today:', today)

