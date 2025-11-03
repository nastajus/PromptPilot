"""Pre-commit enforcement: one prompt → one transcript file."""
import subprocess
import sys

def main():
    out = subprocess.check_output(['git','diff','--cached','--name-status'], text=True)
    added = [l.split('\t',1)[1] for l in out.splitlines() if l.startswith('A\t')]
    added_transcripts = [p for p in added if p.startswith('docs/transcripts/') and p.endswith('.md')]
    if not added_transcripts:
        print('Error: No new transcript file added in this commit. One prompt → one transcript file is required.', file=sys.stderr)
        sys.exit(1)
    print('Transcript per-prompt check passed:', ', '.join(added_transcripts))

if __name__ == '__main__':
    main()
"""
Pre-commit enforcement: one prompt → one transcript file.

Ensures that each commit adds at least one new file under `docs/transcripts/`.
Prevents accidental loss of prompt history by blocking commits with no
new transcript files.
"""
