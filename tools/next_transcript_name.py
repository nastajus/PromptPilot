"""Suggest the next transcript filename for today (timezone-aware)."""
from pathlib import Path
from datetime import datetime
import json
import os
try:
    from zoneinfo import ZoneInfo  # Python 3.9+
except Exception:
    ZoneInfo = None

root = Path('docs/transcripts')

def resolve_today():
    tz = os.environ.get('PROMPTPILOT_TZ')
    cfg = Path('docs/config.json')
    if not tz and cfg.exists():
        try:
            data = json.loads(cfg.read_text(encoding='utf-8'))
            tz = data.get('timezone')
        except Exception:
            tz = None
    if tz and ZoneInfo:
        try:
            return datetime.now(ZoneInfo(tz)).strftime('%Y-%m-%d')
        except Exception:
            pass
    # Fallback: local time
    return datetime.now().strftime('%Y-%m-%d')

today = resolve_today()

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
"""
Suggest the next transcript filename for today.

Honors timezone via `PROMPTPILOT_TZ` or `docs/config.json` (if present),
then prints `NNNN-YYYY-MM-DD-<slug>.md` with the next index.
"""
