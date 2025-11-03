"""Pre-send transcript helper (CLI wrapper).

Creates a 'pending' transcript immediately on send, and can 'finalize' it
after the assistant replies.

Usage:
  # Create a pending transcript with a title/summary
  python tools/transcript_presend.py pending --title "..." --summary "..."

  # Finalize a transcript by index (and optionally append assistant text)
  python tools/transcript_presend.py finalize --index 0035 [--append path/to/assistant.txt]

Notes:
- This is a convenience for local workflows; it does not integrate into the
  chat client automatically. Use it in your terminal or script wrapper.
"""
from __future__ import annotations
from pathlib import Path
from datetime import datetime
import argparse
import json
import os

try:
    from zoneinfo import ZoneInfo  # Python 3.9+
except Exception:
    ZoneInfo = None

TX = Path('docs/transcripts')
STATE = Path('docs/ai/policy/agent_state.json')


def get_today() -> str:
    tz = None
    if STATE.exists():
        try:
            tz = json.loads(STATE.read_text(encoding='utf-8')).get('timezone')
        except Exception:
            tz = None
    if not tz:
        tz = os.environ.get('PROMPTPILOT_TZ')
    if tz and ZoneInfo:
        try:
            return datetime.now(ZoneInfo(tz)).strftime('%Y-%m-%d')
        except Exception:
            pass
    return datetime.now().strftime('%Y-%m-%d')


def next_index() -> int:
    max_idx = 0
    for p in TX.glob('*.md'):
        stem = p.stem
        parts = stem.split('-')
        if parts and parts[0].isdigit():
            try:
                i = int(parts[0])
                if i > max_idx:
                    max_idx = i
            except Exception:
                pass
    return max_idx + 1


def create_pending(title: str, summary: str) -> Path:
    idx = next_index()
    today = get_today()
    slug = title.lower().strip().replace(' ', '-')[:60] or 'pending'
    name = f"{idx:04d}-{today}-{slug}.md"
    path = TX / name
    header = (
        f"Date: {today}\n"
        f"Index: {idx:04d}\n"
        f"Title: {title}\n"
        f"Summary: {summary}\n"
        f"Status: Pending\n\n"
    )
    path.write_text(header, encoding='utf-8')
    print('Created pending transcript:', path)
    return path


def finalize(index: str, append_path: str | None) -> Path:
    matches = list(TX.glob(f"{index}-*.md"))
    if not matches:
        raise SystemExit(f"No transcript found for index {index}")
    path = matches[0]
    text = path.read_text(encoding='utf-8')
    if 'Status: Pending' in text:
        text = text.replace('Status: Pending', 'Status: Final', 1)
    if append_path:
        extra = Path(append_path).read_text(encoding='utf-8')
        text += "\nASSISTANT:\n" + extra.strip() + "\n"
    path.write_text(text, encoding='utf-8')
    print('Finalized transcript:', path)
    return path


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('pending')
    p.add_argument('--title', required=True)
    p.add_argument('--summary', required=True)
    f = sub.add_parser('finalize')
    f.add_argument('--index', required=True)
    f.add_argument('--append')
    args = ap.parse_args()
    if args.cmd == 'pending':
        create_pending(args.title, args.summary)
    else:
        finalize(args.index, args.append)


if __name__ == '__main__':
    main()

