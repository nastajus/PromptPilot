import argparse
from pathlib import Path

def apply(section: str, title: str, transcript: str):
    path = Path('docs/Roadmap.md')
    lines = path.read_text(encoding='utf-8').splitlines()
    out = []
    inserted = False
    for i, line in enumerate(lines):
        out.append(line)
        if line.strip() == f'## {section}':
            out.append(f"- {title} [{Path(transcript).stem.split('-')[0]}]({transcript})")
            inserted = True
    if not inserted:
        out.append('')
        out.append(f'## {section}')
        out.append(f"- {title} [{Path(transcript).stem.split('-')[0]}]({transcript})")
    path.write_text("\n".join(out) + "\n", encoding='utf-8')
    print('Applied to Roadmap:', section, title)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--section', required=True, choices=['Now','Next','Later','Done'])
    ap.add_argument('--title', required=True)
    ap.add_argument('--transcript', required=True)
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()
    if args.apply:
        apply(args.section, args.title, args.transcript)
    else:
        print('Dry-run; use --apply to write changes.')

if __name__ == '__main__':
    main()
"""
Roadmap proposer/apply helper.

Inserts a single list item into a named section (Now/Next/Later/Done) in
`docs/Roadmap.md` with an index-only transcript link label `[000x]`.
Usage: `python tools/roadmap_propose_and_apply.py --section Next --title '...' --transcript transcripts/NNNN-YYYY-MM-DD-slug.md --apply`
"""
